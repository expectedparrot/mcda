# Aggregate and compare participant perspectives {#perspectives}

Is the group conclusion stable across the people whose judgments shaped it? A pooled parameter vector can be useful, but it compresses differences. Before treating it as a collective view, ask what was combined, how, and whether a participant would recognize the resulting tradeoffs.

Three operations are easily confused: aggregating performance estimates, aggregating preference parameters, and aggregating individual rankings. The current analysis combines inputs and then calculates a result. It does not conduct a vote over rankings. Nor does it demonstrate that the pooled result is acceptable to every participant.

## Separate facts from preferences

The baseline deliberately gives Alice, Bob, and Carol the same performance table and thresholds. Their weights differ. Consequently, differences among their individual baseline results arise from weight resolution, with those other components held fixed by the fixture. That simplicity lets us interpret the comparison without guessing whether a disagreement came from a quote, a rubric score, or an importance judgment.

In a real study, all three input families might differ. Bob could judge a space differently because of engineering work needs, use a stricter commute veto, and assign more weight to travel. A complete Bob-specific run would combine those differences. It would answer what the model produces from his full set of entries, but it would not isolate the consequence of his weights alone.

**In this implementation.** `--participant bob` sets all three resolution strategies to `facilitator:bob`: weights, performance, and thresholds. Use the component-specific options when isolating one source of difference.

```sh
mcda analyze run --method electre-iii --participant bob --role robustness --lambda 0.75
mcda analyze run --method electre-iii --weights-from facilitator:bob --perf-from confidence-weighted-mean --thresholds-from median --role robustness --lambda 0.75
```

The first is a full perspective. The second changes only weights from the pooled baseline conventions. The book also executes performance-only and thresholds-only comparisons for each participant. Because baseline performances and thresholds are shared, some results coincide. Coincidence is itself interpretable evidence about this fixture; it is not a reason to omit the distinction in a general workflow.

## Read the individual results

{{table:participants}}

{{figure:participants}}

The additive comparison shows that the perspective matters. Bob's stronger emphasis on commute favors Downtown more than Carol's cost-focused allocation does. Carol's authored tradeoffs favor a different cost-quality-commute bundle. Read the exact values from the generated table rather than interpreting the pooled median as a consensus ranking.

The outranking first groups also need their relation matrices. A group with several offices does not mean that a participant regards those offices as equal. Chapter 8's distinctions continue to apply when the inputs belong to a single person. A perspective-specific model is still a model, not a direct report of every preference that person holds.

The participants project predeclares its pooled outranking run as primary before running robustness analyses. The book checks that the subsequent canonical IDs still refer to that run. In the baseline study, the selected primary is separately retained. A result being created later does not make it more authoritative.

## Supported aggregation choices

The available value strategies include arithmetic mean, median, geometric mean, confidence-weighted mean, a named facilitator's entries, and weighting by a numeric participant trait. Each has conditions and consequences. Geometric mean requires positive values. Confidence or trait weighting requires a positive total among usable coefficients. A facilitator selection requires the named person's requested entry to exist and not be an abstention.

The baseline uses median raw weights and median threshold components, then the documented weight normalization and path multiplication. Performance uses confidence-weighted mean with equal coefficients. Naming these settings in the report permits someone else to reconstruct the calculation. Writing merely that inputs were aggregated would hide decisions that can affect the result.

Trait weighting deserves particular care. Suppose an analyst uses years of experience as influence. That is not an automatic statistical correction for expertise. It is a decision about whose entries should count more, and its substantive justification needs discussion. The software accepts numeric traits; it cannot establish that a particular trait measures decision-relevant authority or knowledge.

## Median aggregation can combine judgments no one supplied

A componentwise median can take cost importance from one person, quality importance from another, and commute importance from a third. After renormalization, the vector may differ from every individual vector. This is not necessarily undesirable, but it is not evidence that there exists a participant who endorsed that exact combination.

Chapter 4's `aggregation_scale` example shows another consequence. Bob's raw allocation rescaling preserves his personal ratios but changes pooled raw medians. The scenario keeps this change explicit and saves both methods before and after it. An agent should report the allocation-unit issue rather than attributing the change to a sudden shift in Bob's priorities.

A useful facilitation response is to put the resolved vector back in front of participants with concrete swing or coalition interpretations. They can then discuss whether to adopt it, retain multiple perspectives, or request further elicitation. The calculation can inform that conversation; it cannot replace the act of adoption.

## Mixed veto is disagreement, not unanimity

The `mixed_veto` example disables Alice's commute veto while Bob and Carol retain 20. Under the current threshold aggregation, missing veto components are excluded from the numeric veto aggregation. The remaining two values resolve to 20, and the package emits the warning code `mixed_veto` with the message that some participants disabled veto while others set it.

That warning is preserved in the command envelope and result artifact. The resolved veto does not mean that everyone agreed to it, that a majority-vote mechanism was applied, or that disabled veto was treated as infinity in a numeric median. It describes this implementation's component filtering and aggregation.

**Judgment required.** Decide whether the aggregation rule appropriately represents disagreement about veto use. An alternative would be to retain separate perspective analyses or facilitate an explicit common judgment. Merely suppressing the warning would remove useful evidence.

## Sessions do not define consensus

Sessions annotate records with a round of work. They can help identify when inputs were collected or revised. They do not automatically recruit people, constrain the analysis to a session cohort, or establish agreement among the named participants. The analysis resolves registered participant entries under its selected strategies.

This distinction matters when an organization adds a new reviewer after the first workshop. A session label is not a guarantee that later analyses exclude that reviewer. Inspect the registered participants, current records, and chosen resolution settings. If the desired cohort differs, define and verify the corresponding workflow instead of relying on an administrative annotation.

## Interpreting disagreement constructively

Disagreement can arise from different observations, different rubric interpretations, different priorities, or different tolerances for severe losses. Each suggests a different next task. A disputed cost quote invites evidence review. A disputed flexibility score invites rubric and contract review. A disputed cost weight invites a preference conversation. A disputed veto invites discussion of the kind of opposition the decision owner intends to preserve.

A single sensitivity label would obscure these differences. The book's full-perspective and component-only runs give them separate identifiers. That makes a report more useful: it can say which input family changed and what comparison resulted, without inventing agreement where the data show none.

## When aggregation and scoring commute

There is a useful special case where averaging preferences and averaging scores give the same result. Suppose all participants use the same fixed single-criterion value table $z_j(a)$, each has normalized weights $w_{ij}$, and participant shares $\alpha_i$ are nonnegative and sum to one. Then finite sums can be exchanged:

$$\sum_i\alpha_i V_i(a)
=\sum_i\alpha_i\sum_jw_{ij}z_j(a)
=\sum_j\left(\sum_i\alpha_i w_{ij}\right)z_j(a).$$

Thus the mean of these additive scores equals the score under the corresponding mean of normalized weights. The assumptions are doing work: the scales must be shared and the aggregation must be the stated linear mean. This identity describes a comparison of mathematical procedures, not a claim that the default CLI uses that procedure.

A componentwise median does not distribute through addition. Even a mean of raw allocations followed by normalization can weight participants differently from their intended shares. If participant $i$ supplies raw vector $r_i=s_iw_i$ with total $s_i>0$, normalizing the pooled raw mean produces

$$\bar w_j=\frac{\sum_i\alpha_i s_iw_{ij}}{\sum_i\alpha_i s_i}.$$

The effective participant shares are proportional to $\alpha_i s_i$. Doubling one person's raw total doubles that person's contribution to this mean-based pooling rule. The package's default raw-median rule has a different mechanism, demonstrated earlier, but likewise makes raw-scale conventions consequential.

If participants also have different performance tables or value scales, the common $z_j(a)$ cannot be factored out. For outranking, interpolation, discordance penalties, and relation cutoffs introduce further nonlinear operations. Input aggregation, score aggregation, and ranking aggregation should therefore be specified as distinct procedures. None establishes collective acceptance simply by returning a number.

## Design a group analysis

Decide what a participant represents before collecting entries. In a software selection, security, operations, and end users may supply distinct assessments and preferences. Preserve the distinction between a common measurement and a role-specific judgment. A shared benchmark test need not become three independent pieces of evidence merely because three roles use it.

Specify how the primary analysis will combine those inputs and how disagreements will be examined. Compare complete participant perspectives when that is the question; hold other input families fixed when isolating the effect of weights. Ask participants to review the resulting comparisons in terms of their stated concerns. An aggregation function supplies a calculation, while acceptance of its role in the decision requires a separate discussion.
