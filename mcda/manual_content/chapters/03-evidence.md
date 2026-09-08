# Assemble and inspect the evidence {#evidence}

Which cells are facts, estimates, or judgments, and which are missing? A performance table hides these distinctions unless we preserve how its entries were obtained. The same number can play very different evidentiary roles: a value transcribed from a verified quote, an analyst's estimate, an individual's judgment, or a model-generated answer. A calculation may accept all four while a recommendation needs to explain them separately.

All baseline entries in this book are authored fictional values. Cost and commute play the role of shared factual inputs within the case. Quality and flexibility play the role of reviewed interval-score judgments. The distinction concerns how the corresponding inputs would be obtained in a real study; it does not transform fictional cost into observed market evidence.

## The unit of evidence

There are three participants, four alternatives, and four leaf criteria. The complete participant-by-alternative-by-criterion grid therefore contains 48 performance records. But there are only 16 distinct supplied performance values, because each participant receives the same table. Writing a quote into Alice's, Bob's, and Carol's records creates three entries in the software grid. It does not create three independent measurements of that quote.

This distinction prevents an easy inference error. Agreement among three copied records provides no additional empirical support. The records are useful for a perspective-specific analysis because every perspective needs a complete input table. Their provenance should still identify the common source.

The book's commands use `--source fictional-authored`, confidence one, and a comment explaining that the value is shared. The adjacent `input-provenance.json` describes the role of each input family. Comments and provenance are part of the evidence record even when the analysis routine only consumes numeric values.

```sh
mcda perf set alice downtown_loft annual_cost 620 --confidence 1 --source fictional-authored --comment 'One shared teaching value, not an independent measurement.'
mcda perf show
mcda next
```

The complete 48-line performance block is printed in Appendix B and executed during the build. Printing every line there keeps all input values reviewable without interrupting this chapter's argument.

## Aggregation is an explicit operation

The baseline requests `confidence-weighted-mean` for performance. For one alternative and criterion, if participant values are $x_i$ and their confidence coefficients are $r_i$, the operation is

$$
\bar{x}=\frac{\sum_i r_i x_i}{\sum_i r_i}.
$$

The sum sign adds over available, nonabstaining entries. With three copies of 620 and coefficients all equal to one, the result is $(620+620+620)/3=620$. The calculation explains why the resolved table matches the supplied table. It adds no independent evidence about cost.

Confidence coefficients here determine aggregation influence. They are not automatically inverse variances, reliability probabilities, or measures of sampling precision. If two assessors supply different confidence numbers, their relative influence changes. A facilitator needs a reason for using those coefficients and a way to examine the consequences. Calling a coefficient confidence does not supply that justification.

**In this implementation.** Available entries are filtered before aggregation. A missing entry and an abstention do not contribute a numeric value. The current policy declarations do not implement all the alternative missing-data behaviors their names may suggest. This edition describes the effective calculation rather than presenting a policy label as an imputation procedure.

## Missing is not zero

A zero quality score says that the office sits at the specified bottom anchor. An absent quality record says that a particular input has not been supplied. An abstention says that a participant deliberately declines to provide that assessment, ideally with a reason. Substituting zero for absence asserts poor performance where we have missing evidence. Substituting a group mean asserts an imputation rule that also needs justification.

The book executes two isolated worked examples. `missing_evidence` omits Alice's Downtown quality record. `abstention` leaves that cell without a numerical value and records a deliberate abstention. Bob and Carol still supply the same value, so the analysis can resolve the aggregate. The report guide examines the full expected grid and can still flag an incomplete handoff.

{{table:coverage}}

Read the blocker codes alongside the numerical output. A resolvable table is not necessarily a complete evidence record. This is a useful distinction for a research agent: it can identify what remains missing without pretending the arithmetic is impossible or the evidence complete.

If every participant lacks a required cell, no available value can be resolved under the baseline aggregation. That is a different failure from one missing contribution. The proper next task is to obtain or deliberately model the missing evidence, not to search for an analysis option that hides the absence.

## Revisions and provenance

Suppose a fictional landlord corrects Downtown's annual quote from 620 to 560. That is a performance revision, not a change in willingness to pay. The `revised_quote` project records the original analysis, appends corrected performance observations for all three perspectives, and runs both methods again. The original records and result IDs remain available. The build captures the exact input files active at each analysis in content-addressed snapshots.

This matters because some entities can be rewritten while observations are appended. A hash of the final project alone cannot explain an earlier result after the alternatives or criteria have changed. Each analysis's command entry therefore binds an input-state map to preserved file contents. The result index links that command to the saved analysis artifact. You can inspect the historical calculation without guessing which settings were active.

The correction example changes all three cost records because the quote is a common supplied fact. Revising only Alice's copy would instead create disagreement in the aggregate and produce a blended value. That would be a different scenario, even though the same command family is used.

## A practical inspection sequence

First compare the registered alternatives and leaves with the data dictionary. Then count the expected cells and inspect missingness. Next review units, ranges, directions, and provenance. Finally examine resolved values under the requested aggregation. This sequence makes it easier to distinguish a data-entry error from a surprising but valid consequence of a modeling choice.

The state-aware `guide` and `next` calls are recorded after material stages. Their suggestions support progress through the workflow. The offline teaching route deliberately supplies direct entries, and the builder never runs an `ep run` suggestion. When you later use model-assisted assessments, Chapter 11 requires inspection of the manifest and complete coverage before ingesting and advancing.
