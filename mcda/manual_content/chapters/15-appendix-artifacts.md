# Artifact and capability map {#appendix-artifacts}

An auditable analysis needs a route from inputs to claims. The following map explains where each stage appears in the exported book. File paths are relative to the build directory unless they begin with the resolved project path recorded in a command log.

## Evidence flow

| Starting record | Resolved object | Result field | Exhibit or claim |
| --- | --- | --- | --- |
| Alternative type | Eligible candidate/reference IDs | Candidate and reference rankings | Which offices may be recommended |
| Criterion direction and raw performance | Normalized value table | `normalized_perf` | Observed best and worst values |
| Raw weights and parent links | Global leaf weights | `resolved_weights` | Contribution and coalition influence |
| Performance entries with confidence | Aggregated performance | `resolved_perf` | Raw performance table |
| Threshold components | Aggregated q/p/v | `resolved_thresholds` | Response curves and ordered-pair calculation |
| Normalized values and weights | Weighted products | `scores` and contributions | Additive score decomposition |
| Raw performance, thresholds, weights | Coalition and opposition calculation | `concordance`, `credibility` | Directional matrix |
| Credibility and requested cutoff | Four pairwise labels | `relations` | Relation table and graph |
| Pairwise labels | Graph layers and filtering | `distillation`, `candidate_ranking` | Package's simplified ranking |
| Explicit primary role or selection event | Canonical analysis ID | Report guide handoff | Main recommendation evidence |

The requested cutoff is attached to the book's result-index entry and exact argv because the current saved result does not expose it as a dedicated field. It cannot be recovered safely by assuming the default once a sensitivity grid has run.

The exact JSON key for the criterion contribution map is `weighted_contributions`. It preserves each term needed to reconstruct an additive total.

## Main output files

`manual.md` is the expanded readable companion. Chapter sources remain under `chapters/`, and `listings.md` retains executable blocks. PDF mode also produces `manual.tex`, the PDF, bibliography and index artifacts, and tool logs. Static source files and fixtures are copied from installed package resources, so an installed wheel needs no sibling Green checkout or repository-only demo script.

`commands.jsonl` is the incremental full machine log written during execution. It remains useful if an unexpected command fails. `commands.json` is the finalized versioned collection, and `commands.txt` is the readable baseline transcript. Scenario command collections contain the corresponding subsets.

`results.json` is a versioned index of actual analyses. Each stable key binds a scenario, analysis ID, role, requested cutoff, aggregation settings, canonical selection as returned at that invocation, artifact path, and command index. The embedded result is the returned envelope data; the saved `.mcda/results/` file is also retained. Some handoff metadata is added to the returned data after the file is written, so the two are related artifacts rather than assumed byte-identical objects.

`input-snapshots/` stores content-addressed copies of the evidence files active at analysis time. A command's `input_state` maps the original project-relative paths to hashes. Append-only observations and rewritten entities can therefore both be reconstructed for a historical analysis. The snapshot excludes the result and primary-selection directories because it describes calculation inputs, while role and selection are separately recorded in command and result metadata.

`generated/tables/` contains readable LaTeX tables and structured table data. `generated/figure-data/` contains every plotted matrix or coordinate set. `generated/figures/` holds vector PDFs for publication and PNG equivalents for the Markdown reader. `generated/visualizations.json` binds each image to units, labels, captions, result IDs, data hashes, and the renderer version and hash.

`checks.json` records independent numerical and behavioral checks. `teaching-checks/` preserves boundary and graph examples, explicitly distinct from office analyses. `scenarios/index.json` declares the scenario projects and helper exercises. `input-provenance.json` explains the fictional role of each input family.

`report-guide.json` and `report-template.json` are the actual application handoff outputs. `writeup/report.md` is authored narrative with generated numeric inserts. Its existence does not mean MCDA now offers automatic report synthesis.

## Manifest and failure evidence

The build manifest records edition, package and Python versions, dependency versions, source hashes, an optional Git revision, modes, omissions, tool versions, duration, counts, build status, and artifact hashes. It excludes its own hash to avoid a circular definition. Matplotlib's working cache is a build aid rather than a meaningful decision artifact and is excluded from the published artifact hash inventory.

A failed build is marked failed and retained. Inspect its manifest and the corresponding command or tool log, correct the cause, and select a fresh output directory. The builder does not silently resume an earlier directory or overwrite a previous project. A PDF whose references fail final verification is moved into the diagnostic log area rather than left as a published current `manual.pdf`.

Source-only exports identify omitted executions and artifacts. An absent `results.json` in that mode is expected. It would be misleading to copy a result from a prior edition into the export merely to fill the gap.

## Current capabilities and boundaries

The package supports local project construction, direct inputs, the two analyzed methods, explicit analysis roles and primary selection, state-aware guidance, EDSL Jobs construction and Results ingestion, and an evidence-oriented report handoff. This book adds a documentation build interface, `mcda docs manual`, that operates in its own new directory.

The presence of the book command does not add a generic sensitivity engine, an AHP solver, nonlinear weighted value functions, full classical ELECTRE III distillation, automatic weight elicitation, recruitment, or report synthesis. The scenario suite repeats ordinary analysis commands. The optional assessment route elicits performance only. Method names recorded as input provenance do not implement those methods.

Policy declarations and session annotations should be interpreted according to their current code paths. They do not automatically implement every named missing-data policy or select an analysis cohort. Stronger numerical validation, richer prompt propagation, or a new ranking routine would be separately scoped product work with its own tests and a revised edition contract.
