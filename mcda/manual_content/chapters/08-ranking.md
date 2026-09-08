# From pairwise evidence to a ranking {#ranking}

What should we conclude when the evidence does not yield a clean ordering? The credibility matrix and its cutoff relations describe comparisons. A ranking procedure is another modeling step that uses those comparisons to organize alternatives. Different procedures can retain or discard different information. The command name is not enough to establish which one ran.

## The classical distinction

Classical ELECTRE III separates construction of a valued outranking relation from its exploitation. The latter builds descending and ascending preorders through distillation, then uses their intersection to form a partial preorder. The discussion in [Figueira, Mousseau, and Roy, p. 146](https://www.lamsade.dauphine.fr/mcda/biblio/PDF/JFVMBR2005.pdf) makes the two opposite directions explicit. Descending extracts preferred classes from the remaining alternatives; ascending proceeds from the opposite end. Their disagreement can preserve incomparability in the final relation.

The important conceptual point is that these are separate constructions using the valued relation. They are not two names for the same list copied after a single graph pass. Appendix A gives a source-linked procedural outline and a small independently checked intersection example. It is explanatory theory, not a hidden replacement for MCDA's routine.

## What this package does

The current routine first computes the four categorical relations at one fixed cutoff. It repeatedly selects alternatives that are not strictly outranked by any remaining alternative. Those become the next rank group and are removed. When no such alternative exists, it puts *all remaining alternatives* into one group. This is the package's simplified outranking ranking.

The routine treats strict `outranks` edges as the relevant graph edges. Mutual support does not count as a strict edge, and neither does incomparability. An alternative can therefore be placed in the same first group as another for several distinct reasons. To interpret that grouping, return to their pairwise relation.

| Feature | Classical theory at issue | Current package |
| --- | --- | --- |
| Input to exploitation | Valued credibility relation | Relations at one requested cutoff |
| Opposite ranking directions | Separate descending and ascending distillations | One graph-layer sequence |
| Final combination | Intersection of two preorders | Candidate filtering of graph groups |
| Cycle handling | Part of specified distillation procedure | Group all remaining nodes if none is un-outranked |
| Saved `ascending` and `descending` | Names imply separate constructions | Both copy the same sequence |

**In this implementation.** The CLI retains the method name `electre-iii`, but this edition does not claim that the ranking is classical ELECTRE III distillation. The source reference is `mcda/core/electre3.py`, function `_rank_from_relations`.

## Trace the office baseline

At cutoff 0.75, Midtown and Suburban strictly outrank Current. None of the three candidates is strictly outranked by another remaining office. The first graph layer therefore contains Downtown, Midtown, and Suburban. Remove those three; Current is left for the next layer. Candidate filtering removes the unavailable reference from the recommendation, leaving one candidate group containing all three offers.

The explanation of that first candidate group is unusually clear in this case: every candidate pair is incomparable at the chosen cutoff. It would be wrong to summarize the result as the three candidates being equally good. The model has failed to support either direction for each pair, under these thresholds and weights. Equal additive value would mean something else, and in fact their additive values differ.

The same caution applies to comparisons across rank groups. The graph-layer summary does not ensure that every member of an earlier group strictly outranks every member of a later one. Downtown is placed ahead of Current in the full sequence because it has no incoming strict edge, even though their pair is incomparable. A reader who sees only group numbers could mistakenly infer a directional claim absent from the matrix.

## A deliberately constructed cycle

Consider four teaching nodes A, B, C, and D, unrelated to the office performance data. Define strict edges A to B, B to C, C to A, and C to D. The first three form a cycle. D is downstream of the cycle and has no return edge.

{{figure:cycle}}

Every remaining node has an incoming strict edge: A from C, B from A, C from B, and D from C. The package finds no un-outranked node and applies its fallback. The result is one group, A/B/C/D. It does not first identify the strongly connected component A/B/C and place D below it. The book calls the actual core routine on this declared graph and checks the exact group.

This counterexample exposes the breadth of the fallback without pretending it is an office analysis. The graph was deliberately constructed to test a property; it was not found by searching through office scenarios for a dramatic outcome. Its artifact lives under `teaching-checks/ranking_cycle.json` and is identified as a helper call.

A ranking group can therefore contain an incomparable pair, a mutually supported pair, or alternatives grouped by a cycle fallback. The numerical group label does not encode which. Preserve relation labels and explain the specific reason relevant to the result being presented.

## Three kinds of apparent tie

An additive tie is equality of the computed scalar values. It may arise from identical profiles, compensating differences, or the six-decimal precision. Mutual outranking means both directional credibilities reach the chosen cutoff. Incomparability means neither does. Same-rank grouping is an output of the ranking procedure and can include more than one of these pairwise situations.

The distinctions are useful in deliberation. If two alternatives have equal additive values but different profiles, the discussion concerns which compensating bundle the owner prefers or whether the scale is too coarse. If they are incomparable, the discussion concerns why neither comparative argument has enough support. If a cycle fallback grouped them, the discussion should start with the graph structure and the ranking approximation's limits.

## A truthful recommendation from ambiguity

A defensible paragraph for this case says that the primary model leaves all three candidate offices pairwise incomparable at cutoff 0.75. It then identifies the tradeoffs: Downtown's cost, Suburban's commute, and the compromises represented by Midtown. It can report that the additive comparison favors Downtown under linear observed-range scales, while explaining why that is a different answer to a different modeling question.

The paragraph should not claim that the package discovered consensus, that all three offers are psychologically equivalent, or that full classical distillation certified a tie. It should also avoid hiding behind ambiguity. The model identifies specific evidence and preference questions that could resolve or clarify the decision, and Chapter 10 investigates them.
