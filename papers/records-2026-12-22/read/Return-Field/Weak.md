[All studies](../../ORDER.md) · [Original source](../../collection/Return-Field/Weak.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which experiment can count the copies?

[Guide](README.md) · [Pion and collision argument](Matter.md) · [Exact checks](../../collection/Return-Field/weak.py) · [Output](../../collection/Return-Field/weak.txt)

**A useful reversal.** Imposing one more consistency condition makes the pion experiment *less* informative about the number of copies. A different weak-decay experiment can then count them. This is a conditional test with existing data and standard particle assumptions. No claim of discovering quark charge assignments or the number of colours is made.

## 1. Cancellation can erase an observable

Take the positive integer copy count $N$ and electric charges $u,d$ of [Matter](Matter.md), $u-d=1$. Add one weak quark doublet per copy and one lepton doublet of charges $(0,-1)$ per generation, with the usual right-handed weak singlets. Use $Q=T_3+Y$. Assume the mixed weak-hypercharge anomaly must cancel without other fields contributing. The condition reads
$$
 N(u+d)=1 .
$$
Indeed each left quark doublet has hypercharge $(u+d)/2$ and the lepton doublet has $-1/2$, with the same doublet index. This fixes $u=(N+1)/(2N)$, $d=(1-N)/(2N)$. The cubic hypercharge sum then vanishes too, since
$$
 N[2((u+d)/2)^3-u^3-d^3]+2(-1/2)^3+1=0 .
$$
For this content with an odd number of generations the global weak anomaly requires $N$ odd. See [Bär and Wiese, §§2–4](https://arxiv.org/abs/hep-ph/0105258) on these conditions and the failure of pion-only colour counting.

The anomalous amplitude factor is now $A=N(u^2-d^2)=1$ for **every** allowed $N$. The leading prediction used in Matter, 7.75 eV, fits its stated PrimEx sensitivity box. The forbidden zero of the inversion-even kinetic model remains excluded. Neither that exclusion nor the agreement of the enlarged theory singles out three copies. Other charged fields in the cancellation, a different weak representation, or an undetermined normalization would change the conclusion.

## 2. A complementary count from W decay

Use the [CMS measurement, Table and Figure 6](https://arxiv.org/pdf/2201.07861#page=21) under lepton flavour universality. The inclusive hadronic branching fraction is $b=0.6732$ with quoted statistical and systematic errors $0.0002,0.0023$. CMS imposes that the three leptonic fractions and hadronic fraction sum to one. The hadronic and leptonic results are consequently not independent measurements. We use only $b$.

Suppose there are three accessible lepton channels and two accessible up-type rows of quark channels with total squared mixing weight two. Assume equal weak normalization per channel before corrections. Let $r$ absorb the relative change of the inclusive hadronic width per copy with respect to that leading ratio, including radiative corrections, neglected masses or normalization error. The partial-width counting follows the structure of [CMS §1](https://arxiv.org/pdf/2201.07861#page=3) with a free multiplicity. Then
$$
 \frac{b}{1-b}=\frac{2Nr}{3},\qquad S=\frac{3b}{2(1-b)}=Nr.
$$
This generalization assumes the quoted branching-fraction extraction can be carried across the trial multiplicities. A changed colour group can also affect production, fragmentation, event selection and the corrections. This is a sensitivity calculation, not a refit of collider events.

Take boxes with half-width $t(0.0002+0.0023)$. For $t=3$,

```math
 2.98698<S<3.19778.
```

Even allowing $0.8\le r\le1.2$, **only $N=3$ survives**. At most two copies give $S\le2.4$ and at least four give $S\ge3.2$. Three with $r=1.03$ give $b\simeq0.673203$. At this box size a fourth copy first becomes possible at a relative correction of about 20.056%. Four are already forbidden if we impose the stated global anomaly. Among odd competitors, at least five require a downward correction exceeding 36%, and one would require a much larger upward correction. The chosen tolerances are stress tests. They are neither independent bounds on quantum corrections nor statistical confidence levels.

Combining **these premises** with mixed anomaly cancellation yields $u=2/3,d=-1/3$. Returning to the low-energy collision test in Matter gives $R_3=2,R_4=10/3$ before corrections, consistent with the example there only after appropriate model errors. A fit to all mechanisms must explain those corrections, not merely choose intervals that contain the answers.

## 3. The assumption that actually carries the count

Let the accessible squared mixing weight instead be $J$. Then $S=NJr/2$. The pairs $(N,J)=(3,2)$ and $(2,3)$ are indistinguishable to this ratio. Even fixing odd multiplicity, $(N,J)=(5,1.2)$ reproduces the same product if the accessible weight is reduced. The other constraints need not survive such a change. These examples demonstrate what this channel alone measures.

The count is of equally coupled copies. Deducing a specific confining gauge group, its representations, the existence of the lepton spectrum, weak universality and anomalous couplings requires additional information. In particular the normalized trace in the original comparison is invariant under idle repetitions, while the decay widths assume physical channels with additive inclusive rates.
