# When an unknown wait helps

**Daniel John Murray · Bounded Observer R437 · Written results for review**

[Guide](README.md) · [Experiment and notation](Bell.md) · [Continuous waits](clock.py) · [Output](clock.txt) · [Discrete waits](times.py) · [Output](times.txt) · [Precedents](Times-context.md)

The same shared reference can face three different timing problems. Choosing once at random, redrawing on every visit and announcing one fixed delay in advance lead to different guarantees.

## 1 · A finite algebraic test

Let $G=\sum_{k=1}^r g_k\Pi_k$ be the comparison generator with distinct energies. Set $R_0=I-JJ^\dagger$ and $B_k=R_0\Pi_k J$. Then the true spectator space in [Bell](Bell.md) is
$$
 S=\bigcap_{k=1}^r\ker B_k .
$$
Indeed if $x$ is in this intersection then the span of $\Pi_kJx$ lies inside $JE$ and reduces $G$. Pulling that span back by $J$ gives a hidden subspace with perfect passage at all times, including after any sequence of visits. Conversely, the lift of any spectator space is invariant under every spectral projector, by polynomial interpolation. This also proves $S=\bigcap_{j=0}^{r-1}\ker(R_0 G^j J)$.

A smaller test uses $L=J^\dagger GJ$ and $F=R_0GJ$. The largest $L$-invariant space in $\ker F$ is precisely $S$, because $GJ=JL+F$. Hence
$$
 S=\ker\left[\sum_{j=0}^{h-1}(L^j)^\dagger F^\dagger F L^j\right] .
$$
The upper limit follows by the characteristic polynomial of $L$. This uses a model, not an estimate from a finite run of quiet bits.

## 2 · Redraw from a distribution

For an independent delay with law $\mu$ on each visit the first red effect satisfies
$$
 D_1=\sum_{k,l}\Gamma_{kl} B_k^\dagger B_l,\qquad
 \Gamma_{kl}=\int e^{it(g_k-g_l)}d\mu(t),\qquad
 D_1\ \succeq\ \lambda_{\min}(\Gamma)\sum_k B_k^\dagger B_k .
$$
Expand the squared norm of $R_0 e^{-itG}Jx$ and use the Gram inequality. If the support has a finite accumulation point, any exponential sum with zero mean square vanishes on the support by continuity and everywhere by analyticity. Its first $r$ derivatives starting at order zero give a nonsingular Vandermonde system. Thus $\Gamma$ is positive definite and **$\ker D_1=S$ already**. We obtain the full [exponential miss bound](Bell.md) with block size one, without knowing the realized wait. One successful shot does not establish certain passage. Very narrow timing distributions or nearly degenerate energies can give a very small lower bound.

For a uniform wait on $[0,T]$, diagonal entries of $\Gamma$ equal one and off-diagonal magnitudes are at most $\min(1,2/(T|g_k-g_l|))$. Subtracting the largest row sum of off-diagonal magnitudes from one gives a conservative lower bound by $2|xy|\le |x|^2+|y|^2$. A finite alternative uses $r$ consecutive multiples of a spacing with distinct eigenphases and strictly positive weights. The same Vandermonde argument applies. These alternatives require an independent timing mechanism shared by device and reference. Rate mismatch remains a [separate calibration problem](../Draft-R434/Calibration.md).

## 3 · Draw once and keep that wait

For **each fixed pair** $H,K$, a single time drawn from an atomless distribution separates the eigenphases of $G$ almost surely. The excluded times are a finite union of countable sets $2\pi\mathbb Z/(g_k-g_l)$ for $k\ne l$. The stable kernel after at most $h$ visits lifts to a reducing subspace of $e^{-itG}$ within $JE$. Its spectral projectors recover those of $G$, so the kernel equals $S$. A known upper bound on spectral width also suffices if the chosen positive delay times that bound is less than $2\pi$.

A single wait announced **before** the choice of the law admits exact aliases. Two specified irrationally related delays work simultaneously for every finite pair by [Bell](Bell.md). Adversarially choosing a different law after seeing a random delay changes the order of the quantifiers.

## 4 · Two settings may need all $h$ visits

Here is a sharp family for delays $1,\sqrt2$ with both probabilities positive. Take a qubit with proposed $K=0$ and a hidden space of dimension $h\ge2$. Both conditional hidden Hamiltonians have eigenvalues in $2\pi\mathbb Z$, so the first wait makes no change. We design their second-wait actions $U,V$ to differ in exactly one direction that moves at every step.

Choose a positive integer $q$ with $z=e^{-2\pi i q\sqrt2}$ of argument $\alpha\in(0,\pi/h)$ by irrational rotation density. Set $x_j=z^{2j}, y_j=z^{2j+1}$ for $`0\le j<h`$, and $c=z^h$. Take arguments $2j\alpha,(2j+1)\alpha\in[0,2\pi)$. Let $X,Y$ be the monic polynomials of roots $x_j,y_j$, respectively. Put
$$
 w_j=-\frac{Y(x_j)}{(c-1)x_j X'(x_j)} .
$$
This residue formula for a rank-one unitary perturbation is classical. See [Forrester and Zhang, equations (3.10)–(3.11)](https://arxiv.org/pdf/1905.05314#page=8). The weights are real and positive. In each difference use $e^{ia}-e^{ib}=2i e^{i(a+b)/2}\sin((a-b)/2)$. The phases cancel since the sum of the $y$ arguments exceeds the $x$ sum by $h\alpha$, and the numerator has one more negative sine than the denominator by interlacing. Partial fractions give
$$
 Y(t)/X(t)=1-(c-1)\sum_j w_j x_j/(t-x_j).
$$
At zero the left side is $c$, hence the weights sum to one. With $v_j=\sqrt{w_j}$, set $U=\mathrm{diag}(x)$ and $V=U(I+(c-1)vv^\dagger)$. Both are unitary. The determinant formula for a rank-one update gives $V$ characteristic polynomial $Y$. In the respective eigenbases take the two conditional energies $2\pi q(2j)$ and $2\pi q(2j+1)$. Their qubit-controlled direct sum realizes the stated waits. An additional common diagonal candidate on the qubit cancels in the reference.

A vector passes the second wait certainly precisely if $Ux=Vx$, or $v^\dagger x=0$. On that kernel it advances by $U$. All length-$`n`$ histories pass certainly exactly on $\bigcap_{k=0}^{n-1}\ker(v^\dagger U^k)$. The rows have Vandermonde rank $\min(n,h)$, so the kernel loses one dimension each visit until zero. [Checks](times.txt) include this construction through dimension six.

## 5 · Almost invisible errors

Conversely take diagonal $K$ (the script uses $0.37 Z$) and set $H=K+2\pi v|1\rangle\langle1|$, with odd integers $v$ from successive solutions of $u^2-2v^2=-1$. Delay one gives exact agreement. Delay $\sqrt2$ gives red probability $\sin^2(\pi v\sqrt2)$ tending to zero since $|v\sqrt2-u|=1/(u+v\sqrt2)$. At time $1/2$ the action relative to the candidate flips the sign of Pauli $X$ under conjugation, an operator-norm difference of two. With second-wait weight $2/3$ and $v=33461$ the mean first red probability is about $7.35\times10^{-10}$. A finite adversarial frequency range or a time distribution can make a decisive difference. These are exact model comparisons and synthetic checks, with no empirical claim.
