# Sensitivity and robustness analysis {#robustness}

Which assumptions or new facts could change the recommendation? Sensitivity analysis is most useful when it tests a stated concern. A long collection of reruns can look thorough while leaving the important questions unanswered. We predeclare exact grids and revisions, preserve their outputs, and distinguish changes in preferences from changes in evidence.

The worked examples are deterministic. We do not assign probabilities to cost weights, cutoffs, or veto values. The fraction of grid points that place an alternative in a first group therefore has no probability-of-being-best interpretation. The grid describes where results differ among deliberately chosen settings.

## Keep the intervention intelligible

For a one-at-a-time example, change one specified assumption and keep the rest fixed. When changing a normalized cost weight, the other weights must change coherently to preserve a total of one. When correcting a common quote, update every participant's copy of that shared fact. When removing a reference, distinguish its numerical participation from eligibility.

Each scenario project is rebuilt with ordinary CLI calls from the same printed baseline setup. Repeated grid analyses within a scenario project append explicit revisions. Every analysis command records the input snapshot active at that moment. The exact requested cutoff is preserved beside its result ID because the current saved analysis JSON does not have a dedicated cutoff field.

The result index is the lookup key. Do not generate a sensitivity chart from whichever result file has the latest timestamp. Later rows may use revised evidence or an entirely different parameter. A figure is trustworthy only if its plotted coordinates and labels are bound to the corresponding settings.

## Cost-weight sensitivity

The cost grid runs from 0.10 to 0.60 in increments of 0.025, including both endpoints and the baseline 0.30. For a selected cost weight $t$, the other weights retain their baseline proportions:

$$
w_{commute}=(1-t)\frac{0.25}{0.70},\quad
w_{quality}=(1-t)\frac{0.30}{0.70},\quad
w_{flexibility}=(1-t)\frac{0.15}{0.70}.
$$

Cost remains the sole child of Financial with unit local weight. All three participants receive the revised root allocations in this controlled example, so the pooled result represents the declared common vector. Both methods run at each point, with explicit sensitivity roles.

{{figure:weight-grid}}

The vertical axis is Downtown's additive value minus Midtown's. A positive value favors Downtown in that scalar comparison; a negative value favors Midtown. Adjacent grid points with opposite signs bracket a switch. They do not identify an exact elicited indifference point, and a displayed line connecting them should not be read as evidence that a stakeholder's preference varies continuously in that way.

Within the unrounded additive formula, the gap is a linear function of $t$ when the normalized performance table is fixed. The current implementation rounds intermediate quantities, so the saved grid is still the authoritative source for the displayed values. An analyst can derive a theoretical crossing as an additional calculation, clearly labeled as such; the book's grid interpretation requires only the observed bracket.

This example does not establish which weight is correct. It tells the decision owner how much the outcome depends on the tradeoff being discussed. A useful next question asks whether the values on either side of the bracket are substantively plausible under the stated swing ranges.

## Solve a weight threshold analytically

A grid locates changes at sampled settings. For additive scoring with a fixed performance table, we can derive the crossing itself. Let $t$ be the weight on criterion $k$, and let $r_j$ be fixed proportions among the other criteria, with $\sum_{j\ne k}r_j=1$. Put

$$B(a)=\sum_{j\ne k}r_jz_j(a),\qquad
V_t(a)=t z_k(a)+(1-t)B(a).$$

For a pair A and B, define $\Delta_k=z_k(a)-z_k(b)$ and $\Delta_B=B(a)-B(b)$. Their score gap is a straight line:

$$D_{ab}(t)=\Delta_B+t(\Delta_k-\Delta_B).$$

If $\Delta_k\ne\Delta_B$, equality occurs at

$$t^*=\frac{\Delta_B}{\Delta_B-\Delta_k}.$$

A crossing matters for the admissible sweep only if $t^*\in[0,1]$. If the denominator is zero, the gap is constant: the alternatives tie throughout if that constant is zero and never tie otherwise. These conclusions concern a fixed set of scales; changing performances or normalization anchors at the same time changes the line.

For Downtown minus Midtown in the cost sweep, the cost gap is $-12/23$. The noncost proportions are $5/14$, $3/7$, and $3/14$. Their normalized gaps are $7/24$, $1/2$, and $-15/43$, respectively, giving

$$\Delta_B=\frac{5}{14}\frac{7}{24}
+\frac{3}{7}\frac12-\frac{3}{14}\frac{15}{43}
=\frac{503}{2064}.$$

Consequently,

$$t^*=\frac{11569}{36337}\approx0.318381.$$

Below this threshold Downtown leads Midtown in the unrounded additive comparison; above it Midtown leads Downtown. At equality they tie under that comparison. The executed 0.300 and 0.325 grid points bracket the crossing. Six-decimal normalization and scoring can shift an apparent tie at the last displayed digits, so the exact fraction is a hand-model result, while the saved results govern claims about CLI output. A pairwise crossing alone does not prove that either option is the overall winner; every other candidate must also be compared.

## Robustness over a set of weights

The admissible normalized weights lie in the simplex

$$\mathcal W=\{w\in\mathbb R^n:w_j\ge0,\ \sum_jw_j=1\}.$$

With fixed normalized performance, the weights favoring A over B satisfy the linear inequality

$$\sum_jw_j[z_j(a)-z_j(b)]\ge0.$$

Intersecting these inequalities over every competing candidate gives the region where A is a weak additive winner. Each inequality describes a half-space; its intersection with the simplex is convex. If two weight vectors make A at least as good as all competitors, any weighted average of those vectors does too, because averaging their nonnegative score gaps preserves nonnegativity.

This gives a precise distinction between **possible** and **necessary** comparisons over a declared admissible set $W\subseteq\mathcal W$. A is possibly at least as good as B if the inequality holds for at least one $w\in W$, and necessarily so if it holds for every $w\in W$. If $W$ is a bounded polytope, checking a linear gap at every vertex is sufficient: every point is a convex combination of vertices, and its gap is the same combination of their gaps. This is an algebraic robustness certificate for the stated fixed-scale model.

The book's CLI scenarios sample explicit parameter grids. They do not implement a general polytope solver or claim that a finite grid establishes necessity throughout an unsampled region. Similarly, a proportion of grid points supporting A becomes a probability only after an appropriate probability model over parameters is specified and used. Geometric coverage and probabilistic belief are different objects.

## Evidence uncertainty is a separate dimension

Changing preference weights explores what the decision owner values. Uncertain performance concerns what consequences may occur. Write $g_j(a,\omega)$ for performance under state $\omega$. A scenario analysis can calculate a result for each stated $\omega$ without assigning state probabilities. Expected-utility analysis would additionally need probabilities $p_\omega$ and a utility function justified for risky consequences:

$$EU(a)=\sum_\omega p_\omega U(g(a,\omega)).$$

[MIT's multiattribute utility notes, slides 3 and 6–14](https://ocw.mit.edu/courses/esd-72-engineering-risk-benefit-analysis-spring-2007/fa8e32c7706086815b54fcbfa342660d_da6.pdf), distinguish preference comparisons at fixed consequences from independence assumptions about lotteries. An additive value model elicited under certainty does not automatically supply that stronger utility interpretation.

Even with a legitimate expected-utility function, taking utility after averaging outcomes generally differs from averaging utility. In a mathematical illustration, let a benefit be zero or one with equal probabilities and let $U(x)=\sqrt{x}$. Then $E[U(X)]=1/2$, while $U(E[X])=\sqrt{1/2}$. The difference follows from the specified nonlinear function. The MCDA package's confidence inputs are weights for resolving supplied performance records; they do not define the probabilities or lottery preferences required by this example.

## The cutoff grid

The cutoff grid contains 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95, and 1.00. Credibility values remain fixed because weights, thresholds, and performances stay at baseline. Only acceptance of each directional assertion changes.

{{figure:lambda-grid}}

Counts in this display use 12 ordered off-diagonal directions among all four offices, including Current. A strict one-way pair contributes one `outranks` direction and one `outranked-by` direction; mutual support contributes two `indifferent` directions; incomparability contributes two `incomparable` directions. The plotted categories are labeled explicitly so the denominator is not confused with six unordered pairs or three candidate pairs.

As the cutoff rises, each accepted direction can be lost but cannot reappear unless some underlying credibility changes. A pair's category can nevertheless move from mutual support to strict one-way support and then to incomparability. Therefore a count of strict outranking labels is not the same as a count of all accepted directional assertions.

The cutoff is a standard for accepting the modeled argument. It is not a statistical confidence level. At 1.00 only credibility exactly one reaches the cutoff. That is a stringent setting within this construction, not a guarantee against errors in the performance evidence or preference elicitation.

## Commute veto and a joint grid

The commute-veto example compares 12, 20, 30 minutes, and disabled veto, keeping $q=3$ and $p=8$. Lowering an enabled veto makes a given sufficiently large loss more opposing. Disabling veto removes the discordance mechanism on commute while preserving its concordance thresholds.

{{figure:veto}}

The disabled setting is categorical, not a numerical veto of zero. It occupies its own point in the display. Connecting the points guides the eye across the declared sequence; it does not suggest equal metric spacing between 30 minutes and disabled.

The joint grid crosses cost weights 0.20, 0.30, and 0.40 with commute vetoes 12, 20, and 30. It produces nine explicit settings and both methods at each. The weighted-sum result does not use veto, so repeated scores across a row's veto variants are expected. The outranking credibility can respond to the interaction of coalition support and opposition.

{{figure:joint}}

Read a cell as the result of its labeled row and column settings. A dark cell is not a frequently occurring event. This is a designed grid over assumptions, not a sample from a distribution of decision makers or future office conditions.

## Correcting a quote can change another office's score

The separate quote revision changes Downtown cost from 620 to 560, preserving the old records and the original analysis. Downtown remains the most expensive alternative. Under observed-range normalization, its normalized cost therefore remains zero. Midtown and Current now lie in a narrower cost range and can receive lower normalized cost values even though their own quotes have not changed.

This is a striking example of the difference between evidence and value scaling. Downtown has become cheaper in original units. Its additive score can remain unchanged because it still occupies the observed worst endpoint, while its competitors' normalized scores move. The original-unit performance revision is real within the authored scenario; the relative-score consequences come from the chosen normalization rule.

Do not interpret this as the software denying the benefit of a lower quote. The model lacks fixed absolute anchors across these runs. A report should state the before-and-after raw costs and explain the normalization, rather than simply announce that an office's value fell after a competitor improved.

## Reference removal and renewed availability

The reference-removal example changes which rows define normalized ranges. The renewed-availability example retains all rows and uses `alt tag current_office --as candidate`. The latter preserves the numerical inputs while changing which alternatives appear in the candidate recommendation. The build checks both the unchanged scores under tagging and retained-pair credibility under reference removal.

{{table:scenarios}}

This comparison table is a doorway into the saved results, not a replacement for their matrices. A first-group summary can hide different relations and cycle effects. Use the explicit scenario key to inspect the underlying evidence when the grouping changes or remains unexpectedly stable.

## What robustness can and cannot establish

A conclusion that survives the declared worked examples is robust to those worked examples. It has not been proven robust to every conceivable omitted criterion, data error, model family, or future state. Conversely, a change under one deliberately extreme setting is not automatically a reason to reject the baseline. The substantive plausibility of that setting matters.

Separate three kinds of follow-up. A factual correction should improve the evidence record. A preference revision should preserve the earlier judgment and explain why it changed. A model comparison should state which assumptions differ between models. All three can change the answer, but they call for different actions by the decision owner.

## Choose sensitivity questions for your project

List the inputs the decision owner could reasonably dispute and the evidence that could plausibly be revised. For an equipment comparison, one scenario might correct an energy-use estimate, another might alter the value placed on throughput, and a third might add a newly feasible model. Keep these interventions distinct so their consequences can be explained.

Choose parameter ranges for stated reasons and record them before reading the resulting rankings. Inspect both the overall recommendation and the comparisons on which it rests. A stable first rank across a narrow weight grid says little about an untested error in the performance table. Finish with a concrete account of which assumption should be reviewed or which missing evidence should be collected next.
