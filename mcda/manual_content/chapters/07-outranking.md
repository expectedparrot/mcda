# Concordance, discordance, and credibility {#outranking}

What supports the assertion that alternative A is at least as good as alternative B? We now combine directions, thresholds, and weights. Work one ordered pair carefully before inspecting the full matrix. The process has four stages: orient differences, calculate partial concordance, aggregate support, and apply discordance penalties.

## Orient the difference once

Define $\delta_j(a,b)$ so that a positive number means A performs better than B. For a higher-is-better criterion, subtract B's performance from A's. For a lower-is-better criterion, subtract A's from B's:

$$
\delta_j(a,b)=
\begin{cases}
g_j(a)-g_j(b),&\text{higher is better},\\
g_j(b)-g_j(a),&\text{lower is better}.
\end{cases}
$$

A loss is $-\delta$. You can use that loss to read the curves in Chapter 6. Keeping the sign convention explicit avoids double-reversing a cost criterion. If Current costs 540 and Downtown costs 620, Current's oriented cost difference against Downtown is $620-540=80$, an advantage.

## Partial and global concordance

For $p_j>q_j$, partial concordance is

$$
c_j(a,b)=
\begin{cases}
1,&\delta_j\ge -q_j,\\
0,&\delta_j<-p_j,\\
(\delta_j+p_j)/(p_j-q_j),&\text{otherwise}.
\end{cases}
$$

At $\delta=-p$, the last branch yields zero. Chapter 6 records the special $p=q$ step. Each partial index says how much that criterion supports the directional assertion within the stated threshold model. It is not a probability.

Global concordance is the weighted average of those partial indices:

$$C(a,b)=\frac{\sum_j w_jc_j(a,b)}{\sum_jw_j}.$$

The denominator is one for our resolved global weights. A criterion with partial concordance one contributes its full weight to support. A criterion in the transition region contributes a fraction. A criterion with zero concordance withholds support; that alone is not yet a veto.

## A complete asymmetric pair

Consider Current against Downtown. Current is cheaper by 80, worse in commute by 10 minutes, worse in quality by 24 points, and worse in flexibility by 10 points. Its partial concordances are therefore one for cost, zero for commute, zero for quality, and one-half for flexibility. The latter is between $q=5$ and $p=15$: $(15-10)/(15-5)=0.5$.

{{table:pair}}

The weighted coalition support is

$$C(Current,Downtown)=0.30(1)+0.25(0)+0.30(0)+0.15(0.5)=0.375.$$

For the reverse comparison, Downtown's cost disadvantage of 80 supplies zero concordance. Its shorter commute, better quality, and better flexibility each supply full concordance. Thus $C(Downtown,Current)=0.25+0.30+0.15=0.70$. The asymmetry is intelligible from the input table; it is not a defect in the matrix.

## Discordance and credibility

Let $L=-\delta$ denote a criterion loss. With veto enabled and $v>p$, discordance is zero through $p$, one beyond $v$, and $(L-p)/(v-p)$ in between. Disabled veto gives zero discordance. The exact boundary and degenerate conventions are those already checked in Chapter 6.

For Current against Downtown, commute discordance is $(10-8)/(20-8)=1/6$. Quality discordance is $(24-15)/(35-15)=9/20=0.45$. Cost contributes no opposition, and flexibility has no veto. Only discordance exceeding global concordance penalizes credibility. Here 0.45 exceeds 0.375, while $1/6$ does not.

For $C<1$, the implementation uses

$$
\sigma(a,b)=C(a,b)\prod_{j:d_j(a,b)>C(a,b)}\frac{1-d_j(a,b)}{1-C(a,b)}.
$$

The product sign means multiply one factor for each criterion whose discordance exceeds global concordance. If there are none, the product is one. Current against Downtown becomes

$$\sigma(Current,Downtown)=0.375\frac{1-0.45}{1-0.375}
=0.375\frac{0.55}{0.625}=0.33.$$

For Downtown against Current, cost discordance is $(80-75)/(175-75)=0.05$. It does not exceed concordance 0.70, so no penalty applies and credibility remains 0.70. We have independently obtained the two saved directional values, 0.33 and 0.70.

The package explicitly handles $C=1$ to avoid division by zero. It returns zero if any criterion has full discordance, otherwise one. With well-formed thresholds and positive weights the first situation is generally inconsistent with all weighted criteria supplying full support, but zero-weight criteria can make the branch relevant. An implementation description should state the branch rather than assume it away.

**Method.** Credibility combines coalition support with sufficiently strong opposition. The formula is a model of a comparative argument, not a probability that an office is objectively best. The theoretical credibility construction is described in [Figueira, Mousseau, and Roy, pp. 145–146](https://www.lamsade.dauphine.fr/mcda/biblio/PDF/JFVMBR2005.pdf); the boundary and rounding behavior here is checked against MCDA's source.

## Bounds and structural properties of credibility

The mathematical structure makes several checks possible before interpreting a ranking. With nonnegative weights of positive total and partial concordances in $[0,1]$, global concordance is a convex combination, so $0\le C\le1$. For $C<1$ and each penalizing criterion $d_j>C$,

$$0\le\frac{1-d_j}{1-C}<1.$$

Multiplying such factors proves $0\le\sigma\le C$. No opposition penalty can create support. If the set of penalizing criteria is empty, the empty product equals one and $\sigma=C$. If any $d_j=1$, a zero factor forces $\sigma=0$. These statements follow directly from the credibility formula; they do not require numerical simulation.

They also explain a useful necessary condition at cutoff $\lambda$: accepted outranking requires enough concordance, since $\sigma\ge\lambda$ implies $C\ge\lambda$. Sufficient coalition support is not sufficient for acceptance when strong discordance remains. In the package, apply the cutoff to the saved rounded credibility, and treat comparisons within the rounding precision of a boundary accordingly.

For well-formed thresholds, Pareto dominance gives full concordance and zero discordance in the dominating direction: every oriented difference is nonnegative. Its credibility is therefore one. The reverse direction can also reach the cutoff when improvements are within indifference thresholds or collectively too small to defeat reverse support. Dominance thus need not yield a strict outranking label. The distinction follows from the model's treatment of small differences.

Now hold performances, thresholds, and weights fixed. Define $S_\lambda$ as the set of accepted ordered pairs. If $\lambda_2>\lambda_1$, then

$$S_{\lambda_2}\subseteq S_{\lambda_1}.$$

An accepted direction can disappear as the cutoff rises; no new accepted direction can appear. A *strict* edge is more specific: its forward pair belongs to $S_\lambda$ and its reverse pair does not. Losing the reverse pair can create a strict edge, even though $S_\lambda$ is shrinking. This set argument explains the apparently surprising strict-edge counts in the sensitivity chapter.

## Why both directions can be zero

Downtown against Suburban suffers a cost loss of $620-390=230$, exceeding the cost veto of 175. Suburban against Downtown suffers a commute loss of $52-28=24$, exceeding the commute veto of 20. Each direction therefore encounters full opposition on a different criterion, and both credibility values are zero under the baseline.

The offices still have substantial strengths. Downtown's commute and quality are attractive; Suburban's cost and flexibility are attractive. Zero credibility in both directions does not mean that neither office has value. It means neither directional at-least-as-good assertion survives the declared opposition model. This is exactly the kind of tradeoff that a single compensating total can obscure.

## Execute and inspect the matrix

{{listing:outranking}}

This run is explicitly primary. Its stored ID is `{{value:primary}}`, bound to `baseline.outranking` in the result index. Every matrix and graph below comes from that run, not from a later sensitivity scenario.

{{table:credibility}}

{{figure:credibility}}

Read a cell as row against column. The diagonal is not applicable because the implementation omits self-comparisons. The table and image display it as a dash; they do not invent a self-credibility value. Rounded matrix values are what the current routine compares with the cutoff.

## From credibility to four relation labels

The cutoff $\lambda$ determines whether each directional credibility reaches the required level. The CLI accepts $0.5<\lambda\le1$. At the baseline $\lambda=0.75$, support reaches the cutoff when the saved six-decimal credibility is at least 0.75, including equality.

| A against B reaches cutoff? | B against A reaches cutoff? | Package label for A vs B | Interpretation |
| --- | --- | --- | --- |
| yes | no | `outranks` | One-way accepted support |
| no | yes | `outranked-by` | Reverse one-way support |
| yes | yes | `indifferent` | Mutual outranking support |
| no | no | `incomparable` | Neither assertion reaches cutoff |

The package's `indifferent` label is explained as mutual support in this book. It does not certify psychological indifference or equal additive values. Incomparability is also distinct from equality: neither assertion has met the declared standard.

{{figure:relations}}

{{figure:graph}}

At 0.75 no candidate outranks another. Midtown outranks Current with credibility one, and Suburban outranks Current at exactly 0.75. Downtown's 0.70 against Current falls below the cutoff, so the pair remains incomparable given the reverse value of 0.33. The graph makes the candidate ambiguity visible while the matrix preserves its numerical basis.

Increasing the cutoff makes each individual directional acceptance harder, but relation *categories* need not move in only one way. A mutually supported pair may become one-way supported before becoming incomparable. The count of strict `outranks` labels can therefore increase over part of a cutoff sweep even though no new directional credibility crosses upward. Chapter 10 preserves the full category counts so this distinction can be checked.
