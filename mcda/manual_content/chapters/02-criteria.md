# Turn objectives into criteria {#criteria}

What must we know about each alternative, and what does a better value mean? The brief contains concerns, but an analysis needs operational criteria. A concern such as a good working environment is too broad to enter as a number without further explanation. Two assessors might agree that it matters and still assign incompatible scores because they have different interpretations.

The baseline uses annual cost, commute time, space quality, and lease flexibility. Lower is preferred for the first two; higher is preferred for the latter two. Financial is a group containing annual cost. The group preserves the structure of the existing office example without adding another concern to the baseline.

## A dictionary before a table

Annual cost is a comparable recurring annual occupancy bundle, in thousands of constant US dollars. It is not the monthly rent, the three-year cash flow, or a discounted present value. Commute time is mean one-way minutes for the fixed fictional workforce and attendance pattern. It is not a maximum, a round trip, or a count of people experiencing long journeys.

Space quality describes the usefulness of the physical work environment, assuming the screening requirements have passed. Lease flexibility describes usable contractual options to adapt occupancy. Flexibility is not general financial attractiveness; including rent in that rubric would overlap with annual cost. A large quality score is not proof of regulatory compliance, which remains a prior screen.

| ID | Operational meaning | Direction | Unit |
| --- | --- | --- | --- |
| `annual_cost` | Comparable recurring annual occupancy bundle | min | thousand USD/year |
| `commute_time` | Mean one-way travel for fixed workforce | min | minutes |
| `space_quality` | Reviewed functional quality under the teaching rubric | max | score points, 0–100 |
| `lease_flexibility` | Reviewed usable adaptation rights under the teaching rubric | max | score points, 0–100 |

This dictionary describes fictional teaching data. It identifies what the numbers mean before they are aggregated. If a supplied cost quote covers rent alone, it does not yet populate the defined annual-cost cell. The remedy is to obtain the missing components or revise the criterion openly, rather than relabel the quote.

## Measurement scales and admissible transformations

A numerical label need not support every arithmetic operation. If a scale only establishes an order, any strictly increasing recoding preserves its information. An interval interpretation is stronger: equal differences have a consistent meaning, and positive affine transformations $x'=\alpha x+\beta$, with $\alpha>0$, change the origin and unit while preserving relative differences. A ratio interpretation additionally makes the zero meaningful, restricting unit changes to $x'=\alpha x$.

Why does this matter for scoring? Consider two illustrative profiles on two benefit criteria, A=$(0,1)$ and B=$(0.6,0.6)$. Equal-weight addition gives 0.5 and 0.6, favoring B. Recoding the first criterion by $x\mapsto x^2$ preserves its ordering and its endpoints, yet changes B's total to $(0.36+0.6)/2=0.48$. A now leads. Thus a weighted sum is not determined by within-criterion order alone. The recoding changed the modeled value of intermediate differences.

The example is a mathematical counterexample, not an extra software scenario. It explains why rubric anchors must support the intended arithmetic. Outranking's constant thresholds also compare numerical differences; declaring inputs “ordinal” does not justify subtracting arbitrary category codes and interpolating between them. Choose a defensible quantitative interpretation or a method designed for the available qualitative information.

## Anchoring the two judgment scales

The quality rubric has anchors at 0, 25, 50, 75, and 100. Zero describes unusable space under the rubric; 25 describes major functional defects; 50 describes basic usable rooms; 75 describes good daylight, acoustics, and accessibility; 100 describes excellent provision across those dimensions. Screening is separate, so a low rubric score is not itself a claim about legal eligibility. Assessors should record the observed features and why they support interpolation between anchors.

Flexibility uses the same numerical anchors with a different meaning. Zero describes no usable break, sublet, or resizing rights. At 25 the rights are narrow and carry high penalties. At 50 one meaningful right is usable. At 75 multiple rights have moderate notice conditions. At 100 broad adaptation rights have low penalties. In a real study, notice periods, penalties, approval conditions, and enforceability would require explicit review. A marketing label such as flexible lease is insufficient evidence.

The intermediate fixture scores, such as Downtown's quality of 92 and flexibility of 55, are authored judgments under these anchors. They were not obtained by applying an undisclosed automatic rubric formula. The book assumes that meaningful interval comparisons can be defended for teaching the arithmetic. A facilitator should test that assumption: is an improvement from 50 to 60 comparable in value to one from 80 to 90? If not, a nonlinear value scale may be appropriate. The current weighted-sum CLI does not expose a native nonlinear value-function option.

**Method.** A numerical encoding is not automatically a value scale. Ordering levels from poor to excellent establishes an ordinal comparison. Taking differences, averages, and weighted sums demands additional interpretation of those differences.

## What the raw table reveals

{{table:performance}}

The conflict is visible before any normalization. Downtown combines the shortest commute and highest quality with the largest cost. Suburban combines the lowest cost and greatest flexibility with the longest commute. Midtown sits between those extremes on several dimensions. Calling Midtown a compromise describes its location in the table; it does not establish that it should win.

Within a criterion, compare values in their original unit. Across criteria, avoid subtracting a dollar amount from a minute or averaging a quality point with a currency unit. Chapter 5 supplies a specific scaling model. Until then, the table is evidence about separate dimensions rather than a combined score.

## Build the criteria tree

{{listing:criteria}}

The commands record IDs, labels, units, directions, and the parent link. A group has no direct performance observations. Leaf criteria have directions and receive observations. In the baseline, annual cost is the only child of Financial, so its normalized local weight is one. Later, a separate hierarchy example gives Financial two nonoverlapping children: annual rent and separately billed annual services.

The criterion description can preserve useful explanations, but Chapter 11 shows an important prompt boundary: the current assessment builder does not automatically include every authored description field. A rubric must reach a supported prompt-visible field if a generated assessment is expected to apply it. The book includes the shared rubric in alternative descriptions for that branch and saves the actual generated survey for inspection.

## Coverage, overlap, and dependence

A criteria set should cover the concerns that could make the decision owner reasonably change the recommendation. It should also make overlaps visible. Adding rent alongside a cost bundle that already includes rent counts the same expenditure through two routes unless the criteria are redefined. This can increase the influence of rent without any explicit weight revision. More criteria do not necessarily mean a more complete analysis.

Statistical correlation is a separate issue. Expensive offices might also have better space, but that pattern does not tell us whether the decision owner can evaluate a quality improvement independently of the cost level. Conversely, uncorrelated observations do not prove that tradeoffs are independent. Chapter 4 tests preference assumptions with comparisons of changes, not by using a correlation matrix as a certificate of additivity.

The mean commute illustrates a coverage limitation. Two offices can have the same mean while imposing very different burdens on a subgroup. A 35-minute average could conceal several 90-minute journeys. An organization that cares about severe individual burdens may need a distributional criterion, a subgroup screen, or a separate examination. Adding that concern requires defining how it relates to the existing mean and how its weight will be elicited. The correct response is not to claim that the average already captures fairness.

**Judgment required.** Decide whether a single mean adequately represents travel consequences for this decision. A data source can report a mean accurately while the criterion remains substantively incomplete.

## A direction mistake is a model change

Entering commute with `--direction max` rewards longer journeys in weighted normalization and reverses oriented differences in outranking. The software cannot infer the intended preference from the English word commute. Inspect the stored dictionary and a simple pair: holding everything else fixed, should reducing one-way travel from 52 to 28 minutes help? If the computed criterion comparison says otherwise, investigate direction or data definition before debating aggregate scores.

The fixture validator rejects nonfinite values, negative teaching quantities, out-of-range rubric scores, invalid threshold orderings, and invalid weight totals. These checks protect this book's authored inputs. They are not a claim that every production setter enforces every mathematical condition. Input acceptance by a CLI and defensibility of a decision model are distinct questions.

## Define criteria for your own decision

Start from the consequences the decision owner cares about. For a supplier comparison, these might include total cost, delivery performance, and the ability to accommodate changes. Those labels still need operational definitions. Delivery performance could mean typical lead time, the share of orders arriving on time, or the delay in a specified adverse scenario. Each answers a different question; entering all three without examining overlap can give one concern repeated influence.

Write the unit, direction, time horizon, source, and interpretation of a meaningful difference for each proposed criterion. For a judgment scale, write anchors that another assessor could apply. Review a pair of alternatives against that dictionary before completing the whole table. If assessors cannot explain why their scores differ, refine the definition before eliciting weights.
