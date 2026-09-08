"""Publication figures and readable tables bound to explicit analysis IDs."""

from __future__ import annotations

import json
import os
from pathlib import Path

from mcda.manual_examples import dump, digest


def tex_escape(value):
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replacements.get(c, c) for c in str(value))


def render(runner, case):
    root = runner.root
    old_cache = os.environ.get("MPLCONFIGDIR")
    old_xdg = os.environ.get("XDG_CACHE_HOME")
    os.environ["MPLCONFIGDIR"] = str(root / "build-logs" / "matplotlib-cache")
    os.environ["XDG_CACHE_HOME"] = str(root / "build-logs" / "font-cache")
    try:
        import matplotlib

        matplotlib.use("Agg")
        from matplotlib import pyplot as plt
        import numpy as np

        return _render(runner, case, plt, np, matplotlib.__version__)
    finally:
        if old_cache is None:
            os.environ.pop("MPLCONFIGDIR", None)
        else:
            os.environ["MPLCONFIGDIR"] = old_cache
        if old_xdg is None:
            os.environ.pop("XDG_CACHE_HOME", None)
        else:
            os.environ["XDG_CACHE_HOME"] = old_xdg


def _render(runner, case, plt, np, version):
    root, results = runner.root, runner.results
    w, e = (
        results["baseline.weighted"]["result"],
        results["baseline.outranking"]["result"],
    )
    aids, cids = list(case["alternatives"]), list(case["criteria"])
    labels = ["Downtown", "Midtown", "Suburban", "Current (ref.)"]
    clabels = ["Cost", "Commute", "Quality", "Flexibility"]
    inserts, visualizations = {}, []

    def table(key, headers, rows, sources=()):
        def cell(v):
            return str(v).replace("|", r"\|").replace("\n", " ")

        markdown = "\n".join(
            [
                "| " + " | ".join(map(cell, headers)) + " |",
                "| " + " | ".join("---" for _ in headers) + " |",
                *["| " + " | ".join(map(cell, row)) + " |" for row in rows],
            ]
        )
        inserts["table:" + key] = (
            "Fictional teaching case and judgments.\n\n"
            + markdown
            + (
                "\n\nEvidence: "
                + ", ".join(f"`{s}`" for s in sources)
                + "; see `results.json`."
                if sources
                else ""
            )
        )
        path = root / "generated" / "tables" / f"{key}.tex"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "\\begin{longtable}{"
            + "l" * len(headers)
            + "}\n\\toprule\n"
            + " & ".join(map(tex_escape, headers))
            + " \\\\\n\\midrule\n"
            + "\n".join(" & ".join(map(tex_escape, row)) + " \\\\" for row in rows)
            + "\n\\bottomrule\n\\end{longtable}\n",
            encoding="utf-8",
        )
        dump(
            root / "generated" / "tables" / f"{key}.json",
            {"headers": headers, "rows": rows, "result_keys": sources},
        )

    table(
        "roles",
        ["Office", "Role", "Eligible?"],
        [
            [
                case["alternatives"][a][0],
                case["alternatives"][a][1],
                "No" if a == "current_office" else "Yes",
            ]
            for a in aids
        ],
    )
    table(
        "performance",
        [
            "Office",
            "Cost (kUSD/yr)",
            "Commute (min)",
            "Quality (points)",
            "Flexibility (points)",
        ],
        [
            [labels[i], *[w["resolved_perf"][a][c] for c in cids]]
            for i, a in enumerate(aids)
        ],
        ["baseline.weighted"],
    )
    table(
        "weights",
        ["Criterion", "Alice raw", "Bob raw", "Carol raw", "Global"],
        [
            [
                clabels[i],
                *[
                    case["weights"][p]["financial" if c == "annual_cost" else c]
                    for p in case["participants"]
                ],
                f"{w['resolved_weights'][c]:.4f}",
            ]
            for i, c in enumerate(cids)
        ],
        ["baseline.weighted"],
    )
    table(
        "scores",
        ["Office", "Cost contribution", "Commute", "Quality", "Flexibility", "Total"],
        [
            [
                labels[i],
                *[f"{w['weighted_contributions'][a][c]:.6f}" for c in cids],
                f"{w['scores'][a]:.6f}",
            ]
            for i, a in enumerate(aids)
        ],
        ["baseline.weighted"],
    )
    table(
        "credibility",
        ["Row to column", *labels],
        [
            [
                labels[i],
                *["—" if a == b else f"{e['credibility'][a][b]:.6f}" for b in aids],
            ]
            for i, a in enumerate(aids)
        ],
        ["baseline.outranking"],
    )
    table(
        "thresholds",
        ["Criterion", "q", "p", "v"],
        [
            [clabels[i], t["q"], t["p"], "disabled" if t["v"] is None else t["v"]]
            for i, c in enumerate(cids)
            for t in [e["resolved_thresholds"][c]]
        ],
        ["baseline.outranking"],
    )
    table(
        "pair",
        [
            "Current → Downtown",
            "Oriented delta",
            "Concordance",
            "Discordance",
            "Weighted support",
        ],
        [
            ["Cost", 80, 1, 0, 0.30],
            ["Commute", -10, 0, "1/6", 0],
            ["Quality", -24, 0, 0.45, 0],
            ["Flexibility", -10, 0.5, 0, 0.075],
        ],
        ["baseline.outranking"],
    )
    reference = results["reference_removed.weighted-sum"]["result"]
    table(
        "reference",
        ["Candidate", "With reference", "Without reference"],
        [
            [labels[i], f"{w['scores'][a]:.6f}", f"{reference['scores'][a]:.6f}"]
            for i, a in enumerate(aids[:3])
        ],
        ["baseline.weighted", "reference_removed.weighted-sum"],
    )
    participant_rows = []
    for p in case["participants"]:
        pw = results[f"participants.{p}.weighted-sum"]["result"]
        pe = results[f"participants.{p}.electre-iii"]["result"]
        participant_rows.append(
            [
                p,
                *[f"{pw['scores'][a]:.6f}" for a in aids[:3]],
                ", ".join(
                    a.replace("_", " ")
                    for a in pe["candidate_ranking"][0]["alternatives"]
                ),
            ]
        )
    table(
        "participants",
        [
            "Perspective",
            "Downtown value",
            "Midtown value",
            "Suburban value",
            "First package group",
        ],
        participant_rows,
        [
            f"participants.{p}.{m}"
            for p in case["participants"]
            for m in ("weighted-sum", "electre-iii")
        ],
    )
    coverage_rows = []
    for name in ("missing_evidence", "abstention"):
        g = json.loads((root / "scenarios" / name / "report-guide.json").read_text())
        coverage_rows.append(
            [
                name,
                "Yes",
                str(g["ready_for_report_agent"]),
                ", ".join(x["code"] for x in g["blockers"]),
            ]
        )
    table(
        "coverage",
        ["Exercise", "Analysis resolved?", "Report ready?", "Blocker codes"],
        coverage_rows,
    )
    scenario_rows = []
    for key in (
        "baseline.outranking",
        "reference_removed.electre-iii",
        "status_quo_available.electre-iii",
        "revised_quote.corrected.electre-iii",
        "mixed_veto.electre-iii",
    ):
        rr = results[key]["result"]
        scenario_rows.append(
            [
                key.split(".")[0],
                " / ".join(
                    a.replace("_", " ")
                    for a in rr["candidate_ranking"][0]["alternatives"]
                ),
            ]
        )
    table("scenarios", ["Scenario", "First package group"], scenario_rows)

    plt.rcParams.update(
        {
            "font.size": 10,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "pdf.fonttype": 42,
        }
    )

    def figure(key, caption, data, source_keys, draw, units="dimensionless"):
        fig, ax = plt.subplots(figsize=(7, 4.1))
        draw(fig, ax)
        fig.tight_layout()
        folder = root / "generated" / "figures"
        folder.mkdir(parents=True, exist_ok=True)
        fig.savefig(
            folder / f"{key}.pdf",
            bbox_inches="tight",
            metadata={"CreationDate": None, "ModDate": None},
        )
        fig.savefig(folder / f"{key}.png", dpi=150, bbox_inches="tight")
        plt.close(fig)
        data_path = root / "generated" / "figure-data" / f"{key}.json"
        dump(data_path, data)
        visualizations.append(
            {
                "id": key,
                "caption": caption,
                "data": str(data_path.relative_to(root)),
                "data_sha256": digest(data_path),
                "pdf": f"generated/figures/{key}.pdf",
                "png": f"generated/figures/{key}.png",
                "result_keys": source_keys,
                "analysis_ids": [results[s]["analysis_id"] for s in source_keys],
                "renderer": "mcda.manual_visuals",
                "renderer_sha256": digest(Path(__file__)),
                "matplotlib_version": version,
                "units": units,
            }
        )
        evidence = (
            ", ".join(source_keys)
            if len(source_keys) <= 3
            else ", ".join(sorted({results[k]["scenario"] for k in source_keys}))
            + f" ({len(source_keys)} analyses bound in visualizations.json)"
        )
        inserts["figure:" + key] = (
            f"![{caption} Fictional teaching case. Evidence: {evidence if source_keys else 'declared teaching helper'}; coordinates: generated/figure-data/{key}.json.](generated/figures/{key}.png){{#fig-{key}}}"
        )

    def heat(ax, matrix, xlabels, ylabels, strings=None, vmax=1):
        ax.imshow(
            np.array(matrix, dtype=float),
            cmap="Greys",
            vmin=0,
            vmax=vmax,
            aspect="auto",
        )
        ax.set_xticks(range(len(xlabels)), xlabels)
        ax.set_yticks(range(len(ylabels)), ylabels)
        for i, row in enumerate(matrix):
            for j, v in enumerate(row):
                text = "—" if v is None else (strings[i][j] if strings else f"{v:.2f}")
                ax.text(
                    j,
                    i,
                    text,
                    ha="center",
                    va="center",
                    color="white" if v is not None and v > vmax * 0.55 else "black",
                )

    matrix = [[w["normalized_perf"][a][c] for c in cids] for a in aids]
    figure(
        "normalized",
        "Where are the observed best and worst values? Cells show normalized value, with numbers as well as grayscale intensity.",
        {"matrix": matrix, "rows": labels, "columns": clabels},
        ["baseline.weighted"],
        lambda f, a: heat(a, matrix, clabels, labels),
    )

    def weights_plot(fig, ax):
        ax.barh(clabels, [w["resolved_weights"][c] for c in cids], color=".4")
        ax.set_xlabel("Resolved global weight")
        ax.set_xlim(0, 0.4)

    figure(
        "weights",
        "How is the total weight allocated? Bar lengths encode resolved leaf weight; cost has a unit local weight within Financial.",
        w["resolved_weights"],
        ["baseline.weighted"],
        weights_plot,
    )

    def tree_plot(fig, ax):
        ax.axis("off")
        ax.set_xlim(-0.6, 3.6)
        ax.set_ylim(-0.5, 2.5)
        positions = {
            "Decision": (1.5, 2),
            "Financial": (0, 1),
            "Commute": (1, 1),
            "Quality": (2, 1),
            "Flexibility": (3, 1),
            "Annual cost": (0, 0),
        }
        for node, pos in positions.items():
            ax.text(
                *pos,
                node,
                ha="center",
                va="center",
                bbox={"boxstyle": "round", "fc": "white", "ec": ".4"},
                fontsize=9,
            )
        for node, label in [
            ("Financial", "0.30"),
            ("Commute", "0.25"),
            ("Quality", "0.30"),
            ("Flexibility", "0.15"),
        ]:
            x, y = positions[node]
            ax.annotate(
                "",
                xy=(x, y + 0.15),
                xytext=(1.5, 1.85),
                arrowprops={"arrowstyle": "->", "color": ".4"},
            )
            ax.text(x, 1.42, label, ha="center", fontsize=9)
        ax.annotate(
            "",
            xy=(0, 0.17),
            xytext=(0, 0.83),
            arrowprops={"arrowstyle": "->", "color": ".4"},
        )
        ax.text(0.18, 0.5, "local 1.00\nglobal 0.30", fontsize=9, va="center")

    figure(
        "hierarchy",
        "How does a local allocation reach a leaf? Root shares sum to one; Financial passes its entire share to its sole cost child.",
        {
            "positions": {
                "Decision": [1.5, 2],
                "Financial": [0, 1],
                "Commute": [1, 1],
                "Quality": [2, 1],
                "Flexibility": [3, 1],
                "Annual cost": [0, 0],
            },
            "global_weights": w["resolved_weights"],
            "annual_cost_local": 1,
        },
        ["baseline.weighted"],
        tree_plot,
    )

    def contributions(fig, ax):
        bottom = np.zeros(4)
        for i, c in enumerate(cids):
            values = [w["weighted_contributions"][a][c] for a in aids]
            ax.bar(
                labels,
                values,
                bottom=bottom,
                label=clabels[i],
                color=str(0.2 + i * 0.2),
                edgecolor="black",
                hatch=["", "//", "..", "xx"][i],
            )
            bottom += np.array(values)
        ax.set_ylabel("Modeled additive value")
        ax.legend(ncol=4, fontsize=8, loc="upper center", bbox_to_anchor=(0.5, 1.15))

    figure(
        "contributions",
        "Which advantages produce each score? Stacked heights sum to value; hatching identifies criteria.",
        w["weighted_contributions"],
        ["baseline.weighted"],
        contributions,
    )

    def reference_plot(fig, ax):
        for i, a in enumerate(aids[:3]):
            ax.plot(
                [0, 1],
                [w["scores"][a], reference["scores"][a]],
                marker=["o", "s", "^"][i],
                linestyle=["-", "--", ":"][i],
                label=labels[i],
                color=str(i * 0.3),
            )
        ax.set_xticks([0, 1], ["Reference included", "Reference removed"])
        ax.set_ylabel("Modeled additive value")
        ax.legend()

    figure(
        "reference",
        "Does an unavailable office affect the scores? Lines connect the same candidate under two normalization sets.",
        {"with_reference": w["scores"], "without_reference": reference["scores"]},
        ["baseline.weighted", "reference_removed.weighted-sum"],
        reference_plot,
    )
    losses = list(range(31))
    concord = [1 if x <= 3 else 0 if x >= 8 else (8 - x) / 5 for x in losses]
    discord = [0 if x <= 8 else 1 if x >= 20 else (x - 8) / 12 for x in losses]

    def threshold_plot(fig, ax):
        ax.plot(losses, concord, color="black", label="Partial concordance")
        ax.plot(losses, discord, "--", color=".4", label="Discordance")
        for x, label in [(3, "q=3"), (8, "p=8"), (20, "v=20")]:
            ax.axvline(x, color=".7", linestyle=":")
            ax.text(x + 0.3, 0.5, label, rotation=90)
        ax.set_xlabel("A's commute disadvantage relative to B (minutes)")
        ax.set_ylabel("Index")
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.18), ncol=2)

    figure(
        "thresholds",
        "When does a commute disadvantage erode support or trigger opposition? Solid and dashed lines use the baseline constant thresholds.",
        {"loss_minutes": losses, "concordance": concord, "discordance": discord},
        ["baseline.outranking"],
        threshold_plot,
        "minutes; indices",
    )
    cm = [[None if a == b else e["credibility"][a][b] for b in aids] for a in aids]
    figure(
        "credibility",
        "How much support survives opposition in each direction? Rows support the assertion against columns; the diagonal is not applicable.",
        {"matrix": cm, "rows": labels, "columns": labels},
        ["baseline.outranking"],
        lambda f, a: heat(a, cm, labels, labels),
    )
    codes = {"outranks": 3, "outranked-by": 1, "indifferent": 2, "incomparable": 0}
    short = {
        "outranks": "OUT",
        "outranked-by": "BY",
        "indifferent": "MUT",
        "incomparable": "INC",
    }
    rm = [[None if a == b else codes[e["relations"][a][b]] for b in aids] for a in aids]
    rs = [["—" if a == b else short[e["relations"][a][b]] for b in aids] for a in aids]
    figure(
        "relations",
        "What do the pairwise labels say at cutoff 0.75? OUT: outranks; BY: outranked by; MUT: mutual support; INC: incomparable. Shades are categorical.",
        {"matrix": rm, "text": rs, "codebook": codes},
        ["baseline.outranking"],
        lambda f, a: heat(a, rm, labels, labels, rs, 3),
        "categorical",
    )

    def graph(fig, ax):
        positions = {a: p for a, p in zip(aids, [(0, 1), (1, 1), (2, 1), (1, 0)])}
        ax.set_xlim(-0.6, 2.6)
        ax.set_ylim(-0.4, 1.5)
        ax.axis("off")
        for i, a in enumerate(aids):
            x, y = positions[a]
            ax.text(
                x,
                y,
                labels[i],
                ha="center",
                va="center",
                bbox={
                    "boxstyle": "round,pad=.5",
                    "fc": "white",
                    "ec": "black",
                    "linestyle": "--" if a == "current_office" else "-",
                },
            )
        for a in aids:
            for b in aids:
                if a != b and e["relations"][a][b] == "outranks":
                    ax.annotate(
                        "",
                        xy=positions[b],
                        xytext=positions[a],
                        arrowprops={"arrowstyle": "->", "shrinkA": 23, "shrinkB": 23},
                    )

    figure(
        "graph",
        "Which directed comparisons survive? Arrows show strict outranking at 0.75; dashed outline marks the reference. No arrows connect the candidates.",
        {"relations": e["relations"], "positions": [[0, 1], [1, 1], [2, 1], [1, 0]]},
        ["baseline.outranking"],
        graph,
        "categorical",
    )

    def cycle_plot(fig, ax):
        positions = {"a": (0, 1), "b": (1, 1), "c": (0.5, 0), "d": (2, 0)}
        ax.axis("off")
        ax.set_xlim(-0.5, 2.5)
        ax.set_ylim(-0.5, 1.5)
        for n, p in positions.items():
            ax.text(
                *p,
                n.upper(),
                ha="center",
                va="center",
                bbox={"boxstyle": "circle", "fc": "white"},
            )
        for a, b in [("a", "b"), ("b", "c"), ("c", "a"), ("c", "d")]:
            ax.annotate(
                "",
                xy=positions[b],
                xytext=positions[a],
                arrowprops={"arrowstyle": "->", "shrinkA": 15, "shrinkB": 15},
            )

    figure(
        "cycle",
        "Why is a rank group not an equivalence class? The A–B–C cycle also leaves downstream D in the package fallback group.",
        json.loads((root / "teaching-checks" / "ranking_cycle.json").read_text()),
        [],
        cycle_plot,
        "categorical",
    )

    def participant_plot(fig, ax):
        for i, a in enumerate(aids[:3]):
            ax.plot(
                list(case["participants"]),
                [
                    results[f"participants.{p}.weighted-sum"]["result"]["scores"][a]
                    for p in case["participants"]
                ],
                marker=["o", "s", "^"][i],
                linestyle=["-", "--", ":"][i],
                color=str(i * 0.3),
                label=labels[i],
            )
        ax.set_ylabel("Modeled additive value")
        ax.legend()

    figure(
        "participants",
        "Whose additive ordering is shown? Lines connect each office's scores across authored perspectives, without averaging their rankings.",
        {"rows": participant_rows},
        [f"participants.{p}.weighted-sum" for p in case["participants"]],
        participant_plot,
    )
    wk = sorted(
        k
        for k in results
        if k.startswith("weight_grid.") and k.endswith("weighted-sum")
    )
    xs = [results[k]["result"]["resolved_weights"]["annual_cost"] for k in wk]
    gaps = [
        results[k]["result"]["scores"][aids[0]]
        - results[k]["result"]["scores"][aids[1]]
        for k in wk
    ]

    def weight_grid(fig, ax):
        ax.plot(xs, gaps, "o-", color="black", markersize=3)
        ax.axhline(0, color=".6", linestyle="--")
        ax.set_xlabel("Cost weight; remaining weights rescaled proportionally")
        ax.set_ylabel("Downtown value minus Midtown value")

    figure(
        "weight-grid",
        "Where does the Downtown–Midtown preference switch? Points are the declared deterministic grid; adjacent sign changes bracket a switch.",
        {"cost_weights": xs, "score_gaps": gaps},
        wk,
        weight_grid,
    )
    lk = sorted(k for k in results if k.startswith("lambda_grid."))
    lx = [results[k]["requested_lambda"] for k in lk]
    counts = [
        [
            sum(
                v == label
                for row in results[k]["result"]["relations"].values()
                for v in row.values()
            )
            for k in lk
        ]
        for label in ["outranks", "indifferent", "incomparable"]
    ]

    def lambda_grid(fig, ax):
        for vals, label, style in zip(
            counts,
            ["Strict outranking", "Mutual support", "Incomparability"],
            ["o-", "s--", "^:"],
        ):
            ax.plot(lx, vals, style, label=label)
        ax.set_xlabel("Credibility cutoff (lambda)")
        ax.set_ylabel("Ordered directions among four offices")
        ax.legend()

    figure(
        "lambda-grid",
        "How do relation categories change with the cutoff? Counts use 12 ordered off-diagonal directions, including the reference.",
        {
            "cutoffs": lx,
            "counts": counts,
            "labels": ["outranks", "indifferent", "incomparable"],
        },
        lk,
        lambda_grid,
        "cutoff; ordered-direction count",
    )
    vk = [f"commute_veto.v{v}" for v in (12, 20, 30, None)]
    vy = [
        results[k]["result"]["credibility"]["suburban_campus"]["midtown_suite"]
        for k in vk
    ]

    def veto_plot(fig, ax):
        ax.plot(range(4), vy, "o-", color="black")
        ax.set_xticks(range(4), ["12", "20", "30", "disabled"])
        ax.set_xlabel("Commute veto (minutes, or disabled)")
        ax.set_ylabel("Credibility: Suburban → Midtown")
        ax.set_ylim(-0.03, 1.03)

    figure(
        "veto",
        "Does relaxing commute opposition restore support? Points retain the other parameters; disabled is a separate setting.",
        {"veto": [12, 20, 30, None], "credibility": vy},
        vk,
        veto_plot,
        "minutes; credibility",
    )
    jk = [
        f"joint_grid.w{round(w*100):02d}_v{v}.electre-iii"
        for w in (0.2, 0.3, 0.4)
        for v in (12, 20, 30)
    ]
    jm = [
        [
            results[f"joint_grid.w{round(w*100):02d}_v{v}.electre-iii"]["result"][
                "credibility"
            ]["suburban_campus"]["midtown_suite"]
            for v in (12, 20, 30)
        ]
        for w in (0.2, 0.3, 0.4)
    ]
    figure(
        "joint",
        "What happens when two assumptions change together? Cells show Suburban-to-Midtown credibility, not probabilities over scenarios.",
        {
            "matrix": jm,
            "cost_weights": [0.2, 0.3, 0.4],
            "commute_veto_minutes": [12, 20, 30],
        },
        jk,
        lambda f, a: heat(
            a, jm, ["v=12", "v=20", "v=30"], ["cost=.20", "cost=.30", "cost=.40"]
        ),
    )
    inserts.update(
        {
            "value:downtown": f"{w['scores']['downtown_loft']:.6f}",
            "value:midtown": f"{w['scores']['midtown_suite']:.6f}",
            "value:gap": f"{w['scores']['downtown_loft']-w['scores']['midtown_suite']:.6f}",
            "value:suburban": f"{w['scores']['suburban_campus']:.6f}",
            "value:current": f"{w['scores']['current_office']:.6f}",
            "value:primary": e["id"],
            "value:weighted-id": w["id"],
        }
    )
    dump(
        root / "generated" / "visualizations.json",
        {"schema_version": 1, "figures": visualizations},
    )
    (root / "generated" / "recommendation-values.tex").write_text(
        "\n".join(
            "\\expandafter\\def\\csname "
            + k.replace(":", "")
            + "\\endcsname{"
            + tex_escape(v)
            + "}"
            for k, v in inserts.items()
            if k.startswith("value:")
        )
        + "\n"
    )
    return inserts
