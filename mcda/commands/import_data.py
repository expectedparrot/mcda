from __future__ import annotations

import json
import csv
import re
from pathlib import Path

import typer

from mcda.commands.common import ctx_project, output
from mcda.core.errors import UserError
from mcda.core.ids import local_iso_now, validate_id
from mcda.core.store import append_record, list_entities, write_entity

app = typer.Typer(no_args_is_help=True, add_completion=False)


def _csv_rows(file: Path) -> list[dict[str, str]]:
    try:
        with file.open(encoding="utf-8-sig", newline="") as stream:
            return list(csv.DictReader(stream))
    except OSError as exc:
        raise UserError("Could not read CSV import.", {"file": str(file), "error": str(exc)}) from exc


@app.command("alternatives")
def import_alternatives(ctx: typer.Context, file: Path = typer.Option(..., "--file")) -> None:
    rows = _csv_rows(file)
    if not rows or not {"id", "name"}.issubset(rows[0]):
        raise UserError("Alternatives CSV requires id and name columns.", {"file": str(file)})
    project = ctx_project(ctx)
    existing = {item["id"] for item in list_entities(project, "alternatives")}
    ids = [row.get("id", "").strip() for row in rows]
    if any(not item for item in ids) or len(ids) != len(set(ids)) or set(ids) & existing:
        raise UserError("Alternative IDs must be nonempty, unique, and new.", {"ids": ids})
    entities = []
    reserved = {"id", "name", "type", "description"}
    for row in rows:
        alt_id = row["id"].strip()
        validate_id(alt_id, "alternative id")
        alt_type = (row.get("type") or "candidate").strip() or "candidate"
        if alt_type not in {"candidate", "reference"}:
            raise UserError("Alternative type must be candidate or reference.", {"id": alt_id, "type": alt_type})
        data = {"id": alt_id, "name": row["name"], "type": alt_type,
                "description": row.get("description", ""), "added_at": local_iso_now()}
        meta = {key: value for key, value in row.items() if key not in reserved and value not in (None, "")}
        if meta:
            data["meta"] = {key: {"value": value, "type": "string", "source": str(file.resolve())} for key, value in meta.items()}
        entities.append(data)
    for item in entities:
        write_entity(project, "alternatives", item["id"], item)
    output(ctx, {"imported": len(entities), "file": str(file.resolve())})


@app.command("performance")
def import_performance(ctx: typer.Context, file: Path = typer.Option(..., "--file"),
                       participant: str = typer.Option(..., "--participant")) -> None:
    rows = _csv_rows(file)
    project = ctx_project(ctx)
    alternatives = {item["id"] for item in list_entities(project, "alternatives")}
    criteria = {item["id"] for item in list_entities(project, "criteria") if item.get("direction")}
    if not rows or "alternative_id" not in rows[0]:
        raise UserError("Performance CSV requires an alternative_id column.", {"file": str(file)})
    criterion_columns = [key for key in rows[0] if key != "alternative_id"]
    if not criterion_columns or set(criterion_columns) - criteria:
        raise UserError("Performance CSV contains no known leaf criterion columns.", {
            "unknown": sorted(set(criterion_columns) - criteria), "available": sorted(criteria),
        })
    if participant not in {p["id"] for p in list_entities(project, "participants")}:
        raise UserError("Unknown participant.", {"participant": participant})
    pending = []
    seen_cells = set()
    for row in rows:
        alt_id = row["alternative_id"].strip()
        if alt_id not in alternatives:
            raise UserError("Performance CSV references an unknown alternative.", {"alternative": alt_id})
        for criterion in criterion_columns:
            cell = (alt_id, criterion)
            if cell in seen_cells:
                raise UserError("Performance CSV contains duplicate alternative/criterion cells.", {"cell": list(cell)})
            seen_cells.add(cell)
            try:
                value = float(row[criterion])
            except (TypeError, ValueError) as exc:
                raise UserError("Performance value must be numeric.", {"alternative": alt_id, "criterion": criterion,
                                                                         "value": row.get(criterion)}) from exc
            pending.append((alt_id, criterion, value))
    for alt_id, criterion, value in pending:
        append_record(project, "perf", [participant, alt_id, criterion], {
            "participant": participant, "alternative": alt_id, "criterion": criterion, "value": value,
            "recorded_at": local_iso_now(), "source": "import", "source_file": str(file.resolve()),
        })
    output(ctx, {"imported": len(pending), "participant": participant, "file": str(file.resolve())})


@app.command("weights")
def import_weights(ctx: typer.Context, file: Path = typer.Option(..., "--file"),
                   participant: str = typer.Option(..., "--participant")) -> None:
    rows = _csv_rows(file)
    project = ctx_project(ctx)
    if not rows or not {"criterion_id", "value"}.issubset(rows[0]):
        raise UserError("Weights CSV requires criterion_id and value columns.", {"file": str(file)})
    participant_ids = {p["id"] for p in list_entities(project, "participants")}
    criteria = {c["id"] for c in list_entities(project, "criteria")}
    if participant not in participant_ids:
        raise UserError("Unknown participant.", {"participant": participant})
    pending = []
    seen = set()
    for row in rows:
        criterion = row["criterion_id"].strip()
        if criterion not in criteria or criterion in seen:
            raise UserError("Weights CSV has an unknown or duplicate criterion.", {"criterion": criterion})
        seen.add(criterion)
        try:
            value = float(row["value"])
        except (TypeError, ValueError) as exc:
            raise UserError("Weight value must be numeric.", {"criterion": criterion, "value": row.get("value")}) from exc
        pending.append((criterion, value))
    for criterion, value in pending:
        append_record(project, "weights", [participant, criterion], {
            "participant": participant, "criterion": criterion, "value": value,
            "recorded_at": local_iso_now(), "elicitation_method": "import", "source_file": str(file.resolve()),
        })
    output(ctx, {"imported": len(pending), "participant": participant, "file": str(file.resolve())})


@app.command("project")
def import_project(ctx: typer.Context, file: Path = typer.Option(..., "--file")) -> None:
    try:
        payload = json.loads(file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise UserError("Could not read project import JSON.", {"file": str(file), "error": str(exc)}) from exc
    if not isinstance(payload, dict):
        raise UserError("Project import must be a JSON object.")
    project = ctx_project(ctx)
    existing = {
        "alternatives": {x["id"] for x in list_entities(project, "alternatives")},
        "criteria": {x["id"] for x in list_entities(project, "criteria")},
        "participants": {x["id"] for x in list_entities(project, "participants")},
    }
    entity_keys = ("alternatives", "criteria", "participants")
    additions: dict[str, list[dict]] = {}
    for collection in entity_keys:
        items = payload.get(collection, [])
        if not isinstance(items, list):
            raise UserError(f"{collection} must be a list.")
        additions[collection] = items
        ids = []
        for item in items:
            if not isinstance(item, dict) or not isinstance(item.get("id"), str):
                raise UserError(f"Every {collection} entry must have an id.", {"entry": item})
            validate_id(item["id"])
            ids.append(item["id"])
        duplicates = sorted({item for item in ids if ids.count(item) > 1})
        conflicts = sorted(set(ids) & existing[collection])
        if duplicates or conflicts:
            raise UserError(f"Duplicate {collection} in import.", {"duplicates": duplicates, "existing": conflicts})
    for criterion in additions["criteria"]:
        direction = criterion.get("direction")
        if direction is not None:
            aliases = {"min": "min", "minimize": "min", "minimise": "min",
                       "max": "max", "maximize": "max", "maximise": "max"}
            normalized = aliases.get(str(direction).lower())
            if normalized is None:
                raise UserError("Imported criterion has an unsupported direction.", {
                    "criterion": criterion["id"], "direction": direction, "accepted": sorted(aliases),
                })
            criterion["direction"] = normalized

    alternative_ids = existing["alternatives"] | {item["id"] for item in additions["alternatives"]}
    criterion_ids = existing["criteria"] | {item["id"] for item in additions["criteria"]}
    performance_criterion_ids = {
        item["id"] for item in [*list_entities(project, "criteria"), *additions["criteria"]]
        if item.get("direction")
    }
    participant_ids = existing["participants"] | {item["id"] for item in additions["participants"]}
    weights = payload.get("weights", {})
    performance = payload.get("performance", {})
    if not isinstance(weights, dict) or not isinstance(performance, dict):
        raise UserError("weights and performance must be JSON objects.")
    problems = []
    for participant, values in weights.items():
        if not isinstance(values, dict):
            problems.append({"participant": participant, "field": "weights", "problem": "expected_object"})
            continue
        if participant not in participant_ids:
            problems.append({"participant": participant, "field": "weights"})
        for criterion, value in values.items():
            if criterion not in criterion_ids or not isinstance(value, (int, float)) or isinstance(value, bool):
                problems.append({"participant": participant, "criterion": criterion, "field": "weights"})
    for participant, alternatives in performance.items():
        if not isinstance(alternatives, dict):
            problems.append({"participant": participant, "field": "performance", "problem": "expected_object"})
            continue
        if participant not in participant_ids:
            problems.append({"participant": participant, "field": "performance"})
        for alternative, values in alternatives.items():
            if not isinstance(values, dict):
                problems.append({"participant": participant, "alternative": alternative,
                                 "field": "performance", "problem": "expected_object"})
                continue
            if alternative not in alternative_ids:
                problems.append({"participant": participant, "alternative": alternative, "field": "performance"})
            for criterion, value in values.items():
                if criterion not in performance_criterion_ids or not isinstance(value, (int, float)) or isinstance(value, bool):
                    problems.append({"participant": participant, "alternative": alternative, "criterion": criterion,
                                     "field": "performance"})
    if problems:
        raise UserError("Import references unknown IDs or non-numeric values; nothing was written.", {"problems": problems})

    for collection, items in additions.items():
        for item in items:
            write_entity(project, collection, item["id"], item)
    imported_weights = 0
    for participant, values in weights.items():
        for criterion, value in values.items():
            append_record(project, "weights", [participant, criterion], {
                "participant": participant, "criterion": criterion, "value": float(value),
                "recorded_at": local_iso_now(), "elicitation_method": "import",
                "source_file": str(file.resolve()),
            })
            imported_weights += 1
    imported_performance = 0
    for participant, alternatives in performance.items():
        for alternative, values in alternatives.items():
            for criterion, value in values.items():
                append_record(project, "perf", [participant, alternative, criterion], {
                    "participant": participant, "alternative": alternative, "criterion": criterion,
                    "value": float(value), "recorded_at": local_iso_now(), "source": "import",
                    "source_file": str(file.resolve()),
                })
                imported_performance += 1
    output(ctx, {"alternatives": len(additions["alternatives"]), "criteria": len(additions["criteria"]),
                 "participants": len(additions["participants"]), "weights": imported_weights,
                 "performance": imported_performance, "source_file": str(file.resolve())})


@app.command("epiq")
def import_epiq(ctx: typer.Context, file: Path = typer.Option(..., "--from-epiq"),
                kind: str = typer.Option(..., "--kind"),
                criteria_map: Path = typer.Option(..., "--criteria-map"),
                participant: str = typer.Option(..., "--participant")) -> None:
    try:
        mapping = json.loads(criteria_map.read_text(encoding="utf-8"))
        from epiq.store import Store
    except ImportError as exc:
        raise UserError("The optional Epiq package is required for this import.", {
            "install": "Install Epiq in the MCDA environment, then retry.",
        }) from exc
    except (OSError, json.JSONDecodeError) as exc:
        raise UserError("Could not read Epiq criteria map.", {"path": str(criteria_map), "error": str(exc)}) from exc
    if not isinstance(mapping, dict) or not mapping:
        raise UserError("Epiq criteria map must be a nonempty JSON object.", {"path": str(criteria_map)})
    project = ctx_project(ctx)
    known_criteria = {item["id"] for item in list_entities(project, "criteria") if item.get("direction")}
    participants = {item["id"] for item in list_entities(project, "participants")}
    if participant not in participants:
        raise UserError("Unknown participant.", {"participant": participant})
    problems = []
    for question, spec in mapping.items():
        if not isinstance(spec, dict) or spec.get("criterion") not in known_criteria:
            problems.append({"question": question, "criterion": spec.get("criterion") if isinstance(spec, dict) else None})
        elif spec.get("transform", "identity") != "identity":
            problems.append({"question": question, "transform": spec.get("transform"), "supported": ["identity"]})
    if problems:
        raise UserError("Epiq map references unknown criteria or unsupported transforms.", {"problems": problems})
    if not file.is_file():
        raise UserError("Epiq SQLite database does not exist.", {"path": str(file)})
    try:
        matrix = Store(file).matrix(kind, question_names=list(mapping))
    except Exception as exc:
        raise UserError("Could not project the Epiq database matrix.", {"path": str(file), "kind": kind, "error": str(exc)}) from exc

    existing = list_entities(project, "alternatives")
    by_epiq_id = {str(item.get("meta", {}).get("epiq_entity_id", {}).get("value")): item
                  for item in existing if item.get("meta", {}).get("epiq_entity_id", {}).get("value")}
    reserved = {item["id"] for item in existing}
    staged_alternatives = []
    staged_perf = []
    warnings = []
    for row in matrix["rows"]:
        epiq_id = str(row["entity_id"])
        alternative = by_epiq_id.get(epiq_id)
        if alternative is None:
            alt_id = re.sub(r"[^A-Za-z0-9_]", "_", str(row["name"])).strip("_").lower()
            if not alt_id or not alt_id[0].isalpha():
                alt_id = "epiq_" + alt_id
            if alt_id in reserved:
                alt_id = f"{alt_id}_{epiq_id[-8:]}"
            try:
                validate_id(alt_id, "alternative id")
            except Exception as exc:
                raise UserError("Could not derive a safe MCDA ID for Epiq entity.", {
                    "entity_id": epiq_id, "name": row["name"],
                }) from exc
            reserved.add(alt_id)
            alternative = {"id": alt_id, "name": row["name"], "type": "candidate",
                           "description": f"Imported from Epiq entity {epiq_id}.",
                           "added_at": local_iso_now(),
                           "meta": {"epiq_entity_id": {"value": epiq_id, "type": "string",
                                                        "source": str(file.resolve())}}}
            staged_alternatives.append(alternative)
        for question, spec in mapping.items():
            cell = row["cells"].get(question, {})
            if cell.get("state") != "Answered":
                warnings.append({"code": "epiq_cell_not_answered", "entity_id": epiq_id,
                                 "question": question, "state": cell.get("state")})
                continue
            value = cell.get("value")
            if not isinstance(value, (int, float)) or isinstance(value, bool):
                warnings.append({"code": "epiq_cell_not_numeric", "entity_id": epiq_id,
                                 "question": question, "value": value})
                continue
            lineage = cell.get("lineage", [])
            sources = [{"url": item.get("source", {}).get("url"),
                        "title": item.get("source", {}).get("title"),
                        "claim_id": item.get("claim_id"), "excerpt": item.get("excerpt")}
                       for item in lineage]
            staged_perf.append({"participant": participant, "alternative": alternative["id"],
                                "criterion": spec["criterion"], "value": float(value),
                                "recorded_at": local_iso_now(), "source": "import",
                                "source_system": "epiq", "source_entity_id": epiq_id,
                                "source_question": question, "evidence": sources})
    for alternative in staged_alternatives:
        write_entity(project, "alternatives", alternative["id"], alternative)
    for record in staged_perf:
        append_record(project, "perf", [participant, record["alternative"], record["criterion"]], record)
    output(ctx, {"entity_kind": kind, "alternatives_created": len(staged_alternatives),
                 "performance_imported": len(staged_perf), "skipped_cells": len(warnings),
                 "source_file": str(file.resolve()), "criteria_map": str(criteria_map.resolve()),
                 "skipped_cell_samples": warnings[:25]}, warnings=[{
                     "code": "epiq_cells_skipped", "count": len(warnings), "sample": warnings[:25],
                 }] if warnings else [])
