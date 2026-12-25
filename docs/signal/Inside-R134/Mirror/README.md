[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R134/Mirror/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Which quantity should look quadratic?

**R134 · A small set of comparisons on a bounded interval**

[Lean](../../../../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R134/Mirror/Mirror-log.txt) · [Calculation](../../../../papers/signal-2026-12-25/Inside-R134/Mirror/check.py) · [Saved output](../../../../papers/signal-2026-12-25/Inside-R134/Mirror/check.txt) · [Three clocks](../Recoil/README.md)

## Equal and opposite tests

Map an affine interval to $[0,1]$. The input is an ordered coordinate with calibrated addition. A displacement $+3h$ with probability $1/4$ and $-h$ with probability $3/4$ has mean zero and second moment $3h^2$. Its mirror has the same properties. The difference in average increases of a table $f$ is

$$
G(x,h)=[f(x+3h)-3f(x+h)+3f(x-h)-f(x-3h)]/4 .
$$

It vanishes on every quadratic and equals $12h^3$ on $x^3$. Testing at a single launch leaves arbitrary even terms there undetected. Testing only tiny neighbouring displacements hides cubic curvature in ordinary absolute noise.

**Sparse comparison theorem.** Let $Q$ be the quadratic interpolating $f$ at 0, 1/2 and 1. Use the whole interval or its uniform grid with an even number $N$ of steps. For each listed quadruple, take $x$ as its centre and $h$ as half its spacing. Also test its reflection about 1/2. Skip repeated points and duplicate comparisons.

| Range of grid node or coordinate $t$ | Consecutive points for each comparison |
|---|---|
| $`0<t\le1/4`$ | $(0,t,2t,3t)$ and $(t,2t,3t,4t)$ |
| $1/4\le t<1/2$ | $(2t-1/2,t,1/2,1-t)$ |

If $f$ is bounded and every $|G|\le\epsilon$, then on the chosen set

$$
\boxed{\sup |f-Q|\le 8\epsilon.}
$$

The grid needs fewer than $2N$ distinct settings. Its centres can fall between nodes. The theorem does not constrain a single unmeasured point without another regularity assumption. For instance, a polynomial vanishing at every node can be scaled to take any specified value between them. The full interval uses infinitely many tests and needs no continuity. The abstract Lean statement covers sets with its stated closure properties. Grid membership and the count follow from the table.

**Proof.** Subtract $Q$. Write $g=f-Q$ and $M=\sup|g|$. In the middle range $|3g(t)|\le2M+4\epsilon$. Three times the first outer difference plus the second cancels $g(3t)$ and yields $|8g(t)-6g(2t)+g(4t)|\le16\epsilon$. When $2t$ is in the middle use its estimate. Otherwise substitute the outer estimate at $2t$ and get

$$
|g(t)-7g(4t)/16+3g(8t)/32|\le 7\epsilon/2.
$$

If $M>8\epsilon$ both cases and their reflections give $`|g|\le(2M+8\epsilon)/3<M`$ throughout, impossible. No claim of an optimal constant. For background on finite differences see [Almira](https://arxiv.org/abs/1303.4089) and the classical Whitney approximation problem. The explicit test list and its quantitative certificate are what we use here.

The [coherent writer](../Device/README.md) can recover such a contrast for an additive target charge using two different packet shapes. Simultaneous bounds $\delta$ on both true orientation differences give $|G|\le7\delta/5$ and hence a table error of at most $56\delta/5$. For noisy estimates add the measured magnitudes to their uncertainty first. The fifteen-site writer requires $x\pm7h$ with all intervening labels. Since $h\le1/8$ the larger interval $[-1/2,3/2]$ suffices. Resource accounting for each comparison and ability to access these centres are genuine requirements.

## A failed interpretation and a second hypothesis

Applying the exact symmetry to ordinary energy through a smooth rest minimum predicts purely quadratic kinetic energy. [This misses the electron graph](../Electron/README.md) at the quoted uncertainty scale. Conservation and a readable record also admit [unequal fees](../Device/README.md). We therefore retain the raw proposal as a failure.

Consider instead a specific clock measurement. In scaled coordinates let $E(m,p)=m e(x)$ with rest energy $m>0$, $x=p/m\in[-1,1]$, $e(0)=1$. This is a homogeneity assumption. Let velocity be $v=E_p=e'$ and internal rate be $r=E_m=e-xe'>0$ at fixed momentum. Reconstruct

$$
A(0)=0,\qquad A'=v/r,\qquad dA=de/r .
$$

A proposed **new test** applies the above mirror comparisons to $A$, the integral of distance per own clock time against scaled momentum. This requires separate clock and velocity measurements or equivalent calibrated increments. The writer does not implement this identification. There is no claim that $A$ is additive conserved energy.

Set $t=(1+x)/2$. Assume the bounded response has equal nonnegative endpoints and passes the exact comparisons. Then $A(x)=a x^2/2$ with $a=2A(1)\ge0$. Rearrangement gives $(1+a x^2)e'=a x e$, so $e^2/(1+a x^2)$ is constant. Thus $E^2=m^2+a p^2$ and $r=1/e$ on the positive branch. The coefficient depends on units and endpoint data. Zero allows flat energy. In **Mirror.energyShell**, $H(t)=e(2t-1)$ and the Lean argument $v$ is $H'(t)$, twice the physical velocity in these units. The proof uses the full interval and derivative hypotheses.

As a rival take $e=\sqrt{1+x^2+\lambda x^4}$ with $\lambda=0.1$. It has positive $r=(1-\lambda x^4)/e$ but $v/r=(x+2\lambda x^3)/(1-\lambda x^4)$. This family meets the clock and scaling assumptions while violating the symmetry. [Three tracers and a change in head count](../Recoil/README.md) give a direct alternative that dispenses with homogeneity and the integral.

## Written error transfer

Assume in addition a smooth positive even $e$, $e''\ge0$ and $r>0$. Then $u=A'=v/r$ is nonnegative on the positive half and $u'=e''e/r^2\ge0$. Put $d=A-a x^2/2$ and $`e_*=\sqrt{1+a x^2}`$. Direct subtraction gives

```math
(\log(e/e_*))'=w d',\qquad w=[(1+xu)(1+a x^2)]^{-1}.
```

The weight decreases from 1. Integration by parts and $d(0)=0$ bound $`|\log(e/e_*)|`$ by $\sup|d|$. With full coverage this is at most $8\epsilon$. With a symmetric grid including zero, spacing $s$ in $x$ and node errors at most $B=8\epsilon$, convexity of $A$ gives an upper chord error $B+a s^2/8$. On each positive interval after the first, extend the previous secant from the left endpoint by $t s$, $0\le t\le1$. The node errors cost at most $(1+2t)B$ and the quadratic costs $a s^2 t(1+t)/2$. On the first interval use $A\ge0$. Reflection gives a uniform log bound $3B+a s^2$. This includes no derivative estimate, quadrature certification or measurement error unless separately budgeted.
