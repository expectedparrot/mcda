"""Independent arithmetic and property checks for the teaching edition."""

from __future__ import annotations

import math
from copy import deepcopy
from fractions import Fraction

from mcda.core import electre3, weighted_sum
from mcda.manual_examples import dump


def validate_fixture(case):
    def finite(value):
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
        ):
            raise ValueError(f"Nonfinite or nonnumeric teaching input: {value!r}")

    if case.get("fictional") is not True:
        raise ValueError(
            "Teaching fixtures must explicitly declare fictional provenance."
        )
    for pid, weights in case["weights"].items():
        if set(weights) != {*case["criteria"], "financial"}:
            raise ValueError(f"Incomplete teaching weights: {pid}")
        for value in weights.values():
            finite(value)
            if value < 0:
                raise ValueError("Negative teaching weight.")
        if (
            sum(v for k, v in weights.items() if k != "annual_cost") <= 0
            or weights["annual_cost"] <= 0
        ):
            raise ValueError("Each sibling set needs positive total weight.")
    for cid, t in case["thresholds"].items():
        for value in (t["q"], t["p"]):
            finite(value)
        if t["v"] is not None:
            finite(t["v"])
        if t["q"] < 0 or t["p"] < t["q"] or (t["v"] is not None and t["v"] < t["p"]):
            raise ValueError(f"Invalid teaching threshold: {cid}")
    for aid, row in case["performance"].items():
        if set(row) != set(case["criteria"]):
            raise ValueError(f"Incomplete teaching performance: {aid}")
        for cid, value in row.items():
            finite(value)
            if value < 0 or (
                cid in {"space_quality", "lease_flexibility"} and value > 100
            ):
                raise ValueError(f"Performance outside teaching range: {cid}")


def check_build(runner, case):
    checks = []

    def check(name, condition, evidence=None):
        checks.append({"id": name, "passed": bool(condition), "evidence": evidence})
        if not condition:
            dump(
                runner.root / "checks.json",
                {"schema_version": 1, "checks": checks, "passed": False},
            )
            raise RuntimeError(f"Teaching check failed: {name}")

    results = runner.results
    w = results["baseline.weighted"]["result"]
    e = results["baseline.outranking"]["result"]
    check(
        "printed_performance_matches_fixture", w["resolved_perf"] == case["performance"]
    )
    check(
        "printed_thresholds_match_fixture",
        e["resolved_thresholds"] == case["thresholds"],
    )
    expected = {
        "downtown_loft": 0.584884,
        "midtown_suite": 0.570814,
        "suburban_campus": 0.5,
        "current_office": 0.250181,
    }
    check(
        "baseline_scores",
        all(abs(w["scores"][k] - v) < 1e-7 for k, v in expected.items()),
        w["scores"],
    )
    check(
        "baseline_weights",
        all(
            abs(w["resolved_weights"][k] - v) < 1e-12
            for k, v in {
                "annual_cost": 0.3,
                "commute_time": 0.25,
                "space_quality": 0.3,
                "lease_flexibility": 0.15,
            }.items()
        ),
    )
    # Independently derived Downtown value: cost 0, commute 1, quality 1, flexibility 10/43.
    exact = Fraction(1, 4) + Fraction(3, 10) + Fraction(3, 20) * Fraction(10, 43)
    check(
        "downtown_hand_score",
        abs(float(exact) - w["scores"]["downtown_loft"]) < 1e-6,
        {"exact_fraction": str(exact), "unrounded": float(exact)},
    )
    check(
        "contribution_decomposition",
        all(
            abs(sum(w["weighted_contributions"][a].values()) - v) < 1e-6
            for a, v in w["scores"].items()
        ),
    )
    # Exact arithmetic for the new mathematical derivations, independently of
    # the analysis implementation's normalized and rounded values.
    spans = {
        cid: max(row[cid] for row in case["performance"].values())
        - min(row[cid] for row in case["performance"].values())
        for cid in case["criteria"]
    }
    gaps = {
        cid: Fraction(
            (1 if criterion["direction"] == "max" else -1)
            * (
                case["performance"]["downtown_loft"][cid]
                - case["performance"]["midtown_suite"][cid]
            ),
            spans[cid],
        )
        for cid, criterion in case["criteria"].items()
    }
    exact_weights = {
        cid: Fraction(str(value)) for cid, value in w["resolved_weights"].items()
    }
    residual = 1 - exact_weights["annual_cost"]
    noncost_gap = sum(
        exact_weights[cid] / residual * gap
        for cid, gap in gaps.items()
        if cid != "annual_cost"
    )
    crossing = noncost_gap / (noncost_gap - gaps["annual_cost"])
    tradeoff = (
        exact_weights["commute_time"]
        * spans["annual_cost"]
        / (spans["commute_time"] * exact_weights["annual_cost"])
    )
    check(
        "analytical_cost_crossing",
        noncost_gap == Fraction(503, 2064)
        and crossing == Fraction(11569, 36337)
        and Fraction(3, 10) < crossing < Fraction(13, 40),
        {"noncost_gap": str(noncost_gap), "crossing": str(crossing)},
    )
    check(
        "marginal_cost_commute_tradeoff", tradeoff == Fraction(575, 72), str(tradeoff)
    )
    for key, entry in results.items():
        if key.startswith("weight_grid.") and key.endswith(".weighted-sum"):
            result = entry["result"]
            t = Fraction(str(result["resolved_weights"]["annual_cost"]))
            hand_gap = t * gaps["annual_cost"] + (1 - t) * noncost_gap
            saved_gap = (
                result["scores"]["downtown_loft"] - result["scores"]["midtown_suite"]
            )
            check(
                "analytical_gap:" + key,
                abs(float(hand_gap) - saved_gap) < 2e-6
                and (hand_gap > 0) == (saved_gap > 0),
            )
    check(
        "credibility_bounded_by_concordance",
        all(
            0 <= sigma <= e["concordance"][a][b] <= 1
            for a, row in e["credibility"].items()
            for b, sigma in row.items()
        ),
    )
    dump(
        runner.root / "teaching-checks" / "analytical_derivations.json",
        {
            "source": "Exact hand-model derivations from the authored fixture; checked against saved grid results",
            "normalized_pair_gaps": {k: str(v) for k, v in gaps.items()},
            "noncost_gap": str(noncost_gap),
            "cost_weight_crossing": str(crossing),
            "crossing_decimal": float(crossing),
            "cost_per_minute_saved": str(tradeoff),
            "cost_unit": "thousand USD per year",
        },
    )
    candidates = [
        a for a, (_, kind) in case["alternatives"].items() if kind == "candidate"
    ]
    check(
        "baseline_incomparability",
        all(
            e["relations"][a][b] == "incomparable"
            for a in candidates
            for b in candidates
            if a != b
        ),
    )
    check(
        "candidate_group",
        len(e["candidate_ranking"]) == 1
        and set(e["candidate_ranking"][0]["alternatives"]) == set(candidates),
    )
    # Downtown -> Current: partials [0,1,1,1], C=.7, cost discordance=.05, no penalty.
    # Reverse: [1,0,0,.5], C=.375; quality discordance=.45 produces .375*.55/.625=.33.
    check(
        "asymmetric_pair",
        e["concordance"]["current_office"]["downtown_loft"] == 0.375
        and e["credibility"]["downtown_loft"]["current_office"] == 0.7
        and e["credibility"]["current_office"]["downtown_loft"] == 0.33,
    )
    check(
        "full_veto_pair",
        e["credibility"]["downtown_loft"]["suburban_campus"] == 0
        and e["credibility"]["suburban_campus"]["downtown_loft"] == 0,
    )
    check(
        "reference_relations",
        e["credibility"]["midtown_suite"]["current_office"] == 1
        and e["credibility"]["suburban_campus"]["current_office"] == 0.75,
    )
    boundary = {
        "q_equality": electre3.partial_concordance(-3, 3, 8),
        "p_equality": electre3.partial_concordance(-8, 3, 8),
        "q_equals_p_at": electre3.partial_concordance(-3, 3, 3),
        "q_equals_p_below": electre3.partial_concordance(-3.001, 3, 3),
        "v_equals_p_at": electre3.discordance(-8, 8, 8),
        "v_equals_p_beyond": electre3.discordance(-8.001, 8, 8),
        "v_equality": electre3.discordance(-20, 8, 20),
        "disabled": electre3.discordance(-100, 8, None),
    }
    check(
        "threshold_boundaries",
        boundary
        == {
            "q_equality": 1,
            "p_equality": 0,
            "q_equals_p_at": 1,
            "q_equals_p_below": 0,
            "v_equals_p_at": 0,
            "v_equals_p_beyond": 1,
            "v_equality": 1,
            "disabled": 0,
        },
        boundary,
    )
    alts = [{"id": a, "type": kind} for a, (_, kind) in case["alternatives"].items()]
    criteria = [{"id": c, **v} for c, v in case["criteria"].items()]
    transformed = deepcopy(e["resolved_perf"])
    ts = deepcopy(e["resolved_thresholds"])
    for row in transformed.values():
        row["annual_cost"] = 1000 * row["annual_cost"] + 100
    ts["annual_cost"] = {
        k: None if v is None else 1000 * v for k, v in ts["annual_cost"].items()
    }
    converted = electre3.analyze(
        alts, criteria, e["resolved_weights"], ts, transformed, 0.75
    )
    check(
        "affine_electre_units",
        converted["credibility"] == e["credibility"]
        and converted["relations"] == e["relations"],
    )
    check(
        "affine_weighted_units",
        weighted_sum.analyze(alts, criteria, w["resolved_weights"], transformed)[
            "scores"
        ]
        == w["scores"],
    )
    tiny = [{"id": "a", "type": "candidate"}, {"id": "b", "type": "candidate"}]
    tc = [{"id": "x", "direction": "max"}]
    constant = weighted_sum.analyze(tiny, tc, {"x": 1}, {"a": {"x": 5}, "b": {"x": 5}})
    check(
        "constant_and_equal_scores",
        constant["scores"] == {"a": 1, "b": 1}
        and len(constant["candidate_ranking"]) == 1,
    )
    mutual = electre3.analyze(
        tiny,
        tc,
        {"x": 1},
        {"x": {"q": 0, "p": 1, "v": None}},
        {"a": {"x": 5}, "b": {"x": 5}},
        1,
    )
    check(
        "cutoff_equality_mutual_support", mutual["relations"]["a"]["b"] == "indifferent"
    )
    zero_weight_veto = electre3.analyze(
        tiny,
        [{"id": "x", "direction": "max"}, {"id": "y", "direction": "max"}],
        {"x": 1, "y": 0},
        {"x": {"q": 0, "p": 1, "v": None}, "y": {"q": 0, "p": 1, "v": 2}},
        {"a": {"x": 5, "y": 0}, "b": {"x": 5, "y": 3}},
        0.75,
    )
    check(
        "concordance_one_with_zero_weight_veto",
        zero_weight_veto["concordance"]["a"]["b"] == 1
        and zero_weight_veto["credibility"]["a"]["b"] == 0,
    )
    # Independently check the authored classical example's first qualification
    # and subset refinement. This does not replace the package ranking routine.
    classical_matrix = {
        "a": {"b": 0.9, "c": 0.8},
        "b": {"a": 0.1, "c": 0.7},
        "c": {"a": 0.1, "b": 0.2},
    }
    edges = [
        (a, b)
        for a, row in classical_matrix.items()
        for b, v in row.items()
        if v > 0.7 and v > classical_matrix[b][a] + 0.15
    ]
    qualification = {
        a: sum(x == a for x, y in edges) - sum(y == a for x, y in edges) for a in "abc"
    }
    check(
        "classical_illustration_first_qualification",
        set(edges) == {("a", "b"), ("a", "c")}
        and qualification == {"a": 2, "b": -1, "c": -1},
    )
    subset_edges = [
        (a, b)
        for a in "bc"
        for b in "bc"
        if a != b
        and classical_matrix[a][b] > 0.2
        and classical_matrix[a][b] > classical_matrix[b][a] + 0.15
    ]
    check("classical_illustration_refinement", subset_edges == [("b", "c")])
    dump(
        runner.root / "teaching-checks" / "classical_illustration.json",
        {
            "source": "Authored hand example; Roy 1978 qualification rules, not package ranking",
            "credibility": classical_matrix,
            "discrimination": 0.15,
            "first_level": 0.7,
            "significant_edges": edges,
            "qualification": qualification,
            "refined_level": 0.2,
            "refined_edges": subset_edges,
            "descending_hand_order": ["a", "b", "c"],
            "ascending_hand_order": ["a", "b", "c"],
        },
    )
    # Core helper is explicitly separate from office CLI results.
    relations = {a: {b: "incomparable" for b in "abcd" if a != b} for a in "abcd"}
    for a, b in (("a", "b"), ("b", "c"), ("c", "a"), ("c", "d")):
        relations[a][b], relations[b][a] = "outranks", "outranked-by"
    cycle = electre3._rank_from_relations(list("abcd"), relations)
    check(
        "cycle_with_downstream_fallback",
        cycle == [{"rank": 1, "alternatives": list("abcd")}],
        cycle,
    )
    dump(
        runner.root / "teaching-checks" / "boundary_cases.json",
        {"thresholds": boundary, "constant": constant, "mutual": mutual},
    )
    dump(
        runner.root / "teaching-checks" / "ranking_cycle.json",
        {
            "source": "mcda.core.electre3._rank_from_relations; teaching graph, not office data",
            "edges": [["a", "b"], ["b", "c"], ["c", "a"], ["c", "d"]],
            "relations": relations,
            "ranking": cycle,
        },
    )
    check(
        "status_quo_scores_unchanged",
        results["status_quo_available.weighted-sum"]["result"]["scores"] == w["scores"],
    )
    reduced = results["reference_removed.electre-iii"]["result"]
    check(
        "reference_pairwise_invariance",
        all(
            reduced["credibility"][a][b] == e["credibility"][a][b]
            for a in candidates
            for b in candidates
            if a != b
        ),
    )
    check(
        "two_child_path_weights",
        all(
            abs(results["hierarchy.weighted-sum"]["result"]["resolved_weights"][k] - v)
            < 1e-12
            for k, v in {"rent": 0.3, "services": 0.1, "commute": 0.6}.items()
        ),
    )
    check(
        "raw_allocation_scale_effect",
        results["aggregation_scale.original.weighted-sum"]["result"]["resolved_weights"]
        != results["aggregation_scale.rescaled.weighted-sum"]["result"][
            "resolved_weights"
        ],
    )
    check(
        "rescaled_individual_invariance",
        results["aggregation_scale.bob-rescaled.weighted-sum"]["result"]["scores"]
        == results["participants.bob.weighted-sum"]["result"]["scores"],
    )
    check(
        "mixed_veto_warning",
        any(
            x["code"] == "mixed_veto"
            for x in results["mixed_veto.electre-iii"]["result"]["warnings"]
        ),
    )
    check(
        "weight_grid_complete",
        len([k for k in results if k.startswith("weight_grid.")]) == 42,
    )
    check(
        "lambda_grid_complete",
        sorted(
            v["requested_lambda"]
            for k, v in results.items()
            if k.startswith("lambda_grid.")
        )
        == [(55 + i * 5) / 100 for i in range(10)],
    )
    check(
        "joint_grid_complete",
        len([k for k in results if k.startswith("joint_grid.")]) == 18,
    )
    check(
        "participant_primary_preserved",
        all(
            v["canonical_analysis_id"] == results["participants.primary"]["analysis_id"]
            for k, v in results.items()
            if k.startswith("participants.")
        ),
    )
    for key, entry in results.items():
        command = runner.logs[entry["command_index"]]
        check(
            f"binding:{key}",
            command["envelope"]["data"]["id"] == entry["analysis_id"]
            and bool(command["input_state"]),
        )
    dump(
        runner.root / "checks.json",
        {
            "schema_version": 1,
            "passed": True,
            "checks": checks,
            "tolerances": {"baseline_scores": 1e-7, "hand_unrounded": 1e-6},
        },
    )
    return checks
