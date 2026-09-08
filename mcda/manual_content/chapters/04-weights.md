# Elicit and interpret weights {#weights}

How much should a difference on one criterion matter relative to another? A weight is easy to enter and difficult to interpret without context. Asking whether cost or quality is more important can produce a confident answer while leaving the actual tradeoff unspecified. Cost changing by one dollar and cost changing by a quarter of a million dollars are different prospects. A weight used in an additive model needs the relevant ranges in view.

The baseline uses authored direct allocations. The `--method direct` label records how those teaching entries are characterized. We use a swing example to explain what further elicitation would be needed to defend them as additive tradeoff weights. No real elicitation took place, and a software label such as `swing` would not make one happen.

## Start with changes, not abstract importance

For the four-alternative baseline, the observed cost range runs from 390 to 620 thousand dollars per year. Commute runs from 28 to 52 minutes. Quality runs from 68 to 92 points. Flexibility runs from 45 to 88 points. An additive full swing improves one criterion from its worst observed level to its best, holding other dimensions at an agreed comparison profile.

Imagine a hypothetical office with cost 620, commute 52, quality 68, and flexibility 45. It is not an offer and should not be registered as a candidate. It is an elicitation device. Four hypothetical improvements are available: reduce cost to 390, reduce commute to 28, raise quality to 92, or raise flexibility to 88. Which improvement is most valuable? How valuable are the other complete improvements relative to it?

This question puts the magnitude of each change on the page. It also invites objections. Perhaps an office with every worst level is not a meaningful comparison profile. Perhaps improving quality has much greater value when commute is already short. Those objections reveal substantive assumptions. They should not be suppressed to make the worksheet easier to fill.

| Fictional swing | Worst level | Best level | Improvement |
| --- | --- | --- | --- |
| Cost | 620 kUSD/year | 390 kUSD/year | Save 230 kUSD/year |
| Commute | 52 minutes | 28 minutes | Save 24 one-way minutes |
| Quality | 68 points | 92 points | Gain 24 rubric points |
| Flexibility | 45 points | 88 points | Gain 43 rubric points |

**Judgment required.** The value of a full swing belongs to these ranges. A preference for reducing cost by 230 thousand dollars does not establish the value of a 20-thousand-dollar reduction under a different reference range.

## A fictional worked allocation

Alice's authored root-level allocation is 30 to Financial, 25 to Commute, 30 to Quality, and 15 to Flexibility. The total is 100. Under a swing interpretation, those values would say that the full cost and quality swings have equal modeled value, the full commute swing has five-sixths of that value, and the full flexibility swing has half of it. Those are propositions to examine with Alice in a real workshop, not facts supplied by the arithmetic.

Normalizing gives $30/100=0.30$, $25/100=0.25$, $30/100=0.30$, and $15/100=0.15$. The four weights sum to one. The normalization fixes a convenient score scale. It does not establish that the original allocations are well elicited, that small within-criterion changes are linear, or that the four dimensions can be added without interactions.

The root-level weight for Financial is passed to its only child, Annual Cost. Alice's raw within-Financial allocation is one. With no sibling, its normalized local weight is $1/1=1$. Its global weight is therefore $0.30\times1=0.30$. Giving that sole child a raw allocation of ten would still yield local weight one for Alice alone.

{{table:weights}}

{{figure:weights}}

Bob places more of his authored allocation on commute and less on cost. Carol places more on cost and less on quality and commute. The table preserves these differences. Calling the median aggregate the group weights describes an operation, not a finding that every participant endorses the result.

## Local and global weights

{{figure:hierarchy}}

A hierarchy is a set of nested sibling allocations. At each group, divide a child's raw allocation by the sum of allocations to its siblings. Multiply the resulting local proportions along a path from the root to a leaf. The product is the global leaf weight used in the analysis.

The separate `hierarchy` example assigns Financial 40 and Commute 60 at the root. Financial contains Rent with raw allocation three and separately billed Services with raw allocation one. Their local shares are $3/4$ and $1/4$. The resulting global weights are $0.40\times0.75=0.30$ for Rent, $0.40\times0.25=0.10$ for Services, and $0.60$ for Commute. They sum to one.

This example defines new, nonoverlapping annual expense criteria with its own two-offer performance table. It does not split the baseline cost by inventing components that were never supplied. A tree can organize a well-defined decomposition; it cannot justify one by its shape alone.

If a parent carries zero weight, every leaf below it has zero global weight. If a sibling set has no positive total, normalization is undefined. The book fixture checks rule out invalid teaching allocations before execution. A very small positive weight also needs attention: in an additive model it permits only a small maximum contribution, but a separately configured veto can still create opposition in the outranking implementation. Inspect both weight and threshold semantics rather than interpreting one parameter in isolation.

## The order of aggregation matters

The CLI aggregates raw allocations criterion by criterion, normalizes sibling totals, and then computes path products. It does not first normalize every participant and then aggregate normalized weights. These procedures can differ when participants use different allocation scales.

The baseline participants each allocate a root total of 100. Their componentwise raw medians are Financial 30, Commute 25, Quality 30, and Flexibility 15, which happen to sum to 100. The baseline therefore resolves to the familiar $0.30,0.25,0.30,0.15$. Equal totals help interpretation here, although a componentwise median vector need not generally preserve a common total before renormalization.

In `aggregation_scale`, Bob multiplies all his sibling allocations by ten. His personal ratios are unchanged. But the root raw medians become 40, 25, 30, and 15: the large Bob entries can change which other participant supplies each middle value. Their total is 110, so the pooled normalized vector changes. Bob's own normalized result remains unchanged; the book checks this against his earlier participant-specific analysis.

This is a modeling lesson, not a numerical bug invented for dramatic effect. If raw allocations are to be aggregated, their scales need an agreed interpretation. Alternatively, a different aggregation workflow may be appropriate. The current package's semantics must be described as they are, and any transformation performed before entry must be recorded.

## What additivity asks us to defend

The additive value model sums criterion contributions. In practical terms, it asks whether the value assigned to an improvement on one dimension can be carried across the relevant levels of the others without needing an interaction term. A commute reduction might be worth much more when the organization expects daily attendance than when attendance is occasional. This book holds the attendance scenario fixed; changing it could require revisiting both performance and preferences.

Keeney and Raiffa's [chapter on tradeoffs under certainty](https://www.cambridge.org/core/books/abs/decisions-with-multiple-objectives/tradeoffs-under-certainty/63531BB0093A8674D12FE2A6F9FF88B4) is the formal reference for this family of questions. This book does not claim that a single verbal independence question proves an additive representation theorem. It uses the office comparisons to expose assumptions an analyst should investigate before treating the sum as a defensible value model.

Test a concrete pair of hypothetical improvements under two backgrounds. If the decision owner prefers the quality improvement in one background and the commute improvement in another, a context-independent tradeoff model needs examination. The relevant evidence is the preference comparison, not whether quality and commute happen to be correlated across four offices.

## Additive separability as a mathematical restriction

Let $x=(x_1,\ldots,x_n)$ be a consequence profile in a stated product domain $X_1\times\cdots\times X_n$. A general additive value model has the form

$$V(x)=\sum_{j=1}^{n}w_j u_j(x_j),\qquad
w_j\ge0,\qquad\sum_jw_j=1.$$

Here $u_j$ is a single-criterion **value** function under certainty. This symbol does not imply an expected-utility interpretation. Normalize its chosen worst and best anchors to zero and one. Then a full swing on criterion $j$, holding the other coordinates fixed, changes the modeled value by exactly $w_j$. The software uses the particular linear, observed-range function $u_j=z_j$; additivity in the general theory does not require linearity in raw performance.

For a subset of criteria $I$, preferential independence from its complement means that the ordering of profiles on $I$, with a common background on the remaining criteria, does not depend on which common background is used. In symbols, for backgrounds $z$ and $z'$ on the complement,

$$(x_I,z)\succeq(y_I,z)
\quad\Longleftrightarrow\quad
(x_I,z')\succeq(y_I,z').$$

The [DCLG manual, Section 5.4.4.4, printed p. 36](https://assets.publishing.service.gov.uk/media/5a790545e5274a2acd18b975/1132618.pdf), discusses preference independence and the assumptions behind additive models. The implication we need here can be proved directly: in an additive representation, subtracting two profiles with the same background cancels every contribution outside $I$. The sign of the remaining difference cannot depend on that background.

This implication is a diagnostic, not a complete representation theorem. Checking that “more quality is better” at several cost levels tests much less than the stability of tradeoffs between groups of attributes. A formal converse requires additional conditions on the domain and preferences; a few favorable answers in a workshop cannot establish them. In particular, statistical independence of observed criterion values is a different statement.

An explicit interaction illustrates the restriction. On $[0,1]^2$, consider the authored function

$$F(x_1,x_2)=x_1+x_2+\gamma x_1x_2,\qquad \gamma>0.$$

Both coordinates are desirable everywhere. But improving $x_1$ by $\Delta$ changes this particular value scale by $\Delta(1+\gamma x_2)$, which depends on the background $x_2$. Its four-corner difference is

$$F(1,1)-F(1,0)-F(0,1)+F(0,0)=\gamma.$$

For a sum $f_1(x_1)+f_2(x_2)$ the corresponding difference is zero because all terms cancel. Thus this specified cardinal function is not an additive sum of its coordinates. The qualification “specified cardinal function” matters: a nonlinear increasing transformation can preserve an ordinal ranking while changing value differences. For this example, $1+\gamma F=(1+\gamma x_1)(1+\gamma x_2)$, so taking logarithms produces an additive representation of the same ordering. This is why a claim about additive *value differences* must be distinguished from a claim about an additive representation of *order*.

## Marginal tradeoffs and the role of units

For differentiable single-criterion functions, a small change has the first-order effect

$$dV=\sum_j w_j u'_j(x_j)\,dx_j.$$

Holding all but criteria $j$ and $k$ fixed, a locally equal-value change satisfies

$$\frac{dx_k}{dx_j}=-\frac{w_j u'_j(x_j)}{w_k u'_k(x_k)},$$

provided the denominator is nonzero. The ratio contains the value-function slopes as well as the weights. It is therefore a substitution rate in the specified units, not merely a ratio of “importance.” With linear functions and fixed anchors, the same equation holds exactly for finite changes within those scales.

For the baseline cost and commute criteria, the slopes are $-1/230$ per thousand dollars per year and $-1/24$ per minute. Holding other criteria fixed,

$$\Delta V=-\frac{0.30}{230}\Delta\text{cost}
-\frac{0.25}{24}\Delta\text{commute}.$$

Reducing commute by one minute offsets an annual cost increase of

$$\frac{0.25\times230}{24\times0.30}
=\frac{575}{72}\approx7.9861$$

thousand dollars under this model. This is the exact tradeoff implied by the authored weights and linear ranges, not an observed willingness to pay. Stating it makes the consequences of the model available for review. If the decision owner rejects that exchange, investigate the ranges, value functions, or allocations before using the score to recommend an action.

## The same numbers in two different methods

In weighted sum, a weight scales the value of a full normalized swing and governs compensation. In the outranking construction, weights determine how much each criterion contributes to a supporting coalition. Thresholds and opposition then matter separately. Reusing the baseline numerical weights in both methods is a controlled teaching assumption; it does not make the interpretations identical.

A later real elicitation could ask separate questions for additive swing tradeoffs and outranking importance coefficients. Record separate parameter sets and explain why they differ. The current book's initial comparison holds their numbers fixed so we can study the consequence of changing the aggregation model itself.

## Elicit weights for a new application

Bring the actual criterion ranges to the elicitation. In an equipment decision, ask the owner to compare a specified reduction in lifetime cost with a specified improvement in throughput, using an agreed comparison profile. Record the endpoints and the reasoning with the allocation. A number copied from the office case carries none of this information about equipment.

Then identify the method that will consume the weights. For additive scoring, discuss the value of improvements on the chosen scales. For outranking, discuss the relative contribution of criteria to a supporting coalition. If participants intend different meanings, record separate parameter sets. Check the resolved weights after any hierarchy or group aggregation so that the implemented tradeoffs can be reviewed.
