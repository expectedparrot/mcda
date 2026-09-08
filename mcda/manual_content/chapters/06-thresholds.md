# Preference thresholds and vetoes {#thresholds}

Can an alternative be attractive on several dimensions and still have a disadvantage that blocks a favorable comparison? Weighted sum allows every contribution to participate in a compensating total. Outranking offers a different way to assemble an argument: look for a sufficiently strong supporting coalition and examine whether opposition defeats it.

The assertion we will evaluate is that alternative A is at least as good as alternative B. It is directional. Evidence supporting A against B need not support B against A. The methods in the ELECTRE family distinguish the construction of such an argument from its later use in choosing or ranking alternatives. Figueira, Mousseau, and Roy's [ELECTRE Methods chapter, especially pp. 145–146](https://www.lamsade.dauphine.fr/mcda/biblio/PDF/JFVMBR2005.pdf), supplies the theoretical context for credibility and exploitation. Our office calculations use the constant-threshold formulas and ranking behavior of this specific package.

## Three thresholds, three questions

An indifference threshold $q$ says how small a disadvantage can be before the criterion stops giving full support to the at-least-as-good assertion. A preference threshold $p$ marks the loss at which that criterion's support has fallen to zero, under the ordinary nondegenerate interpolation. A veto threshold $v$ governs severe opposition, rather than merely withholding support.

For commute, $q=3$, $p=8$, and $v=20$ minutes. If A's commute is no more than three minutes longer than B's, commute supplies full concordance with the assertion that A is at least as good as B. Between three and eight extra minutes, support declines linearly. Beyond eight, commute supplies no support. Beyond eight and up to twenty, opposition increases; at the nondegenerate veto boundary, opposition reaches one.

These thresholds are in the criterion's original units. A commute preference threshold of eight minutes cannot be compared numerically with a cost threshold of 75 thousand dollars as though they were the same kind of magnitude. Each belongs to a local comparison on its own scale.

{{table:thresholds}}

All threshold values in the table are authored judgments. Equal baseline thresholds across perspectives simplify the teaching calculation. They do not record an actual agreement about acceptable commute losses or the precision of quality judgments.

## Eliciting the meaning before the number

A useful indifference question asks whether the decision maker can reasonably distinguish two alternatives when the relevant measured or judged difference is small. A preference question asks at what disadvantage that criterion should cease supporting the at-least-as-good assertion. A veto question asks how severe a disadvantage must be before the comparative argument should be opposed even if other dimensions support it.

These questions may be informed by measurement quality, practical significance, and preference judgments. They do not turn the resulting thresholds into confidence intervals. A three-minute indifference threshold is not a statement that a travel estimate has a three-minute standard error. If travel is uncertain, preserve that uncertainty and analyze suitable scenarios; do not silently encode a statistical distribution in a threshold label.

Constant thresholds apply the same numerical tolerances throughout a criterion's scale. A performance-dependent threshold could vary with the level being compared, for example when relative differences are more meaningful at larger values. This edition executes constants only. The reader should distinguish the broader modeling possibility from an option actually available in the current CLI.

## A veto is pairwise

Suppose the organization sets an absolute maximum average commute of 45 minutes. Suburban's 52 minutes fails that screen regardless of the other office against which it is compared. This is a feasibility rule and belongs in the brief or screening process.

The baseline commute veto instead depends on a *difference*. Suburban is 24 minutes worse than Downtown, 17 worse than Midtown, and 14 worse than Current. Its opposition against the at-least-as-good assertion can therefore differ across these comparisons. An alternative can face a veto against one competitor but not another. Calling this an absolute acceptable commute limit would be incorrect.

**Judgment required.** Decide whether severe travel burden should exclude an offer outright or should oppose a particular pairwise comparison. The two choices answer different questions and can produce different eligible sets.

## Inspect the response curves

{{figure:thresholds}}

The horizontal axis is A's disadvantage in one-way commute minutes. Full support is flat through $q$. The solid line then falls to zero at $p$. The dashed discordance line remains zero through $p$, rises toward $v$, and then stays at one. Both curves are constructed independently from the stated teaching formulas and checked at their boundaries against the package helpers.

The picture separates an absence of support from active opposition. At a ten-minute commute loss, commute supplies no concordance but has only modest discordance under the baseline thresholds. Whether that opposition reduces global credibility depends on the overall supporting coalition, as Chapter 7 shows. At a sufficiently severe loss, full opposition can drive credibility to zero.

## Equality and disabled veto

Boundary conventions matter in reproducible examples. The implementation gives full concordance when the oriented difference is exactly $-q$. At exactly $-p$ with $p>q$, interpolation gives zero concordance. When $p=q$, concordance becomes a step: it is one at the shared boundary and zero for any greater loss. There is no division by zero.

Discordance is zero for a loss at or below $p$. When $v>p$, it reaches one exactly at $v$. When $v=p$, the step is zero at the shared boundary and one for any larger loss. Disabling veto yields zero discordance for that criterion at every loss; the criterion can still withhold concordance. The book checks these cases separately because a smooth-looking plot can hide a boundary mistake.

This is also why thresholds need consistent unit conversion. Multiplying dollar performances by a thousand requires multiplying dollar threshold *differences* by a thousand. Adding a common fixed offset to all performances does not add that offset to threshold differences.

## Enter thresholds

The full threshold block in Appendix B sets all four leaf criteria for each participant. A representative pair of commands is:

```sh
mcda thresholds set alice commute_time --q 3 --p 8 --v 20
mcda thresholds set alice lease_flexibility --q 5 --p 15 --no-veto
mcda next
```

No veto for flexibility is a positive modeling declaration: losses on flexibility can reduce coalition support but do not create veto opposition. It does not mean that the flexibility criterion is absent. Mixed veto and no-veto participant inputs are explored in Chapter 9, where the current aggregation warning must be retained.

## Define thresholds in the new criterion units

Use concrete pairwise differences to elicit thresholds. For a delivery-time criterion, compare otherwise specified offers that differ by a small number of days, then increase the disadvantage. Ask when the criterion ceases to support the at-least-as-good assertion and when the disadvantage should defeat a favorable argument supported by other criteria. Record the reasons in days, alongside the criterion definition.

Keep a fixed deadline in the decision brief if missing it makes an offer infeasible. A pairwise veto depends on the competing alternative's performance; a deadline does not. If the criterion changes from calendar days to working days, review both the evidence and the thresholds. This is a definition change, not necessarily a simple unit conversion.
