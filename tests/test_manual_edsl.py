from __future__ import annotations

import json
from pathlib import Path

import pytest

from mcda.manual import build_manual


def test_optional_native_edsl_coverage_and_rejections(tmp_path):
    edsl = pytest.importorskip("edsl")
    root = tmp_path / "with-edsl"
    build_manual(root, with_edsl=True)
    manifest = json.loads((root / "build-manifest.json").read_text())
    jobs = edsl.Jobs.git.load(manifest["edsl"]["jobs"])
    results = edsl.Results.git.load(manifest["edsl"]["authored_results"])
    assert (
        len(jobs.agents) == 3
        and len(jobs.scenarios) == 4
        and len(jobs.survey.questions) == 2
    )
    assert len(results) == 12
    coverage = json.loads((root / "edsl/coverage.json").read_text())
    assert coverage["valid"]["coverage"]["observed_answers"] == 24
    assert coverage["valid"]["coverage"]["expected_answers"] == 24
    assert coverage["valid"]["coverage"]["complete"]
    assert set(coverage["rejections"]) == {
        "missing-cell",
        "duplicate-cell",
        "unknown-identity",
    }
    for rejected in coverage["rejections"].values():
        assert rejected["performance_and_manifest_unchanged"]
        assert rejected["error"]["status"] == "error"
        assert Path(rejected["artifact"]).is_file()
        edsl.Results.git.load(rejected["artifact"])
    perf = [
        json.loads(p.read_text())
        for p in (root / "edsl/study/.mcda/perf").glob("*.json")
    ]
    assert len(perf) == 48
    assert all(
        p["source"] == "fictional-authored"
        for p in perf
        if p["criterion"] in {"annual_cost", "commute_time"}
    )
    assert all(
        p["source"] == "edsl"
        for p in perf
        if p["criterion"] in {"space_quality", "lease_flexibility"}
    )
