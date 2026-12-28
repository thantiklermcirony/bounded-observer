# Can a finite edge take loads and almost never signal on blanks?

Daniel John Murray · Bounded Observer · R309 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](blanks.py) · [Results](blanks.txt)

**Yes over a finite watch, even with perfect immediate uptake and no permanently silent subspace.** But the preparation and the retention time matter. In one exact reversible example the chance of any signal in $10^8$ consecutive blank contacts on a single uniform start is below $0.000976563$. One specially prepared start signals on the first contact with certainty. Demanding that the device keep an arbitrary earlier load quietly is much stronger than asking it to take the load when it arrives.

This answers the first question of *Can the grain fall?* in a finite weight-sector model. A signal means departure from the specified quiet output. A literal empty carrier can be identified separately only if there is a label distinguishing its return from silence.

## 1 · Count all the output space

Let the body's upper weight sector $F$ have dimension $m$, and its sector $L$ one unit lighter have dimension $n\le m$. A fresh carrier has a blank state of weight zero and a loaded state of weight one. In total weight equal to the upper body weight take a unitary

```math
 U=\begin{pmatrix}A&B\\ C&D\end{pmatrix}
 \quad\text{on}\quad
 (F\otimes|0\rangle)\oplus(L\otimes|1\rangle).
```

Use identity on other total weights. The quiet output is the upper block with its single blank label. Given a blank on $F$, a signal here is a loaded output, leaving the body lighter. Given a load on $L$, uptake means a quiet output with the weight now in the body. A physical output wire exists in both cases. We are testing its state, not counting wires by clicks.

Since $I-AA^\dagger=BB^\dagger$ and $I-A^\dagger A=C^\dagger C$, the blank signal and load uptake effects have the same nonzero eigenvalues. This gives the same forward balance as the binary shell in R297,

$$
 \Pr(\text{signal}\mid I_m/m,\text{blank})
 =\frac n m\Pr(\text{uptake}\mid I_n/n,\text{load}).
$$

In particular, blank failure at most $\epsilon$ on **every** pure state bounds uptake on every load state by $\epsilon$, without the dimension ratio. A uniform *average* is different.

If additional outputs are allowed while the quiet block still has dimension $m$, the first equality becomes $I-AA^\dagger\succeq BB^\dagger$. The lower bounds on departures survive. Nothing forces a fraction of these departures to be flagged **empty** returns. All could carry weight, as they do in this example. If several distinguishable output records are classed as quiet, the quiet block must be enlarged. Treating all of them as one state would hide a physical memory.

## 2 · What a finite observer can catch

Use $T$ blank inputs on one body, with no re-preparation after silence. Monitor each outgoing carrier once. The unitary may vary by contact. For the all-quiet branch put

$$
 K=A_T\cdots A_1,\qquad
 Q_T=I-K^\dagger K,\qquad
 q_T(\rho)=\mathrm{Tr}(\rho Q_T).
$$

This is the probability of **at least one** signal. It includes the change of conditional body state after each quiet observation. The two-weight example permits at most one signal on a blank stream. For a general binary input string the number of blank-to-load events minus load-to-blank events is exactly the initial minus final body weight on every weight-resolved history. Timing independence is unnecessary.

First impose the calibration $B_j^\dagger B_j=p I_n$ at every step. Every load direction is taken with probability $p$. Set $M=m/n$, $a=1-(1-p)^T$ and $b=1-(1-p)^{T/M}$. The next table gives extrema **over allowed devices**, for integer $M\ge2$. Minimum and maximum over inputs refer to the device held fixed.

| Detection statistic | Smallest possible | Largest possible |
|---|---:|---:|
| Uniform average $q_T(I_m/m)$ | $a/M$ | $Tp/M$ if $T\le M$, otherwise $b$ |
| Least detectable input $\lambda_{\min}(Q_T)$ | $0$ | $0$ if $`T<M`$, otherwise $b$ |
| Most detectable input $\lambda_{\max}(Q_T)$ | $p$ if $T\le M$, otherwise $b$ | $a$ |

Every endpoint can be attained by **one fixed unitary repeated throughout the watch**. The design may depend on the chosen horizon. For $M=1$ all three statistics are $a$. The inequalities continue to hold for noninteger $M>1$ without the full attainment claim.

**Proof of the bounds.** Each $A_j$ has $n$ singular values $\sqrt{1-p}$ and $m-n$ ones. Hence $0\preceq Q_T\preceq a I$. The first step gives $\lambda_{\max}(Q_T)\ge p$. The first-signal amplitudes are $C_j A_{j-1}\cdots A_1$. Stacking them yields a Gram matrix $Q_T$, so its rank is at most $Tn$ and its trace at most $Tnp$. Also $\det(K^\dagger K)=(1-p)^{Tn}$. The geometric mean of its eigenvalues lies between their minimum and arithmetic mean. This gives the bounds involving $b$.

For the lower average, write $s_i(X)$ for descending singular values. The product of the largest $k$ is the largest volume expansion of a $k$-frame, hence submultiplicative. It follows that

$$
 \sum_i s_i(K)^2\le
 \sum_i\prod_j s_i(A_j)^2
 \le\frac1T\sum_j\sum_i s_i(A_j)^{2T}.
$$

For detail, take logarithms of the squared singular values. Each prefix sum for the product matrix is at most the corresponding sum for the coordinatewise products. Subtract $kt$ from each prefix and maximize over $k$ including zero. This bounds the sum of positive parts above $t$. Integrating against $`e^t\,dt`$ gives the first inequality, with zero singular values handled by continuity. The second is scalar arithmetic–geometric mean. The right side is $m-na$.

This proof also gives the **sharp answer for mean-only uptake**. If $`\mathrm{Tr}\,B_j^\dagger B_j/n\ge p`$ at each contact, let $k=\lfloor np\rfloor$ and $u=np-k$. Then

$$
 \boxed{q_T(I_m/m)\ \ge\ \frac{k+1-(1-u)^T}{m}.}
$$

Indeed $1-(1-x)^T$ is increasing and concave on $[0,1]$. At fixed total uptake its sum is minimized by concentrating the uptake eigenvalues into $k$ ones, a remainder $u$ and zeros. Aligning the same directions every step attains the bound. The bound $a/M$ instead holds whenever **every** load direction has uptake at least $p$.

For exact calibration and a known initial density $\rho$, the smallest possible detection probability is $a$ times the sum of its $n$ smallest eigenvalues. This follows from $Q_T\le aI$ and $`\mathrm{Tr}\,Q_T\ge na`$ by filling its diagonal first against the least populated states. The aligned device realizes it.

## 3 · Stationary devices that attain the table

Any proposed $A$ with the stated singular values can be completed. In its singular bases pair each attenuated direction with one lower input by the orthogonal matrix

```math
 \begin{pmatrix}\sqrt{1-p}&\sqrt p\\ \sqrt p&-\sqrt{1-p}\end{pmatrix},
```

and leave the other directions unchanged. Restore the two singular bases. This constructs a full reversible weight-preserving step.

* Keep the same $n$ attenuated directions stationary for the smallest average, a silent complement and the largest possible input response.
* Cycle $M$ blocks of $n$ axes, attenuating one block on passage. For $T\le M$ precisely $Tn$ directions are touched once. For $p=1$ all inputs have signalled by $M$.
* For $`0<p<1`$ and $T\ge M$, even when $T$ is **not** a multiple of $M$, use the following fixed step on each of $n$ copies of an $M$-dimensional block.

Choose distinct $`T`$th roots of unity $\omega_j$ and let $\lambda_j=(1-p)^{1/(2M)}\omega_j$. Give a basis $v_j$ the Gram matrix

$$
 \langle v_i,v_j\rangle=(1-\bar\lambda_i\lambda_j)^{-1},
 \qquad A v_j=\lambda_j v_j.
$$

The geometric series shows positivity, strict by the first $M$ Vandermonde rows. In this basis the quadratic form of $I-A^\dagger A$ has every entry one. Thus the defect has rank one and is positive. The determinant gives the one exceptional squared singular value $1-p$. Yet the $`T`$th **power** of $A$ equals $(1-p)^{T/(2M)}I$. Every input therefore has detection probability $b$.

For $m=15,n=3,p=0.4,T=7$, a uniform launch detects with probability $0.19440128$ in the aligned device and $0.51088413$ in the last device. The same mean uptake concentrated into $1,0.2,0$ lowers detection to $0.11935232$ under alignment. Seven independent uniform re-preparations would instead give $1-(1-0.4/5)^7$.

## 4 · Retaining a load costs observable departures

Suppose a single load arrives at slot $j$ on the lower sector, with the earlier lower-plus-blank steps acting as identity. Define $H_j=A_T\cdots A_{j+1} B_j$. Its squared norm on an input is the probability of uptake followed by silence to the deadline. Write $\mathcal H=[H_1\ \cdots\ H_T]$. Telescoping the quiet row identity gives

```math
 I-KK^\dagger=\mathcal H\mathcal H^\dagger,
 \qquad m q_T(I_m/m)=\sum_j\|H_j\|_F^2 .
```

This is the finite storage identity of R250 in weight-sector form. The nonzero spectrum of $Q_T$ also equals that of $\mathcal H^\dagger\mathcal H$. With no record of insertion time other than the incident carrier string, $\mathcal H$ is the quiet amplitude for a coherent superposition of the single-load histories. Requiring survival at least $`p_*`$ for every insertion time on a uniform lower input forces $`q_T(I_m/m)\ge Tnp_*/m`$. Requiring it for **every coherent superposition**, with $`p_*>0`$, already forces $m\ge Tn$ by rank. The cyclic construction attains both costs through $M$ steps.

For a fixed step put $`h_j=\|A^j B\|_F^2/n`$. The first-signal probability at step $j+1$ from the uniform upper sector is exactly $nh_j/m$, by taking differences of the storage identity. It can only decrease with $j$. This is an unconditional first-event distribution, not a conditional hazard.

For completeness let $r$ be the dimension spanned by all $A^j B$ columns. The orthogonal complement is invariant under $A^\dagger$ and $A^\dagger$ preserves norms there by the row identity. In finite dimension it is therefore a reducing unitary part. The reachable part has no unit-modulus eigenvector, since such a vector would also be an eigenvector of $A^\dagger$ and orthogonal to all columns. Thus powers vanish on that part and the probability of ever signalling from the uniform upper sector is $r/m$. For mean immediate uptake $p>0$, a uniform load conditioned on uptake has expected delay to re-emission $\sum_{j\ge0}h_j/p=r/(np)$ blank contacts. Including the initial loaded trial and immediate reflections gives the familiar monitored return mean $1+r/n$ of [Bourgain, Grünbaum, Velázquez and Wilkening, Theorem 3.2](https://arxiv.org/pdf/1302.7286#page=16).

**Can the minimum coexist with eventual detection?** Under the fixed-step calibration $B^\dagger B=pI_n$ with $`0<p\le 1`$, $`n<m`$, the answer is no once $T\ge2$. The least squared singular value of $A$ gives $h_j\ge p(1-p)^j$. Attaining the average lower bound forces equality at $j=1$. Thus the range of $B$ must be exactly the $n$-dimensional attenuated input space. By the quiet row identity this is also the attenuated output space. Its complement is a reducing unitary part, hence permanently silent. Section 5 shows how closely an eventually detectable device can approach this minimum for a fixed watch.

## 5 · A long quiet watch without permanent hiding

Take $m=1024$, $n=1$, $p=1$. Attenuate the first coordinate fully and then rotate the upper output by a fixed unitary $R$ with the discrete Fourier basis as eigenvectors and phases $j\delta/m$, $`0\le j<m`$, $\delta=10^{-10}$. Thus $A=R(I-|0\rangle\langle0|)$ and $B=R|0\rangle$. A norm-preserving eigenvector of $A$ would be an eigenvector of $R$ perpendicular to the first coordinate. None exists. Every start eventually signals.

Set $\Pi=I-|0\rangle\langle0|$. The first contact detects one full row. At contact $j\ge 2$ the row for the first signal is

$$
 \langle 0| A^{j-1} = \langle0|(R-I)\Pi A^{j-2}.
$$

Its squared norm is at most $\delta^2$ since $A$ is a contraction. The disjoint first-signal events contribute their squared row norms divided by $m$ on a uniform start. Thus for $T=10^8$,

$$
 \frac1m \le q_T(I_m/m)\le\frac{1+(T-1)\delta^2}{m}<0.000976563 .
$$

The price is immediate. A newly accepted load lands nearly on the direction that signals next. Long quiet storage would violate section 4. The example uses a chosen sector ratio, a pure supply of blank carriers, a very weak rotation and a specified receiver. Finiteness and reversibility alone set neither the ratio nor a mixing time for a physical edge.

## 6 · What an observer with active control can guarantee

Suppose an observer can rotate the upper sector privately just before each blank contact. The device may change orientation arbitrarily between contacts, with each contact fixed before its current private rotation. Assume mean uptake at least $p$ on every contact and no extra hidden systems controlling the response beyond the declared sector. Start from any upper state. With mandatory outgoing tests and access only to the rotations and those tests, the sharp guaranteed probability of a signal in $T$ contacts is

$$
 1-(1-np/m)^T .
$$

Indeed apply a fresh uniform phase ramp and cyclic shift, each indexed from zero to $m-1$. The phase average removes off-diagonals by the roots of unity sum. The shift average makes the diagonal uniform. Conditional on every previous silent history, averaging the fresh rotation therefore guarantees at least $np/m$ now. Multiply the bounds on conditional silence. This does not require independent body preparations.

Conversely choose an independent uniform subset of $n$ basis axes at each time and let the device use a paired rotation of uptake $p$ on them. Whatever the observer's current state, averaging that device choice gives exactly $np/m$ conditional signal probability. Some deterministic sequence of such devices must do at least as well at hiding against the proposed strategy. This upper argument allows varying devices. It does not bound what can be learned from a calibrated stationary law. The observer pays for control of the sector and up to $m^2$ choices per tick. If that setting is predictable to the device in advance the guarantee need not hold.
