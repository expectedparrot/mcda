from __future__ import annotations

from pathlib import Path

import typer

from mcda.commands.common import ctx_project, output
from mcda.core.errors import UserError
from mcda.core.store import list_entities, list_records, read_json, write_json

app = typer.Typer(no_args_is_help=True, add_completion=False)


@app.command("sweep")
def sweep(
    ctx: typer.Context,
    method: str = typer.Option("weighted-sum", "--method"),
    range_: str = typer.Option(..., "--range", help="Inclusive criterion weight range: start,end,step (0..1 or 0..100)."),
    criterion: str | None = typer.Option(None, "--criterion"),
    analysis_id: str | None = typer.Option(None, "--analysis"),
    output_path: Path | None = typer.Option(None, "--output"),
) -> None:
    if method != "weighted-sum":
        raise UserError("Weight sweeps currently support weighted-sum only.", {"method": method})
    try:
        start, end, step = (float(part.strip()) for part in range_.split(","))
    except (ValueError, TypeError) as exc:
        raise UserError("--range must be start,end,step.", {"range": range_}) from exc
    if not 0 <= start <= end <= 100 or step <= 0:
        raise UserError("Sweep range must satisfy 0 <= start <= end <= 100 and step > 0.", {"range": [start, end, step]})
    if end > 1:
        start, end, step = start / 100, end / 100, step / 100

    project = ctx_project(ctx)
    if analysis_id:
        result_path = project.path("results", f"{analysis_id}.json")
        baseline = read_json(result_path)
    else:
        selections = list_records(project, "analysis_selections")
        selected = selections[-1][1].get("analysis_id") if selections else None
        if not selected:
            raise UserError("Select a primary analysis or pass --analysis.", {"next_step": "mcda analyze primary set <analysis-id>"})
        baseline = read_json(project.path("results", f"{selected}.json"))
    if baseline.get("method") != "weighted-sum" or "normalized_perf" not in baseline:
        raise UserError("The selected analysis must be a weighted-sum result.", {"analysis_id": baseline.get("id"), "method": baseline.get("method")})
    weights = {key: float(value) for key, value in baseline["resolved_weights"].items()}
    criteria = [item for item in list_entities(project, "criteria") if item.get("direction")]
    leaves = [item["id"] for item in criteria if item["id"] in weights]
    targets = [criterion] if criterion else leaves
    unknown = sorted(set(targets) - set(leaves))
    if unknown:
        raise UserError("Unknown sweep criterion.", {"unknown": unknown, "available": leaves})
    alternatives = {item["id"]: item for item in list_entities(project, "alternatives")}
    matrix = baseline["normalized_perf"]
    candidates = {item["id"] for item in alternatives.values() if item.get("type") == "candidate"}
    first_group = baseline.get("candidate_ranking", [{}])[0]
    baseline_winner = next((alt for alt in first_group.get("alternatives", []) if alt in candidates), None)
    values = []
    count = int(round((end - start) / step))
    for index in range(count + 1):
        value = round(start + index * step, 10)
        if value <= end + step * 1e-8:
            values.append(value)
    criteria_sweeps = {}
    for target in targets:
        other = [key for key in leaves if key != target]
        other_total = sum(weights[key] for key in other)
        points = []
        for weight in values:
            if weight > 1:
                continue
            adjusted = {target: weight}
            if other:
                for key in other:
                    adjusted[key] = ((1 - weight) * weights[key] / other_total
                                     if other_total > 0 else (1 - weight) / len(other))
            scores = {alt: round(sum(adjusted.get(c, 0) * score for c, score in cells.items()), 6)
                      for alt, cells in matrix.items()}
            ordered = sorted((alt for alt in scores if alt in candidates), key=lambda alt: (-scores[alt], alt))
            winner = ordered[0] if ordered else None
            points.append({"weight": weight, "winner": winner, "score": scores.get(winner), "ranking": ordered})
        crossovers = []
        prior = baseline_winner
        for point in points:
            if point["winner"] and point["winner"] != prior:
                crossovers.append({"weight": point["weight"], "new_winner": point["winner"], "displaced": prior})
                prior = point["winner"]
        stable_intervals = []
        for point in points:
            if point["winner"] != baseline_winner:
                continue
            if stable_intervals and abs(point["weight"] - stable_intervals[-1][1] - step) < max(1e-9, step * 1e-6):
                stable_intervals[-1][1] = point["weight"]
            else:
                stable_intervals.append([point["weight"], point["weight"]])
        baseline_weight = weights[target]
        baseline_interval = next((interval for interval in stable_intervals
                                  if interval[0] - 1e-9 <= baseline_weight <= interval[1] + 1e-9), None)
        criteria_sweeps[target] = {
            "crossover_points": crossovers,
            "stability_interval": baseline_interval,
            "stable_intervals": stable_intervals,
            "winner_at_each_step": [{k: point[k] for k in ("weight", "winner", "score")} for point in points],
            "points": points,
        }
    stable_criteria = [key for key, item in criteria_sweeps.items() if not item["crossover_points"]]
    sensitive = [key for key in targets if key not in stable_criteria]
    result = {
        "sweep_type": "one_at_a_time", "method": method, "analysis_id": baseline.get("id"),
        "baseline_weights": weights, "baseline_winner": baseline_winner, "range": values,
        "criteria_sweeps": criteria_sweeps,
        "robustness_summary": {
            "stable_criteria": stable_criteria, "sensitive_criteria": sensitive,
            "overall_stability": ("high" if not sensitive else
                                  "low" if len(sensitive) > len(targets) / 2 else "medium"),
        },
    }
    target = (output_path or project.path("results", "sensitivity_sweep.json")).resolve()
    write_json(target, result)
    output(ctx, {**result, "path": str(target)}, next_steps=[f"mcda --project {project.root} report guide"])
