from __future__ import annotations

from pathlib import Path

import typer

from mcda.commands.common import ctx_project, output
from mcda.core.errors import UserError
from mcda.core.store import list_entities, read_json

app = typer.Typer(no_args_is_help=True, add_completion=False)


def _analysis(project, analysis_id: str):
    return read_json(project.path("results", f"{analysis_id}.json"))


def _pyplot():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    return plt


@app.command("ranking")
def ranking(ctx: typer.Context, analysis_id: str = typer.Option(..., "--analysis"),
            output_path: Path = typer.Option(..., "--output"),
            show_contributions: bool = typer.Option(False, "--show-contributions"),
            title: str | None = typer.Option(None, "--title"), dpi: int = typer.Option(160, "--dpi")) -> None:
    project = ctx_project(ctx)
    result = _analysis(project, analysis_id)
    alternatives = {item["id"]: item for item in list_entities(project, "alternatives")}
    ranking = [a for group in result.get("candidate_ranking", []) for a in group["alternatives"]]
    weighted = bool(result.get("scores"))
    if not ranking:
        raise UserError("Ranking plot requires a completed analysis with a candidate ranking.", {"analysis_id": analysis_id})
    if show_contributions and not result.get("weighted_contributions"):
        raise UserError("Contribution bars are available for weighted-sum analyses.", {"analysis_id": analysis_id})
    scores = result.get("scores") or {
        alternative: float(len(result["candidate_ranking"]) - group_index)
        for group_index, group in enumerate(result["candidate_ranking"])
        for alternative in group["alternatives"]
    }
    plt = _pyplot()
    fig, ax = plt.subplots(figsize=(9, max(3, .45 * len(ranking))))
    labels = [alternatives[a]["name"] for a in ranking]
    if show_contributions and result.get("weighted_contributions"):
        criteria = list(result.get("resolved_weights", {}))
        left = [0.0] * len(ranking)
        palette = ["#3A9E5F", "#2C6FAC", "#E05A2B", "#7C6FB0", "#D4A72C", "#3F9A9A"]
        for index, criterion in enumerate(criteria):
            values = [result["weighted_contributions"].get(alt, {}).get(criterion, 0) for alt in ranking]
            ax.barh(labels[::-1], values[::-1], left=left[::-1], label=criterion,
                    color=palette[index % len(palette)])
            left = [x + y for x, y in zip(left, values)]
        ax.legend(title="Criterion", bbox_to_anchor=(1.02, 1), loc="upper left")
    else:
        colors = ["#3A9E5F" if i == 0 else "#2C6FAC" for i in range(len(ranking))]
        ax.barh(labels[::-1], [scores[a] for a in ranking[::-1]], color=colors[::-1])
    ax.set_xlabel("Weighted sum score" if weighted else "Ordinal rank (higher is better)")
    ax.set_title(title or "Alternative ranking")
    ax.grid(axis="x", alpha=.2)
    fig.tight_layout()
    target = output_path.resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(target, dpi=dpi, bbox_inches="tight")
    plt.close(fig)
    output(ctx, {"path": str(target), "analysis_id": analysis_id, "alternatives": len(ranking),
                 "show_contributions": show_contributions})


@app.command("contributions")
def contributions(ctx: typer.Context, analysis_id: str = typer.Option(..., "--analysis"),
                  output_path: Path = typer.Option(..., "--output"),
                  title: str | None = typer.Option(None, "--title"), dpi: int = typer.Option(160, "--dpi")) -> None:
    project = ctx_project(ctx)
    result = _analysis(project, analysis_id)
    contributions = result.get("weighted_contributions")
    if not contributions:
        raise UserError("Contribution plot requires a weighted-sum analysis.", {"analysis_id": analysis_id})
    alternatives = {item["id"]: item for item in list_entities(project, "alternatives")}
    order = [a for group in result.get("candidate_ranking", []) for a in group["alternatives"]]
    criteria = list(result.get("resolved_weights", {}))
    plt = _pyplot()
    fig, ax = plt.subplots(figsize=(10, max(3, .48 * len(order))))
    left = [0.0] * len(order)
    colors = ["#3A9E5F", "#2C6FAC", "#E05A2B", "#7C6FB0", "#D4A72C", "#3F9A9A"]
    for index, criterion in enumerate(criteria):
        values = [contributions.get(alt, {}).get(criterion, 0) for alt in order]
        ax.barh([alternatives[a]["name"] for a in order][::-1], values[::-1], left=left[::-1],
                label=criterion, color=colors[index % len(colors)])
        left = [x + y for x, y in zip(left, values)]
    ax.set_xlabel("Weighted contribution")
    ax.set_title(title or "Weighted score contributions")
    ax.legend(title="Criterion", bbox_to_anchor=(1.02, 1), loc="upper left")
    fig.tight_layout()
    target = output_path.resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(target, dpi=dpi, bbox_inches="tight")
    plt.close(fig)
    output(ctx, {"path": str(target), "analysis_id": analysis_id, "criteria": criteria})


@app.command("sensitivity")
def sensitivity_plot(ctx: typer.Context, sweep: Path = typer.Option(..., "--sweep"),
                     output_path: Path = typer.Option(..., "--output"),
                     title: str | None = typer.Option(None, "--title"), dpi: int = typer.Option(160, "--dpi")) -> None:
    data = read_json(sweep.resolve())
    criteria = data.get("criteria_sweeps", {})
    if not criteria:
        raise UserError("Sensitivity plot requires a completed one-at-a-time sweep.", {"path": str(sweep)})
    plt = _pyplot()
    fig, ax = plt.subplots(figsize=(9, max(3, .48 * len(criteria))))
    labels = list(criteria)
    counts = [len(criteria[item].get("crossover_points", [])) for item in labels]
    ax.barh(labels[::-1], counts[::-1], color=["#E05A2B" if n else "#3A9E5F" for n in counts[::-1]])
    ax.set_xlabel("Winner changes across sweep")
    ax.set_title(title or "Weight sensitivity by criterion")
    ax.grid(axis="x", alpha=.2)
    fig.tight_layout()
    target = output_path.resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(target, dpi=dpi, bbox_inches="tight")
    plt.close(fig)
    output(ctx, {"path": str(target), "sweep": str(sweep.resolve()), "criteria": len(criteria)})


@app.command("outranking")
def outranking(ctx: typer.Context, analysis_id: str = typer.Option(..., "--analysis"),
               output_path: Path = typer.Option(..., "--output"),
               title: str | None = typer.Option(None, "--title"), dpi: int = typer.Option(160, "--dpi")) -> None:
    project = ctx_project(ctx)
    result = _analysis(project, analysis_id)
    relations = result.get("relations")
    if relations is None:
        raise UserError("Outranking plot requires an ELECTRE analysis with pairwise relations.", {"analysis_id": analysis_id})
    alternatives = {item["id"]: item for item in list_entities(project, "alternatives")}
    nodes = list(alternatives)
    plt = _pyplot()
    import math
    fig, ax = plt.subplots(figsize=(8, 8))
    positions = {node: (math.cos(2 * math.pi * i / max(1, len(nodes))), math.sin(2 * math.pi * i / max(1, len(nodes))))
                 for i, node in enumerate(nodes)}
    for left, targets in relations.items():
        for right, relation in targets.items():
            if relation != "outranks" or left not in positions or right not in positions:
                continue
            x1, y1 = positions[left]; x2, y2 = positions[right]
            ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                        arrowprops={"arrowstyle": "->", "color": "#2C6FAC", "lw": 1.5,
                                    "shrinkA": 18, "shrinkB": 18, "connectionstyle": "arc3,rad=.08"})
    for node, (x, y) in positions.items():
        ax.scatter([x], [y], s=1200, color="#3A9E5F" if alternatives[node].get("type") == "candidate" else "#E05A2B", zorder=3)
        ax.text(x, y, alternatives[node]["name"], ha="center", va="center", fontsize=9, color="white", zorder=4, wrap=True)
    ax.set_title(title or "ELECTRE outranking relations")
    ax.set_xlim(-1.35, 1.35); ax.set_ylim(-1.35, 1.35); ax.axis("off")
    fig.tight_layout()
    target = output_path.resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(target, dpi=dpi, bbox_inches="tight")
    plt.close(fig)
    output(ctx, {"path": str(target), "analysis_id": analysis_id, "alternatives": len(nodes)})
