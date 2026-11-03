from __future__ import annotations

import html
import json
from pathlib import Path

import typer

from mcda.commands.common import ctx_project, output
from mcda.core.errors import UserError
from mcda.core.store import list_entities, list_records, read_json

app = typer.Typer(no_args_is_help=True, add_completion=False)


@app.command("export")
def export(ctx: typer.Context, output_path: Path = typer.Option(..., "--output"),
           baseline_label: str = typer.Option("Baseline", "--baseline-label"),
           analysis_id: str | None = typer.Option(None, "--analysis"),
           presets: str = typer.Option("baseline,equal", "--presets"),
           presets_file: Path | None = typer.Option(None, "--presets-file")) -> None:
    project = ctx_project(ctx)
    if not analysis_id:
        selections = list_records(project, "analysis_selections")
        analysis_id = selections[-1][1].get("analysis_id") if selections else None
    if not analysis_id:
        raise UserError("Select a primary analysis before exporting the explorer.",
                        {"next_step": "mcda analyze primary set <analysis-id>"})
    result = read_json(project.path("results", f"{analysis_id}.json"))
    if result.get("method") != "weighted-sum" or not result.get("normalized_perf"):
        raise UserError("The explorer currently requires a weighted-sum analysis.", {"analysis_id": analysis_id})
    criteria = [c for c in list_entities(project, "criteria") if c.get("direction") and c["id"] in result["resolved_weights"]]
    alternatives = list_entities(project, "alternatives")
    first_rank = result.get("candidate_ranking", [{}])[0]
    baseline_winner = next((alt for alt in first_rank.get("alternatives", [])
                            if any(item["id"] == alt and item.get("type") == "candidate" for item in alternatives)), None)
    baseline_ranks = {alternative: group.get("rank", index + 1)
                      for index, group in enumerate(result.get("candidate_ranking", []))
                      for alternative in group["alternatives"]}
    profiles = {}
    requested = [p.strip() for p in presets.split(",") if p.strip()]
    if "baseline" in requested:
        profiles["Baseline weights"] = dict(result["resolved_weights"])
    if "equal" in requested:
        profiles["Equal weights"] = {c["id"]: 1 / len(criteria) for c in criteria}
    if presets_file:
        try:
            extra = json.loads(presets_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise UserError("Could not read preset profiles JSON.", {"path": str(presets_file), "error": str(exc)}) from exc
        for name, values in extra.items():
            if set(values) != {c["id"] for c in criteria} or any(not isinstance(v, (int, float)) or v < 0 for v in values.values()) or sum(values.values()) <= 0:
                raise UserError("Each preset must provide positive total weights for every leaf criterion.", {"preset": name})
            total = sum(values.values())
            profiles[name] = {key: value / total for key, value in values.items()}
    missing_presets = sorted(set(requested) - {"equal", "baseline"} - set(profiles))
    if missing_presets:
        raise UserError("Requested preset profiles are missing from --presets-file.", {
            "missing": missing_presets, "available": sorted(profiles),
        })
    data = {"criteria": criteria, "weights": result["resolved_weights"],
            "performance": result["normalized_perf"], "alternatives": alternatives,
            "baselineScores": result["scores"], "baselineWinner": baseline_winner,
            "baselineRanks": baseline_ranks, "presets": profiles}
    encoded = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    title = html.escape(read_json(project.path("meta.json")).get("title") or "MCDA Weight Explorer")
    label = html.escape(baseline_label)
    document = f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} — MCDA Explorer</title>
<style>body{{font:16px system-ui;max-width:1050px;margin:2rem auto;padding:0 1rem;color:#223}}.grid{{display:grid;grid-template-columns:1fr 2fr;gap:2rem}}.control{{margin:1rem 0}}label{{display:flex;justify-content:space-between}}input{{width:100%}}.row{{display:grid;grid-template-columns:2fr 1fr 3fr;gap:1rem;margin:.7rem 0;align-items:center}}.bar{{height:18px;background:#eee;border-radius:8px;position:relative}}.fill{{height:100%;background:#3A9E5F;border-radius:8px;transition:width .15s}}.baseline{{position:absolute;height:24px;top:-3px;border-left:2px solid #222;z-index:2}}button{{padding:.5rem;margin:.2rem}}@media(max-width:700px){{.grid{{grid-template-columns:1fr}}}}</style>
<body><h1>{title}</h1><p>Weighted-sum explorer. Baseline: {label}. Scores use the analysis' normalized performance values.</p><div id="presets"></div><button id="reset">Reset to baseline weights</button><p id="winner"></p><div class="grid"><section id="controls"></section><section id="chart"></section></div><footer><small>Analysis {html.escape(analysis_id)}. Slider changes redistribute the remaining weight in proportion to baseline weights.</small></footer>
<script>const D={encoded}, ids=D.criteria.map(c=>c.id), w={{...D.weights}};const controls=document.getElementById('controls');
function esc(s){{return String(s).replace(/[&<>"']/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]))}}function badges(a){{return Object.entries(a.meta||{{}}).slice(0,3).map(([k,v])=>`<small class="badge">${{esc(k)}}: ${{esc(typeof v==='object'&&v!==null&&'value'in v?v.value:v)}}</small>`).join(' ')}}
for(const c of D.criteria){{const d=document.createElement('div');d.className='control';d.innerHTML=`<label>${{esc(c.name)}} <b id="v-${{c.id}}"></b></label><input id="s-${{c.id}}" type="range" min="0" max="100" value="${{Math.round(w[c.id]*100)}}">`;controls.append(d);d.querySelector('input').oninput=e=>{{w[c.id]=+e.target.value/100;const rest=ids.filter(x=>x!==c.id),sum=rest.reduce((s,x)=>s+D.weights[x],0);for(const x of rest){{w[x]=sum?(1-w[c.id])*D.weights[x]/sum:(1-w[c.id])/rest.length;document.getElementById('s-'+x).value=Math.round(w[x]*100)}}render()}}}}
function render(){{for(const id of ids)document.getElementById('v-'+id).textContent=(w[id]*100).toFixed(0)+'%';const rows=D.alternatives.filter(a=>a.type==='candidate').map(a=>{{const score=Object.entries(D.performance[a.id]).reduce((s,[c,v])=>s+(w[c]||0)*v,0);return{{...a,score}}}}).sort((a,b)=>b.score-a.score);const max=1;const winner=rows[0];document.getElementById('winner').textContent='Current top choice: '+(winner?.name||'')+(winner&&winner.id!==D.baselineWinner?' — winner changed from '+D.alternatives.find(a=>a.id===D.baselineWinner)?.name:'');document.getElementById('chart').innerHTML=rows.map((a,i)=>{{const movement=(D.baselineRanks[a.id]||i+1)-(i+1),arrow=movement>0?'↑':movement<0?'↓':'•';return`<div class="row"><span>${{i+1}}. ${{esc(a.name)}} ${{badges(a)}}</span><span>${{a.score.toFixed(3)}} ${{Math.abs(movement)>0?arrow+' '+Math.abs(movement):''}}</span><div class="bar"><span class="baseline" style="left:${{D.baselineScores[a.id]/max*100}}%"></span><div class="fill" style="width:${{a.score/max*100}}%;background:${{i===0?'#3A9E5F':i===1?'#2C6FAC':'#E05A2B'}}"></div></div></div>`}}).join('')}}
document.getElementById('reset').onclick=()=>{{Object.assign(w,D.weights);for(const id of ids)document.getElementById('s-'+id).value=Math.round(w[id]*100);render()}};for(const [name,weights] of Object.entries(D.presets)){{const b=document.createElement('button');b.textContent=name;b.onclick=()=>{{Object.assign(w,weights);for(const id of ids)document.getElementById('s-'+id).value=Math.round(w[id]*100);render()}};document.getElementById('presets').append(b)}}render();</script></body></html>'''
    target = output_path.resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(document, encoding="utf-8")
    output(ctx, {"path": str(target), "analysis_id": analysis_id, "criteria": [c["id"] for c in criteria],
                 "alternatives": len(alternatives), "presets": list(profiles)})
