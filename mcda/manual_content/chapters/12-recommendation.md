# Interpret results and write a recommendation {#recommendation}

What can the organization decide now, and what still needs investigation? The analysis has produced more than a score. It has a decision brief, a criteria dictionary, an evidence record, preference parameters, a selected primary analysis, and labeled robustness comparisons. The final narrative should connect those pieces to an action the decision owner can understand.

The first task is to retrieve the canonical evidence. In the baseline study, the selected primary is `{{value:primary}}`, the outranking run indexed as `baseline.outranking`. The weighted-sum comparison is `{{value:weighted-id}}`. Do not infer priority from a result timestamp. The last run in a scenario grid answers a different question from the predeclared main case.

```sh
mcda report guide
mcda report template
```

The guide identifies readiness, coverage, evidence paths, candidates and references, primary selection, and interpretation rules. The template supplies a non-narrative skeleton. The author owns the final reasoning. The book builder inserts verified values into an authored teaching memorandum; it does not ask MCDA to synthesize a recommendation or compile a user's report.

## An authored decision memorandum

The following worked memorandum demonstrates how to connect model assumptions, computed results, and unresolved questions in a report. The build also exports its complete text to `writeup/report.md`, alongside the report guide and template artifacts.

### Executive recommendation

Retain Downtown Loft, Midtown Suite, and Suburban Campus as an unresolved shortlist under the declared primary outranking model at cutoff 0.75. The three candidates are pairwise incomparable under the baseline judgments. Investigate travel burdens, validate the quality rubric, and examine the usable lease rights before making the final tradeoff.

This recommendation concerns a fictional three-year relocation. It records an analytical conclusion, not a signed lease, participant consent, or an authorization to commit funds. The executive director remains the decision owner. Current Office is an unavailable benchmark because renewal is not offered.

### Evidence and scope

All case values and perspectives are authored teaching inputs. Annual cost is a simplified recurring occupancy bundle in constant dollars. Moving expenses, unusual fit-out costs, financing, taxes, and residual values are excluded. Commute is a mean one-way value for a fixed workforce and attendance pattern. The quality and flexibility scales require an interval interpretation under the stated rubrics.

Repeated values across three participant records are common supplied inputs, not three independent observations. The baseline performance grid is complete, and its report handoff is ready. Readiness means the expected evidence and canonical analysis are available for an author; it does not validate the realism of the fictional assumptions.

### The primary result

The canonical analysis uses median raw weights, median thresholds, confidence-weighted-mean performance, and cutoff 0.75. It reports the package's simplified outranking ranking, not classical ELECTRE III distillation. All three candidates share the first candidate group because no candidate pair reaches the cutoff in either direction. Their grouping must not be translated into equal preference.

Midtown outranks Current with credibility 1.00, and Suburban outranks Current at 0.75. Downtown and Current are incomparable given credibilities 0.70 and 0.33. These comparisons describe modeled improvements and losses relative to a known benchmark. Renewal's unavailability already makes relocation necessary.

### The additive comparison

Under linear observed-range scaling and compensating tradeoffs, Downtown has the highest value, {{value:downtown}}, followed by Midtown at {{value:midtown}} and Suburban at {{value:suburban}}. The Downtown–Midtown gap is {{value:gap}}. Current's benchmark value is {{value:current}}.

This comparison provides a conditional reason to favor Downtown if the decision owner endorses the stated value scales, swing interpretations, and compensation. It does not negate the primary model's ambiguity. The methods answer different modeling questions with the same initial numbers: weighted sum permits compensation through contributions, while outranking examines coalition support and opposition.

### Robustness and unresolved questions

The archived worked examples vary cost weight, cutoff, commute veto, combinations of weight and veto, participant perspective, reference participation, and a common quote correction. They retain exact settings and analysis IDs. Their deterministic grids are not probability distributions. Later robustness results do not replace the selected baseline primary.

The practical next questions are specific. Does the average commute conceal an unacceptable burden on a subgroup? Do the quality and flexibility rubrics represent meaningful interval differences? Do excluded financial components change the comparison? Does the decision owner endorse the additive tradeoffs, or should a severe pairwise disadvantage continue to block support even when other criteria favor an offer?

If facts change, append corrected evidence and explain the revision. If preferences change, preserve the earlier inputs and explain the new judgment. If the shortlist remains unresolved after those reviews, the owner can example an explicit managerial judgment among the candidates. The analysis has exposed the tradeoff; it has not established an office that is optimal independently of those judgments.

## Make the handoff reviewable

A reviewer should be able to move from a sentence to the corresponding result without reconstructing the author's memory. Put the primary ID and method settings near the main conclusion. Identify the role of each comparison. Link tables and figures to their archived coordinates and analysis keys. Keep important missing evidence and warnings in the narrative rather than relegating them to inaccessible logs.

The book's `results.json` contains the actual analysis artifacts and stable keys. `commands.json` records resolved argv, envelopes, working directory, execution outcome, and input-state bindings. `generated/visualizations.json` connects figures with their data files, result IDs, units, captions, and renderer hash. `build-manifest.json` inventories source and artifact hashes. These records let a reviewer distinguish a regenerated conclusion from a pasted stale table.

It is also useful to distinguish numerical and editorial review. Numerical checks verify arithmetic, invariance properties, coverage, and artifact bindings. Editorial review asks whether the narrative accurately interprets those outputs, distinguishes theory from implementation, and avoids unsupported social or empirical claims. Passing a test suite cannot replace reading the recommendation as a decision owner would.

## Adapt the workflow to another decision

Start with a new brief and feasible set. Define criteria and units before collecting scores. Separate shared evidence from perspective-specific judgment. Elicit weights with their ranges visible and thresholds with their opposition meaning explicit. Predeclare the primary model and preserve alternatives as comparisons. Inspect missingness before analysis and interrogate robustness after it. Finally write the recommendation in terms of the choices and unresolved questions in the brief.

The field offers other tools when the decision changes. AHP uses pairwise comparison structures; PROMETHEE offers other outranking constructions; ELECTRE variants serve different choosing, ranking, and sorting tasks. Portfolio decisions involve interactions and joint resource limits among selected actions. Stochastic acceptability and utility analysis under risk require an explicit treatment of uncertainty that this deterministic office case does not supply. These are orientation points, not hidden command capabilities.

For staged decisions under uncertainty, the companion [Raiffa project](https://github.com/expectedparrot/raiffa) works with decision trees, chance outcomes, and value-of-information questions. For learning preferences from choice observations, the companion [Green project](https://github.com/expectedparrot/green) develops a different empirical workflow. Consult each project's current guide before constructing a study. Choice-data inference and authored MCDA judgments have different evidence contracts. A synthetic fixture can teach mechanics without estimating a population preference.
