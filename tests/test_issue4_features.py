from __future__ import annotations

import csv
import json
import sys
import types
from pathlib import Path

from typer.testing import CliRunner

from mcda.cli import app

runner = CliRunner()


def invoke(args: list[str]) -> dict:
    result = runner.invoke(app, args, catch_exceptions=False, color=False, prog_name="mcda")
    assert result.exit_code == 0, result.output
    return json.loads(result.output)


def project_cmd(project: Path, args: list[str]) -> dict:
    return invoke(["-C", str(project), *args])


def basic_project(tmp_path: Path) -> Path:
    project = tmp_path / "decision"
    invoke(["init", str(project), "--description", "Choose a product."])
    project_cmd(project, ["participant", "add", "owner", "Decision owner"])
    project_cmd(project, ["alt", "add", "candidate_a", "Candidate A"])
    project_cmd(project, ["alt", "add", "candidate_b", "Candidate B"])
    project_cmd(project, ["crit", "add", "quality", "Quality", "--direction", "max", "--unit", "points"])
    project_cmd(project, ["crit", "add", "cost", "Cost", "--direction", "min", "--unit", "USD"])
    project_cmd(project, ["weights", "set", "owner", "quality", "2"])
    project_cmd(project, ["weights", "set", "owner", "cost", "1"])
    for alt, quality, cost in [("candidate_a", "10", "10"), ("candidate_b", "5", "0")]:
        project_cmd(project, ["perf", "set", "owner", alt, "quality", quality])
        project_cmd(project, ["perf", "set", "owner", alt, "cost", cost])
    project_cmd(project, ["analyze", "run", "--method", "weighted-sum"])
    return project


def test_sensitivity_sweep_and_report_handoff(tmp_path: Path) -> None:
    project = basic_project(tmp_path)
    response = project_cmd(project, ["sensitivity", "sweep", "--range", "0,100,50"])
    data = response["data"]
    assert data["baseline_winner"] == "candidate_a"
    assert data["criteria_sweeps"]["quality"]["crossover_points"][0]["new_winner"] == "candidate_b"
    assert Path(data["path"]).exists()
    guide = project_cmd(project, ["report", "guide"])["data"]
    assert guide["available_evidence"]["sensitivity_sweep"]["baseline_winner"] == "candidate_a"


def test_capabilities_advertise_added_decision_tools() -> None:
    commands = invoke(["capabilities"])["data"]["commands"]
    for command in ("sensitivity sweep", "explorer export", "alt set-meta", "import project",
                    "import epiq", "plot ranking", "plot contributions", "plot sensitivity",
                    "plot outranking"):
        assert command in commands


def test_typed_metadata_and_report_styles(tmp_path: Path) -> None:
    project = basic_project(tmp_path)
    project_cmd(project, ["alt", "set-meta", "candidate_a", "--key", "rating", "--value", "4.2",
                         "--type", "float", "--source", "Reviews, 2026"])
    project_cmd(project, ["alt", "set-meta", "candidate_a", "--key", "has_warranty", "--value", "true",
                         "--type", "bool"])
    with_meta = project_cmd(project, ["alt", "show", "candidate_a", "--include-meta"])["data"]
    assert with_meta["meta"]["rating"]["value"] == 4.2
    assert with_meta["meta"]["has_warranty"]["value"] is True
    assert "meta" not in project_cmd(project, ["alt", "show", "candidate_a"])["data"]
    guide = project_cmd(project, ["report", "guide", "--style", "consumer-purchase"])["data"]
    assert any("Address the reader directly" in rule for rule in guide["writing_rules"])
    template = project_cmd(project, ["report", "template", "--style", "consumer-purchase"])["data"]["markdown"]
    assert "## Why It Wins For You" in template
    assert "## Executive recommendation" not in template


def test_csv_and_project_json_import(tmp_path: Path) -> None:
    project = tmp_path / "imports"
    invoke(["init", str(project)])
    project_cmd(project, ["participant", "add", "owner", "Owner"])
    project_cmd(project, ["crit", "add", "quality", "Quality", "--direction", "max", "--unit", "points"])
    alternatives_file = tmp_path / "alternatives.csv"
    alternatives_file.write_text("id,name,type,brand\na,Option A,candidate,Acme\nb,Option B,reference,Other\n")
    imported = project_cmd(project, ["import", "alternatives", "--file", str(alternatives_file)])["data"]
    assert imported["imported"] == 2
    assert project_cmd(project, ["alt", "show", "a", "--include-meta"])["data"]["meta"]["brand"]["value"] == "Acme"
    scores = tmp_path / "scores.csv"
    scores.write_text("alternative_id,quality\na,9\nb,5\n")
    assert project_cmd(project, ["import", "performance", "--file", str(scores), "--participant", "owner"])["data"]["imported"] == 2
    weights = tmp_path / "weights.csv"
    weights.write_text("criterion_id,value\nquality,1\n")
    assert project_cmd(project, ["import", "weights", "--file", str(weights), "--participant", "owner"])["data"]["imported"] == 1

    payload = {
        "alternatives": [{"id": "json_alt", "name": "JSON Option", "type": "candidate"}],
        "criteria": [{"id": "safety", "name": "Safety", "direction": "maximize", "unit": "points"}],
        "participants": [{"id": "reviewer", "name": "Reviewer"}],
        "weights": {"reviewer": {"safety": 2}},
        "performance": {"reviewer": {"json_alt": {"safety": 8}}},
    }
    project_file = tmp_path / "project.json"
    project_file.write_text(json.dumps(payload))
    project_cmd(project, ["import", "project", "--file", str(project_file)])
    assert project_cmd(project, ["crit", "show", "safety"])["data"]["direction"] == "max"
    assert len(project_cmd(project, ["perf", "show"])["data"]) == 3


def test_explorer_and_plots_export(tmp_path: Path) -> None:
    project = basic_project(tmp_path)
    project_cmd(project, ["alt", "set-meta", "candidate_a", "--key", "brand", "--value", "Acme"])
    html_path = tmp_path / "explorer.html"
    preset_file = tmp_path / "presets.json"
    preset_file.write_text(json.dumps({"travel": {"quality": 8, "cost": 2}}))
    exported = project_cmd(project, ["explorer", "export", "--output", str(html_path),
                                    "--baseline-label", "Decision weights", "--presets", "baseline,equal,travel",
                                    "--presets-file", str(preset_file)])["data"]
    assert exported["analysis_id"]
    assert "Decision weights" in html_path.read_text()
    assert "Reset to baseline weights" in html_path.read_text()
    assert "winner changed from" in html_path.read_text()
    assert "class=\"baseline\"" in html_path.read_text()
    assert "brand" in html_path.read_text()
    assert "travel" in exported["presets"]
    ranking = tmp_path / "ranking.png"
    project_cmd(project, ["plot", "ranking", "--analysis", exported["analysis_id"],
                          "--output", str(ranking), "--show-contributions"])
    contributions = tmp_path / "contributions.png"
    project_cmd(project, ["plot", "contributions", "--analysis", exported["analysis_id"],
                          "--output", str(contributions)])
    sensitivity_path = project_cmd(project, ["sensitivity", "sweep", "--range", "0,1,0.5"])["data"]["path"]
    sensitivity_image = tmp_path / "sensitivity.png"
    project_cmd(project, ["plot", "sensitivity", "--sweep", sensitivity_path, "--output", str(sensitivity_image)])
    assert all(path.exists() and path.stat().st_size > 0 for path in (ranking, contributions, sensitivity_image))
    for criterion in ("quality", "cost"):
        project_cmd(project, ["thresholds", "set", "owner", criterion, "--q", "0", "--p", "1"])
    electre = project_cmd(project, ["analyze", "run", "--method", "electre-iii", "--role", "exploratory"])["data"]
    outranking = tmp_path / "outranking.png"
    project_cmd(project, ["plot", "outranking", "--analysis", electre["id"], "--output", str(outranking)])
    assert outranking.exists() and outranking.stat().st_size > 0


def test_optional_epiq_import_preserves_sources_and_warns_on_unresolved_cells(
    tmp_path: Path, monkeypatch,
) -> None:
    project = tmp_path / "epiq_import"
    invoke(["init", str(project)])
    project_cmd(project, ["participant", "add", "owner", "Owner"])
    project_cmd(project, ["crit", "add", "quality", "Quality", "--direction", "max", "--unit", "points"])
    db = tmp_path / "source.sqlite"
    db.touch()
    mapping_path = tmp_path / "map.json"
    mapping_path.write_text(json.dumps({"quality_score": {"criterion": "quality", "transform": "identity"}}))

    class FakeStore:
        def __init__(self, path):
            assert Path(path) == db

        def matrix(self, kind, question_names):
            assert kind == "Product"
            return {"rows": [
                {"entity_id": "entity1", "name": "Product One", "cells": {"quality_score": {
                    "state": "Answered", "value": 8, "lineage": [{"claim_id": "claim1", "excerpt": "score",
                        "source": {"url": "https://example.test", "title": "Evidence"}}]}}},
                {"entity_id": "entity2", "name": "Product Two", "cells": {"quality_score": {"state": "Contested", "values": [5, 7]}}},
            ]}

    epiq_module = types.ModuleType("epiq")
    store_module = types.ModuleType("epiq.store")
    store_module.Store = FakeStore
    epiq_module.store = store_module
    monkeypatch.setitem(sys.modules, "epiq", epiq_module)
    monkeypatch.setitem(sys.modules, "epiq.store", store_module)

    result = project_cmd(project, ["import", "epiq", "--from-epiq", str(db), "--kind", "Product",
                                   "--criteria-map", str(mapping_path), "--participant", "owner"])
    assert result["data"]["alternatives_created"] == 2
    assert result["data"]["performance_imported"] == 1
    assert result["warnings"][0]["code"] == "epiq_cells_skipped"
    performance = project_cmd(project, ["perf", "show"])["data"][0]
    assert performance["source_system"] == "epiq"
    assert performance["evidence"][0]["url"] == "https://example.test"
