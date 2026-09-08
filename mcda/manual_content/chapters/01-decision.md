# Frame a decision and create a project {#decision}

An MCDA project represents a decision under explicit assumptions. Before calculating, establish who owns the decision, what actions are feasible, which consequences matter, and what form of answer will be useful. A recommendation, a shortlist, and an ordering serve different purposes. A precise score can answer the wrong question when the brief leaves those purposes unclear.

## Write the brief before the model

A decision brief should identify the owner, the decision horizon, the available actions, feasibility conditions, and the evidence needed to compare them. It should also name exclusions. An equipment comparison based on annual operating cost might omit acquisition and disposal costs; a software comparison might assume that migration is already feasible. Those boundaries determine what the eventual recommendation can support.

Distinguish an objective from a constraint. Lower cost can be an objective over feasible options; an authorized spending ceiling can exclude an option before scoring. An attractive value on another criterion does not automatically waive that ceiling. Record a conditional option explicitly if the decision owner is willing to consider changing a constraint.

## Choosing, ranking, and sorting

Choosing narrows a set to one action or a small subset worth further attention. Ranking organizes actions into an order, potentially allowing ties or unresolved relations. Sorting assigns actions to predefined categories such as suitable, revise, or reject. These tasks can share inputs while using different rules. A ranking table does not automatically implement a sorting policy, and an absolute eligibility rule is not a preference weight.

Suppose the organization has an inviolable legal occupancy requirement. Giving compliance a large weight would permit excellent performance elsewhere to offset a failure in an additive model. Screening makes the requirement explicit before comparison. Conversely, a preference for shorter travel need not be elevated into a hard constraint merely because it is important. We will later express pairwise opposition through a commute veto, which has a different meaning again.

The boundary between an objective and a constraint deserves discussion. If the budget ceiling can be raised with approval, it is not physically impossible to exceed it. But the analyst still needs to know whether approval is within the current decision scope. An option that depends on a different budget authorization can be recorded as a conditional scenario, rather than silently entering the feasible set.

## Alternatives, consequences, and preference relations

Let $A$ be a finite set of feasible actions, and let $J=\{1,\ldots,n\}$ index the criteria. Each action has a consequence vector

$$g(a)=(g_1(a),\ldots,g_n(a)),\qquad a\in A.$$

The entries can have different units and preferred directions. This vector describes performance. A preference relation expresses how the decision owner compares consequences. Write $a\succeq b$ for “A is at least as good as B.” Strict preference means $a\succeq b$ and not $b\succeq a$; indifference means both hold. If neither holds, the pair is incomparable under the relation being used.

A relation is **complete** if every pair can be compared in at least one direction. It is **transitive** if $a\succeq b$ and $b\succeq c$ imply $a\succeq c$. A complete, transitive relation is a weak order. On a finite set it can be represented by scalar values: assign the same number to each indifference class and increasing numbers to successively preferred classes. Conversely, a relation defined by

$$a\succeq_V b\quad\Longleftrightarrow\quad V(a)\ge V(b)$$

is complete and transitive because the ordinary ordering of real numbers has those properties. This elementary argument explains what any scalar score commits us to. It does not explain how to construct an additive score from several criteria.

Outranking starts with a different object: a directional relation supported by criterion-level comparisons. It can retain incomparability and need not be transitive. A ranking procedure may subsequently organize that relation, but the extra step cannot be mistaken for the original evidence. Chapter 7 constructs the relation; Chapter 8 examines its exploitation.

## Pareto dominance before preference weights

Orient each criterion so that larger is better: use $h_j(a)=g_j(a)$ for a maximizing criterion and $h_j(a)=-g_j(a)$ for a minimizing one. Alternative A Pareto-dominates B when

$$h_j(a)\ge h_j(b)\quad\text{for every }j,\qquad
h_k(a)>h_k(b)\quad\text{for at least one }k.$$

The nondominated set contains actions for which no other feasible action satisfies this condition. This comparison requires directions and comparable evidence, but no tradeoff weights. If two actions each improve on the other somewhere, dominance alone leaves their comparison unresolved.

Here is a direct consequence useful for checking an additive model. Suppose each single-criterion value is nondecreasing in oriented performance and every weight is nonnegative. Under dominance, every term in $V(a)-V(b)$ is nonnegative, so the total is nonnegative. It is strictly positive if at least one strict performance advantage produces a strict value gain on a positively weighted criterion. Zero weights or flat value functions can instead produce a tie. Rounded software scores can also conceal a sufficiently small strict gap.

Apply this reasoning to the modeled criteria and the feasible candidate set. It does not establish that the criteria capture every relevant consequence. Nor does it imply that removing a dominated or reference row from an observed-range normalization leaves all other comparisons unchanged: the set used to define the scales is another part of the model.

## What belongs in an MCDA project

The project holds several kinds of record. Keeping their meanings distinct makes revisions interpretable: correcting a performance estimate changes the evidence, while revising a weight changes the preference model.

| Record | Meaning | Example outside the running case |
| --- | --- | --- |
| Participant | A perspective whose inputs can be retained and examined | Procurement or engineering |
| Alternative | An action to compare; a reference can supply a benchmark | A supplier offer or the incumbent contract |
| Criterion | An operational dimension with units and a preferred direction | Delivery time in days, lower preferred |
| Performance | A participant-associated assessment of an alternative on a criterion | A documented delivery estimate |
| Weight | A parameter with a method-specific preference meaning | Value of a full delivery-time improvement in an additive model |
| Threshold | A criterion-level distinction or opposition parameter | A delivery disadvantage that defeats pairwise support |
| Analysis | A saved result under particular inputs and a declared role | Primary result or a sensitivity comparison |

The same organization can have several projects, each with a separate brief and evidence. Within a project, compare results by their declared roles and recorded inputs. A later run need not be more authoritative than an earlier primary analysis.

## Worked example: the office case

Our fictional organization, the Harbor Research Cooperative, must relocate for a three-year occupancy. Its executive director owns the eventual decision. Alice Rivera contributes an operations perspective, Bob Chen an engineering perspective, and Carol Singh a finance perspective. The names help us follow different judgments; they are not recruited respondents or representatives of a sampled population.

The decision horizon is the next three occupancy years. The workforce scenario holds 60 staff and a common three-day weekly office pattern fixed. All three candidate offers are assumed to have enough usable space for 45 concurrent occupants, a comparable move-in date, and the required basic accessibility and safety approvals. These are fictional screening assumptions, not assessments performed by this book. If one fails in a real application, its consequences must be addressed before treating the offer as feasible.

The occupancy budget screen is 650 thousand constant US dollars per year. All candidate offers pass it. Annual cost includes a simplified comparable recurring occupancy bundle, including rent and ordinary services. Moving costs, financing, tax consequences, unusual fit-out expenses, and residual values are excluded. We do not turn a three-year office decision into a complete financial appraisal by multiplying one annual number by three. The simplification lets us isolate preference modeling; a real brief should revisit exclusions that could discriminate among offers.

The current office cannot be renewed. It remains a benchmark because the decision owner understands it. That familiarity helps interpret proposed improvements and losses, but it does not make staying an available action.

## What the worked example will demonstrate

Here is the eventual recommendation in miniature. Under the declared primary outranking model, the three candidate offices remain pairwise incomparable at the baseline cutoff. Under the additive comparison, Downtown has the largest modeled value, {{value:downtown}}, followed by Midtown at {{value:midtown}}. A decision owner could favor Downtown if the additive tradeoffs are endorsed. The primary analysis supports retaining an unresolved shortlist while investigating the particular disadvantages and judgments that separate the candidates.

That conclusion is more useful than either an unexplained winner or an unexplained refusal to choose. It identifies what is established under each model and what remains a judgment. The organization can decide whether to gather evidence, renegotiate terms, revise preferences with a recorded reason, or example managerial judgment among the remaining options.

**Judgment required.** Predeclare what would make the analysis useful. In this case, a conditional shortlist and a focused set of follow-up questions are acceptable outcomes. A clean first-to-last ordering is not required.

## Construct the project

The executable `decision` block in Appendix B initializes a new directory and records participants, roles, alternatives, and their types. The complete command is printed once there and is executed by the book builder. The central pattern is:

```sh
mcda init office_choice --description 'Choose an office for three years.'
cd office_choice
mcda participant add alice 'Alice Rivera'
mcda alt add downtown_loft 'Downtown Loft' --type candidate
mcda alt add current_office 'Current Office' --type reference
mcda guide
mcda next
```

These abbreviated teaching lines illustrate the interface; Appendix B supplies the authoritative full block, including the other people and offers. Create the project and enter its directory once. MCDA finds `.mcda/meta.json` in the current directory or the nearest parent, so later commands do not need a project argument. This also works from a subdirectory such as `writeup/`. From elsewhere, use `mcda -C /path/to/office_choice <command>` to select a project explicitly. The builder records the working directory and the executed argv for every command. No project snapshot is silently installed in place of those commands.

{{table:roles}}

The project has a `.mcda/` evidence directory. `guide` describes the state-aware workflow and `next` suggests the appropriate next task. Read their structured envelopes rather than treating success as an empty exit code. The explicit offline path in this book enters authored performance directly; an intermediate assessment suggestion does not authorize external inference.

## The alternative set is part of the model

A reference is excluded from candidate recommendations after calculation. That ordering of operations matters. As Chapter 5 will show, the current office participates in the observed normalization ranges. It can therefore affect candidate additive scores despite being unavailable. In the outranking calculation, adding a reference supplies more pairs; it does not change an existing pair's criterion values, weights, or thresholds.

The `status_quo_available` example keeps the four performance rows and changes Current Office to a candidate. It asks what changes when an action becomes eligible. The `reference_removed` example removes its row altogether by rebuilding three candidates in a fresh project. It asks what changes when a benchmark stops participating numerically. These are different interventions and need different interpretations.

A tempting failure is to describe Current Office's low score as a reason that the organization should move. Relocation is already required by the brief. Its benchmark result can illuminate whether an offer improves the modeled dimensions of the known workplace. It cannot provide the reason that renewal is unavailable, and it cannot convert staying into a live option.

## Before asking for data

Read the brief aloud and test it against a concrete disagreement. If Carol says the three-year horizon omits a large exit payment in year four, has she challenged evidence, scope, or preferences? At this point she has challenged scope. If Bob says a mean commute ignores the burden on a particular team, he has challenged the criteria. Those are valuable objections before anyone spends time debating weights.

For a different decision, write the owner, horizon, feasible actions, exclusions, and desired form of answer in ordinary language. Then inspect whether each can be traced to a model input or a documented boundary. A tidy input schema cannot repair an unclear brief.
