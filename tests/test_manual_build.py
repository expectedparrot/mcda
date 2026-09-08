from __future__ import annotations

import importlib.resources
import json
import re
import shutil
import subprocess
import sys

import pytest
from typer.testing import CliRunner

from mcda.cli import app
from mcda.manual import build_manual
from mcda.manual_examples import digest, listings


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    root = tmp_path_factory.mktemp("manual") / "edition"
    build_manual(root)
    return root


def test_full_book_binds_sources_commands_results_and_figures(built):
    manifest = json.loads((built / "build-manifest.json").read_text())
    assert manifest["status"] == "complete"
    assert manifest["analysis_count"] == 113
    assert manifest["duration_seconds"] < 300
    assert manifest["source_hashes"]["mcda/core/electre3.py"]
    for path, sha in manifest["artifacts"].items():
        assert digest(built / path) == sha, path
    checks = json.loads((built / "checks.json").read_text())
    assert checks["passed"] and all(c["passed"] for c in checks["checks"])
    commands = json.loads((built / "commands.json").read_text())["commands"]
    results = json.loads((built / "results.json").read_text())["analyses"]
    for entry in results.values():
        log = commands[entry["command_index"]]
        assert log["envelope"]["argv"] == log["argv"]
        assert log["envelope"]["data"]["id"] == entry["analysis_id"]
        assert (
            float(log["argv"][log["argv"].index("--lambda") + 1])
            == entry["requested_lambda"]
        )
        for path, sha in log["input_state"].items():
            assert digest(built / "input-snapshots" / f"{sha}.json") == sha
        assert (built / entry["artifact"]).is_file()
    figures = json.loads((built / "generated/visualizations.json").read_text())[
        "figures"
    ]
    assert 12 <= len(figures) <= 16
    for f in figures:
        assert digest(built / f["data"]) == f["data_sha256"]
        assert (built / f["pdf"]).is_file()
        assert (built / f["png"]).is_file()
        assert f["analysis_ids"] == [
            results[k]["analysis_id"] for k in f["result_keys"]
        ]
    text = (built / "manual.md").read_text()
    assert not re.search(r"\{\{(?:value|figure|table):", text)
    assert "classical ELECTRE III distillation" in text
    assert "503}{860}" in text
    assert "Not executed in this edition" not in text
    primary = results["baseline.outranking"]["analysis_id"]
    assert primary in (built / "writeup/report.md").read_text()
    assert "0.584884" in text
    assert "mcda init office_choice" in text
    assert "cd office_choice" in text
    assert "{project}" not in text
    assert "mcda -C '" not in text
    for target in re.findall(r"\]\((generated/[^)]+)\)", text):
        assert (built / target).is_file()


def test_source_only_has_readable_navigation_and_no_stale_outputs(
    tmp_path, monkeypatch
):
    def forbidden(*args, **kwargs):
        raise AssertionError("Source-only must not execute studies or compile.")

    monkeypatch.setattr("mcda.manual.build_baseline", forbidden)
    monkeypatch.setattr("mcda.manual.compile_pdf", forbidden)
    root = tmp_path / "sources"
    build_manual(root, sources_only=True)
    manifest = json.loads((root / "build-manifest.json").read_text())
    assert manifest["analysis_count"] == 0
    assert manifest["omissions"]
    for name in (
        "study",
        "scenarios",
        "results.json",
        "checks.json",
        "generated",
        "edsl",
        "writeup",
    ):
        assert not (root / name).exists()
    text = (root / "manual.md").read_text()
    assert "Source-only edition" in text
    assert "[Not executed in this edition: value:downtown]" in text
    anchors = set(re.findall(r'<a id="([^"]+)"', text))
    for target in re.findall(r"\]\(#([^)]+)\)", text):
        assert target in anchors, target


def test_new_directory_guard_and_caller_project_preservation(tmp_path, built):
    existing = tmp_path / "existing"
    existing.mkdir()
    marker = existing / "important.txt"
    marker.write_text("Keep this.")
    before = {str(p): p.read_bytes() for p in existing.rglob("*") if p.is_file()}
    with pytest.raises(ValueError, match="already exists"):
        build_manual(existing)
    assert before == {
        str(p): p.read_bytes() for p in existing.rglob("*") if p.is_file()
    }
    # An outer project argument must not redirect any manual input/output.
    cli = CliRunner()
    caller = tmp_path / "caller"
    assert cli.invoke(app, ["init", str(caller)]).exit_code == 0
    before = {str(p): p.read_bytes() for p in caller.rglob("*") if p.is_file()}
    out = tmp_path / "outer-project-sources"
    response = cli.invoke(
        app,
        ["-C", str(caller), "docs", "manual", "--output-dir", str(out)],
        prog_name="mcda",
    )
    assert response.exit_code == 0, response.output
    assert json.loads(response.output)["command"] == "mcda docs manual"
    assert before == {str(p): p.read_bytes() for p in caller.rglob("*") if p.is_file()}


def test_failed_build_keeps_diagnostics(tmp_path, monkeypatch):
    def fail(*args):
        raise RuntimeError("Deliberate test failure")

    monkeypatch.setattr("mcda.manual.build_scenarios", fail)
    root = tmp_path / "failed"
    with pytest.raises(RuntimeError, match="Deliberate"):
        build_manual(root)
    assert json.loads((root / "build-manifest.json").read_text())["status"] == "failed"
    assert (root / "commands.json").is_file()
    assert (root / "commands.jsonl").is_file()
    assert not (root / "manual.pdf").exists()


def test_incompatible_modes_and_non_mcda_blocks(tmp_path):
    with pytest.raises(ValueError, match="cannot be combined"):
        build_manual(tmp_path / "invalid", sources_only=True, with_edsl=True)
    assert not (tmp_path / "invalid").exists()
    with pytest.raises(ValueError, match="Only literal"):
        listings("```mcda-exec id=bad\nep run jobs.ep\n```")
    with pytest.raises(ValueError, match="Duplicate"):
        listings(
            "```mcda-exec id=a\nmcda guide\n```\n```mcda-exec id=a\nmcda next\n```"
        )


def test_core_build_offline_without_edsl_import_and_deterministic(tmp_path, built):
    script = r"""
import importlib.abc, socket, sys
from pathlib import Path
class NoEdsl(importlib.abc.MetaPathFinder):
    def find_spec(self,fullname,path=None,target=None):
        if fullname == 'edsl' or fullname.startswith('edsl.'):
            raise AssertionError('Core manual imported EDSL')
sys.meta_path.insert(0,NoEdsl())
def no_network(*args,**kwargs):
    raise AssertionError('Core manual attempted network access')
socket.socket.connect=no_network
socket.create_connection=no_network
from mcda.manual import build_manual
build_manual(Path(sys.argv[1]))
"""
    out = tmp_path / "offline"
    result = subprocess.run(
        [sys.executable, "-c", script, str(out)],
        text=True,
        capture_output=True,
        timeout=120,
    )
    assert result.returncode == 0, result.stdout + result.stderr

    def meaningful(root):
        analyses = json.loads((root / "results.json").read_text())["analyses"]
        return {
            k: {
                field: v["result"][field]
                for field in (
                    "resolved_weights",
                    "resolved_perf",
                    "resolved_thresholds",
                    "candidate_ranking",
                    "reference_ranking",
                    "scores",
                    "credibility",
                    "relations",
                )
                if field in v["result"]
            }
            for k, v in analyses.items()
        }

    assert meaningful(out) == meaningful(built)


def test_all_baseline_commands_come_from_packaged_listings(built):
    resources = importlib.resources.files("mcda").joinpath("manual_content")
    blocks = listings(resources.joinpath("listings.md").read_text())
    logs = json.loads((built / "commands.json").read_text())["commands"]
    for name, commands in blocks.items():
        recorded = [
            log
            for log in logs
            if log["scenario_id"] == "baseline" and log["block_id"] == name
        ]
        assert [log["source_argv"] for log in recorded] == commands
        for command, log in zip(commands, recorded):
            expected = list(command)
            if command[:2] == ["mcda", "init"]:
                expected[2] = str(built / "study")
                assert log["cwd"] == str(built)
            elif command[0] == "cd":
                expected[1] = str(built / "study")
                assert log["cwd_after"] == str(built / "study")
            else:
                assert log["cwd"] == str(built / "study")
                assert "-C" not in log["argv"]
                assert log["project"] == str(built / "study")
            assert log["argv"] == expected


def test_set_once_workflow_discovers_project_from_subdirectory(tmp_path, monkeypatch):
    cli = CliRunner()
    monkeypatch.chdir(tmp_path)
    assert cli.invoke(app, ["init", "office_choice"], prog_name="mcda").exit_code == 0
    project = tmp_path / "office_choice"
    monkeypatch.chdir(project)
    result = cli.invoke(
        app, ["participant", "add", "alice", "Alice Rivera"], prog_name="mcda"
    )
    assert result.exit_code == 0, result.output
    subdirectory = project / "writeup"
    subdirectory.mkdir()
    monkeypatch.chdir(subdirectory)
    result = cli.invoke(app, ["participant", "list"], prog_name="mcda")
    assert result.exit_code == 0, result.output
    assert json.loads(result.output)["data"][0]["id"] == "alice"


@pytest.mark.skipif(
    not all(shutil.which(tool) for tool in ("pandoc", "pdflatex", "makeindex")),
    reason="PDF publication toolchain is optional outside the release environment",
)
@pytest.mark.parametrize("sources_only", [False, True])
def test_pdf_conversion_preserves_captions_and_source_only_status(
    tmp_path, sources_only
):
    root = tmp_path / "publication"
    build_manual(root, pdf=True, sources_only=sources_only)
    latex = (root / "manual.tex").read_text()
    assert (root / "manual.pdf").is_file()
    assert "CSLReferences" in latex
    assert r"\lstdefinelanguage{sh}" in latex
    assert r"keywordstyle=[2]\color{codeoption}" in latex
    assert "morestring=[b]'" in latex
    assert r"\{\#fig-" not in latex
    if sources_only:
        assert "Source-only edition" in latex
        assert "Not executed in this edition" in latex
        assert not (root / "study").exists()
    else:
        assert r"\label{fig-weight-grid}" in latex
        assert len(re.findall(r"\\caption\{", latex)) == 15
        assert "What do the pairwise labels" in latex
