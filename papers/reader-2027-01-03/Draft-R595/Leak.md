# What can a material phase reader survive leaking?

**R595 · Level information and the surviving phase record**

[Test](leak.py) · [Results](leak.txt) · [Material spectrum](spectrum.txt)

There are two physically different questions. Does the environment record the energy level by the same mechanism in every run? Or can it respond to the source as well? An inequality which is valid in the first case can fail even at **perfect receiver accuracy** in the second.

Let $j$ be one of $m=6$ equiprobable preparations, and take $d=31$ levels. The final joint pure states have form

```math
 |\Psi_j\rangle=\sum_l\sqrt{p_l} e^{i\theta_{jl}}|l\rangle|e_{jl}\rangle,\qquad \|e_{jl}\|=1 .
```

The probabilities $p_l$ are identical across preparations. Allow a different environment measurement for each $j$, so the source label is disclosed to the environment when guessing the level. Write $G$ for its optimal mean success. A single receiver measurement with effects $M_j$ guesses the source from the material system alone with mean success $P$. A mixed environment can be purified, giving any extra registers to the environment for an upper bound. We impose no further interaction law here.

## 1. A dimension-dependent obstruction for arbitrary responses

Set $a=1/m$, $h=(1-G)/(d-1)$. If $G^2+(1-G)^2/(d-1)>a$ then
$$
 z=\frac{a-h}{G-h},\qquad
 \boxed{\displaystyle P\le\left(\sqrt{Gz}+\sqrt{(1-G)(1-z)}\right)^2.}
$$
Below that threshold use $P\le1$. The upper bound arises from a relaxation. It need not be achievable with the same apparatus and populations in all cases. At $G=1$ one gets $P=1/6$ for an optimal receiver. At $G=0.9$ the ceiling is about $0.47731$. Perfect recovery requires $G\le(1+\sqrt{30(31/6-1)})/31\approx0.3929142$. These statements require all spectral populations to match.

**Derivation.** Measure the environment first. Refine its measurement until the conditional receiver states are pure, retaining the same guess for each refined outcome. In one such outcome let $v$ be the normalized state, $g$ its squared component in the guessed level, $M$ the appropriate receiver effect $M_j$, and $D$ dephasing in the level basis. Average over all inputs and all refined outcomes. The means of $g,\langle v|M|v\rangle,\langle v|D(M)|v\rangle$ are respectively $G,P,1/m$. The last identity holds since $\sum M_j=I$ and every unconditional diagonal equals $p$.

For $`0<t<d`$, the expectation of $M$ against $vv^\dagger-tD(vv^\dagger)$ is bounded by its largest positive eigenvalue or zero. There is at most one positive eigenvalue. A positive eigenvalue $u$ solves
$$
 \sum_i |v_i|^2/(u+t|v_i|^2)=1.
$$
At fixed $g$, making the other $d-1$ probabilities equal maximizes the left side by concavity, hence maximizes this eigenvalue. The resulting bound is
$$
 L_t(g)=\tfrac12\left[A+B+\sqrt{(A-B)^2+4g(1-g)}\right],\quad
 A=(1-t)g,\quad B=(1-t/(d-1))(1-g).
$$
This is concave in $g$. In the square root of a quadratic the second derivative has sign determined here by $(1-t)(1-t/(d-1))-1\le0$. Thus $P-ta\le L_t(G)$.

Equivalently $L_t(G)$ is the maximum on $0\le u\le1$ of
$$
 F(u)-t[Gu+h(1-u)],\qquad
 F(u)=(\sqrt{Gu}+\sqrt{(1-G)(1-u)})^2 .
$$
Use $t=F'(z)/(G-h)$. This is positive since $`z<G`$, and less than $d$ since the maximizing $u$ at $t=d$ corresponds to the null vector with components reciprocal to the amplitudes. Its diagonal cost is $`d/(1/G+(d-1)^2/(1-G))\le1/d<a`$. Concavity of $F$ now gives the displayed result. At $G=1$ the environment perfectly resolves the level, so the receiver is diagonal.

## 2. A sharper bound if the response is calibrated

Write $g_{jl}$ for the joint probability of level $l$ and a correct environment guess for input $j$, and $a_{jl}=\langle l|M_j|l\rangle$. Define
$$
 A=\frac1m\sum_{jl}g_{jl}a_{jl}.
$$
The jointly purified state projected onto the correct-guess event has squared norm $G$. The probability for the receiver to guess the source in that normalized projection is $A/G$ because the environment has orthogonal guess flags. Compare that projection with the original state, using a coherent input index register on both sides. Their overlap is $\sqrt G$. Splitting the overlap by the receiver success effect and its complement gives, when $A/G\le G$,
$$
 P\le \left(\sqrt{A}+\sqrt{(1-G)(1-A/G)}\right)^2 .
$$
This estimate is monotone in $A$ in the stated range. For a common environment response, an optimal level measurement can be chosen identically, hence $A=G/m$. The same equality holds if the environmental states differ only by a common unitary per input and individual phases. For approximately matching correct-guess profiles use
$$
 A\le G/m+\frac1{2m}\sum_{jl}|g_{jl}-\bar g_l|,\qquad \bar g_l=\tfrac1m\sum_j g_{jl}.
$$
The correction follows by dropping all negative deviations. If the corrected cost exceeds $G^2$ use section 1.

## 3. Exact counterexample to carrying over the common-response rule

Start with two inputs. Use $p=(2,1,1,1)/5$, $v_l=\sqrt{p_l}$, $Q=I-vv^\dagger$, $w=(1,1/6,1/6,1/6)$. The first receiver state is $vv^\dagger$ and the second is $`Q\,\mathrm{diag}(w)\,Q`$. Both have exactly diagonal $p$. Their supports are orthogonal. In a purification of the second, put the $`l`$th column of $`Q\,\mathrm{diag}(\sqrt w)`$ alongside environment flag $l$. Measuring those flags guesses the level with success
$$
 \sum_l w_l(1-p_l)^2=17/25 .
$$
For the first input the environment can guess the most likely level with probability $2/5$. Tensor the two cases with three orthogonal Fourier states on a three-dimensional factor. Each has uniform diagonal there. The receiver reads all six without error while the environment reaches at least $(17/25+2/5)/6=9/50>1/6$. Padding to 31 levels is possible with zero weights. In the pure comparison before allowing source-dependent correlations, the first four probabilities can also encode an orthogonal pair by phase alone. For example make one component of weight $1/5$ opposite the largest and the other two at angles $\pm 2\pi/3$. Their weighted complex sum vanishes.

**The actual nominal spectrum has the same vulnerability.** For the printed 31 populations and six nominal phase columns in this edition, leave five inputs pure. Orthogonalize those five columns to define their receiver measurement, let $Q$ project onto their common complement, then solve
$$
 \sum_l |Q_{kl}|^2 w_l=p_k.
$$
A positive solution supplies the last receiver state by the same column construction. All six choices of changed input passed numerically with $\min w>0.003$, receiver success within $10^{-12}$ of one, and achieved $G>0.187$. These are floating-point tests of the **nominal** design. They do not certify positivity for every possible corrected spectrum. For each construction the original phases can always be factored out of the purification rows into the explicit $\theta_{jl}$. The remaining row states can depend on $j$. No common unitary coupling to the receptor alone is asserted. This example exploits the possibility that the source also controls the environment.

## 4. Exact optimization if the full population vector matters

The following finite variational formula is sharp without any assumptions on the environment other than the joint-state model. At a required level-guessing score $G\ge g$, choose a receiver POVM $M$ and for that fixed POVM solve the positive-matrix optimization

```math
 \begin{aligned}
 \text{maximize }&\ \tfrac1m\sum_{j,l}\mathrm{tr}(M_j X_{jl})\\
 \text{subject to }&\ X_{jl}\succeq0,\qquad \mathrm{diag}\sum_l X_{jl}=p\quad(\text{each }j),\\
 &\ \tfrac1m\sum_{j,l}(X_{jl})_{ll}\ge g .
 \end{aligned}
```

The maximum over $M_j\succeq0,\sum_jM_j=I$ of this value is the exact desired ceiling. For fixed $M$ the inner problem is a semidefinite program. Joint optimization is bilinear. One direction groups all conditional receiver states by the environment guess. For the other direction purify each $X_{jl}$ with a separate flag $l$ and combine these purifications. Measuring the flag reaches the required score. The fixed row norms give the desired common populations. The environment need have no more than $d^2$ dimensions. Compactness gives attainment. An operator-norm $\delta$-net of POVMs (maximum norm over effects) gives global bounds within $\delta$ by positivity and unit trace. We did not perform a global numerical optimization over this large net.

The operational distinction for gravity is sharp. Matching initial level populations and even exact mean energies cannot demonstrate that backreaction carries no phase information. A calculation needs either a common source-independent interaction, quantitative control over the environment's response profiles, or an explicit joint model. The common-response curve alone can overstate the loss of readability.
