# Weighted-sum analysis {#additive}

What recommendation follows if scaled advantages can compensate for disadvantages? We now have a performance table and explicit weights. An additive model turns them into a scalar modeled value for each alternative. That produces comparable scores, allowing ties. The usefulness of the comparison depends on the scales and tradeoffs we are prepared to endorse.

For criterion $j$ and alternative $a$, write the raw performance as $g_j(a)$. Let $m_j$ and $M_j$ be the minimum and maximum across all registered alternatives. The package first maps performance to a normalized value $z_j(a)$. For a higher-is-better criterion,

$$z_j(a)=\frac{g_j(a)-m_j}{M_j-m_j}.$$

For a lower-is-better criterion,

$$z_j(a)=\frac{M_j-g_j(a)}{M_j-m_j}.$$

Both formulas give one at the best observed level and zero at the worst. The second reverses a cost or burden, so lower raw performance becomes higher normalized value. When every alternative has the same value, the denominator is zero. The package's convention assigns one to every alternative on that criterion.

## Scaling is a substantive choice

These formulas provide linear value across observed ranges. They imply that equal raw increments within a criterion yield equal normalized increments. The formulas do not discover whether a minute saved at 50 minutes is worth the same as a minute saved at 30 minutes. That is a modeling assumption. A nonlinear preference curve could express diminishing or increasing value, but it is not a native option of this edition's weighted-sum command.

Observed anchors also make the model depend on the alternative set. The score scale is convenient for this particular comparison; it is not an absolute rating of an alternative. A score of 0.6 does not mean 60 percent satisfaction, 60 percent of the organization's welfare, or a 60 percent chance of being best.

**In this implementation.** References participate in the extrema used for normalization. Candidate filtering happens after scoring. This behavior is checked in `mcda/core/weighted_sum.py` and reproduced in the reference-removal example.

{{figure:normalized}}

The normalized table is readable across criteria because every column now has the same numerical endpoints. That common format should not obscure the different meanings of a full swing. A full cost swing still represents 230 thousand dollars per year, while a full commute swing represents 24 minutes. The weights from Chapter 4 determine how those changes are compared in the additive model.

## Adding contributions

With global leaf weights $w_j$ summing to one, the modeled value is

$$V(a)=\sum_j w_j z_j(a).$$

Each product is a criterion's contribution to the total. A low cost contribution can be compensated by high commute or quality contributions. There is no veto in this formula. If the analyst wants some comparative disadvantages to block an otherwise strong argument, Chapters 6–7 supply a different construction.

Work Downtown by hand. Its cost is the worst observed, so normalized cost is zero. Its commute and quality are the best observed, so both normalized values are one. Its flexibility lies ten points above the observed minimum of 45, across a span of 43 points:

$$z_{\text{flex}}(D)=\frac{55-45}{88-45}=\frac{10}{43}.$$

Therefore the unrounded additive value is

$$V(D)=0.30(0)+0.25(1)+0.30(1)+0.15\frac{10}{43}
=\frac{503}{860}\approx0.584883721.$$

This independent fraction is checked against the executed result. The published value is {{value:downtown}}. The small difference is explained by the documented rounding sequence, rather than dismissed as noise.

## The rounding sequence

The package rounds normalized performance to six decimals, then rounds each weighted contribution to six decimals, then rounds their sum to six decimals. For Downtown flexibility, $10/43$ first becomes 0.232558. Multiplication by 0.15 gives 0.0348837, which rounds to 0.034884. Add 0.25 and 0.30 to obtain 0.584884.

This sequence matters when checking a displayed total. Multiplying unrounded fractions and rounding only once may differ by the last displayed decimal. It also matters for ties: the ranking groups computed rounded scores. Two nearly equal theoretical values can become equal at the saved precision. Do not infer a meaningful preference from a difference smaller than the numerical or substantive resolution of the inputs.

The build checks that the archived contribution values reconstruct each total within the specified tolerance. It also checks that a positive affine unit conversion of cost preserves the normalized scores. Converting thousands of dollars to dollars changes the units, not the underlying alternatives or modeled tradeoffs, when the scale is converted consistently.

## Execute the alternative-method comparison

{{listing:weighted}}

The explicit role prevents this run from silently becoming the main recommendation. It saves an analysis with an ID, resolved weights, resolved performance, normalization, contributions, scores, and candidate and reference rankings. The book binds these outputs to `baseline.weighted`; it does not use a later invocation of `analyze ranking` to guess which result was intended.

{{table:scores}}

{{figure:contributions}}

Downtown's advantage over Midtown is {{value:gap}}. It is a difference in modeled value under the stated assumptions. It is not an uncertainty interval, a statistical significance result, or a measure of practical lease risk. The small gap provides a reason to examine nearby assumptions, but its numerical size alone cannot tell us whether the decision is fragile. Chapter 10 supplies the actual changes and outputs needed to investigate that question.

## What rescaling preserves

On a benefit criterion with nonzero observed range $R_j=M_j-m_j$, a positive affine change of units leaves normalized values invariant:

$$\frac{(\alpha g_j(a)+\beta)-(\alpha m_j+\beta)}
{(\alpha M_j+\beta)-(\alpha m_j+\beta)}
=\frac{g_j(a)-m_j}{R_j},\qquad\alpha>0.$$

The minimizing formula has the same cancellation. If every row is transformed consistently and weights are retained, the unrounded scores are unchanged. This identity explains the unit-conversion check. A nonlinear recoding generally lacks the cancellation, as Chapter 2 demonstrated.

Changing the comparison set is different. For fixed directions and anchors, the gap between two alternatives can be written

$$V(a)-V(b)=\sum_j\frac{w_j s_j}{R_j}
\bigl[g_j(a)-g_j(b)\bigr],$$

where $s_j=1$ for a benefit and $s_j=-1$ for a cost. Anchor-dependent intercepts cancel, but the ranges remain. If a new alternative changes $R_j$, keeping $w_j$ fixed changes the marginal exchange rates between the retained alternatives.

For nonzero old and new ranges on every included criterion, it is possible to preserve those linear tradeoffs deliberately. Define

$$K=\sum_jw_j\frac{R'_j}{R_j},\qquad
w'_j=\frac{w_jR'_j/R_j}{K}.$$

Then $w'_j/R'_j=(w_j/R_j)/K$, so every retained pair's gap is multiplied by the same positive factor $1/K$. Its sign is unchanged. This is a derivation of how weights would have to change to preserve the old linear preference slopes. MCDA does not make this adjustment automatically, and an analyst should not make it silently. The reference-removal scenario intentionally holds the numerical weights fixed to reveal the consequence of changed ranges.

## Removing the unavailable benchmark

The `reference_removed` project rebuilds the same three candidates with the same raw data and weights, excluding Current Office. Cost and commute extrema are unchanged because the candidates already supply their extremes. Quality's minimum rises from 68 to 72. Flexibility's minimum rises from 45 to 55. The value scales therefore change even though every retained candidate keeps its original raw performance.

{{table:reference}}

{{figure:reference}}

Read the realized scores and ranking from the example. A reference-set change can alter normalized values; it need not cause a rank reversal. The example is valuable because it isolates exactly which endpoints changed. It would be misleading to describe any change as newly discovered office evidence. The offices stayed the same; the mapping from performance to modeled value changed.

If fixed substantive anchors were wanted, the analyst would need a workflow that preserves them rather than relying on the current command's observed extrema. This edition does not invent a `--fixed-anchors` option. A proposal for such a capability should specify how out-of-range values, constant criteria, and comparability across runs would work.

## Two useful counterexamples

First, a constant criterion contributes the same amount to every office because the package assigns one everywhere. It does not discriminate. Deleting it and renormalizing the remaining weights changes the numerical score scale even when the order is preserved. A changed absolute score is therefore not automatically a changed substantive preference.

Second, equal scalar scores can arise from compensating differences. One offer may excel in quality while another excels in cost. Equality of the sum does not imply identical performance or identical stakeholder judgments. The analysis has made those profiles equivalent *under this modeled value function*. Outranking mutual support and incomparability are different objects, introduced next.

## Decide whether additive scoring fits

Before using a weighted sum for another decision, ask whether the modeled gains can compensate for the modeled losses. Consider two concrete alternatives and explain the exchange implied by their contributions. If the decision owner rejects that exchange because one option fails an absolute requirement, revisit feasibility. If the objection concerns the value of changes over a scale, revisit the value model and elicitation.

The package's observed-range normalization also requires a deliberate comparison set. Adding a software product with an extreme price can change the price scale for products already registered. Inspect the new anchors and contributions before interpreting a changed score as changed performance. Keep the alternative set and the associated weight interpretation together in the analysis record.
