# A hidden frequency can be compulsory while its weight is arbitrarily small

**R256 · Sharp finite spectral bounds**

[Probe and assumptions](Probe.md) · [Spin realizations](Build.md) · [Exact calculations](tail.py) · [Guide](README.md)

## 1 · What the readings force

Let a finite positive distribution of transition energies $t>0$ obey $\mathbb E(1/t)=u$, $\mathbb E t=v$, $\mathbb E t^2=1$, with $`0<v<1`$ and $uv>1$. For a cutoff $T>v$ write $p_T=\Pr(t\ge T)$. This is weight in the $X$ spectrum of the coupled system. Dark states and the identity of the constituents are outside the question.

Define

$$
C(T)=\frac{1-v^2}{T^2-2vT+1},\qquad
I(T)=\frac{T(uv-1)}{uT^2-2T+v},\qquad
h(T)=(uv-1)T^2-(u-v)T+1-v^2 .
$$

The two roots $\tau_-<\tau_+$ of $h$ satisfy $`0<\tau_-<v<1/v<\tau_+`$. The exact possibilities are

| Threshold | Attainable weight $p_T$ |
|---|---|
| $`v<T<\tau_+`$ | $(0,I(T))$ |
| $T=\tau_+$ | $(0,C(T)]$ |
| $T>\tau_+$ | $[0,C(T))$ |

Each attainable weight is realized by a chain of at most three spins. No bound on its couplings or inverse gap is imposed. The supremum of the fraction of the **static** $X$ susceptibility from these energies is $\min(C,I)/(Tu)$. Indeed each high weight is multiplied by at most $1/T$, and the sequences below place almost the full maximum at $T$ itself.

### Two frequencies that no model can evade

For any feasible mean $m>0$, second moment $s>m^2$ and inverse moment $r>1/m$, put

$$
P=\frac{s-m^2}{rm-1},\qquad S=m+rP.
$$

The polynomial $x^2-Sx+P$ is positive at zero and negative at $m$. Its two positive roots straddle $m$. Use the unique weights giving mean $m$. The quadratic gives second moment $Sm-P=s$ and inverse moment $(S-m)/P=r$. Conversely every two-point representation must solve these equations. At $m=v,s=1,r=u$ the polynomial is proportional to $h$. Its upper root is greater than $1/v$ since $1=\mathbb E t^2<\tau_+\mathbb E t$ for this representation.

For any law with the same moments, form

```math
M=\begin{pmatrix}u&1\\1&v\end{pmatrix},\qquad
K=\begin{pmatrix}1&v\\v&1\end{pmatrix}.
```

The quotient of the quadratic forms $K/M$ on $(a,b)$ is an average of $t$ with weights proportional to $(a+bt)^2/t$. The denominator matrix is positive definite. The extremal quotients are the two roots of $\det(TM-K)=h(T)$, by diagonalizing $M^{-1/2}KM^{-1/2}$. Consequently

$$
\min t\le\tau_-,\qquad \max t\ge\tau_+ .
$$

Equality in either assertion requires the optimizing linear polynomial to vanish at all frequencies except the extremal one. That gives at most two points, hence the unique two-point law. In particular a line above a chosen cutoff can be mandatory even when the infimum of its total weight is zero.

## 2 · Two upper certificates

Take $`a=(vT-1)/(T-v)<v`$ and $b=(T-v)/(uT-1)\in(0,v)$. For every $t>0$ the following functions dominate the indicator of $t\ge T$,

$$
\frac{(t-a)^2}{(T-a)^2},\qquad
\frac{T(t-b)^2}{t(T-b)^2}.
$$

They are nonnegative and increasing from 1 for $t\ge T$. Their expectations are $C(T),I(T)$. This gives both bounds. Equality requires the entire distribution to lie at $T$ and the single zero of the corresponding certificate. This is possible only at $T=\tau_+$, where the two-point law works. Both denominators are positive. Cross multiplication gives the sign of $I-C$ as the sign of $(T-v)h(T)$.

[Record.lean](Record.lean) proves both inequalities together for an arbitrary finite index set with nonnegative weights and the stated moments. The following optimality arguments are on paper.

## 3 · Which values can actually occur?

At $T$ place an atom of weight $p$ with $0\le p<\min(C(T),I(T))$. The residual raw mass, first, second and inverse moments are

$$
n=1-p,\qquad m=v-pT,\qquad s=1-pT^2,\qquad r=u-p/T.
$$

The two strict bounds give $ns-m^2>0$ and $rm-n^2>0$ by expansion. Also $`p<I(T)<v/T`$ since the latter comparison reduces to $(T-v)^2>0$. Hence $m>0$ and the normalized residual has the positive two-point solution in §1. After clearing denominators its polynomial is

$$
q(x)=(rm-n^2)x^2-(rs-nm)x+ns-m^2 .
$$

Direct substitution gives $q(T)=h(T)$, independent of $p$. The residual mean is less than $T$. Thus when $T>\tau_+$ both remaining nodes are below $T$, and the total high weight is precisely $p$. When $T<\tau_+$ one further node lies above $T$, an important distinction between the planted atom and the total. Even then the supremum is sharp by sending $p$ up to the smaller bound.

**Every intermediate value.** Write $`p_*=C(\tau_+)`$. For any desired $`0<p<p_*`$ and $T\le\tau_+$, choose $H>\tau_+$ with $C(H)=p$ by strict decrease. Decrease $H$ slightly at fixed $p$. The strict conditions now hold at the new high node. As the original $H$ is approached, the residual variance vanishes while $rm-n^2$ stays positive since $I(H)>C(H)$. The residual nodes approach zero and $`(vH-1)/(H-v)<v`$. Thus both can be kept below $T$ and the prescribed high mass is achieved. At $`p_*`$ use the original two-point law.

For $T<\tau_+$ the construction planted at $T$ as $p$ ranges from zero toward $I(T)$ has total tail continuous, starting at $`p_*`$ and tending to $I(T)$ by the two bounds. This fills the remaining interval. The extremal-frequency proof in §1 decides when zero is attainable.

## 4 · A concrete pair

Set $u=2,v=4/5$. Then $\tau_\pm=1\pm\sqrt{2/5}$. At $T=2$ the true interval of spectral weights is $[0,1/5)$, and the static share has supremum $1/20$. The [spin calculation](chain.txt) constructs actual systems with weights zero and 0.19 at or above two. At $T=1.3$, every system must have a line in the tail. [The escaping sequence](tail.txt) reduces its weight below four billionths while retaining both readings. Exact moments are imposed before floating-point diagonalization.

Moment bounds have a long history. For an optimization framework see [Bertsimas and Popescu, §2](https://www.mit.edu/~dbertsim/papers/MomentProblems/Optimal-inequalities-in-probability-theory-A-convex-optimization-approach-SIAM15.pdf#page=6). Weighting the law by $1/t$ turns this instance into an ordinary moment problem with moments $(u,1,v,1)$. Here the sharpness includes a physical finite-spin realization within the stated class.
