# A single autonomous encounter with a long-lived record

[R84 overview](../README.md) · [Why these couplings](../Selection/README.md) · [Two-probe experiment](../Probe/README.md) · [Exact moments](check.py) · [Outward bounds](results.txt) · [Lean](Escape.lean) · [Proof log](Lean-log.txt)

The closed four-spin writer eventually unwrites its answer. Let one shared mechanical coordinate carry the same interacting spins apart. Under the following Hamiltonian a reader can come at **any one sufficiently late time**. No pulse sequencer, timing postselection or switch at the moment of completion is needed. An unconfined radial degree of freedom, an incoming packet and a physical blank are the resources that replace them.

## One degree of motion

Set $\hbar=1$ and radial mass one. A normalized state belongs to $L^2((0,\infty),dr)\otimes(\mathbb C^2)^{\otimes4}$. Let $T_{ij}=(I+P_{ij})/2$ be the projector onto the symmetric sector of a pair. Use

$$
\mathcal H=\tfrac12(-\partial_r^2+M/r^2),\qquad
M=9(T_{13}+T_{23})+3(T_{14}+T_{24})+6T_{34}.
$$

There are no separate internal gate matrices or programmed clock transitions. A single static interaction writes both flags. The signal sector is conserved at all times since $[M,P_{12}]=0$. The blank must initially be a singlet on 34. The two labels can agree even when the spin orientations are disturbed.

We assume a common separation coordinate, a quadratic kinetic term, dilation symmetry with space and time weights one and two, and a derivative-free spin potential. Within this choice of dynamics homogeneity fixes the inverse square. The symmetry, kinematics, four spins and initial preparation are additional physical hypotheses. In particular R82's collinear collision rule is not a derivation of this radial Hamiltonian. The shared element is its exchange generator.

## Reduction to two moving components

Let $L_\lambda=-\partial_r^2+\lambda/r^2$ and $\nu_\lambda=\sqrt{\lambda+1/4}$. The [six-weight reduction](../Selection/README.md) gives the following eigenvalues.

| Angular part | Eigenvalue |
|---|---:|
| Double singlet $SS$ | 18 |
| Two triplets coupled to zero, $R_0$ | 12 |
| Singlet signal, triplet blank, $A$ | 24 |
| Active triplet combinations $(B\pm Z)/\sqrt 2$ | $18\pm3\sqrt2$ |
| Total spin two | 30 |

Here $B$ has a triplet signal and singlet blank. $Z$ has two triplets coupled to total spin one. Their phases can be chosen as in Selection. The block is identical for all magnetic components. At singlet input $K=1$ at every time. For triplet input the two active eigenmodes have scattering indices $3\sqrt2\pm1/2$, differing by one. They emerge with opposite phases, transferring $B$ to $Z$. The indices for $R_0$ and the spin-two sector differ by two, so their scattering phases agree. The second condition is needed for the particular R83 certificate.

For $s\ne0$ put $C_s f(r)=|s|^{-1/2}\exp(ir^2/(2s)) f(r/|s|)$. At time $-T$ launch the same packet $C_{-T}f$ for every spin state. At $t>0$ put $u=1/T+1/t$. The exact comparison identity is

$$
C_t^\dagger e^{-i(t+T)L_\lambda/2} C_{-T}
= e^{-i\pi(1+\nu_\lambda)} e^{iuL_\lambda/2}.
$$

The comparison only changes radial coordinates and leaves spin probabilities unchanged. Every index is at least one. The [diagonalization by Bruneau, Dereziński and Georgescu, Theorem 5.2](https://arxiv.org/pdf/0911.5569#page=23) and [Weber's Bessel identity](https://dlmf.nist.gov/10.22.E67) yield the propagator with kernel proportional to $\sqrt{rr'}J_\nu(rr'/h)\exp(i(r^2+r'^2)/(2h))/h$ at positive elapsed time $h$. Substitution of $r=tx,r'=Ty,h=t+T$ gives the displayed negative-time residual propagator, including the index-dependent phase. [R81, section 2](../../R81/Flow/README.md) gives the derivation and boundary choice. This comparison tends to the scattering operation when both times grow. Sending only the read time to infinity leaves $u=1/T$.

Write $\chi_\lambda=\exp(iuL_\lambda/2)f$ and $\lambda_\pm=18\pm3\sqrt2$. The probability $p$ of a missed triplet copy and the spectator mismatch $w$ are

```math
p=\tfrac14\|\chi_{\lambda_+}-\chi_{\lambda_-}\|^2,\qquad
w=\|\chi_{30}-\chi_{12}\|^2 .
```

The signs of the two scattering phases account for the first difference. The $A$ input never reaches $Z$. The $Z$ survival probability is $p$. Consequently the observable [R83 product-input rates](../../R83/Calibration/README.md) are

$$
L=1/8+p/8,\quad R=3/8-p/8,\quad H=(1-p)/4+w/18,\qquad D=p+w/3 .
$$

The radial environment transforms trivially under spin rotations, as the certificate requires. These are single-use probabilities after tracing out motion. No conditioning on separation or flag success is used.

## What a finite preparation buys

Choose $f(x)=c x^6e^{-x^2/2}$ normalized in $dx$. Then $x^2$ has gamma shape $13/2$ and unit scale. For the shifted operator $A_\lambda=L_\lambda-13/2$ let $`b_\lambda=\|A_\lambda^2 f\|`$. A common phase cancels in each norm. The second-order remainder inequality $|e^{iy}-1-iy|\le y^2/2$ and reverse triangle inequality give, for any two of the above eigenvalues,

```math
\left|\|\chi_b-\chi_a\|-\frac{u|b-a|}{2}\sqrt{4/99}\right|
\le \frac{u^2}{8}(b_a+b_b).
```

The density gives $\langle x^{-4}\rangle=4/99$. To reproduce $b_\lambda$, apply $A_\lambda$ twice to the packet using the map on powers, suppressing the Gaussian,

$$
x^j\longmapsto (\lambda-j(j-1))x^{j-2}+(2j+1-13/2)x^j-x^{j+2}.
$$

The lowest power after two steps is two. All required vectors are in the stated operator domains. The [rational replay](check.py) integrates the squares and encloses the square roots using integer arithmetic.

At $T=1024$ these **outward-rounded** analytic brackets are in parts per million.

| Time $t$ | Triplet miss $p$ | R83 bound $D$ | $H-1/4$ |
|---|---:|---:|---:|
| 1,024 | 0.6839–0.7033 | 4.8132–4.8971 | 0.5124–0.5280 |
| 2,048 | 0.3860–0.3943 | 2.7133–2.7487 | 0.2893–0.2960 |
| Late limit at the same launch | 0.1721–0.1747 | 1.2085–1.2191 | 0.1290–0.1311 |

The upper estimate on each squared difference increases with $u$ and $u\le2/T$ for all $t\ge T$. Thus **the triplet miss is below 0.704 per million for every such single read**. The singlet miss is zero. This does not count errors from building the device, sourcing singlets or reading spins. The packet has infinite support. Its initial root mean square separation is $1024\sqrt{13/2}$ in model units. A finite reflecting box would change the conclusion.

There is a useful check besides the limiting table. With $c_u=u^2\langle x^{-4}\rangle/4$, the leading terms are $p=18c_u+o(u^2)$ and $w=324c_u+o(u^2)$. Thus $D/p\to7$ and $(H-1/4)/p\to3/4$. The third product test is sensitive to information outside the two label states.

## Physical cost and a way to distinguish motion

For fixed real smooth input shape with compact support away from zero, or this packet, set $m_2=\langle x^2\rangle$, $R_T^2=T^2m_2$ and let $E_T$ be the launch energy. Differentiating the packet gives $E_T\to m_2/2$. In the late limit first and then $T\to\infty$,

$$
E_T R_T^2 p \to \tfrac{18}8 m_2^2\langle x^{-4}\rangle\ge\tfrac94,
\qquad E_T R_T^2 D \to \tfrac{126}8 m_2^2\langle x^{-4}\rangle\ge\tfrac{63}4.
$$

The cheaper, copy-only optimum replaces 18 by $9/2$ in the miss formula, giving $9/16$ as its lower limit. These infima over fixed shapes follow by convexity and concentration in thin annuli. They are not uniform bounds over launch-dependent input families. The cost of a pure blank and the thermodynamics of reset in [R83](../../R83/Fuel/README.md) remain separate.

Each spin eigenmode also changes the force by its coefficient in $M/r^3$. In separate eigenmode runs the virial identity of R81 gives mean square radii at the reference time $t=0$ of $95/22\pm 6\sqrt2/11$ for the two active modes. The [equal-gap experiment](../Probe/README.md) instead uses two preparations and local spin readings to confront a prescribed common trajectory with arbitrary timing noise.

A single time-reversed incoming state could undo the operation. The present guarantee concerns a choice of one inspection time per fresh launch. Permanent memory in a finite box, repeated nondestructive readout, an autonomous source and a self-replenishing sink have not been established. The [Lean file](Escape.lean) checks scalar implications from the support, error and moment bounds. The operator argument is a mathematical derivation, separate from the formalized portion.
