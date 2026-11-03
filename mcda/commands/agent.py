from __future__ import annotations

import typer

from mcda.commands.common import ctx_project, output
from mcda.core.errors import ProjectNotFound
from mcda.core.store import list_entities, list_records, read_json


def _state(project):
    alternatives = list_entities(project, "alternatives")
    criteria = [item for item in list_entities(project, "criteria") if item.get("direction")]
    participants = list_entities(project, "participants")
    assessments = sorted(project.path("assessments").glob("*/manifest.json"))
    assessment_states = [read_json(path) for path in assessments]
    results = sorted(project.path("results").glob("*.json"))
    analysis_records = [(path.stem, read_json(path)) for path in results]
    selection_records = list_records(project, "analysis_selections")
    selected_primary = selection_records[-1][1].get("analysis_id") if selection_records else None
    result_ids = {item[0] for item in analysis_records}
    pooled_ids = [rid for rid, result in analysis_records
                  if not any(str(value).startswith("facilitator:")
                             for value in result.get("aggregation", {}).values())]
    if selected_primary in result_ids:
        primary_status = "explicit"
    elif selected_primary:
        primary_status = "missing"
    elif len(pooled_ids) == 1:
        primary_status = "inferred"
        selected_primary = pooled_ids[0]
    elif len(pooled_ids) > 1:
        primary_status = "ambiguous"
    else:
        primary_status = "absent"
    performance_keys = {
        (record.get("participant"), record.get("alternative"), record.get("criterion"))
        for _, record in list_records(project, "perf") if not record.get("abstention")
    }
    required_keys = {(p["id"], a["id"], c["id"]) for p in participants for a in alternatives for c in criteria}
    return {
        "project": str(project.root),
        "counts": {
            "alternatives": len(alternatives), "criteria": len(criteria),
            "participants": len(participants), "performance_records": len(list_records(project, "perf")),
            "weight_records": len(list_records(project, "weights")),
            "assessments": len(assessments), "analyses": len(results),
            "required_performance_cells": len(required_keys),
            "covered_performance_cells": len(required_keys & performance_keys),
            "missing_performance_cells": len(required_keys - performance_keys),
        },
        "assessment_manifests": [str(path) for path in assessments],
        "assessments": [{"id": item["id"], "status": item.get("status", "awaiting_results"),
                         "coverage": item.get("coverage")} for item in assessment_states],
        "primary_analysis": {"status": primary_status, "analysis_id": selected_primary,
                             "eligible_analysis_ids": pooled_ids,
                             "selection_events": len(selection_records)},
    }


def _recommendation(state: dict) -> tuple[str, str]:
    counts = state["counts"]
    if not counts["alternatives"]:
        return "mcda alt add <id> <name>", "Define the decision alternatives."
    if not counts["criteria"]:
        return "mcda crit add <id> <name> --direction <min|max> --unit <unit>", "Define at least one measurable criterion."
    if not counts["participants"]:
        return "mcda participant add <id> <name>", "Add the people or digital-twin perspectives that will evaluate alternatives."
    if not counts["weight_records"]:
        return "mcda weights set <participant-id> <criterion-id> <weight>", "Record criterion importance before analysis."
    if counts["missing_performance_cells"] and not counts["assessments"]:
        return "mcda assessment build --id round_1", "Generate EDSL Jobs for agent-based performance elicitation."
    if counts["missing_performance_cells"] and counts["assessments"]:
        return "ep run <jobs.ep> --output <results.ep>", "Run generated Jobs outside mcda, then ingest the Results package."
    if not counts["analyses"]:
        return "mcda analyze run --method weighted-sum", "Analyze the collected evidence."
    primary = state["primary_analysis"]
    if primary["status"] == "inferred":
        return f"mcda analyze primary set {primary['analysis_id']}", "Record the inferred legacy primary explicitly."
    if primary["status"] in {"ambiguous", "missing", "absent"}:
        return "mcda analyze primary set <analysis-id>", "Select the canonical primary analysis before report handoff."
    return "mcda report guide", "Hand the authoritative decision evidence to the report-writing agent."


def capabilities(ctx: typer.Context) -> None:
    output(ctx, {
        "agent_first": True, "json_envelope_schema": "1.0",
        "edsl_boundary": "mcda generates Jobs and ingests Results; it never executes model calls",
        "commands": ["guide", "next", "assessment build", "assessment ingest", "analyze run",
                     "analyze primary set", "sensitivity sweep", "explorer export", "plot ranking",
                     "plot contributions", "plot sensitivity", "plot outranking",
                     "alt set-meta", "import alternatives", "import performance", "import weights",
                     "import project", "import epiq", "report guide",
                     "report template", "docs manual"],
    }, next_steps=["mcda guide"])


def guide(ctx: typer.Context) -> None:
    try:
        state = _state(ctx_project(ctx))
        command, reason = _recommendation(state)
    except ProjectNotFound:
        state = {"project": None}
        command, reason = "mcda init <project_name>", "Create a project first."
    output(ctx, {
        "workflow": [
            "Define alternatives, criteria, and participants.",
            "Record weights and thresholds directly or generate an EDSL assessment.",
            "Run generated .ep Jobs externally with ep run.",
            "Ingest the resulting .ep Results package.",
            "Analyze and inspect the ranking.",
            "Use report guide to hand authoritative evidence to the calling report-writing agent.",
        ],
        "execution_boundary": "Model inference is external. mcda does not run EDSL Jobs.",
        "state": state, "recommendation": command, "reason": reason,
    }, next_steps=[command])


def next_command(ctx: typer.Context) -> None:
    try:
        state = _state(ctx_project(ctx))
        command, reason = _recommendation(state)
    except ProjectNotFound:
        state = {"project": None}
        command, reason = "mcda init <project_name>", "No MCDA project was found."
    output(ctx, {"recommendation": command, "reason": reason, "state": state}, next_steps=[command])
