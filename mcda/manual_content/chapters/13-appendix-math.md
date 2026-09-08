\appendix

# Mathematical notation and derivations {#appendix-math}

This appendix collects the objects used in the main text and separates the package calculation from the classical method outline. The office numbers remain fictional. Equations derived from the declared inputs can be checked by hand; saved software results remain bound to their analysis IDs.

## Notation glossary

| Symbol | Meaning | Range or unit |
| --- | --- | --- |
| $A,J$ | Feasible action set and criterion index set | Finite sets |
| $\succeq$ | At-least-as-good preference relation | Ordered pairs of alternatives |
| $u_j(x_j)$ | General single-criterion value under certainty | Anchored to 0–1; linear only in the package example |
| $R_j$ | Observed range $M_j-m_j$ | Original criterion unit |
| $\mathcal W$ | Nonnegative normalized weight simplex | Weights sum to one |
| $a,b$ | Alternatives being compared | Registered IDs or declared teaching nodes |
| $j$ | Leaf criterion index | Cost, commute, quality, flexibility |
| $g_j(a)$ | Raw performance | Criterion's original unit |
| $m_j,M_j$ | Observed minimum and maximum | Across all registered alternatives |
| $z_j(a)$ | Normalized performance value | 0–1 in the current observed set |
| $w_j$ | Resolved global leaf weight | Nonnegative; baseline sums to one |
| $V(a)$ | Additive modeled value | Sum of weighted normalized contributions |
| $q_j$ | Indifference threshold | Nonnegative criterion difference |
| $p_j$ | Preference threshold | At least $q_j$ |
| $v_j$ | Veto threshold, if enabled | At least $p_j$ |
| $\delta_j(a,b)$ | Oriented difference, positive for A's advantage | Original criterion difference |
| $c_j(a,b)$ | Partial concordance | 0–1 |
| $C(a,b)$ | Global concordance | Weighted average of partial concordance |
| $d_j(a,b)$ | Discordance | 0–1 |
| $\sigma(a,b)$ | Credibility | Concordance after opposition penalties |
| $\lambda$ | Package acceptance cutoff | Greater than 0.5, at most 1 |

The symbols $q$ for indifference and $Q$ for classical qualification below are different objects. Qualification counts significant relations during exploitation; it is not an input performance threshold. Likewise, the changing classical separation level is not the one fixed acceptance cutoff used by this package's graph routine.

## Additive value under certainty

The office analysis concerns deterministic performance inputs at one stated scenario. We use modeled value rather than utility because no lottery preferences or stronger expected-utility interpretation are elicited. A deterministic sum may be useful without claiming that its numerical values can be averaged over risky outcomes as utilities.

Write a linear normalized value as an intercept plus a slope times raw performance. For a maximizing criterion with nonzero span,

$$z_j(a)=-\frac{m_j}{M_j-m_j}+\frac{1}{M_j-m_j}g_j(a).$$

For a minimizing criterion, the slope changes sign and the intercept becomes $M_j/(M_j-m_j)$. Holding observed anchors fixed, the additive difference between two alternatives is the sum of their weighted normalized differences. Intercepts cancel in that pairwise score gap. The slope contains both a criterion weight and its range, which is why a weight cannot be interpreted independently of the scaling convention.

If one raw criterion undergoes a positive affine transformation $g'_j=\alpha g_j+\beta$ with $\alpha>0$, its new extrema are $\alpha m_j+\beta$ and $\alpha M_j+\beta$. Substitution cancels the common offset and positive scale factor in normalization. The unrounded normalized values are unchanged. The executable teaching check converts cost to dollars with a common offset and verifies the saved scores away from rounding concerns.

A negative scale factor would reverse order and require a direction change; it is outside that invariance claim. An inconsistent transformation applied only to some alternatives is a change of data, not a unit conversion. Thresholds are differences, so a positive affine performance transformation multiplies $q,p,v$ by $\alpha$ and does not add $\beta$.

## Hierarchical weights as a path product

Let $r_{k}$ denote a resolved raw allocation to child $k$ within a sibling set $S$. Its normalized local share is $\ell_k=r_k/\sum_{h\in S}r_h$. A leaf's global weight is the product of local shares along its root-to-leaf path. When sibling shares sum to one and the tree is complete, the leaf weights sum to one by repeated distribution of each parent's mass among its children.

For the two-child example, Financial receives 0.4 of total mass. Rent takes three-quarters of that and Services one-quarter. Commute receives the remaining 0.6 directly at the root. Expanding the parent contribution yields $0.4(0.75z_{rent}+0.25z_{services})+0.6z_{commute}$, equivalent to global weights 0.3, 0.1, and 0.6.

This algebra does not justify the grouping or the allocations. Nonoverlapping criterion definitions and range-aware preferences remain necessary. It explains why multiplying along a path is the relevant computation once the hierarchy has been adopted.

## Credibility boundary conventions

The main text derives partial concordance and discordance using the package's sign convention. The table records equality cases explicitly.

| Case | Concordance or discordance outcome |
| --- | --- |
| $\delta=-q$ | Concordance one |
| $\delta=-p$, with $p>q$ | Concordance zero |
| $p=q$, loss exactly $p$ | Concordance one |
| $p=q$, loss greater than $p$ | Concordance zero |
| Loss exactly $p$ | Discordance zero |
| Loss exactly $v$, with $v>p$ | Discordance one |
| $v=p$, loss exactly $p$ | Discordance zero |
| $v=p$, loss greater than $p$ | Discordance one |
| Veto disabled | Discordance zero at every loss |

For $C<1$, each included penalty factor lies between zero and one because it applies only when $d>C$. A full discordance $d=1$ supplies a zero factor and eliminates credibility. A discordance no larger than $C$ does not change credibility in the current product. This explains why moderate opposition may remain visible in a criterion calculation without reducing the final index.

The result matrices round concordance and credibility to six decimals. Relation construction compares the rounded credibility with the requested cutoff. A theoretical value just below a cutoff can round up to it. Boundary-sensitive claims should therefore inspect the exact saved precision and convention. The baseline's equality comparison at 0.75 is explicitly checked rather than inferred from a two-decimal figure.

## Classical distillation: source-linked procedural outline

This subsection explains theory and is **not executed as MCDA's ranking algorithm**. Roy's original [1978 paper, printed pp. 18–21, equations 10–14 and Sections III.2.2–2.4](https://www.lamsade.dauphine.fr/mcda/biblio/PDF/BR-Cahiers-CERO1978.pdf) gives the qualification, separation, refinement, and stopping rules summarized here. The author-hosted scan has discontinuous printed pagination; these references use the numbers printed on the inspected pages. The later Figueira, Mousseau, and Roy chapter describes the two opposite preorders and their intersection.

Let $B$ be the remaining set and $s$ a stated discrimination function on credibility levels. At level $L$, count a significant directed relation from A to B only when its credibility exceeds $L$ and exceeds the reverse credibility by more than $s$ evaluated at the forward credibility. Qualification $Q$ is significant outgoing count minus significant incoming count. This additional comparison between opposite credibilities differs from simply accepting every edge above a fixed cutoff.

Define a separation operator as the greatest credibility strictly below a stated limit within the current subset, or zero if none exists. A distillation begins with the subset's maximum credibility and lowers the level through this separation operation after subtracting discrimination. At each step descending refinement keeps maximal qualification; ascending refinement keeps minimal qualification. Refinement ends when the level is zero or the retained subset contains one alternative. The resulting class is removed from the starting remaining set before the next distillation in that direction.

```text
INPUT: credibility matrix, discrimination function s, direction
remaining := all alternatives
classes := empty sequence
while remaining is not empty:
    D := remaining
    L := maximum credibility within D
    repeat:
        L := greatest credibility in D strictly below L - s(L), else 0
        construct significant directed relations within D at level L
        Q(a) := outgoing count(a) - incoming count(a)
        D := alternatives with maximal Q, if descending
             alternatives with minimal Q, if ascending
    until L = 0 or D contains one alternative
    append D to classes and remove D from remaining
return classes, reversing ascending extraction order for best-to-worst display
```

This outline omits optional early truncation of the ranked set and follows a complete-set presentation. A production implementation would need explicit diagonal conventions, discrimination admissibility, floating-point boundaries, and independent reference cases. None of these steps is silently substituted into the current package. Its `ascending` and `descending` fields still copy the fixed-cutoff graph grouping described in Chapter 8.

## A small independent classical illustration

Consider a declared three-node teaching matrix with forward credibilities $\sigma(A,B)=0.9$, $\sigma(A,C)=0.8$, and $\sigma(B,C)=0.7$. The reverse values are 0.1, 0.1, and 0.2, respectively. Use constant discrimination $s=0.15$. These values are constructed for this explanation, not obtained from the office CLI.

The first maximum is 0.9. The greatest credibility strictly below $0.9-0.15=0.75$ is 0.7, so the first separation level is 0.7. Significant accepted directions are A to B and A to C; B to C is exactly at the level and is excluded by the strict inequality. Qualifications are 2, -1, and -1 for A, B, and C. Descending extraction therefore selects A immediately.

With B and C remaining, the maximum is 0.7. The greatest credibility below 0.55 is 0.2. B significantly outranks C at that level, yielding qualifications 1 and -1. Descending extraction selects B, then C. The complete descending order is A, B, C.

Ascending refinement initially keeps B and C, the two lowest qualification nodes. Lowering the level within that retained subset from 0.7 again gives 0.2. C then has the lower qualification and is extracted first from the bottom. Repeating on A and B extracts B before A. Reversing the bottom-up extraction yields A, B, C. In this constructed example the two displayed preorders coincide. The checked arithmetic includes the significant edges and qualification vectors; it does not claim that an office analysis executed this procedure.

The intersection operation can be understood without another distillation calculation. Suppose one independently supplied best-to-worst preorder is A, B, C and the other is B, A, C. A and B are ordered oppositely, so neither is at least as good as the other in both preorders. Both remain above C. This is an illustration of intersection, not a claim that those two preorders came from the preceding matrix.

## Source and claim map

| Chapters or claims | Authority used | What was verified |
| --- | --- | --- |
| Brief, criteria, evidence | Authored case; ordinary decision modeling | Input definitions and software records |
| Swing ranges | DCLG manual, printed pp. 63–64 | Full text on range-sensitive swing comparisons |
| Preference independence | DCLG manual, Section 5.4.4.4, printed p. 36 | Full-text assumptions; main text proves the forward additive implication |
| Utility under risk | Apostolakis, MIT lecture DA 6, slides 3 and 6–14 | Preference independence distinguished from lottery independence |
| Mathematical consequences | Derivations in Chapters 1, 2, 4, 5, 7, 9, and 10 | Dominance, scale recoding, marginal tradeoffs, credibility bounds, aggregation identities, and weight-region geometry |
| Certainty and tradeoffs | Keeney and Raiffa, Chapter 3 | Publisher chapter record; no theorem asserted from an inaccessible full text |
| Credibility construction | Figueira, Mousseau, Roy, printed pp. 145–146 | Equations and explanation visually inspected |
| Classical distillation | Roy 1978, printed pp. 18–21 | Qualification, separation, refinement and stopping equations visually inspected |
| Package algorithms | Included Python source hashes | Constant thresholds, rounding, graph fallback, aggregation order |
| Numerical exhibits | Saved CLI results and independent checks | Baseline anchors, invariances, scenarios, provenance bindings |
| Recent ELECTRE extensions | Figueira and colleagues, 2013 | Publisher metadata; further reading only |

The government manual's [discussion of swing weights on pp. 63–64](https://assets.publishing.service.gov.uk/media/5a790545e5274a2acd18b975/1132618.pdf) is a useful practical companion: comparison concerns the value of a defined worst-to-best change. Our office worksheet and its numbers are original. The formal literature should be consulted before extending this teaching model into theorem-level claims or a new ranking implementation.
