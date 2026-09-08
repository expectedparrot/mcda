"""Execute the book's published listings through the real CLI, without a shell."""

from __future__ import annotations

import hashlib
import json
import re
import shlex
import sys
import time
from contextlib import chdir
from pathlib import Path

from click.testing import CliRunner
from typer.main import get_command

from mcda.core.errors import McdaError
from mcda.core.project import find_project


def dump(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n",
        encoding="utf-8",
    )


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def listings(source: str) -> dict[str, list[list[str]]]:
    blocks = {}
    for name, body in re.findall(
        r"```mcda-exec id=([a-z0-9_-]+)\n(.*?)\n```", source, re.S
    ):
        if name in blocks:
            raise ValueError(f"Duplicate executable block: {name}")
        commands = []
        for line in body.splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            argv = shlex.split(line)
            if (
                not argv
                or (argv[0] != "mcda" and argv != ["cd", "office_choice"])
                or any(t in {";", "&&", "|", ">"} for t in argv)
            ):
                raise ValueError(
                    f"Only literal mcda commands and cd office_choice are executable: {line}"
                )
            commands.append(argv)
        blocks[name] = commands
    return blocks


class Runner:
    def __init__(self, root: Path):
        from mcda.cli import app

        self.root = root
        self.command = get_command(app)
        self.runner = CliRunner()
        self.logs: list[dict] = []
        self.results: dict[str, dict] = {}
        self.working_directories: dict[str, Path] = {}

    def snapshot(self, project: Path) -> dict:
        state = {}
        for path in sorted((project / ".mcda").rglob("*.json")):
            if path.relative_to(project / ".mcda").parts[0] in {
                "results",
                "analysis_selections",
            }:
                continue
            sha = digest(path)
            state[str(path.relative_to(project))] = sha
            target = self.root / "input-snapshots" / f"{sha}.json"
            if not target.exists():
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(path.read_bytes())
        return state

    def call(
        self,
        argv: list[str],
        *,
        block: str,
        scenario: str = "baseline",
        expected_failure=False,
        cwd: Path | None = None,
        source_argv: list[str] | None = None,
    ) -> dict:
        working_directory = (cwd or Path.cwd()).resolve()
        directory_change = source_argv == ["cd", "office_choice"] and argv[0] == "cd"
        if argv[0] != "mcda" and not directory_change:
            raise ValueError(
                "External commands are never executed by the manual runner."
            )
        project = None
        if directory_change:
            project = find_project(override=Path(argv[1])).root
        elif "-C" in argv:
            project = Path(argv[argv.index("-C") + 1])
        elif argv[1:2] != ["init"]:
            project = find_project(start=working_directory).root
        inputs = (
            self.snapshot(project)
            if project and "analyze" in argv and "run" in argv
            else None
        )
        start = time.perf_counter()
        original_argv = sys.argv
        try:
            sys.argv = argv
            with chdir(project if directory_change else working_directory):
                if directory_change:
                    self.working_directories[scenario] = Path.cwd()
                    result = None
                else:
                    result = self.runner.invoke(
                        self.command, argv[1:], prog_name="mcda", color=False
                    )
        finally:
            sys.argv = original_argv
        stdout, stderr = (result.stdout, result.stderr) if result else ("", "")
        code = result.exit_code if result else 0
        if directory_change:
            envelope = None
        elif isinstance(result.exception, McdaError):
            exc = result.exception
            envelope = {
                "schema_version": "1.0",
                "command": "mcda",
                "status": "error",
                "argv": argv,
                "data": {},
                "warnings": [],
                "errors": [
                    {"code": exc.code, "message": exc.message, "details": exc.details}
                ],
                "next_steps": [],
            }
            stderr = json.dumps(envelope)
            code = exc.exit_code
        else:
            try:
                envelope = json.loads(stdout if code == 0 else stderr)
            except (ValueError, TypeError):
                envelope = None
        entry = {
            "block_id": block,
            "scenario_id": scenario,
            "argv": argv,
            "cwd": str(working_directory),
            "cwd_after": str(project if directory_change else working_directory),
            "source_argv": source_argv,
            "project": str(project) if project else None,
            "duration_seconds": time.perf_counter() - start,
            "exit_code": code,
            "stdout": stdout,
            "stderr": stderr,
            "envelope": envelope,
            "expected_failure": expected_failure,
            "input_state": inputs,
            "produced_artifacts": [],
        }
        data = envelope.get("data", {}) if envelope else {}
        if isinstance(data, dict):
            entry["produced_artifacts"] = [
                v
                for k, v in data.items()
                if k.endswith("path") and isinstance(v, str) and Path(v).exists()
            ]
            if project and "id" in data:
                entry["produced_artifacts"].extend(
                    str(p) for p in (project / ".mcda").glob(f"*/{data['id']}.json")
                )
            if argv[1:2] == ["init"] and data.get("data_dir"):
                entry["produced_artifacts"].append(
                    str(Path(data["data_dir"]) / "meta.json")
                )
            if isinstance(data.get("primary_selection"), dict):
                entry["produced_artifacts"].append(data["primary_selection"]["path"])
        self.logs.append(entry)
        with (self.root / "commands.jsonl").open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(entry, allow_nan=False) + "\n")
        if bool(code) != bool(expected_failure) or (
            envelope is None and not directory_change
        ):
            raise RuntimeError(
                f"Unexpected command outcome ({code}): {shlex.join(argv)}\n{stdout}\n{stderr}\n{result.exception or ''}"
            )
        return data if not expected_failure else envelope

    def in_project(self, project: Path, args: list[str], **kwargs):
        return self.call(["mcda", "-C", str(project), *map(str, args)], **kwargs)

    def execute(
        self, block: str, commands: list[list[str]], project: Path, scenario="baseline"
    ):
        result = None
        for command in commands:
            resolved = list(command)
            if command[:3] == ["mcda", "init", "office_choice"]:
                project.parent.mkdir(parents=True, exist_ok=True)
                self.working_directories[scenario] = project.parent
                resolved[2] = str(project)
            elif command == ["cd", "office_choice"]:
                resolved[1] = str(project)
            result = self.call(
                resolved,
                block=block,
                scenario=scenario,
                cwd=self.working_directories[scenario],
                source_argv=command,
            )
        return result

    def analyze(
        self,
        project: Path,
        scenario: str,
        key: str,
        method: str,
        *,
        role="sensitivity",
        cutoff=0.75,
        extra=(),
    ):
        args = [
            "analyze",
            "run",
            "--method",
            method,
            "--role",
            role,
            "--weights-from",
            "median",
            "--perf-from",
            "confidence-weighted-mean",
            "--thresholds-from",
            "median",
            "--lambda",
            str(cutoff),
            *extra,
        ]
        result = self.in_project(project, args, block=key, scenario=scenario)
        self.register(key, scenario, project, result, cutoff)
        return result

    def register(self, key, scenario, project, result, cutoff=0.75):
        self.results[key] = {
            "scenario": scenario,
            "analysis_id": result["id"],
            "role": result["role"],
            "requested_lambda": cutoff,
            "aggregation": result["aggregation"],
            "canonical_analysis_id": result["canonical_analysis_id"],
            "artifact": str(
                (project / ".mcda" / "results" / f"{result['id']}.json").relative_to(
                    self.root
                )
            ),
            "command_index": len(self.logs) - 1,
            "result": result,
        }

    def finish(self):
        dump(self.root / "commands.json", {"schema_version": 1, "commands": self.logs})
        dump(
            self.root / "results.json", {"schema_version": 1, "analyses": self.results}
        )
        printed = [
            shlex.join(e["argv"])
            for e in self.logs
            if e["scenario_id"] == "baseline" and e["block_id"] not in {"guide", "next"}
        ]
        (self.root / "commands.txt").write_text(
            "\n".join(printed) + "\n", encoding="utf-8"
        )
        for scenario in sorted({e["scenario_id"] for e in self.logs} - {"baseline"}):
            target = self.root / (
                "edsl" if scenario == "edsl" else f"scenarios/{scenario}"
            )
            dump(
                target / "commands.json",
                {
                    "schema_version": 1,
                    "commands": [e for e in self.logs if e["scenario_id"] == scenario],
                },
            )
            dump(
                target / "results.json",
                {
                    "schema_version": 1,
                    "analyses": {
                        k: v
                        for k, v in self.results.items()
                        if v["scenario"] == scenario
                    },
                },
            )


def build_baseline(runner: Runner, blocks: dict, project: Path):
    for stage in (
        "decision",
        "criteria",
        "performance",
        "weights",
        "weighted",
        "thresholds",
        "outranking",
    ):
        result = runner.execute(stage, blocks[stage], project)
        if stage == "decision":
            runner.in_project(project, ["guide"], block="guide")
        if stage in {"weighted", "outranking"}:
            runner.register(f"baseline.{stage}", "baseline", project, result)
        runner.in_project(project, ["next"], block="next")
    guide = runner.in_project(project, ["report", "guide"], block="handoff")
    template = runner.in_project(project, ["report", "template"], block="handoff")
    dump(runner.root / "report-guide.json", guide)
    dump(runner.root / "report-template.json", template)
    if not guide["ready_for_report_agent"]:
        raise RuntimeError(
            "The complete baseline did not produce a ready report handoff."
        )


def build_scenarios(runner: Runner, blocks: dict, case: dict):
    """Every project is rebuilt through the published setup commands."""
    definitions = []
    declared = json.loads(
        (runner.root / "fixtures" / "scenario-definitions.json").read_text()
    )

    def setup(name, *, omit_reference=False, omit_cell=False, factual_only=False):
        project = runner.root / "scenarios" / name
        for stage in ("decision", "criteria", "performance", "weights", "thresholds"):
            commands = []
            for command in blocks[stage]:
                if omit_reference and "current_office" in command:
                    continue
                if (
                    omit_cell
                    and stage == "performance"
                    and command[3:6] == ["alice", "downtown_loft", "space_quality"]
                ):
                    continue
                if (
                    factual_only
                    and stage == "performance"
                    and command[5] in {"space_quality", "lease_flexibility"}
                ):
                    continue
                commands.append(command)
            runner.execute(stage, commands, project, name)
            if stage == "decision":
                runner.in_project(project, ["guide"], block="guide", scenario=name)
            runner.in_project(project, ["next"], block="next", scenario=name)
        definitions.append(
            {
                "id": name,
                "project": str(project.relative_to(runner.root)),
                "omitted_reference": omit_reference,
                "omitted_cell": omit_cell,
            }
        )
        return project

    def call(project, name, args):
        return runner.in_project(project, args, block="revision", scenario=name)

    def pair(project, name, suffix="", **kwargs):
        for method in ("weighted-sum", "electre-iii"):
            runner.analyze(
                project,
                name,
                f"{name}.{suffix + '.' if suffix else ''}{method}",
                method,
                **kwargs,
            )
        runner.in_project(project, ["next"], block="next", scenario=name)

    def cost_weight(project, name, w):
        values = {
            "financial": w,
            "commute_time": (1 - w) * 0.25 / 0.70,
            "space_quality": (1 - w) * 0.30 / 0.70,
            "lease_flexibility": (1 - w) * 0.15 / 0.70,
        }
        for pid in case["participants"]:
            for cid, value in values.items():
                call(
                    project,
                    name,
                    ["weights", "set", pid, cid, str(value), "--confidence", "1"],
                )

    def commute_veto(project, name, v, participants=None):
        for pid in participants or case["participants"]:
            call(
                project,
                name,
                [
                    "thresholds",
                    "set",
                    pid,
                    "commute_time",
                    "--q",
                    "3",
                    "--p",
                    "8",
                    *(["--no-veto"] if v is None else ["--v", str(v)]),
                ],
            )

    p = setup("reference_removed", omit_reference=True)
    pair(p, "reference_removed")
    p = setup("status_quo_available")
    call(
        p, "status_quo_available", ["alt", "tag", "current_office", "--as", "candidate"]
    )
    pair(p, "status_quo_available")
    p = setup("weight_grid")
    for w in declared["weight_grid"]["cost"]:
        cost_weight(p, "weight_grid", w)
        pair(p, "weight_grid", f"w{round(w*1000):03d}")
    p = setup("lambda_grid")
    for cutoff in declared["lambda_grid"]:
        runner.analyze(
            p,
            "lambda_grid",
            f"lambda_grid.l{round(cutoff*100):03d}",
            "electre-iii",
            cutoff=cutoff,
        )
    p = setup("commute_veto")
    for v in declared["commute_veto"]:
        commute_veto(p, "commute_veto", v)
        runner.analyze(p, "commute_veto", f"commute_veto.v{v}", "electre-iii")
    p = setup("joint_grid")
    for w in declared["joint_grid"]["cost"]:
        cost_weight(p, "joint_grid", w)
        for v in declared["joint_grid"]["commute_veto"]:
            commute_veto(p, "joint_grid", v)
            pair(p, "joint_grid", f"w{round(w*100):02d}_v{v}")
    p = setup("revised_quote")
    pair(p, "revised_quote", "original")
    for pid in case["participants"]:
        call(
            p,
            "revised_quote",
            [
                "perf",
                "set",
                pid,
                "downtown_loft",
                "annual_cost",
                "560",
                "--confidence",
                "1",
                "--source",
                "fictional-revised-quote",
                "--comment",
                "Authored correction from 620 to 560; common supplied quote.",
            ],
        )
    pair(p, "revised_quote", "corrected")
    p = setup("participants")
    runner.analyze(
        p, "participants", "participants.primary", "electre-iii", role="primary"
    )
    for pid in case["participants"]:
        pair(p, "participants", pid, role="robustness", extra=["--participant", pid])
        for component in ("weights", "perf", "thresholds"):
            runner.analyze(
                p,
                "participants",
                f"participants.{pid}.{component}-only",
                "electre-iii",
                role="robustness",
                extra=[f"--{component}-from", f"facilitator:{pid}"],
            )
    dump(p / "report-guide.json", call(p, "participants", ["report", "guide"]))
    p = setup("aggregation_scale")
    pair(p, "aggregation_scale", "original")
    for cid, value in case["weights"]["bob"].items():
        call(
            p,
            "aggregation_scale",
            ["weights", "set", "bob", cid, str(value * 10), "--confidence", "1"],
        )
    pair(p, "aggregation_scale", "rescaled")
    pair(p, "aggregation_scale", "bob-rescaled", extra=["--participant", "bob"])
    p = setup("mixed_veto")
    commute_veto(p, "mixed_veto", None, ["alice"])
    pair(p, "mixed_veto")
    for name, abstain in (("missing_evidence", False), ("abstention", True)):
        p = setup(name, omit_cell=True)
        if abstain:
            call(
                p,
                name,
                [
                    "perf",
                    "abstain",
                    "alice",
                    "downtown_loft",
                    "space_quality",
                    "--reason",
                    "Fictional participant has not reviewed the rubric.",
                ],
            )
        pair(p, name)
        latest_key = f"{name}.electre-iii"
        call(
            p,
            name,
            ["analyze", "primary", "set", runner.results[latest_key]["analysis_id"]],
        )
        dump(p / "report-guide.json", call(p, name, ["report", "guide"]))
    # Separate nonoverlapping financial criteria; it is not an office-cost decomposition.
    name = "hierarchy"
    p = runner.root / "scenarios" / name
    runner.call(
        [
            "mcda",
            "init",
            str(p),
            "--description",
            "Fictional two-child hierarchy: annual rent and separately billed annual services.",
        ],
        block="hierarchy",
        scenario=name,
    )
    call(p, name, ["guide"])
    call(p, name, ["participant", "add", "owner", "Fictional owner"])
    call(p, name, ["crit", "add-group", "financial", "Financial"])
    for cid, parent in (
        ("rent", "financial"),
        ("services", "financial"),
        ("commute", None),
    ):
        call(
            p,
            name,
            [
                "crit",
                "add",
                cid,
                cid.title(),
                "--direction",
                "min",
                "--unit",
                "minutes" if cid == "commute" else "thousands USD per year",
                *(["--parent", parent] if parent else []),
            ],
        )
    for cid, value in {
        "financial": 40,
        "commute": 60,
        "rent": 3,
        "services": 1,
    }.items():
        call(p, name, ["weights", "set", "owner", cid, str(value)])
    for aid, values in (("a", [300, 40, 25]), ("b", [250, 80, 40])):
        call(p, name, ["alt", "add", aid, aid.upper()])
        for cid, value in zip(("rent", "services", "commute"), values):
            call(
                p,
                name,
                [
                    "perf",
                    "set",
                    "owner",
                    aid,
                    cid,
                    str(value),
                    "--source",
                    "fictional-hierarchy",
                ],
            )
    runner.analyze(p, name, "hierarchy.weighted-sum", "weighted-sum")
    call(p, name, ["next"])
    definitions.append(
        {
            "id": name,
            "project": str(p.relative_to(runner.root)),
            "authored_values": {"a": [300, 40, 25], "b": [250, 80, 40]},
        }
    )
    dump(
        runner.root / "scenarios" / "index.json",
        {
            "schema_version": 1,
            "scenarios": definitions,
            "helpers": ["boundary_cases", "ranking_cycle"],
        },
    )
