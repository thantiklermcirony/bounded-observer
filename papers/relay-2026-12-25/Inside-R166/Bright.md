# Counting binary factors without a uniform preparation

**R166 · Two repeatable swap readings and reversible controls**

[Overview](README.md) · [Checks](Checks.md) · [Replay](bright.py) · [Saved results](bright.txt)

Suppose two registers can be compared by swap, but their state is unknown. Even the pair may be correlated. Can a reader establish that the dimension of either register is a multiple of four, eight or more?

**Yes, if the joint state after the first reading has full rank and the exact tests below pass.** Each new binary control needs a reversible operation that exchanges its two answers while preserving the earlier answers. The exchanges need not commute with one another. A three-level counterexample shows why knowing that both individual registers look perfectly uniform is insufficient.

## 1. What is measured

Each register has the same finite dimension $D$. Let $F$ swap the entire registers, with projections $\Pi_s=(I+sF)/2$ for outcomes $s=\pm1$. Take the following steps on each run.

1. Measure swap. Keep both registers and record the sign $s$.
2. Apply a chosen unitary word $U$ on the first register with the second held fixed.
3. Measure swap again, record $t$, and average the product $st$ over runs.

The first measurement is **repeatable**. Immediately repeating it without motion would give the same sign. Write $\Omega_s$ for the unnormalized output state in branch $s$, including its probability. Thus $\Pi_s\Omega_s\Pi_s=\Omega_s$. The state when the sign is ignored is $\Omega=\Omega_++\Omega_-$, of trace one. It commutes with $F$ and

$$
\Omega_+-\Omega_-=F\Omega=\Omega F.
$$

The same preparation and first instrument must be used for all words, independently of the chosen word. The second measurement must read the specified swap on the retained system, with no uncontrolled dependence on the first outcome. Operations and their inverses must be reproducible as unitary actions, up to irrelevant overall phases. An identical final unitary on both arms cancels. More generally if the two arms implement $U_1,U_2$, use $U=U_2^\dagger U_1$ in the following formula. Products of relative operations should only be inferred when the apparatus actually implements the required relative words.

The signed mean, which can be negative, is

```math
\begin{aligned}
f(U)&=\mathbb E[st]\\
&=\mathrm{Tr}\big[(U^\dagger\otimes I)F(U\otimes I)F\Omega\big]\\
&=\mathrm{Tr}\big[\Omega(U^\dagger\otimes U)\big].
\end{aligned}
\tag{1}
```

Here $\mathrm{Tr}$ is the ordinary trace. For independent identical inputs $\rho\otimes\rho$ and a Lüders first measurement, $\Omega=\rho\otimes\rho$ and $f(U)=|\mathrm{Tr}(\rho U)|^2$. The argument below does not require this product form or the Lüders update inside each swap eigenspace.

**Faithfulness assumption.** The joint state $\Omega$ is positive definite on the full $D^2$-dimensional pair. For example any full-rank input pair and a Lüders swap measurement suffice, since compressing to the two eigenspaces and adding preserves a positive lower bound. Mere repeatability does not guarantee faithfulness.

### The exact equality detector

Let $Ue_a=e^{i\alpha_a}e_a$ in an orthonormal basis. Put $w_{ab}=\langle e_a\otimes e_b,\Omega(e_a\otimes e_b)\rangle$. The weights sum to one, satisfy $w_{ab}=w_{ba}$ by swap symmetry, and are all positive by faithfulness. Thus

$$
f(U)=\sum_{a,b}w_{ab}\cos(\alpha_b-\alpha_a),
\qquad
\boxed{f(U)=1\ \Longleftrightarrow\ U\text{ is scalar}.}
\tag{2}
$$

Indeed every cosine must equal one. The eigenbasis may depend on $U$. For powers of a fixed unitary the same basis and weights work throughout. This is the reason for using a common preparation.

The assumption is external to the recorded means. In fact the exact arguments only need $\langle v\otimes w,\Omega(v\otimes w)\rangle>0$ for all orthogonal unit pairs $v,w$, since only distinct eigenvectors enter the exclusions. For instance $2\Pi_+/[D(D+1)]$ works despite having no antisymmetric support. The quantitative floor in Section 5 is stronger.

## 2. Recognizing a binary control

Let $B$ be any unitary that passes

$$
f(B^4)=1,\qquad f(B^2)<1,\qquad 2f(B)=1+f(B^2).
\tag{3}
$$

Then, for some phase $\beta$ of modulus one,

$$
\boxed{B=\beta\frac{I+iX}{\sqrt2},\qquad
 X=X^\dagger,\quad X^2=I,\quad X\ne\pm I .}
\tag{4}
$$

Conversely every such control passes (3). The two eigenspaces of $X$ need not yet have equal dimension.

**Proof.** Equation (2) makes $B^4$ scalar. Multiply $B$ by a phase to put its eigenvalues among the four fourth roots of unity. Every phase difference $\delta$ is then a multiple of $\pi/2$. For these angles only,

```math
1+\cos(2\delta)-2\cos\delta
=\begin{cases}4&\delta=\pi\pmod{2\pi},\\0&\text{otherwise}.\end{cases}
```

Consequently $1+f(B^2)-2f(B)$ is four times the total weight on ordered pairs of antipodal eigenvalues. Its vanishing excludes every antipodal pair by positivity. At most two distinct roots remain and, if two, they are adjacent. The strict inequality in (3) rules out a singleton by (2). Moving their common phase to the midpoint of the shorter arc puts the eigenvalues at $e^{\pm i\pi/4}$. The difference of the corresponding spectral projections gives $X$. Conversely the two adjacent values have no antipodal pair and their squares differ, proving all three tests.

In particular this calibration uses neither a known spectrum nor a prescribed value $f(B)=1/2$. Equal eigenspace dimensions and equal input weights are different conditions.

## 3. Reading preservation and reversal

For a calibrated $B$ as in (4) and any unitary $V$,

```math
\begin{aligned}
 f(BVB^\dagger V^\dagger)=1
 &\quad\Longleftrightarrow\quad VXV^\dagger=X,\\
 f(BVBV^\dagger)=1
 &\quad\Longleftrightarrow\quad VXV^\dagger=-X.
\end{aligned}
\tag{5}
```

Remove $\beta$ and write $B_0=(I+iX)/\sqrt2$. This changes either word only by a phase. The first test makes $VB_0V^\dagger$ a scalar multiple of $B_0$, the second a scalar multiple of $B_0^\dagger$. All three operators have the same set of distinct eigenvalues $`\{e^{i\pi/4},e^{-i\pi/4}\}`$. Its only rotational stabilizer is one, since the two values are neither equal nor antipodal. The scalar multiple in each case is therefore exactly one. Comparing the coefficients of $i$ in (4), or simply subtracting $I/\sqrt 2$, proves the desired equations. The converses follow by substitution. A reversal is thus a unitary identification of the two eigenspaces, which forces equal dimensions.

## 4. A finite dimension certificate

Take $n\ge1$ calibrated controls $B_1,\ldots,B_n$ and $n$ unitary operations $V_1,\ldots,V_n$. Use (3) on every $B_j$. In addition require

```math
\begin{aligned}
 f(B_i B_j B_i^\dagger B_j^\dagger)&=1 &&(i<j),\\
 f(B_j V_j B_j V_j^\dagger)&=1 &&(1\le j\le n),\\
 f(B_i V_j B_i^\dagger V_j^\dagger)&=1 &&(i<j).
\end{aligned}
\tag{6}
```

Then

$$
\boxed{D=2^n m\quad\text{for some integer }m\ge1.}
$$

In fact the recovered $X_j$ are simultaneously the standard diagonal binary observables on $n$ separate two-level factors tensored with the identity on a common $m$-dimensional factor.

**Proof.** The first row and (5) make $B_j$ commute with $X_i$, hence $X_j$ commute with $X_i$. The other rows give $V_jX_jV_j^\dagger=-X_j$ and $V_jX_iV_j^\dagger=X_i$ for $`i<j`$. In each joint eigenspace of the earlier $X_i$, the new $X_j$ therefore splits that space into two pieces exchanged bijectively by $V_j$. Starting with the full space, each split halves every existing dimension. All $2^n$ sign strings have the same positive multiplicity $m$. Choose a basis within each final piece and label its vectors by the sign string and a multiplicity index. This gives the asserted tensor representation.

The tests use at most $3n+n+2\binom n2=n^2+3n$ exact means, each for a word of at most four elementary operations if inverse controls are available directly. This is a count of settings. Determining equality of means is an idealization.

A flip may change later answers. Nothing requires the $V_j$ themselves to act as separate Pauli flips or even square to the identity. Conversely the dimension bound is attained by taking the $X_j$ to be Pauli $Z$ at their respective sites and the $V_j$ to be the corresponding Pauli $X$, with arbitrary common multiplicity. No claim of spatial separation or dynamically independent subsystems follows.

## 5. Four levels that pass, three that should fail

### A faithful example with a negative mean

Write $Z=\mathrm{diag}(1,-1)$ and let $X$ be the Pauli flip. In dimension four use (4) with $\beta=1$ and

$$
X_1=Z\otimes I,\qquad X_2=I\otimes Z,\qquad
V_1=X\otimes X,\qquad V_2=\mathrm{diag}(1,i)\otimes X .
$$

These pass (6). The first flip changes the second answer too, and the flips do not commute. As a correlated input take $\Omega=(I-F/2)/14$ on the pair of four-level registers. It has full rank, trace one, and a Lüders swap leaves it unchanged when the outcome is ignored. Using $\mathrm{Tr}(F(A\otimes B))=\mathrm{Tr}(AB)$ gives

```math
f(U)=(|\mathrm{Tr}\,U|^2-2)/14,\qquad
f(B_j)=3/7,\quad f(B_j^2)=-1/7 .
```

The calibration works even though interpreting the signed means themselves as probabilities would fail.

### A false certificate with perfectly uniform marginals

Take $D=3$, $B=\mathrm{diag}(1,i,-1)$, and let $V$ exchange levels 0 and 1 while fixing level 2. Start with two independent maximally mixed registers. The first swap outcomes have probabilities $2/3$ and $1/3$. Use a repeatable instrument that reads swap and then resets within the observed eigenspace. With $|\psi_\pm\rangle=(|01\rangle\pm|10\rangle)/\sqrt2$ use the following conditional states.

* On the positive outcome prepare the equal mixture of $|\psi_+\rangle$ and $|22\rangle$.
* On the negative outcome prepare $|\psi_-\rangle$.

Each new state has the required swap sign. Ignoring that sign gives

$$
\Omega=\tfrac13\big(|01\rangle\langle01|+|10\rangle\langle10|
                          +|22\rangle\langle22|\big).
$$

Each marginal is $I/3$. The joint state has rank three out of nine. It gives

$$
f(B^4)=1,\qquad f(B)=1/3,\qquad f(B^2)=-1/3,\qquad
f(BVBV^\dagger)=1 .
$$

Indeed $BVBV^\dagger=\mathrm{diag}(i,i,1)$, which is nonscalar but invisible to (2) on the occupied pairs. The third level also hides an antipodal eigenvalue of $B$. All tests for $n=1$ pass, yet three is odd. A full-rank input **before** a repeatable first measurement cannot replace the joint faithfulness assumption **after** it.

### Exact tests and finite errors

Mix the preceding reset instrument with probability $\epsilon$ of using the ordinary Lüders instrument instead, on the same input. For $0<\epsilon\le1$ the new joint state is faithful with smallest eigenvalue $\epsilon/9$. The fourth-power equality still holds, but

$$
1+f_\epsilon(B^2)-2f_\epsilon(B)=8\epsilon/9,\qquad
1-f_\epsilon(BVBV^\dagger)=4\epsilon/9 .
$$

These follow by linearity since the Lüders branch gives $`|\mathrm{Tr}\,U/3|^2`$. Thus arbitrarily small errors in the equality tests can mimic success in the wrong dimension, even among faithful preparations. In this example the limiting readings also occur for a genuine two-level model. Take $B'=\mathrm{diag}(1,i)$, the ordinary flip, and a diagonal pair state with weights $(1/6,1/3,1/3,1/6)$ in the order $00,01,10,11$. A Lüders first measurement preserves that state when averaged. Its readings agree on all four tests with the three-level reset limit. Even the full two-sign distributions agree on those four words. Both first signs have mean $1/3$. Both averaged pair states and all four test words are diagonal in the chosen bases, so the second marginal also has mean $1/3$. The two marginal means and product mean determine all four probabilities.

A supplied quantitative floor $\Omega\ge\gamma I/D^2$ gives at least the following estimate for any unitary word,

```math
1-f(U)\ \ge\ \gamma\left(1-\left|\frac{\mathrm{Tr}\,U}{D}\right|^2\right).
```

Sum $w_{ab}(1-\cos(\alpha_b-\alpha_a))$ using $w_{ab}\ge\gamma/D^2$. This bounds the distance of the trace reading from a scalar return. It does not by itself certify exact divisibility from noisy data.

## 6. Replay

Run **python -B bright.py** with assertions enabled and compare with [bright.txt](bright.txt). The reference run used Python 3.12 and NumPy 2.3.5. The code evaluates the four joint outcome probabilities and independently checks (1) for each tested unitary. It tests the correlated example, two independent nonuniform inputs with the same density, the false three-level certificate, its two-level counterpart and four full-rank perturbations. Numerical comparisons use absolute tolerance $2\times10^{-12}$. These are synthetic checks. The dimension result is a written argument under the stated instrument and state assumptions.
