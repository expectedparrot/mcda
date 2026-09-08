"""Optional native EDSL artifacts with authored answers; no execution/inference."""

from __future__ import annotations

from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
import json

from mcda.manual_examples import dump, digest


def build_edsl(runner, blocks, case):
    with redirect_stdout(StringIO()):
        from edsl import Agent, Jobs, Model, Result, Results, Scenario
    root = runner.root / "edsl"
    project = root / "study"
    for stage in ("decision", "criteria", "performance", "weights", "thresholds"):
        commands = [
            c
            for c in blocks[stage]
            if not (
                stage == "performance"
                and c[5] in {"space_quality", "lease_flexibility"}
            )
        ]
        runner.execute(stage, commands, project, "edsl")
        runner.in_project(
            project,
            ["guide" if stage == "decision" else "next"],
            block="guide" if stage == "decision" else "next",
            scenario="edsl",
        )
    manifest = runner.in_project(
        project,
        [
            "assessment",
            "build",
            "--id",
            "authored",
            "--criteria",
            "space_quality,lease_flexibility",
        ],
        block="assessment-build",
        scenario="edsl",
    )
    if manifest["expected_answers"] != 24 or manifest["expected_interviews"] != 12:
        raise RuntimeError("Unexpected optional EDSL grid.")
    with redirect_stdout(StringIO()):
        jobs = Jobs.git.load(manifest["jobs_path"])
    dump(
        root / "jobs-inspection.json",
        {
            "manifest": manifest,
            "survey": jobs.survey.to_dict(),
            "scenarios": jobs.scenarios.to_dict(),
            "authorship": "All answers are authored fictional teaching values; no model was run.",
        },
    )
    if not all(
        "Fictional teaching rubric" in s["alternative_description"]
        for s in jobs.scenarios
    ):
        raise RuntimeError(
            "Rubric did not reach EDSL's prompt-visible alternative description."
        )

    def native(rows, path):
        records = []
        for row in rows:
            records.append(
                Result(
                    agent=Agent(traits={"participant_id": row["participant"]}),
                    scenario=Scenario({"alternative_id": row["alternative"]}),
                    model=Model("test", service_name="test"),
                    iteration=0,
                    answer=row["answer"],
                    survey=jobs.survey,
                )
            )
        obj = Results(survey=jobs.survey, data=records)
        with redirect_stdout(StringIO()):
            saved = obj.git.save(
                str(path), message="Authored fictional answers; no inference"
            )
            loaded = Results.git.load(saved["path"])
        if len(loaded) != len(rows):
            raise RuntimeError("Native Results serialization lost rows.")
        return saved["path"]

    rows = [
        {
            "participant": p,
            "alternative": a,
            "answer": {c: case["performance"][a][c] for c in manifest["criteria"]},
        }
        for p in manifest["participants"]
        for a in manifest["alternatives"]
    ]
    authored = json.loads(
        (runner.root / "fixtures" / "edsl-authored-answers.json").read_text()
    )
    if not authored["fictional"] or any(
        row["answer"] != authored["answers"][row["alternative"]] for row in rows
    ):
        raise ValueError(
            "Authored EDSL fixture does not match the published office values."
        )
    valid = native(rows, root / "authored-results.ep")
    imported = runner.in_project(
        project,
        ["assessment", "ingest", "authored", "--results", valid, "--confidence", "1"],
        block="valid-import",
        scenario="edsl",
    )
    if (
        not imported["coverage"]["complete"]
        or imported["coverage"]["observed_answers"] != 24
    ):
        raise RuntimeError("Optional import was not complete.")
    rejections = {}
    for name in ("missing-cell", "duplicate-cell", "unknown-identity"):
        invalid = deepcopy(rows)
        if name == "missing-cell":
            del invalid[0]["answer"][manifest["criteria"][0]]
        elif name == "duplicate-cell":
            invalid.append(deepcopy(rows[0]))
        else:
            invalid[0]["participant"] = "unknown_person"
        path = native(invalid, root / "invalid-inputs" / f"{name}.ep")
        before = {
            str(p): digest(p) for p in (project / ".mcda" / "perf").glob("*.json")
        }
        before_manifest = digest(
            project / ".mcda" / "assessments" / "authored" / "manifest.json"
        )
        error = runner.in_project(
            project,
            ["assessment", "ingest", "authored", "--results", path],
            block=name,
            scenario="edsl",
            expected_failure=True,
        )
        after = {str(p): digest(p) for p in (project / ".mcda" / "perf").glob("*.json")}
        unchanged = before == after and before_manifest == digest(
            project / ".mcda" / "assessments" / "authored" / "manifest.json"
        )
        if not unchanged:
            raise RuntimeError("Rejected Results changed the previous evidence state.")
        rejections[name] = {
            "error": error,
            "performance_and_manifest_unchanged": unchanged,
            "artifact": path,
        }
    runner.analyze(
        project, "edsl", "edsl.weighted-sum", "weighted-sum", role="alternative-method"
    )
    runner.analyze(project, "edsl", "edsl.primary", "electre-iii", role="primary")
    runner.in_project(project, ["next"], block="next", scenario="edsl")
    dump(
        root / "coverage.json",
        {"schema_version": 1, "valid": imported, "rejections": rejections},
    )
    return {
        "jobs": manifest["jobs_path"],
        "authored_results": valid,
        "observed_answers": 24,
        "expected_answers": 24,
        "rejections": list(rejections),
    }
