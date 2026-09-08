from __future__ import annotations

import importlib.resources
import json

import pytest

from mcda.manual_checks import validate_fixture
from mcda.manual_visuals import tex_escape


@pytest.mark.parametrize("value", [float("nan"), float("inf"), -1, 101, True, "90"])
def test_fixture_rejects_invalid_quality(value):
    case = json.loads(
        importlib.resources.files("mcda")
        .joinpath("manual_content/fixtures/office-case.json")
        .read_text()
    )
    case["performance"]["downtown_loft"]["space_quality"] = value
    with pytest.raises(ValueError):
        validate_fixture(case)


@pytest.mark.parametrize(
    "family,key,value",
    [
        ("thresholds", "q", -1),
        ("thresholds", "p", 2),
        ("thresholds", "v", 7),
        ("weights", "financial", -1),
        ("weights", "financial", float("inf")),
    ],
)
def test_fixture_rejects_invalid_preferences(family, key, value):
    case = json.loads(
        importlib.resources.files("mcda")
        .joinpath("manual_content/fixtures/office-case.json")
        .read_text()
    )
    if family == "thresholds":
        case[family]["commute_time"][key] = value
    else:
        case[family]["alice"][key] = value
    with pytest.raises(ValueError):
        validate_fixture(case)


def test_tex_escape_preserves_literal_user_characters():
    assert (
        tex_escape("A&B_50% #1 $2 {x} ~^" + chr(92))
        == r"A\&B\_50\% \#1 \$2 \{x\} \textasciitilde{}\textasciicircum{}\textbackslash{}"
    )
