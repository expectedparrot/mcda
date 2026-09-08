# Exercises and worked answers {#appendix-answers}

This optional appendix collects all practice questions and worked answers, grouped by chapter. The main chapters can be read without completing them. The answers distinguish arithmetic checks from facilitation judgments. Numerical calculations follow the fictional inputs and declared conventions. Open-ended exercises admit more than one defensible response; the purpose is to make assumptions and consequences explicit.

## Chapter 1: the decision

### Questions

1. Write two sentences that distinguish Current Office's benchmark role from eligibility to be recommended. Then explain the change needed if renewal becomes available.
2. An otherwise attractive offer exceeds the authorized occupancy ceiling. Describe one defensible way to exclude it and one defensible way to retain it conditionally. State which decision scope each requires.
3. Identify an omitted cost that could materially change this case. Explain whether it belongs in annual cost, a separately defined criterion, or a revised financial analysis. Do not count the same expense twice.

### Worked answers

1. Current Office is a benchmark for interpreting the offers, but renewal is unavailable, so it cannot be recommended in the baseline. If renewal becomes feasible, retain its performance row and tag it as a candidate. That changes eligibility; removing it from the project would instead change numerical participation.

2. Excluding an over-budget offer is defensible when the authorized ceiling defines the feasible decision set. Retaining it conditionally is defensible when a budget exception is a live action within the decision owner's scope. Record the required approval as a condition and do not compare it as unconditionally feasible. A weight on cost does not itself enforce the ceiling.

3. A large fit-out expense could enter a revised comparable cost analysis over the occupancy horizon. If separately represented, define its meaning and avoid including it both in an annualized bundle and a second expense criterion. The choice depends on the financial question, timing, and decision scope. No unique criterion tree follows from the fact that the expense exists.

## Chapter 2: criteria

### Questions

1. An assessor uses round-trip commute time for one office and one-way time for the others. Explain how you would detect and repair the inconsistency without changing preference weights.
2. Write an improved flexibility rubric anchor that specifies a notice period and an exit penalty. Identify the additional factual evidence needed to apply it.
3. Explain why adding rent to the baseline annual-cost bundle risks double counting. Design a two-child Financial group whose children do not overlap.
4. Construct two fictional four-person commute distributions with the same mean and different maximum journeys. State what decision concern the mean fails to distinguish.

### Worked answers

1. Check the travel unit and raw source for every office. Convert all observations to the same one-way definition under the fixed workforce scenario. Preserve the original and corrected records with an explanation. Changing weights to compensate for a mixed-unit table would hide the data error and distort the intended preferences.

2. One possible flexibility anchor could specify a usable break right after twelve months with six months' notice and a stated capped penalty, subject to reviewed conditions. To apply it, preserve the relevant contract language and professional interpretation. The anchor must also explain how other rights and restrictions affect the score; merely counting clauses may not create an interval scale.

3. Rent is already included in the baseline recurring occupancy bundle. Giving both separate weights can count the same expense twice. A nonoverlapping Financial group could instead contain annual rent and separately billed annual services, with each bundle's boundaries documented. The separate hierarchy exercise uses that definition.

4. The four-person distributions 20/20/20/60 and 30/30/30/30 both average 30 minutes. Their maximum journeys are 60 and 30. If the decision owner cares about a severely burdened minority, the mean does not distinguish those consequences. An additional distributional examination is warranted, with attention to overlap if a new criterion is added.

## Chapter 3: evidence

### Questions

1. Count baseline software records and distinct supplied values. Explain why neither count is a respondent sample size for inference about office preferences.
2. Give a sentence of provenance for each of these: a quoted price, a travel estimate, a human rubric score, and a model-generated score. State what evidence you would preserve.
3. Alice abstains from a cell that Bob and Carol populate. Explain why an analysis might run while the report guide still identifies missing evidence.
4. A shared cost quote is corrected. Explain why updating only one participant's record changes the meaning of the scenario.

### Worked answers

1. There are $3\times4\times4=48$ participant-specific software records and $4\times4=16$ distinct supplied values. Three copied versions of a shared quote remain one input. Neither record count estimates how frequently a preference occurs in a population.

2. A quoted price should identify its document, date, included services, and exclusions. A commute estimate should identify the workforce, route assumptions, attendance scenario, and method. A human score should identify the assessor, rubric, supporting observations, and review status. A model-generated score should additionally retain prompt context, model/execution provenance, source Results, and human review. In this book all such roles are explicitly fictional.

3. Bob and Carol can supply available numeric values for the aggregate while Alice's cell remains missing or abstained. The analysis can therefore resolve the aggregate. The report guide checks the full expected participant grid and retains a missing-performance blocker. Numerical resolvability and complete handoff coverage are different conditions.

4. Updating only Alice's copy makes the aggregation combine a revised value with two old ones. If the correction is a shared quote, that mixture is not the intended updated fact. Update all common copies and preserve the revision's provenance. A deliberately perspective-specific estimate would be a different scenario.

## Chapter 4: weights

### Questions

1. Under Alice's authored swing interpretation, compare the full flexibility swing with the full cost swing. Explain why the result is about ranges, not intrinsic importance.
2. Compute the global weights in the two-child Financial example. What changes if the raw child allocations become six and two?
3. Reproduce the raw-median change after Bob multiplies his allocations by ten. Explain why his personal normalized weights remain fixed while the pooled weights change.
4. Write one question that could reveal an interaction between commute and another aspect of the office decision. State what this would challenge in the additive model.

### Worked answers

1. Under Alice's authored swing interpretation, the full flexibility improvement has weight 0.15 and the full cost improvement 0.30, so the former carries half the modeled value of the latter. The comparison concerns a 43-point flexibility swing and a 230-thousand-dollar annual saving. It does not say that flexibility is intrinsically half as important as money in every decision.

2. Financial's root weight is 0.4. Rent receives $0.4(3/4)=0.3$ and Services $0.4(1/4)=0.1$; Commute receives 0.6. Replacing three and one with six and two leaves the child proportions and global weights unchanged for that individual allocation.

3. Bob's rescaled root entries are 200, 350, 300, and 150. Componentwise medians with Alice and Carol become 40, 25, 30, and 15. Their sum is 110, giving proportions $40/110$, $25/110$, $30/110$, and $15/110$. Bob's own root total becomes 1000, preserving his normalized shares 0.20, 0.35, 0.30, and 0.15. The difference demonstrates aggregate-raw-then-normalize semantics.

4. Ask whether the value of reducing commute from 52 to 28 minutes is the same under occasional and daily attendance, or whether a quality improvement changes value when travel is already burdensome. A changed preference comparison may challenge the current fixed scenario or an additive independence assumption. It does not automatically tell us which replacement model is best.

## Chapter 5: additive value

### Questions

1. Reproduce Downtown's exact fraction and the three-stage rounding sequence. Explain why both calculations are useful.
2. Calculate Midtown's normalized commute and cost values using the baseline extrema. Use the contribution table to reconcile its total.
3. Identify which normalization anchors change when Current Office is removed. Explain why the candidate performance facts have not changed.
4. Construct a two-criterion, equal-weight example with equal additive scores and different performance profiles. State what the equality means and what it does not establish.

### Worked answers

1. Downtown has contributions $0$, $0.25$, $0.30$, and $0.15(10/43)$. The exact sum is $503/860$, about 0.584883721. The package rounds flexibility's normalized value to 0.232558 and its contribution to 0.034884, producing {{value:downtown}}. The exact fraction checks the model; the rounded reconstruction checks the saved implementation sequence.

2. Midtown's normalized commute is $(52-35)/24=17/24$. Its normalized cost is $(620-500)/230=12/23$. Multiply by 0.25 and 0.30 respectively, applying the documented intermediate rounding, then add quality and flexibility contributions from the generated table. The saved total is {{value:midtown}}.

3. Removing Current raises the quality minimum from 68 to 72 and the flexibility minimum from 45 to 55. Cost and commute endpoints stay fixed. The candidates' raw inputs have not changed, but the observed normalization function has. The generated reference comparison shows the realized scores; it does not claim a rank reversal merely because scores changed.

4. With equal weights on two normalized criteria, profiles $(1,0)$ and $(0,1)$ both score 0.5. They differ completely in their performance mix. Equality means the model values the two contributions equally in total, not that the profiles are identical or that every stakeholder is indifferent.

## Chapter 6: thresholds

### Questions

1. Explain the difference between a 45-minute absolute commute screen and a 20-minute pairwise commute veto.
2. Calculate commute concordance and discordance for disadvantages of three, eight, fourteen, and twenty minutes.
3. Set $p=q=3$ in a teaching calculation. Compare a loss of exactly three minutes with a loss just above it. Repeat for $v=p=8$.
4. Explain what remains operative when flexibility veto is disabled. Why is that different from assigning the criterion zero weight?

### Worked answers

1. A 45-minute absolute screen evaluates each office against a fixed requirement. A 20-minute veto compares one office's commute loss against another office. The former can exclude Suburban from eligibility; the latter may block some directional assertions while leaving others possible.

2. With $q=3,p=8,v=20$, losses of 3, 8, 14, and 20 have concordances 1, 0, 0, and 0. Their discordances are 0, 0, $(14-8)/(20-8)=0.5$, and 1. Lack of concordance occurs before full opposition.

3. When $p=q=3$, concordance is one at a loss of exactly three and zero just above it. When $v=p=8$, discordance is zero at exactly eight and one just above. These are step conventions, not interpolation with a zero denominator.

4. Disabled veto removes flexibility discordance while its q/p concordance and weight remain active. A zero weight would remove its contribution to weighted coalition support, but veto handling is a separate mechanism in this implementation. The two interventions should not be conflated.

## Chapter 7: outranking

### Questions

1. Reproduce Current against Downtown from the raw performance table through credibility. Identify which discordance actually applies a penalty.
2. Explain the full-veto result for Downtown and Suburban in both directions. Identify the different opposing criteria.
3. A pair has credibilities 0.82 and 0.68. Classify it at cutoffs 0.65, 0.75, and 0.85. Explain why a cutoff is not a confidence level.
4. Explain why displaying only a rounded two-decimal heatmap can be insufficient to reconstruct a cutoff-boundary result. Identify the archived precision used by the implementation.

### Worked answers

1. Current's partial concordances against Downtown are 1, 0, 0, and 0.5, yielding $C=0.375$. Commute discordance is $1/6$ and quality discordance 0.45. Only the latter exceeds $C$. Credibility is $0.375(0.55/0.625)=0.33$. The saved matrix verifies that result.

2. Downtown's cost loss against Suburban is 230, above the cost veto 175. Suburban's commute loss against Downtown is 24, above the commute veto 20. Each direction faces full opposition on a different criterion. Neither zero implies that the office has no strengths.

3. At cutoff 0.65, values 0.82 and 0.68 both reach the cutoff, so the relation is mutual support. At 0.75 it is one-way support in the 0.82 direction. At 0.85 it is incomparable. These are changes in acceptance of modeled arguments, not statistical confidence statements.

4. A two-decimal display can conceal which side of a cutoff the saved value occupies. The package compares six-decimal credibility with the requested cutoff, including equality. Preserve that precision and exact cutoff in the artifact binding, even when the presentation uses fewer digits.

## Chapter 8: ranking

### Questions

1. Trace the baseline graph layers including Current Office. Explain why an earlier layer does not imply every possible strict pairwise comparison with a later layer.
2. Reproduce the cycle-with-downstream fallback and identify why D joins the same group. Contrast it with what a strongly connected component decomposition would distinguish.
3. Write one sentence each for additive equality, mutual support, incomparability, and same-rank grouping.
4. Draft a short recommendation from the baseline that acknowledges the additive comparison and accurately names the package ranking approximation.

### Worked answers

1. The first full graph layer contains all three candidates, each without an incoming strict edge. Current follows after they are removed. Downtown's earlier layer does not imply it strictly outranks Current: their pair is incomparable. Rank groups summarize the graph routine rather than supplying every pairwise claim.

2. In A→B→C→A with C→D, every node has an incoming strict edge. The fallback therefore returns A/B/C/D together. A strongly connected component decomposition would distinguish the A/B/C cycle from downstream D; the package routine does not perform that decomposition.

3. Additive equality means equal computed scalar value. Mutual support means both credibilities reach the cutoff. Incomparability means neither does. Same-rank grouping means the ranking routine placed alternatives together, for a reason that must be checked in the relations or fallback behavior.

4. A truthful paragraph can retain the three offices as an unresolved primary shortlist, describe the cost/commute/quality/flexibility tradeoffs, and report Downtown's additive advantage conditionally. It must call the ranking the package's simplified outranking ranking and avoid a claim of equal preference or classical distillation.

## Chapter 9: perspectives

### Questions

1. Explain the difference between `--participant bob` and `--weights-from facilitator:bob`. Give a case in which their results would differ.
2. Why does a componentwise median vector not demonstrate stakeholder consensus? Design a short follow-up question using a concrete tradeoff.
3. Describe the current handling of one disabled and two enabled commute vetoes. State the warning that must be retained.
4. A new participant joins a later session. Explain why the analyst should inspect the resolution cohort instead of assuming the first session controls subsequent analysis.

### Worked answers

1. `--participant bob` resolves weights, performance, and thresholds from Bob. The weights-only option uses his allocations while leaving the other components under their separately specified aggregation. The commands differ when Bob's performance or thresholds differ from the pooled values. The shared baseline intentionally makes some component comparisons coincide.

2. A componentwise median can combine entries from different people and then renormalize them. No participant need have supplied the resulting vector. Ask whether the decision owner accepts a concrete swing comparison implied by it, and retain disagreement if the answer is no.

3. Disabled veto components are excluded from the numeric veto aggregate. The remaining two commute vetoes of 20 resolve to 20, and `mixed_veto` is retained. This does not demonstrate unanimity, nor is it an explicit majority-vote model.

4. Sessions annotate records. They do not automatically restrict the analysis cohort. Inspect registered participants, current entries, and the actual resolution settings after a new participant joins.

## Chapter 10: robustness

### Questions

1. Compute the noncost weights when the cost weight is 0.40. Verify that all four sum to one.
2. Locate the adjacent cost-grid points that bracket the Downtown–Midtown switch in your executed build. Explain why this is not a confidence interval.
3. Explain why a strict-outranking count can increase over part of a rising-cutoff sequence even though accepted directional support can only be lost.
4. Explain why Downtown's corrected quote can leave its normalized cost at zero and reduce another office's normalized score. Propose a way to communicate the original-unit benefit clearly.

### Worked answers

1. At cost weight 0.40, the remaining total is 0.60. Commute receives $0.60(0.25/0.70)=3/14$, quality $0.60(0.30/0.70)=9/35$, and flexibility $0.60(0.15/0.70)=9/70$. Together with $2/5$ for cost, these sum to one.

2. Inspect `weight_grid.w300.weighted-sum` and `weight_grid.w325.weighted-sum` in the executed result index to identify the adjacent sign change for the edition baseline. A grid bracket describes two chosen model settings. It is not a sampling interval and does not assign a probability to the preference parameter.

3. A mutually accepted pair has no strict `outranks` label because both directions reach the cutoff. If the weaker direction falls below a higher cutoff, the stronger direction becomes strict one-way support. Thus the strict-label count can rise while the total count of accepted directions falls.

4. Downtown remains the observed most expensive office after the correction, so its cost value remains zero. The range contracts and changes competitors' normalized positions. Report the raw saving alongside the scores and explain that normalization uses the active observed set. Do not imply that an unchanged relative endpoint means no cost benefit.

## Chapter 11: assessment

### Questions

1. Derive the expected interview and answer counts for three participants, four alternatives, and two selected criteria. Explain how an interview can exist while one of its cells is missing.
2. Inspect `jobs-inspection.json` in an optional build. Identify exactly where the rubric enters the prompt context.
3. Explain why a native Results package with the right answer count can still be invalid. Use the duplicate and unknown-identity exercises.
4. Draft provenance text for a model-assisted quality assessment that does not imply a human workshop or an observed market measurement.

### Worked answers

1. Twelve participant-alternative interviews each answer two questions, giving 24 expected cells. An interview missing one question can preserve the interview count while reducing answer coverage. Both levels of coverage are worth inspecting.

2. The rubric is included in the alternative description carried by EDSL scenarios, a field interpolated by the generated question. The criterion description alone is not guaranteed to reach the current prompt. Inspect the saved survey and scenarios rather than relying on the source author's intention.

3. A package can contain duplicate recognized cells or answers attributed to an unknown identity even when its raw count looks plausible. Ingestion checks identity and uniqueness as well as completeness. The optional exercises retain actual nonzero failures and verify unchanged prior performance and manifest files.

4. Suitable provenance identifies the answer as model-assisted, names its prompt and source Results artifact, states the rubric and evidence context, and describes human review. It should not imply that the named fictional Agent is a consenting human respondent or that its answer is a market observation.

## Chapter 12: recommendation

### Questions

1. Rewrite the executive recommendation for a decision owner who explicitly adopts the additive model as primary. Explain what primary-selection event and narrative changes would be needed.
2. Identify one sentence in the memorandum that depends on a modeling assumption, one that reports a computed result, and one that states a scope limitation.
3. Write a follow-up plan separating evidence collection from preference elicitation. Name the result or comparison each task would help interpret.
4. Choose a different decision and draft a one-page brief using the reusable workflow. Identify one reason the office criteria should not be copied unchanged.

### Worked answers

1. If the decision owner adopts the additive model as primary, explicitly select the corresponding saved analysis with `analyze primary set <analysis-id>` or run a new explicitly primary analysis with the adopted settings. Rewrite the recommendation around its conditional Downtown preference, preserving outranking as comparison evidence and explaining the adoption. Do not simply relabel the last run in prose.

2. The linear observed-range value interpretation is a modeling assumption. Downtown's generated additive score is a computed result. Renewal's unavailability and the exclusion of moving costs are scope statements. A strong memorandum distinguishes all three rather than presenting them as equally empirical facts.

3. Evidence tasks could include a subgroup commute analysis and contract review for flexibility. Preference tasks could revisit swing comparisons and the meaning of commute veto. Each should name the uncertainty or judgment it addresses and the comparison it could change. There is no requirement that every follow-up produce a different winner.

4. For another decision, specify the owner, horizon, feasible alternatives, constraints, criteria, evidence, preference elicitation, primary model, robustness questions, and narrative handoff. Office criteria should not be copied merely because the software accepts them. Their relevance depends on the new decision's objectives and consequences.

## Artifact review

### Question

Choose one sentence from Chapter 12 that reports an additive value. Locate its stable insert, result-index key, analysis ID, result field, command index, and input snapshot. Then locate the contribution table and reconstruct the total. Repeat with an outranking relation, tracing its credibility and exact cutoff.

### Worked answer

For Downtown’s additive value, follow the manuscript insert to `baseline.weighted` in `results.json`, then open the indexed saved analysis. Its `scores` and `weighted_contributions` fields supply the total and its decomposition. The entry’s command index identifies the exact CLI invocation and input-state hashes in `commands.json`. For the primary outranking claim, begin at `baseline.outranking`, inspect the ordered pair in `credibility` and `relations`, and read the indexed requested cutoff. Use the recorded IDs from this build, since another build creates different IDs.

## Topic index for text readers

| Topic | Main discussion |
| --- | --- |
| Abstention and missing cells | [Evidence](#evidence), [Assessments](#assessments) |
| Preference relations and Pareto dominance | [Decision foundations](#decision) |
| Additive separability and marginal tradeoffs | [Weights](#weights) |
| Scale invariance and changing anchors | [Additive model](#additive) |
| Analytical crossings and weight regions | [Robustness](#robustness) |
| Value under certainty and utility under risk | [Robustness](#robustness) |
| Additive value and compensation | [Additive model](#additive) |
| Aggregation and consensus | [Weights](#weights), [Perspectives](#perspectives) |
| Classical distillation | [Ranking](#ranking), [Mathematical appendix](#appendix-math) |
| Concordance and credibility | [Outranking](#outranking) |
| Cutoff and deterministic grids | [Robustness](#robustness) |
| Evidence and provenance | [Evidence](#evidence), [Artifact map](#appendix-artifacts) |
| Hierarchy and swing ranges | [Weights](#weights) |
| Primary selection and reporting | [Recommendation](#recommendation) |
| References and eligibility | [Decision](#decision), [Additive model](#additive) |
| Rubrics and scale meaning | [Criteria](#criteria) |
| Veto and feasibility screens | [Thresholds](#thresholds) |

## Bibliography for text readers

Ralph L. Keeney and Howard Raiffa. *Decisions with Multiple Objectives: Preferences and Value Trade-Offs*. Cambridge University Press, 1993. [Chapter 3 publisher record](https://www.cambridge.org/core/books/abs/decisions-with-multiple-objectives/tradeoffs-under-certainty/63531BB0093A8674D12FE2A6F9FF88B4). Formal further reading on tradeoffs under certainty; this edition does not assert a theorem from publisher-summary text.

Department for Communities and Local Government. *Multi-criteria analysis: a manual*. 2009. ISBN 9781409810230. [Official publication and full text](https://www.gov.uk/government/publications/multi-criteria-analysis-manual-for-making-government-policy). The range-sensitive swing-weight discussion is on printed pp. 63–64.

José Figueira, Vincent Mousseau, and Bernard Roy. “ELECTRE Methods.” In *Multiple Criteria Decision Analysis: State of the Art Surveys*, 2005, pp. 133–162. DOI 10.1007/0-387-23081-5_4. [Author-hosted chapter](https://www.lamsade.dauphine.fr/mcda/biblio/PDF/JFVMBR2005.pdf). The inspected full chapter has 30 pages; some catalogs give an inconsistent shorter page range. Credibility and the exploitation discussion are on printed pp. 145–146.

Bernard Roy. “ELECTRE III: Un algorithme de classements fondé sur une représentation floue des préférences en présence de critères multiples.” *Cahiers du Centre d'Études de Recherche Opérationnelle* 20(1), 1978, pp. 3–24. [Author-hosted scan](https://www.lamsade.dauphine.fr/mcda/biblio/PDF/BR-Cahiers-CERO1978.pdf). The qualification and distillation outline uses the visually inspected printed pp. 18–21; the scan's file-page count differs from printed pagination.

José Rui Figueira, Salvatore Greco, Bernard Roy, and Roman Słowiński. “An Overview of ELECTRE Methods and their Recent Extensions.” *Journal of Multi-Criteria Decision Analysis* 20, 2013, pp. 61–85. DOI 10.1002/mcda.1482. [Publisher record](https://onlinelibrary.wiley.com/doi/10.1002/mcda.1482). Further reading; detailed algorithm claims in this edition use the inspected sources above and recorded package implementation.

George E. Apostolakis. *Multiattribute Utility Theory*. MIT OpenCourseWare, Engineering Risk-Benefit Analysis, lecture DA 6, Spring 2007. [Lecture and slides](https://ocw.mit.edu/courses/esd-72-engineering-risk-benefit-analysis-spring-2007/resources/da6/). Slides 3 and 6–14 distinguish comparisons under certainty and independence assumptions involving lotteries.
