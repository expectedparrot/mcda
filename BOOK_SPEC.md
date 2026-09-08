# MCDA: book specification

**Working title:** *MCDA: Multiple-Criteria Decision Analysis in Practice*

**Status:** implementation-ready specification for a first working edition; this document does not implement the book or change the analysis engine.

**Prepared:** 7 September 2026.

**Software baseline inspected:** MCDA checkout `d1aaab5891355a77ee36146401e1b15bbe9c6717`, package version `0.1.0`. Existing `SPEC.md` and `SPEC2.md` describe a broader intended product; the executable CLI and source govern claims about current functionality. Recheck this baseline when authoring begins.

## 1. Purpose and reader promise

Write a substantial, self-contained introduction to multiple-criteria decision analysis, using MCDA to make the method executable and inspectable. The central question is:

> What must we assume to turn several conflicting criteria into a recommendation?

The reader learns MCDA concepts and the software workflow, from framing a decision through criteria construction, performance evidence, preference elicitation, weighted scoring, outranking, sensitivity analysis, and a defensible recommendation. The office case is a running worked example. Introduce the general model before the case and explain how to apply each stage to other decisions. Mathematics explains the analysis; ordinary MCDA commands construct the project; actual command outputs supply the numerical tables and figures.

The book must be useful to a reader who has never used MCDA software and to an agent helping someone make a decision. It must explain why a command should be run, how its inputs were obtained, and what its output permits the reader to conclude.

Success means a reader can:

1. Frame a decision, define its feasible alternatives, and distinguish candidates from reference alternatives.
2. Construct criteria with explicit directions, units, operational definitions, and justified value scales.
3. Explain the assumptions and compensation permitted by an additive value model.
4. Elicit weights with their reference ranges visible and distinguish additive tradeoff weights from outranking coalition weights.
5. Work through concordance, discordance, credibility, and pairwise relations numerically.
6. Distinguish classical ELECTRE III from the ranking approximation implemented in this package.
7. Investigate how judgments, aggregation, thresholds, and the alternative set affect a recommendation.
8. Preserve disagreement and missing evidence instead of hiding them in a final score.
9. Reproduce every material computed claim in the book and adapt the workflow to another decision.

### Audience and prerequisites

Primary readers are applied researchers, analysts, facilitators, and decision-makers working with coding agents. Assume comfort with percentages and elementary algebra, but no prior knowledge of MCDA, Python programming, or ELECTRE. Introduce summation notation gradually. Develop preference relations, Pareto dominance, additive separability, marginal tradeoffs, scale invariance, credibility properties, aggregation identities, and analytical sensitivity in the main chapters. Put supplementary derivations and implementation details in Appendix A. Collect every optional practice question and worked answer in Appendix E; no end-of-chapter exercise lists.

Target approximately **100–140 typeset pages**, including appendices, with roughly **25,000–35,000 words**. These are planning ranges, not quotas. Favor complete reasoning and readable figures over repetitive prose or command inventories. The chapter estimates below allocate about 100 pages of main text; appendices and front matter supply the remainder.

### Scope

The first edition covers finite alternatives, deterministic performance tables, additive weighted scoring, ELECTRE-style outranking with constant thresholds, stakeholder aggregation, and deterministic sensitivity exercises. It introduces uncertainty as an analytical concern without presenting arbitrary parameter sweeps as probability distributions.

AHP, PROMETHEE, ELECTRE I/II/IV/TRI, stochastic multicriteria acceptability analysis, portfolio optimization, and full multiattribute utility analysis under risk receive only a short orientation where useful. Do not invent commands for them. Full classical ELECTRE III distillation is explained as theory, with an explicit implementation comparison; implementing it is a separate software project.

## 2. What to take from Green

The design model is Green's *A Robot in the House*, especially:

- [Book entry point](../green/green/manual_content/manual.tex).
- [Authoring and build contract](../green/green/manual_content/README.md).
- [User-facing manual documentation](../green/green/docs_content/manual.md).
- [Executable builder](../green/green/manual.py).
- [Scenario exercises](../green/green/manual_scenarios.py).
- [Validation exercises](../green/green/manual_validation.py).
- [Manual tests](../green/tests/test_manual.py).

Adopt the following features deliberately:

| Green feature | MCDA adaptation |
| --- | --- |
| A consistent worked example connects calculations | The office case supplies reproducible numbers; MCDA concepts and transferable workflows determine the structure and emphasis. |
| Study definition is constructed using the commands printed in the book | Create participants, alternatives, criteria, weights, thresholds, and performance through the published CLI listings. No unexplained project-directory snapshot as initialization. |
| Outputs come from actual execution | Generate scores, matrices, relations, ranks, and sensitivity displays from saved command results. |
| Synthetic data have explicit provenance | Use authored fictional office data and workshop judgments. No model calls are needed to produce the base book. |
| Exercises live in separate projects | Keep baseline, reference-set changes, weight revisions, threshold changes, and invalid-input examples isolated. |
| Validation is part of the teaching narrative | Challenge directions, scale ranges, aggregation, incomplete evidence, pairwise interpretation, and algorithm assumptions. |
| A readable transcript accompanies a complete machine log | Print substantive commands; retain `guide`/`next` calls, failures, envelopes, and exact paths in the audit log. |
| Packaged sources, fresh output directories, and source-only builds | Ship the book sources and fixtures with MCDA; build into a new directory without modifying the caller's project. |
| Numerical and graphical provenance | Record source hashes, input files, result IDs, renderer inputs, environment, and command outcomes. |

Adapt the statistical story to this subject. There is no estimated population preference or known universally correct office. The fixtures define an inspectable decision problem, not a ground-truth social welfare function. Do not add confidence intervals, synthetic respondent counts, or a market-demand interpretation merely because Green has them.

## 3. Editorial rules

### The repeating chapter pattern

Each substantive chapter should contain:

1. A general MCDA modeling question, followed by a concrete worked example.
2. The method and the assumptions needed to answer it.
3. A small numerical example worked by hand when appropriate.
4. The MCDA commands and the artifacts they create.
5. A figure or table generated from those artifacts.
6. An interpretation of the worked result and guidance for applying the concept to another decision.
7. A failure or counterexample. Place optional practice questions and their worked answers in Appendix E, grouped by chapter.

Use three short, consistent callouts: **Method**, **In this implementation**, and **Judgment required**. They separate established theory, software behavior, and the analyst's choices. They should clarify substantive issues rather than turn every page into a warning panel.

### Language and claim discipline

- Define MCDA as the field and `mcda` as the executable.
- Introduce weighted-sum scores as modeled values under stated scales and weights. Use “utility” only when the stronger interpretation is justified.
- Say that weighted sum gives comparable scalar scores, allowing ties. Do not copy the existing demo caption claiming it necessarily forces a strict total order.
- An outranking credibility value is not a probability that an office is best.
- A veto threshold is a pairwise opposition mechanism; an absolute feasibility constraint belongs in the decision brief and screening process.
- A same-rank group can contain incomparable alternatives or arise from the ranking approximation. Never translate it automatically into equal preference.
- A numerical aggregation rule does not demonstrate stakeholder consensus.
- Distinguish a measured or quoted performance, an authored teaching value, an elicited human judgment, and a model-generated judgment.
- Repeated copies of a factual value in three participant records remain one supplied fact, not three independent measurements.
- Every fixture table must visibly say that the case and judgments are fictional.
- No fabricated stakeholder quotations or claims that an actual workshop took place.
- Material theory claims need precise primary-source citations. Package behavior needs a source or artifact reference.

### Visual and reading design

Use Green's readable LaTeX book format: 11-point body text, generous margins, numbered chapters, linked contents, restrained color, `booktabs` tables, readable command listings, and vector mathematical plots. Add an index and a notation glossary. Provide a text-readable Markdown companion generated from the same chapter sources, with stable chapter IDs; a PDF alone is insufficient for reliable agent retrieval.

Aim for 12–16 substantive figures. Give each a question-led caption, units, provenance, and an explicit explanation of the encoding. Keep labels readable in grayscale and distinguish relations by text or line style as well as color. Avoid radar charts as the principal comparison and avoid bars whose lengths imply cardinal meaning for ordinal ranks.

## 4. The running office decision

### 4.1 Decision brief

A fictional organization must choose a new office for a three-year occupancy period. Three feasible offers are under consideration. The current office is a benchmark in the main case because renewal is unavailable. A separate exercise makes staying feasible and changes its type to candidate.

The brief must name the decision owner, horizon, workforce scenario, space requirements, budget-screening assumptions, and conditions held constant. Treat annual cost as a simplified comparable annual occupancy cost in constant dollars; document exclusions such as moving costs rather than silently implying a complete financial valuation. Treat commute time as one-way mean travel time for a fixed fictional workforce and attendance pattern, and discuss what that average conceals.

The main decision is a shortlist/recommendation under explicit judgments. No book chapter may invent a signed lease, actual participant consent, or an optimal decision independent of those judgments.

### 4.2 Baseline inputs

Adapt the existing [office demo](examples/office_lease_demo.py) and [test scenario](TEST_SCENARIO.md). Preserve their values for the baseline so the book strengthens an existing example. Do not invoke the current demo as the book builder: it deletes an existing output project and writes directly into repository documentation directories.

| Alternative ID | Label | Type | Annual cost, thousands USD | Commute, minutes | Space quality, 0–100 | Lease flexibility, 0–100 |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| `downtown_loft` | Downtown Loft | candidate | 620 | 28 | 92 | 55 |
| `midtown_suite` | Midtown Suite | candidate | 500 | 35 | 80 | 70 |
| `suburban_campus` | Suburban Campus | candidate | 390 | 52 | 72 | 88 |
| `current_office` | Current Office | reference | 540 | 38 | 68 | 45 |

Lower cost and commute are preferred; higher quality and flexibility are preferred. Supply operational definitions and anchored rubrics for the two 0–100 scores. Explain that arithmetic on these scores requires a defensible interpretation of intervals. A label such as “quality score” alone is insufficient.

Retain the three fictional perspectives: Alice Rivera (operations), Bob Chen (engineering), and Carol Singh (finance). All three receive the same baseline performance table and thresholds. Their weight judgments differ:

| Participant | Financial group | Commute | Space quality | Lease flexibility | Annual cost within financial |
| --- | ---: | ---: | ---: | ---: | ---: |
| Alice | 30 | 25 | 30 | 15 | 1 |
| Bob | 20 | 35 | 30 | 15 | 1 |
| Carol | 40 | 20 | 25 | 15 | 1 |

The single-child financial group preserves continuity with the existing example. Explain its unit local weight; add a separate two-child hierarchy exercise so the reader actually learns how path multiplication works. Do not inflate the baseline merely to demonstrate hierarchy.

| Criterion | Indifference `q` | Preference `p` | Veto `v` |
| --- | ---: | ---: | ---: |
| Annual cost, thousands USD | 25 | 75 | 175 |
| Commute, minutes | 3 | 8 | 20 |
| Space quality, score points | 5 | 15 | 35 |
| Lease flexibility, score points | 5 | 15 | disabled |

Use equal confidence of 1 for baseline performance records, making confidence-weighted aggregation transparent. Confidence is an aggregation input, not a statistical precision estimate. Use explicit `median` weight and threshold aggregation, `confidence-weighted-mean` performance aggregation, and `lambda = 0.75` for the outranking analysis.

The same numerical weights may be used for the initial method comparison as a controlled teaching assumption. Explain that transferring them between additive scoring and outranking does not establish that the two methods interpret weights identically. A later exercise elicits them separately.

### 4.3 Verified baseline anchors

The following values were reproduced through the current CLI in a temporary project while preparing this specification. They are reference checks for the initial edition, not a substitute for generating the book's tables at build time:

- Resolved leaf weights: cost `0.30`, commute `0.25`, quality `0.30`, flexibility `0.15`.
- Weighted-sum scores, including the reference in normalization: Downtown `0.584884`, Midtown `0.570814`, Suburban `0.500000`, Current `0.250181`.
- Weighted-sum candidate order: Downtown, Midtown, Suburban.
- At `lambda = 0.75`, all three candidates are pairwise incomparable and share the package's first candidate rank group.
- Midtown outranks Current with credibility `1.0`; Suburban outranks Current with credibility `0.75`. Downtown and Current are incomparable (`0.70` and `0.33` in the two directions).
- Downtown versus Suburban has credibility zero in both directions under the stated vetoes.
- The report handoff is ready when the complete baseline inputs and an explicitly selected primary analysis are present.

The editorial payoff is that Downtown's highest additive score and the absence of a decisive outranking winner answer different modeling questions. The book must explain this difference without choosing whichever method produces a convenient answer.

Predeclare the outranking run as the main case's primary analysis because the fictional brief gives severe disadvantages special importance. Present the earlier weighted-sum run as `alternative-method`. This is an authored decision-model choice, not evidence of real stakeholder agreement. Use explicit roles on every subsequent run.

## 5. Chapter plan

### Front matter — How to use this book (4 pages)

Explain the case, fictional-data status, reading routes, software edition, installation, offline build, and source-only mode. Introduce the three callouts. Give a one-page workflow and a map from chapter questions to project artifacts. An agent-facing reading route should identify the relevant chapter before each elicitation or interpretation task.

### Chapter 1 — Frame a decision and create a project (6 pages)

**Question:** What decision does the project represent, and what form of answer will be useful?

Teach decision ownership, feasible alternatives, objectives, constraints, the time horizon, and the distinction between choosing, ranking, and sorting. Explain the role of a reference alternative and why renewal is unavailable in the baseline. Compare “pick the highest score” with a decision brief that specifies acceptable tradeoffs and unresolved evidence.

Construct the project, alternatives, and participants with ordinary CLI commands. Produce the decision brief and an alternative-role table. Exercise: make staying feasible and explain the modeling change before running anything.

### Chapter 2 — Turn objectives into criteria (8 pages)

**Question:** What must we know about each alternative, and what does a better value mean?

Develop a criteria tree, units, direction, operational definitions, meaningful scale differences, overlap, and double counting. Discuss an omitted distributional concern: an average commute can hide a severely disadvantaged subgroup. Distinguish independent data collection from the preference assumptions needed for an additive representation; statistical correlation alone neither proves nor disproves additive separability.

Create criteria and the financial group. Supply rubrics with concrete score anchors and a data dictionary. Show the baseline performance table before normalization. Exercise: diagnose why adding both annual cost and rent, without redefining either, can count the same concern twice.

### Chapter 3 — Assemble and inspect the evidence (7 pages)

**Question:** Which cells are facts, estimates, or judgments, and which are missing?

Explain provenance, confidence metadata, shared facts, perspective-specific assessments, missingness, abstention, and the need to inspect coverage before calculating. Enter the performance table with `perf set`; show representative full commands and include the complete executable listing in an appendix. Preserve explanatory provenance alongside the fixtures.

Introduce the local-first project and `guide`/`next` loop. Explain that completing direct evidence entry is a legitimate offline teaching path even when an intermediate recommendation suggests building an assessment. Do not execute that suggestion automatically.

Produce a coverage table and a source/provenance map. Exercises distinguish missing, zero, and abstention, and challenge treating self-assessed confidence as inverse variance.

### Chapter 4 — Elicit and interpret weights (10 pages)

**Question:** How much should a difference on one criterion matter relative to another?

Teach additive value scales and swing-weight elicitation using explicitly stated worst-to-best ranges. Show why a generic question about “importance” is insufficient. Explain local sibling weights, normalization, and multiplication along a criteria-tree path. Distinguish the role of weights in additive value models from their role in concordance coalitions.

Work one participant's weights by hand, then resolve the baseline group weights. Explain the current package's aggregate-raw-weights-then-normalize order. All baseline participants allocate the same total within each sibling set; document why that matters.

Produce a criteria tree with local/global weights, a swing-elicitation worksheet, and a participant comparison. Exercises rescale one participant's raw allocations and compare aggregation orders, and add a two-child group without double counting.

### Chapter 5 — Weighted-sum analysis (9 pages)

**Question:** What recommendation follows if these scaled advantages can compensate for disadvantages?

Introduce the additive value model and conditions that must be defended before using it. Explain the package's observed-range min–max scaling, cost reversal, constant-criterion convention, and six-decimal numerical behavior. Separate substantive value modeling from the mechanical normalization used here. Explain that nonlinear value functions and fixed anchors are methodological possibilities but are not exposed as native weighted-sum options in this checkout.

Calculate Downtown's score by hand and reconcile it to the saved output. Run weighted sum explicitly as an alternative-method analysis. Show normalized performance, contribution bars, scores, and the small Downtown–Midtown margin.

Demonstrate that reference alternatives participate in normalization even though they cannot appear in the candidate recommendation. Exercise: rebuild without Current Office, recompute, and explain any changed scores or ranking from the changed anchors. Do not promise rank reversal unless the actual fixture produces it.

### Chapter 6 — Preference thresholds and vetoes (7 pages)

**Question:** Can an alternative perform well on several dimensions and still have a disadvantage that blocks a favorable comparison?

Introduce outranking as a different preference model. Explain indifference, preference, and veto thresholds in each criterion's original units. Use practical elicitation questions and distinguish thresholds for imperfect discrimination from statistical uncertainty intervals. Explain constant versus performance-dependent thresholds; this edition executes constants only.

Set `q`, `p`, and `v` using the CLI. Plot concordance and discordance as functions of an oriented disadvantage. Include threshold equality cases and disabled veto. Contrast a pairwise commute veto with an absolute commute eligibility rule.

### Chapter 7 — Concordance, discordance, and credibility (11 pages)

**Question:** What supports the assertion that alternative A is at least as good as alternative B?

Derive oriented differences, partial concordance, weighted concordance, discordance, and credibility using the baseline. Fully work at least one asymmetric pair, one full-veto pair, and one threshold-boundary example. Then calculate the complete credibility matrix through the CLI.

Introduce `lambda` and the four pairwise relation labels. Explain that increasing the cutoff need not change all relation categories monotonically: mutual support can become one-way support before disappearing. Do not call `lambda` a confidence level.

Produce a step-by-step pair table, credibility heatmap, categorical relation matrix, and graph with separate encodings for one-way support and mutual support. Exercise: explain why zero credibility in both directions can coexist with substantial advantages for each office on different criteria.

### Chapter 8 — From pairwise evidence to a ranking (8 pages)

**Question:** What should we conclude when the evidence does not yield a clean ordering?

Explain classical ELECTRE III exploitation/distillation at a useful conceptual level, supported by a precise scholarly source and a small published or independently checked example. Contrast that procedure with the actual graph-layer routine in this package. Put detailed classical pseudocode in an appendix; do not execute it as though it were MCDA's current implementation.

Trace the baseline relation matrix into its candidate rank group. Explain incomparability, mutual outranking, cycles, and how each differs from equality of weighted scores. Explicitly explain the current fallback that groups all remaining alternatives when no un-outranked node exists, and the identical `ascending`/`descending` arrays in the result schema.

Produce a theory/implementation comparison table and a tiny graph counterexample including a cycle with a downstream node. The latter exposes the breadth of the fallback; it must not be described as strongly connected component detection. Exercise: write a truthful one-paragraph recommendation from the three-way incomparable baseline.

### Chapter 9 — Aggregate and compare participant perspectives (8 pages)

**Question:** Is the group recommendation stable across the people whose judgments shaped it?

Distinguish aggregating performance estimates, aggregating preference parameters, and aggregating individual rankings. Show the supported aggregation choices and which ones the example actually uses. Discuss confidence and trait weighting as normative choices needing justification.

Run Alice-, Bob-, and Carol-specific analyses as robustness evidence. Explain that `--participant` overrides all three aggregation inputs; use the separate `--weights-from`, `--perf-from`, and `--thresholds-from` options when changing only one component. Compare separately elicited weight interpretations for the two methods.

Produce a stakeholder-by-method comparison retaining ties and incomparability. Demonstrate mixed veto/no-veto input and retain the package warning. Explain that sessions annotate work rather than automatically defining the analysis cohort or consensus.

### Chapter 10 — Sensitivity and robustness analysis (10 pages)

**Question:** Which assumptions or new facts could change our recommendation?

Run predeclared deterministic exercises covering weight changes, `lambda`, veto strength, performance revision, reference inclusion, and the possibility of staying. Explain one-at-a-time sensitivity, a small joint grid, and how to preserve a coherent weight total when varying one criterion. Distinguish a parameter revision from a factual correction and document both.

Keep raw performance and preference inputs fixed when comparing the methods unless the exercise explicitly changes them. Produce score-difference curves, relation-transition displays, and a scenario comparison table. State whether plotted relations count ordered directions or unordered pairs.

Use grids with exact included endpoints and stable scenario IDs. Treat switch points between grid values as brackets, not precisely estimated thresholds. No probability-of-being-best claim may be inferred from the fraction of arbitrary grid points in a rank group.

### Chapter 11 — Collect human and model-assisted assessments (7 pages)

**Question:** How could a real study obtain the inputs used in the teaching example?

Explain a human workshop and reviewed direct entry, then the actual EDSL assessment path. MCDA turns participants into Agents, alternatives into Scenarios, and selected leaf criteria into numerical questions. It currently elicits performance, not weights or thresholds. Explain how rubric context must reach the generated prompt and why a score range in the unit label is not automatically an enforced bound.

Show `assessment build --criteria`, review of generated questions and manifests, the external `ep run` handoff, and complete-by-default `assessment ingest`. Use only quality/flexibility for the assessment demonstration; factual cost and commute remain direct entries. The optional executable branch uses authored native EP Results, with no inference.

Include a valid import plus missing-cell, duplicate-cell, and wrong-provenance examples. Teach human-versus-model judgment provenance and the fact that job completion does not validate the rubric or make simulated views representative. Do not imply that the present package implements recruitment, Humanize publication, automatic weight elicitation, or automatic threshold elicitation.

### Chapter 12 — Interpret results and write a recommendation (8 pages)

**Question:** What can the organization decide now, and what still needs investigation?

Return to the original brief. Show a complete authored decision memorandum using `report guide` and `report template` artifacts, with generated numerical inserts. Identify the selected primary analysis and the role of each comparison. Explain the weighted-sum winner, the outranking ambiguity, the comparison to the unavailable status quo, and specific evidence or preference questions that could resolve the decision.

MCDA supplies the evidence and a report skeleton; the author writes the interpretation. Keep the book's compilation machinery separate from the application's report handoff. No runtime model synthesis is needed.

End with a reusable workflow for another decision and a short method-selection guide linking to Raiffa for staged uncertainty and Green for learning preferences from choice data. The memo may recommend a conditional shortlist or further investigation; it must not invent a decisive winner to provide a satisfying ending.

### Appendices (20–30 pages combined)

- **A. Mathematical notation and derivations:** additive representation, scaling, hierarchical weights, threshold boundary conventions, credibility, and a properly sourced outline of classical distillation.
- **B. Executed command transcript:** substantive setup and analysis commands, grouped by chapter/scenario; full machine logs remain separate.
- **C. Artifact and capability map:** input record → resolved parameter → result field → table/figure → claim; current versus proposed commands.
- **D. Reproduction and troubleshooting:** dependencies, source-only builds, fresh directories, expected failures, numerical tolerances, PDF build diagnostics, and version changes.
- **E. Exercises and worked answers:** fully checked numerical answers and open-ended facilitation guidance, with no claim that a normative exercise has one objectively correct preference.
- Bibliography and index.

## 6. Mathematical and implementation contract

The book must reconcile every formula in an executable derivation with the checked implementation. The following observations come from the current source, not the aspirational specifications.

### 6.1 Weighted sum

For criterion `j`, let `m_j` and `M_j` be its minimum and maximum over **all registered alternatives, including references**. The implementation uses:

```text
z_j(a) = (g_j(a) - m_j) / (M_j - m_j)    for a max criterion
z_j(a) = (M_j - g_j(a)) / (M_j - m_j)    for a min criterion
z_j(a) = 1                               when M_j = m_j
V(a)   = sum_j w_j z_j(a)
```

It rounds normalized performance, weighted contributions, and final scores to six decimal places. The book's derivation should show unrounded arithmetic and explain differences introduced by the published rounding sequence. Ties depend on the computed rounded scores. A constant criterion contributes equally to all alternatives; it does not discriminate, and deleting it changes the score scale if weights are renormalized.

**Sources:** [weighted_sum.py](mcda/core/weighted_sum.py), [ranking.py](mcda/core/ranking.py).

### 6.2 Weight resolution and aggregation

The CLI first aggregates raw entries for each criterion/group, then normalizes sibling values, then multiplies normalized weights along the path to each leaf. This is not generally equivalent to normalizing each participant's allocations first and then aggregating. Baseline equal-total allocations avoid a distracting units mismatch; a dedicated exercise must reveal the distinction.

Record the raw participant allocations and their sibling totals, the aggregation choice, and resolved global weights. A `--method swing` label records provenance; it does not perform or validate swing elicitation. A label such as `ahp` does not mean the package implements an AHP solver.

**Sources:** [analyze.py](mcda/commands/analyze.py), [aggregate.py](mcda/core/aggregate.py), [criteria.py](mcda/core/criteria.py), [weights.py](mcda/commands/weights.py).

### 6.3 Outranking calculation

Use the sign convention of [electre3.py](mcda/core/electre3.py): positive `delta_j(a,b)` means A is better than B. Partial concordance is one at `delta >= -q`, zero at `delta < -p`, and linearly interpolated between. The `p = q` case is a step without interpolation.

Global concordance is the weighted mean of partial concordances. Discordance is zero when veto is disabled or the disadvantage does not exceed `p`, rises linearly between `p` and `v`, and becomes one above `v`. Explain the `v = p` step convention, including its equality boundary.

Credibility multiplies global concordance by the implementation's discordance penalties. Reconcile the `C = 1` branch explicitly in the derivation. Credibility matrices are rounded to six decimals before the cutoff comparison; scenarios at a boundary must account for that behavior.

The CLI accepts `0.5 < lambda <= 1`. The relation labels mean:

| A→B reaches cutoff | B→A reaches cutoff | Package relation for A versus B |
| --- | --- | --- |
| yes | no | `outranks` |
| no | yes | `outranked-by` |
| yes | yes | `indifferent` |
| no | no | `incomparable` |

Label the third case as mutual outranking in the explanatory prose; avoid implying numerical or psychological identity.

### 6.4 Ranking approximation: mandatory disclosure

The current routine repeatedly selects alternatives not strictly outranked by another remaining alternative. If none exist, it assigns **all remaining alternatives** to one rank group. The returned `distillation.descending` and `distillation.ascending` both copy that same sequence.

Therefore, this edition must call the result **the package's simplified outranking ranking**, even though the command remains `--method electre-iii`. It must not claim that the package performs independent ascending and descending classical ELECTRE III distillations. The pairwise relation matrix remains essential evidence.

No book helper may silently replace this algorithm and still label its ranks as package output. A future full-distillation implementation needs its own specification, independent mathematical validation, versioned outputs, and revised book examples.

### 6.5 Other behavior the author must account for

| Observed behavior | Requirement for the book |
| --- | --- |
| `policy set/list` store policy declarations; current analysis does not route those declarations into alternative missing-data handling. The aggregate functions accept policy arguments but exclude absent/abstaining values without implementing all named policies. | Explain the effective calculation. Do not teach an imputation-policy command as though it changes current analysis. Show missing evidence through explicit coverage diagnostics and isolated exercises. |
| Performance coverage in the report guide is checked across the full participant × alternative × criterion grid. Analysis may resolve available cells even when that grid is incomplete. | Distinguish numerical resolvability from readiness to hand off a complete evidence record. |
| Some setters accept broader numeric inputs than the mathematical model permits. | Treat validation as something to test, not an undocumented guarantee. The book fixture validator must reject nonfinite values, invalid thresholds, and invalid weights before generating baseline commands; label this as a teaching-input check. |
| Saved analysis JSON does not currently include the requested `lambda` as an explicit result field. | The book manifest must preserve exact analysis argv and resolved settings, binding each saved result ID to its cutoff. A future metadata improvement is desirable but not assumed. |
| `analyze ranking` reads the latest result; report guidance uses the selected primary. | Bind all book outputs to explicit IDs and paths. Never source the main recommendation from whichever analysis happened to run last. |
| `--participant` changes weight, performance, and threshold resolution together. | Explain the distinction between a complete participant perspective and a weights-only sensitivity run. |
| Reference alternatives participate in calculations and are filtered out of candidate rankings afterward. | Demonstrate their effect on scaling and graph ranking separately from whether they may be recommended. |
| Assessment prompts use criterion name/unit and alternative description; the current builder does not automatically incorporate every authored rubric field. | Inspect the actual prompt. Include required rubric text in a supported prompt-visible field or document a separately scoped product improvement before claiming the rubric reached the model. |
| The top-level CLI has no `docs`, generic `sensitivity`, `decision record`, or report-compilation command. | Mark the manual command below as proposed. Use ordinary repeated analyses and author-owned outputs for the corresponding book tasks. |

## 7. Executable exercise suite

Every exercise has a stable ID, an explicit starting configuration, declared changes, exact commands, saved results, and a statement of the question it tests. Rebuild independent projects through CLI commands; do not edit `.mcda` internals to manufacture states. Retain separate deliberately malformed input artifacts for import-failure demonstrations.

| ID | Exercise | Required evidence |
| --- | --- | --- |
| `baseline` | Full office definition; both methods; explicit primary selection | All inputs, resolved parameters, contribution table, matrices, candidate/reference ranks, report handoff. |
| `reference_removed` | Rebuild the same three candidates without Current Office | Changed normalization endpoints, scores, ranks, and pairwise comparisons for retained alternatives. |
| `status_quo_available` | Keep the four alternatives; make Current Office a candidate | Candidate eligibility change separated from unchanged numerical inputs. |
| `weight_grid` | Vary cost weight from 0.10 to 0.60 in increments of 0.025; rescale other leaf weights proportionally | All grid values and outputs; Downtown–Midtown score gap; outranking relations/rank groups. Preserve a valid local hierarchy. |
| `lambda_grid` | Cutoffs 0.55 through 1.00 in increments of 0.05, including the baseline | Relation transition table and rank-group membership; numeric cutoff stored beside each result. |
| `commute_veto` | Compare commute veto 12, 20, 30, and disabled with `q=3`, `p=8` | Paired changes in discordance, credibility, and relations; other inputs fixed. |
| `joint_grid` | Cost weights 0.20/0.30/0.40 crossed with commute veto 12/20/30 | Nine named scenarios; joint effects without probability language. |
| `revised_quote` | Correct Downtown cost from 620 to 560 in a separate project | Original and revised records, resolved table, both analyses, and explanation of changed normalization. |
| `participants` | Alice, Bob, Carol perspectives and a weights-only comparison | Explicit aggregation settings, roles, individual outputs, preserved canonical primary. |
| `aggregation_scale` | Multiply all of one participant's sibling allocations by a common factor | Contrast preserved individual normalized preferences with possible changes to aggregate-raw-then-normalize output. |
| `hierarchy` | Small two-child financial group with newly defined nonoverlapping criteria | Hand calculation of local-to-global weights; own performance data and provenance. |
| `mixed_veto` | One participant disables veto and others retain it | Exact `mixed_veto` warning and resolved threshold; no invented unanimity. |
| `missing_evidence` | Omit one assessment, then make a distinct abstention variant | Effective contributors, coverage, analysis/report behavior, and interpretation. |
| `boundary_cases` | Small independent mathematical cases | Constant criterion; equal scores; `p=q`; `v=p`; no veto; cutoff equality; mutual support versus incomparability. |
| `ranking_cycle` | Small graph fixture with a cycle and downstream node | Illustration of current graph-layer fallback, explicitly a teaching helper calling the core routine rather than an office CLI scenario. |
| `edsl_roundtrip` | Optional extra: selected criteria → Jobs → authored native Results → ingest | Prompt/manifest inspection, exact coverage, saved EP files, factual inputs kept separate. |
| `edsl_rejections` | Optional extra: missing cell, duplicate, unknown identity | Nonzero failures, structured errors, and verification that rejected imports did not append performance records. |

Use deterministic inputs throughout. If a random teaching experiment is later added, specify its generator and seed and preserve the realized input. Do not search for and silently select examples that support a preferred substantive recommendation. Small counterexamples may be deliberately constructed to teach a property, with that construction disclosed.

The default book build must include the non-EDSL suite. The EDSL branch is optional for readers but mandatory for acceptance of the chapter's software walkthrough in a release. Keep it entirely offline using real EP serialization APIs and authored Results; never use a fake `.ep` extension over another file format.

## 8. Build and packaging specification

### 8.1 Proposed public interface

Add an authoring/documentation interface, modeled on Green:

```bash
mcda docs manual --output-dir build/mcda-manual --pdf
mcda docs manual --output-dir build/mcda-manual-data
mcda docs manual --output-dir build/mcda-manual-sources --sources-only
mcda docs manual --output-dir build/mcda-manual-edsl --pdf --with-edsl
```

**These commands are proposed, not available in the inspected checkout.** The manual builder compiles authored documentation; it does not synthesize or compile a user's decision report. The existing `report guide`/`report template` ownership contract remains in force.

Required semantics:

- Output directory must be new. Never delete, clear, or overwrite an existing project to build the book.
- Default mode executes the complete non-EDSL suite, exports editable sources and numerical artifacts, and generates Markdown companion text. TeX is needed only for `--pdf`.
- `--sources-only` exports authored sources, fixtures, and reading text without executing MCDA analyses. Generated-result references become explicit “not executed in this edition” placeholders, not stale values. `--sources-only --pdf` is allowed if TeX is installed and must display that status prominently.
- `--with-edsl` adds the local serialization/import exercises and requires a documented compatible EDSL installation. Reject its combination with `--sources-only` to keep intent unambiguous.
- All modes operate without credentials or network access once dependencies are installed. No survey publication, recruitment, or inference belongs in the build.
- Capture errors, stderr, timeouts, and subprocess exit codes. Expected teaching failures are declared in advance and rendered as lessons; unexpected failures fail the build.
- Keep a partial failed build and its manifest for diagnosis. Mark it failed and explain how to choose a fresh directory; do not silently resume it or publish an earlier PDF as current.
- Respect the package's JSON envelope. The final command returns artifact paths, build mode/status, versions, and warnings in one envelope.
- Aim for a core build under five minutes on a normal development laptop. Record actual timing; optimize setup execution if necessary without bypassing the public command semantics.

### 8.2 Suggested source layout

```text
mcda/
  commands/docs.py                 # proposed docs interface
  manual.py                        # export/build orchestration
  manual_examples.py               # baseline and scenario construction
  manual_checks.py                 # teaching-input and artifact consistency checks
  manual_visuals.py                # figures from recorded outputs
  manual_edsl.py                   # optional local EP roundtrip/rejection exercises
  manual_content/
    README.md
    manual.tex
    01-decision.tex ... 12-recommendation.tex
    appendices/
    references.bib
    fixtures/
      office-case.json
      provenance.json
      rubrics.md
      scenario-definitions.json
      edsl-authored-answers.json
    assets/                       # original static artwork only if useful
tests/
  test_manual_build.py
  test_manual_examples.py
  test_manual_edsl.py
docs/
  manual.md                       # user-facing build and reading instructions
```

Names may be adjusted to fit repository conventions, but sources and fixture resources must be included in wheels and source distributions. Use package-resource APIs; installed builds must not require a sibling Green checkout or repository-only `examples/` files.

### 8.3 Executable listings

The chapter's substantive setup listings are the authoritative commands. Give executable blocks stable IDs and distinguish them from illustrative shell snippets, external-execution instructions, and Python teaching helpers. Tokenize commands with no shell execution; do not execute arbitrary LaTeX content or follow printed `ep run` commands during a build.

Use one complete command per source line, with visual wrapping in LaTeX. Bind path and result-ID placeholders through explicit substitutions recorded in `commands.json`. Show all baseline entities and input values to the reader, either in the chapter or the executed appendix. A fixture file may validate the printed setup, but must not silently initialize the project in its place.

An efficient in-process CLI runner is acceptable if it exercises the same command implementation and records argv, envelopes, exit status, and working directory. Include an installed-package subprocess smoke test to catch dependence on the author's checkout. Scenario helpers may generate repeated CLI calls, provided their complete parameter grids and realized commands are recorded and explained.

Record `mcda guide` at the start and `mcda next` after material stages. Keep these agent-control checks in the machine log and out of the main printed transcript unless they teach a workflow issue. Intermediate next-action recommendations are guidance, not permission for external execution. The declared offline fixture route is explicit.

### 8.4 Output artifact contract

```text
mcda-manual/
  manual.pdf                       # only when requested and successful
  manual.md                        # readable companion derived from chapter sources
  manual.tex and chapter sources
  references.bib
  README.md
  build-manifest.json
  commands.json
  commands.txt
  results.json
  input-provenance.json
  checks.json
  generated/
    tables/*.tex
    figures/*.pdf
    figure-data/*.json
    visualizations.json
    recommendation-values.tex
  study/.mcda/
  scenarios/<scenario-id>/.mcda/
  scenarios/<scenario-id>/commands.json
  scenarios/<scenario-id>/results.json
  scenarios/index.json
  teaching-checks/                  # explicit hand-calculation/graph helpers
  edsl/                            # only with --with-edsl
    study/.mcda/
    jobs.ep
    authored-results.ep
    invalid-inputs/
    coverage.json
    commands.json
  writeup/report.md                # authored teaching memo with generated values
  build-logs/
```

The exact placement of `.ep` files may follow paths returned by MCDA; the manifest must resolve their actual locations rather than assume these display paths. Source-only exports omit study directories, run logs, numerical checks, generated values, and EP artifacts that were not created. Their manifest lists those omissions explicitly.

Each executed command log entry includes block/scenario ID, argv, cwd, timestamps or duration, exit code, stdout/stderr, parsed envelope when present, expected-failure status, and produced artifact paths. Record the resolved project path and bind every result to the inputs active at that invocation; a final-state hash alone is insufficient for earlier results after revisions.

The build manifest records book edition, package and Python versions, source revision when available, relevant source hashes, dependency versions, TeX/tool versions when used, modes, fixtures, scenarios, build status, and file hashes. Exclude the manifest's own hash from its artifact inventory to avoid a circular definition. Source hashes must still work for an installed wheel without Git metadata.

`results.json` is a versioned index of actual baseline and scenario outputs. It includes analysis IDs, roles, requested aggregation/cutoff settings, canonical selection, artifact paths, and stable keys used by prose macros. `visualizations.json` binds each figure to its plotted data, result IDs, renderer version/hash, labels, and units.

### 8.5 Rendering

Use a standard LaTeX toolchain compatible with Green: `pdflatex`, Latin Modern, `amsmath`, `booktabs`, `longtable`, `listings`, `hyperref`, `xurl`, and PGFPlots or vector figures generated by Matplotlib. Bibliography/index tools are authoring dependencies. Disable TeX shell escape. Use an isolated writable Matplotlib cache within the build area.

Support HTML/Markdown-friendly equations in the companion text. A small controlled conversion or Pandoc step may generate it from the same sources; document the dependency and test handling of custom macros, listings, citations, and generated tables. Do not maintain an independently edited second book.

For every generated figure, archive numeric coordinates or matrices in JSON/CSV. Escape user/fixture text for LaTeX. Present long commands without clipping. Fail PDF publication on unresolved citations/references or missing figures; review overfull boxes and inspect representative pages visually.

## 9. Required tables, figures, and worksheets

| Deliverable | Source and purpose |
| --- | --- |
| Decision brief and alternative-role table | Authored case, checked against registered alternatives. |
| Criterion dictionary and rubric anchors | Authored definitions with IDs matching the project. |
| Performance/provenance table | CLI input records and fixture provenance; show original units. |
| Criteria tree and local/global weight diagram | Recorded hierarchy and actual resolved weights. |
| Swing-elicitation worksheet | Explicit ranges and a fictional worked elicitation. |
| Weighted contribution chart | Actual `weighted_contributions`, with reference clearly identified. |
| Reference-inclusion comparison | Baseline and rebuilt three-candidate results, including changed anchors. |
| Threshold response curves | Named teaching helper using documented formulas, checked at boundaries. |
| Hand-worked ordered pair | Independent calculation reconciled against CLI concordance/credibility. |
| Credibility matrix | Saved result; diagonal shown as not applicable. |
| Pairwise relation matrix and graph | Saved relations; all four labels explained. |
| Rank-group and cycle illustration | Package output and an explicitly separate graph helper. |
| Stakeholder comparison | Actual participant and component-specific sensitivity analyses. |
| Weight/cutoff/veto sensitivity displays | Complete saved grids, with deterministic scenario interpretation. |
| Evidence coverage and rejected-import table | Actual diagnostics/failures; optional EP chapter clearly marked when not executed. |
| Final decision memorandum | Authored prose, generated values, exact canonical analysis and comparison references. |

The first chapter should show the completed decision memo in miniature or excerpt so readers know what the workflow will produce. Avoid a large gallery of figures with no connection to a decision question.

## 10. Scholarly sources and citation work

The book's prose and examples must be original. Cite established theory and describe the package's simplifications directly. Do not make the current code the authority for what ELECTRE III means in the literature.

Start with these verified source locations:

1. **Keeney and Raiffa, *Decisions with Multiple Objectives: Preferences and Value Trade-Offs*.** Use for objectives, additive value modeling, elicitation, and the distinction between certainty and uncertainty. The publisher's [chapter on tradeoffs under certainty](https://www.cambridge.org/core/books/abs/decisions-with-multiple-objectives/tradeoffs-under-certainty/63531BB0093A8674D12FE2A6F9FF88B4) identifies the 1993 Cambridge edition and chapter DOI. The publisher summary was inspected for this spec; obtain the relevant full sections before making theorem-level claims.
2. **Department for Communities and Local Government, *Multi-criteria analysis: a manual* (2009).** Use as a practical companion for structuring, performance tables, elicitation, and sensitivity. The [official publication page](https://www.gov.uk/government/publications/multi-criteria-analysis-manual-for-making-government-policy) provides the manual and publication history. Verify chapter/page references during authoring.
3. **Figueira, Mousseau, and Roy, “ELECTRE Methods” (2005).** Use for preference modeling, the family of methods, and the distinction between constructing and exploiting outranking relations. An [author-hosted chapter](https://www.lamsade.dauphine.fr/mcda/biblio/PDF/JFVMBR2005.pdf) and [publisher volume](https://link.springer.com/book/10.1007/b100605) are available. Verify exact pagination and the distillation procedure from full text; catalog pagination is not sufficiently consistent to copy unchecked.
4. **Figueira and colleagues, “An Overview of ELECTRE Methods and their Recent Extensions,” *Journal of Multi-Criteria Decision Analysis*, 20, 61–85 (2013).** The [publisher record and abstract](https://onlinelibrary.wiley.com/doi/10.1002/mcda.1482) identify the article and its account of concordance, nondiscordance, thresholds, and limited compensation. Use the full text for detailed claims; the abstract alone does not validate an algorithm.

This is the initial bibliography, not a claim that full-text scholarly verification has already been completed. During authoring, add original references needed for specific claims, validate editions/DOIs/page numbers, and maintain a chapter-to-source map. Distinguish Roy's established method from the package's particular constant-threshold, rounding, cutoff, aggregation, and ranking choices. Do not reproduce copyrighted figures or extended passages; redraw original examples from the book's own data.

## 11. Acceptance criteria

### 11.1 Editorial and mathematical acceptance

- The book is complete prose about MCDA concepts, methods, and software workflows. The sustained office case supplies worked examples; the title, opening, chapter structure, and application guidance center on MCDA.
- Every chapter delivers its modeling question, mathematical reasoning, outputs, and interpretation; optional practice questions and worked answers are collected in Appendix E.
- The main weighted-sum and outranking examples include hand calculations reconciled with saved CLI output.
- Weights are explained with ranges and method-specific meaning; arbitrary importance ratings are not passed off as validated swing weights.
- The distinction between classical ELECTRE III and current package ranking is prominent in the introduction, ranking chapter, output captions, and final memo where relevant.
- Equal scores, mutual outranking, incomparability, same-rank grouping, and cycle fallback remain distinct throughout.
- No generated statistic is presented as empirical office-market evidence or a population preference estimate.
- The final memo interprets the actual primary and comparison results and names the remaining decision questions.
- A method review checks theory claims against primary sources; a software review checks the edition against the recorded implementation. These are review requirements, not an instruction to delegate to autonomous agents.

### 11.2 Numerical and behavioral checks

Use meaningful independent checks, not tests that merely repeat the implementation:

- Hand-derived small examples verify normalization, contribution sums, hierarchical weights, one asymmetric concordance pair, full veto, and equality boundaries.
- Baseline outputs match section 4.3 within declared tolerances. Compare continuous values with tolerances and relation/rank-group memberships exactly where away from boundaries. A software revision that changes them triggers an investigated edition update.
- A positive affine unit conversion with consistently converted thresholds preserves ELECTRE pairwise results away from rounding boundaries; weighted normalization preserves its scores under positive affine conversion of a criterion.
- Repeated deterministic builds produce the same meaningful numerical outputs after excluding documented nondeterministic fields such as timestamps, IDs, paths, and PDF metadata.
- The scalar weighted-score decomposition reconstructs displayed totals with the known rounding sequence.
- Reference-set and candidate-tag exercises isolate numerical participation from recommendation eligibility.
- Raw allocation rescaling and component-specific participant exercises expose their actual aggregation semantics.
- Every grid result is linked to its exact settings; no sensitivity chart can be regenerated from an unlabeled “latest” result.
- Later robustness runs do not replace the baseline's canonical primary analysis.
- A cycle example demonstrates the current fallback, with an explicit expected grouping; it must not falsely certify classical distillation.
- Optional EP roundtrip uses native loadable artifacts and verifies 3 participants × 4 alternatives × 2 selected criteria = 24 expected answers. Invalid imports leave the previous performance state unchanged under complete-by-default ingestion.
- Fixture validation prevents invalid numeric teaching inputs. Its protections must not be attributed to the production CLI unless production tests establish them.

### 11.3 Build and artifact checks

- Build into a new temporary directory and verify the caller's existing project is unchanged.
- Reject an existing output directory without changing its contents.
- Execute listings through the real CLI implementation and parse actual envelopes.
- Build with network access disabled and no credentials; the core path needs no EDSL import.
- Test source-only mode without TeX or EDSL and confirm numerical results are marked absent.
- Build from an installed wheel outside the repository to verify packaged resources and path independence.
- Test text-to-LaTeX escaping with special characters and verify artifact references/links.
- Validate generated figure data, result bindings, file hashes, expected scenario coverage, and manuscript numerical inserts.
- Compile the PDF and inspect the title/contents, a dense table, the longest listing, equations, matrices, sensitivity figures, bibliography, and final memo at normal reading size.
- Verify the Markdown companion retains the method distinctions, numerical tables or linked equivalents, code blocks, and usable chapter navigation.
- Run the existing required `pytest -q` and `git diff --check`, plus focused manual tests. EDSL-specific skips must be resolved in the release environment before claiming the optional walkthrough is verified.

### 11.4 Definition of done

A first working edition is complete when the source book, reproducible builder, offline fixture suite, generated PDF, Markdown companion, bibliography, exercises/answers, artifact manifests, and build instructions all meet these criteria. It must run from an installed package and explain the software that actually exists. A polished PDF with copied or stale numbers does not satisfy this specification.

## 12. Implementation sequence and scope boundaries

1. **Confirm the edition contract.** Recheck CLI/source behavior against section 6; verify the scholarly algorithm references; settle the glossary and method-label wording. Record any implementation changes since the inspected revision.
2. **Build the smallest executable book slice.** Implement packaging, fresh-directory export, setup listings, baseline CLI execution, generated score/matrix tables, provenance, and source-only mode. Complete Chapters 1–5 enough to prove the workflow.
3. **Complete the outranking treatment.** Write Chapters 6–8, independent hand checks, boundary cases, and the ranking approximation comparison. Make these correct before polishing graphics.
4. **Add disagreement and robustness.** Implement the full deterministic scenario suite, bind every result to its settings, and complete Chapters 9–10.
5. **Complete the evidence handoff.** Implement the optional offline EP examples, write Chapters 11–12, and supply the authored decision memo and full exercises.
6. **Finish publication quality.** Complete references/index, Markdown conversion, installed-wheel reproduction, PDF review, and the release acceptance checks.

The book should be able to ship while accurately describing the current ranking approximation. Do not quietly expand this work into a new MCDA engine. Potential software improvements discovered during authoring—full classical distillation, enforced policy semantics, broader numeric validation, richer rubric propagation, or explicit cutoff metadata in saved results—should be separately specified, tested, and versioned if undertaken.

The following decisions are settled for this spec: office lease as the central case; existing baseline inputs; both analysis methods; outranking as the declared primary; transparent treatment of the current approximation; fictional offline examples; optional native EDSL branch; Green-style executable sources; a full book with a readable agent companion; no automatic report synthesis or external inference.
