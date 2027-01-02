# Two observers, one interference test

**Daniel John Murray · The Bounded Observer · R554 · Local research note · 1 January 2027**

[Guide](README.md) · [Lean certificate](Markers.lean) · [Independent inequality and countermodel](Audit.md) · [Exact numerical checks](paired.py) · [Multiple observers](Algorithm.md)

## What each observer misses

Two routes feed a device with two output ports. We call one output rejection. Each observer keeps a yes or no answer about the route. Their answers can be correlated. Neither needs to identify the route perfectly. Can both answers survive on the same trial while rejection stays as rare as each observer separately permits?

For the following calibration the answer depends on the **joint** response.

| What is retained | Route P alone | Route Q alone |
|---|---:|---:|
| Alice answers yes | 9/16 | 1/16 |
| Bob answers yes | 1/16 | 9/16 |

Under a fixed quadratic response, Alice alone permits a balanced rejection rate as low as **8.603%**. Bob alone permits the same. If their answers are simultaneously retained and the rule holds for the joint outcomes, the exact minimum is **12.5%**. Their correlation is unrestricted. If only the separate responses have to be quadratic, the minimum returns to **8.603%**, even with a common record and a complete account of both outputs.

These are predictions for a specified score model. No experimental data were used. This extends [the R553 flag question](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2027-01-01b/Draft-R553/Flags.md) to apparatus that preserves another record. It supplies a finite consistency test for that apparatus. It does not derive its response law from observer boundedness.

## Measured quantities and assumptions

Use the four joint bins $a,b,c,d$ for Alice only, Bob only, both, neither. They are actual pairs of recorded answers, not hypothetical readings of incompatible instruments. The matrix in the [audit](Audit.md) has rows Alice yes/no and columns Bob **no/yes**, so the layout there is $((a,c),(d,b))$.

Let $p_z,q_z$ be the conditional probabilities of bin $z$ when only route P or only route Q is active. Each column sums to one. Use independently calibrated nonnegative weights $x,y$. The standalone intensity scale is quadratic in each weight. The total on both ports in a bin is calibrated to $p_z x^2+q_z y^2$. Let $r_z(x,y)$ be twice the unnormalized rejected score. In an exhaustive two-port experiment the per-trial rejection probability in that bin is $r_z(x,y)/(2(x^2+y^2))$. Thus the balanced rate is

$$
J=\tfrac14\sum_z r_z(1,1).
$$

The response model is $r_z=p_z x^2+q_z y^2-2k_z xy$ with the **same** coefficient $k_z$ at each setting. This already assumes half splitting on the axes. A stable bypass, independent exposure calibration, simultaneous marker records and unconditioned counts are physical obligations. A hidden gain, a lost trial or a new environment selected by a control setting can spoil the conversion. Missing outcomes must be recorded and the model extended or the missing rates independently bounded. Deleting them and renormalizing does not perform this test.

## A finite identity

Write $P_A=p_a+p_c$, $Q_A=q_a+q_c$, $P_B=p_b+p_c$, $Q_B=q_b+q_c$. Let $S=P_A+Q_B-3(Q_A+P_B)$. For bin a, multiplying the balanced reading by three and subtracting the reading at weights $(1,3)$ cancels the unknown mixed coefficient. Bin b uses the reversed setting.

$$
3r_a(1,1)-r_a(1,3)=2p_a-6q_a,\qquad
3r_b(1,1)-r_b(3,1)=2q_b-6p_b .
$$

**Only these two contrasts are needed.** Adding them gives the exact remainder

$$
12J-2S=r_a(1,3)+r_b(3,1)+3r_c(1,1)+3r_d(1,1)+4(p_c+q_c).
$$

Every term on the right is nonnegative. In the table $S=3/4$, hence

$$
\boxed{J\ge 1/8+(p_c+q_c)/3.}
$$

The rightmost term has a physical meaning. Simultaneous yes answers make the minimum rejection larger. At equality with $1/8$, both route-conditioned coincidence probabilities vanish, determining the joint table uniquely. Four named rejected scores must also vanish. That is more restrictive than predicting the total.

**Attainment.** Give bins $a,b,c,d$ the route pairs $(9,1),(1,9),(0,0),(6,6)$ divided by 16. Set $r_z=(x\sqrt{p_z}-y\sqrt{q_z})^2$. The complementary score uses the plus sign, with both scores halved. The rates at balanced, 1 to 3 and 3 to 1 settings are respectively $1/8,11/40,11/40$. This constructs a score table. A laboratory realization must justify which record degrees of freedom remain coherent.

## Why separate tests fail

[The counterexample](Audit.md) uses route pairs $(8,0),(0,8),(1,1),(7,7)$ divided by 16. All four standalone margins remain unchanged. Express the actual rejected scores in units of $1/32$ before dividing by exposure. Define

$$
u=(3x-y)^2,\quad v=(x-3y)^2,\quad w=\min(u,v),\quad
T=16(x^2+y^2)-2(3+k)xy .
$$

Give the four bins scores $(u-w,v-w,w,T-\max(u,v))$ in those units. For $0\le k\le\sqrt{105}$ each score lies between zero and its bin total for every $x,y\ge0$. The remaining output takes the rest. The yes margins are $u,v$. The no margins are $7x^2+15y^2-2kxy$ and $15x^2+7y^2-2kxy$. All are quadratic. The joint bins change rule when the weights cross.

At $k=10$, the balanced rejection is $3/32$, below $1/8$. At $k=\sqrt{105}$ it reaches $(13-\sqrt{105})/32$, the optimum allowed by either observer alone. This is an abstract alternative score rule. It makes no claim that a fixed linear interferometer implements the switch. It isolates what the separate checks fail to establish.

## Exactly what extra record is needed?

There is a shortcut. At each setting the ordinary summaries give the total rejected score $L=a+b+c+d$ and the two rejected yes scores $A=a+c$ and $B=b+c$. Here the letters denote the values of the bins at that setting. They leave one freedom, the coincidence $c$. One extra count of **disagreements on rejected trials** gives $X=a+b$. Then

$$
2a=X+A-B,\qquad 2b=X+B-A,\qquad 2c=A+B-X,\qquad d=L-a-b-c.
$$

Only the disagreement bit needs to enter the extra counter. The observer can discard the individual pair afterwards. At the two route-only settings one can similarly count disagreement on all trials to recover the joint route weights. An equivalent measurement is any agreed statistic that identifies the coincidence. Separate unpaired logs cannot in general recover this bit retrospectively.

**Necessity and sufficiency for one added linear statistic.** For a reported value $W=wa+xb+yc+zd$, subtract the part already known. The remainder is

$$
W-zL-(w-z)A-(x-z)B=(y+z-w-x)c.
$$

This determines the table for every input exactly when that last coefficient is nonzero. If it vanishes, the distributions $(1/2,1/2,0,0)$ and $(0,0,1/2,1/2)$ give the same reports despite opposite agreement patterns. Disagreement uses weights $(1,1,0,0)$ with coefficient $-2$. This has the largest possible absolute coefficient for weights between zero and one. That observation concerns linear sensitivity, with no optimal sampling variance claim.

Consequently, given the total and two marginal contrasts at all three weight settings, **a contrast check on the disagreement counts completes the joint contrast check** by linearity. For each required ratio, test the same identity on the recovered scores with their route-only coefficients. The bit enables this test. Collecting it does not make the identity true. In the rational counterexample both exclusive rejection scores vanish at equal weights while all six units of the rejected total in the chosen units are in the agreement bins.

## Any finite number of records

Nonnegativity at every pair of nonnegative weights gives $k_z\le\sqrt{p_zq_z}$ by choosing $(x,y)=(\sqrt{q_z},\sqrt{p_z})$ for positive probabilities and taking an extreme ratio when one vanishes. Consequently the least balanced rejection at a fixed joint table equals $(1-F)/2$ for affinity $F=\sum_z\sqrt{p_z q_z}$. The square construction attains it. For either individual sensor, $F=(3+\sqrt{105})/16$.

When only separate route laws are known, take their least informative common refinement in the Blackwell order. For two possible routes its receiver operating characteristic is the upper boundary of the convex hull of the individual curves. Every joint law dominates this refinement. Processing an experiment through a common stochastic map can only increase affinity, by Cauchy–Schwarz applied to each output. Conversely the refinement can simulate each sensor by such a map. Draw their readings independently **conditional on the refinement's output** to construct a joint law. By the two inequalities, the best joint affinity equals the affinity of the refinement. This construction never assumes independence given the physical route.

This uses established theory. See [Bertschinger and Rauh, Proposition 16](https://arxiv.org/pdf/1401.3146#page=8) and [de Oliveira, Ishii and Lin, Lemmas 1–2 and Appendix A.1](https://arxiv.org/pdf/2106.00088#page=12). The physical question is related to [Englert's visibility and which-way inequality](https://doi.org/10.1103/PhysRevLett.77.2154). The application here concerns several fixed, jointly readable classical marginals, the finite contrast identity and the failure of a marginal-only test. No priority claim is made. The [algorithm](Algorithm.md) gives exact rational hull edges and numerical affinities.

## A falsifiable protocol

Predeclare the four bins, weights, the calibration chain and any losses. Randomize interleaved trials with relative weights $(1,0),(0,1),(1,1),(1,3),(3,1)$. Record both marker bits, both ports and all failures per trial. A 1 to 3 weight ratio is a 1 to 9 standalone intensity ratio. Use total exposure to restore $r_z$ before comparing. Under the exhaustive idealization, multiply each balanced bin probability by four and each off-balance bin probability by twenty.

Use one sample for calibration and a held-out one for the balanced prediction. If the contrast shortfalls are bounded by $e_a,e_b$ on a common scale, a conservative rejection test with simultaneous limits is

$$
12J_{\rm upper}+e_a+e_b < 2(P_{A,\rm lower}+Q_{B,\rm lower}-3Q_{A,\rm upper}-3P_{B,\rm upper}).
$$

Equality does not reject. With zero contrast allowances and identical absolute half-widths $h$ on all five probabilities, the rational counterexample at its population means separates whenever $h<3/224$. This is a precision target, not a sample-size or power guarantee. Bound systematic errors separately. Do not fit allowances on the same held-out results. The full remainder identity is a second diagnostic if coincidences and individual bins are measured.

A violation challenges the shared-record model together with the specified calibrations. A pass does not establish the response for other settings, the general quantum law, or a physical theory of observers. The next question is whether the two contrast identities follow from weaker tests of the actual apparatus. That question remains open.
