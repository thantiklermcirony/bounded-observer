# Which clocks agree when observers share a subsystem?

**Bounded Observer R582 · Conditional theorem and experimental proposal**  
[Earlier single-clock test](../Draft-R581/Clock.md) · [Calculation](overlap.py) · [Recorded results](overlap.txt)

Two laboratories share the middle of a three-part system. The clocks assigned to their two rooms need not commute, even when the rooms fit together perfectly. The correction is to **run the middle clock backwards once**. The two possible orders of this corrected sequence give an experiment with a precise meaning. A discrepancy certifies that the observed pair of reduced states has no exact quantum Markov completion. Agreement alone cannot exclude information hidden from both laboratories.

This result concerns modular evolution in finite quantum mechanics. It assumes a tensor division, density matrices, and access to the indicated evolutions. [R581](../Draft-R581/Clock.md) gives a separate test of whether record weights generate an independently observed clock. A nonzero discrepancy here supplies no evidence by itself for spatial curvature, physical redshift or gravity.

## 1. Correcting the shared time

Take a faithful state $\rho$ of $ABC$ and its reductions $L=\rho_{AB}$, $M=\rho_B$, $R=\rho_{BC}$. Tensor with spectator identities when necessary. Write $x=I(A:C\mid B)$ for the conditional mutual information in nats, so

$$
 K=\log\rho-\log L+\log M-\log R,\qquad
 x=\mathrm{tr}(\rho K)=S(L)+S(R)-S(M)-S(\rho).
$$

At dimensionless time $t$ let

$$
 U(t)=\rho^{it},\qquad F(t)=L^{it}M^{-it}R^{it},\qquad
 G(t)=R^{it}M^{-it}L^{it}.
$$

These definitions fix signs and scalar phases by normalized states. Each laboratory gets to enact its own evolution once. Since each already contains $B$, the middle factor removes one extra advance.

**Two exact questions.**

1. Does the **actual** state have $U(t)=F(t)$ at all times? Exactly when $x=0$. The forward implication follows by differentiation and tracing. The reverse implication follows from the bound below, or from the [finite quantum Markov structure theorem](https://arxiv.org/abs/quant-ph/0304007). Then $G=F$ too.
2. Is there **some** Markov state with the given reductions? Exactly when $F(t)=G(t)$ on a nonempty open interval. For necessity apply the first result to a Markov completion. With faithful marginals its Markov block decomposition makes the completion faithful. For sufficiency analytically continue the matrix equality to $t=-i/2$. Then $\Theta=L^{1/2}M^{-1/2}R^{1/2}$ is Hermitian. In particular it is normal, the [Di Giorgio–Mateus–Mera compatibility criterion](https://arxiv.org/abs/1902.10087). Explicitly $\Theta\Theta^\dagger=\Theta^\dagger\Theta$ has the $AB$ and $BC$ marginals by tracing the two expressions in turn. A Petz map on $B$ reconstructs this state from $L$ while taking $M$ to $R$, giving equality by data processing in both directions.

There is a finite exact version of question 2. Form the distinct frequencies $\omega=\log l-\log m+\log r$ from the three spectra, in number $J$. Each matrix entry of $F-G$ is a sum of those exponentials. Choose $\Delta>0$ with $\Delta$ times the frequency spread below $2\pi$. Equality at $0,\Delta,\ldots,(J-1)\Delta$ suffices by the Vandermonde determinant. It is exact equality of probabilities that is required. Ill-conditioned interpolation at finite precision is a separate issue.

**Two controls.** Take a generic faithful entangled or correlated $AB$ state times an independent $C$. This is Markov. Yet $[\log L,\log R]=[\log L,\log M]$ need not vanish. Our numerical example has unnormalized Frobenius norm 2.39452. The corrected test is exactly quiet. Conversely take $\rho=(I+Z_A Z_B Z_C/2)/8$ on three qubits. All proper marginals are maximally mixed. Both paths agree for every time, yet $x=0.130812$ nats and the actual global evolution is nontrivial. No operation that depends only on the two marginal descriptions can choose between this state and the maximally mixed completion.

## 2. A quantitative test without a lower eigenvalue cutoff

Use the input-weighted distance $`d_F(t)=\|(U(t)-F(t))\sqrt\rho\|_2`$, where the norm is Hilbert–Schmidt. Define $d_G$ correspondingly. For an independently controllable coherent choice of the two local orders on the actual input, the probability of a minus click after recombining a balanced path qubit is

```math
 p(t)=\tfrac14\|(F(t)-G(t))\sqrt\rho\|_2^2.
```

The experiment requires coherent routing, relative phase calibration and the ability to implement the overlap reversal. It uses no controlled global $\rho^{it}$. Path-dependent changes to the operations could themselves produce a click. The test is independent of a scalar phase attached to any one of the three component gates if it is the same in both orders.

**Bound.** Let $d=\min(\dim A,\dim C)$ and for any $\beta>0$ put

$$
 B_\beta(x,d)=2(1+\beta)x\log\left(1+\frac{8d}{\beta x}\right),\qquad B_\beta(0,d)=0 .
$$

For arbitrary faithful finite states, including noncommuting marginals,

```math
 \mathrm{tr}(\rho K^2)\le B_\beta(x,d),\qquad
 \max\{d_F(t)^2,d_G(t)^2,p(t)\}
 \le \frac{\sinh^2(\pi t)}{\pi^2}\,B_\beta(x,d).
```

The estimate does not depend on the dimension of the shared room $B$. It weights preparations by the actual state. It does not control arbitrary interventions on rare inputs. The factor grows quickly at long times. For fixed positive $\beta$, $B_\beta$ is increasing in $x$, as seen from $\log(1+y)>y/(1+y)$ for $y>0$. Thus an observed lower confidence bound for $p(t)$ at a prespecified nonzero time gives a lower confidence bound on $x$ by scalar inversion. Use independent fresh repetitions and a validated error model. The calculation below uses ideal probabilities only.

## 3. Proof by comparing resolvents

The proof uses the relative modular compression behind [Carlen and Vershynina's data processing estimates](https://arxiv.org/abs/1710.02409). We give the details because interchanging a product of clocks and the exponential of a sum would be invalid.

On Hilbert–Schmidt spaces of matrices over $ABC$ and $BC$ introduce the positive definite superoperators

$$
 T(X)=L X\rho^{-1},\qquad N(Y)=M Y R^{-1}.
$$

Let $v=\sqrt\rho$, $u=\sqrt R$, and $VY=(I_A\otimes (Y R^{-1/2}))\sqrt\rho$. Then $V$ is an isometry, $Vu=v$, and $V^\dagger T V=N$. For the first assertion take the partial trace of $\rho$ over $A$. For the last assertion, cyclically cancel the factors of $\rho$ in the quadratic form of $T$ on $VY$, then trace $L$ over $A$. The logarithm splits into left and right actions because these commute. Hence

```math
 x=\langle u,\log N\,u\rangle-\langle v,\log T\,v\rangle .
```

For $s>0$ put $h(s)=(s+T)^{-1}v-V(s+N)^{-1}u$ and $k(s)=s h(s)$. Expanding the square and using the compression gives

$$
 \langle h(s),(s+T)h(s)\rangle
 =\langle v,(s+T)^{-1}v\rangle-\langle u,(s+N)^{-1}u\rangle.
$$

By integrating the scalar logarithm identity in each spectrum one obtains

```math
 x=\int_0^\infty\langle h,(s+T)h\rangle\,ds
 \ \ge\ \int_0^\infty\|k\|_2^2\,\frac{ds}{s}.
```

Two extreme-scale estimates exploit the missing system's dimension $c=\dim C$. At small scales, bounding the squared difference by twice each squared length gives

```math
 \int_0^\infty\|h\|_2^2\,ds
 \le 2\langle v,T^{-1}v\rangle+2\langle u,N^{-1}u\rangle\le4c .
```

Indeed $\rho\le c L$ with the usual spectator identity. To see this, project onto a basis on $C$, apply the squared-sum bound to the $c$ components after $\sqrt\rho$, and bound each diagonal block by their sum $L$. Then $\sqrt\rho L^{-1}\sqrt\rho\le cI$, and $\langle v,T^{-1}v\rangle=\mathrm{tr}(\rho L^{-1}\rho)\le c$. The same proof applies to $R,M$. At large scales cancel $v-Vu=0$ to write $k=VN(s+N)^{-1}u-T(s+T)^{-1}v$. Thus

```math
 \int_0^\infty\|k\|_2^2\,ds
 \le 2\langle v,Tv\rangle+2\langle u,Nu\rangle=4c ,
```

since both expectations trace a normalized marginal tensored with $I_C$.

Now weight the logarithmic integral by $w(s)=1+\lambda\max(s,1/s)$ for any $\lambda>0$. The three inequalities above give $`\int w\|k\|_2^2 ds/s\le x+8c\lambda`$. Also $\int ds/(sw)=2\log(1+1/\lambda)$. By Cauchy–Schwarz, uniformly in real $t$,

```math
 \left\|\int_0^\infty s^{-it}h(s)\,ds\right\|_2^2
 \le 2(x+8c\lambda)\log(1+1/\lambda).
```

At $t=0$ the vector is $K\sqrt\rho$. At $t\ne0$ use

$$
 \int_0^\infty s^{-it}\left(\frac1{s+y}-\frac1{s+1}\right)ds
 =\frac{\pi(y^{-it}-1)}{i\sinh(\pi t)} .
$$

For instance differentiate in $y$, substitute $s=yu$, and use the Euler beta integral $\int_0^\infty u^{-it}(1+u)^{-2}du=\pi t/\sinh(\pi t)$. The common subtraction cancels. The vector norm is $\pi d_F(t)/|\sinh(\pi t)|$, since

$$
 T^{-it}v-VN^{-it}u
 =(L^{-it}\rho^{it}-M^{-it}R^{it})\sqrt\rho .
$$

Take $\lambda=\beta x/(8c)$ for positive $x$, or take the limit down to zero when $x=0$. Reversing $A,C$ exchanges $F,G$. Moreover $d_G(t)=d_F(-t)$ since $G(t)=F(-t)^\dagger$ and $U$ commutes with $\rho$. Thus both estimates use the smaller dimension. Finally $\sqrt p\le(d_F+d_G)/2$. This proves the claim.

## 4. Which part is sharp?

For fixed $d\ge2$ let $\beta=1/\log(1/x)$ at small $x$. The instantaneous second moment is at most $(2+o(1))x\log(1/x)$. Even for two qubits and an independent middle this leading coefficient cannot be decreased. Take

$$
 |\psi_r\rangle=\sqrt{1-r}|00\rangle+\sqrt r|11\rangle,\qquad
 \rho_{AC}=(1-r^3)|\psi_r\rangle\langle\psi_r|+r^3 I/4 .
$$

Each marginal has small eigenvalue $(1-r^3)r+r^3/2$ and the joint entropy is $O(r^3\log(1/r))$. Hence $x\sim2r\log(1/r)$. On the leading joint eigenvector, $\log\rho_{AC}$ acts by $\log(1-3r^3/4)$, whereas the sum of the two marginal logs on $|11\rangle$ acts by $2\log r+o(1)$. The $|00\rangle$ component contributes $O(r^2)$ to the squared norm. All other joint eigenvectors together contribute $O(r^3\log^2(1/r))$. It follows that $\mathrm{tr}(\rho K^2)\sim4r\log^2(1/r)$. This proves sharp leading behavior for the generator, including its variance since centering removes only $x^2$. We make no sharpness claim for the fixed nonzero time estimate.

## 5. A three-qubit experiment

The same marginal pair and a feasible state, up to a change of basis on $A$, appear in [The Markov Marginal Problem for Density Operators, Example 4.3 and Lemmas 4.4–4.7](https://arxiv.org/pdf/2605.19453). Here we use the example to evaluate an ordered experiment.

Let $P=Z_A X_B$, $Q=Z_B Z_C$ with omitted identities. They anticommute. For $`0<a<1/\sqrt2`$ set $`\rho_*=(I+aP+aQ)/8`$. Its pair states are $(I+aP)/4$ and $(I+aQ)/4$ on their own spaces, and the middle is flat. With $b=\mathrm{atanh}(a)$ the two paths are, up to a common phase, the two orders of $\exp(itbP)$ and $\exp(itbQ)$. Their difference is $-2\sin^2(tb)PQ$ times that phase. Thus

$$
 p(t)=\sin^4(tb)
$$

on **every** input, even on a different completion. At $a=1/2$ the first maximum is at $t=2.85960087$. There the paths differ by a global sign, invisible without coherent comparison. At half this time the click probability is $1/4$. The true least conditional information of these pair states is $0.015027578$ nats. Indeed $`\log\rho_*`$ lies in the span of $I,P,Q$, so every other completion $\sigma$ has the same expectation of $`\log\rho_*`$. Consequently $`S(\rho_*)-S(\sigma)=D(\sigma\|\rho_*)\ge0`$. The pair entropies and middle entropy are fixed, so $`\rho_*`$ also minimizes $x$. A shorter duration can give a better certified lower bound even with fewer clicks, as the [numerical example](overlap.txt) shows.

## 6. A chain of overlapping laboratories

For $n\ge3$ cells in a given order let $\rho_{j:k}$ denote a contiguous marginal. Define

$$
 T_z=\rho_{1:2}^z\rho_2^{-z}\rho_{2:3}^z\rho_3^{-z}\cdots
 \rho_{n-1}^{-z}\rho_{n-1:n}^z,\qquad F(t)=T_{it},\qquad G(t)=T_{-it}^\dagger .
$$

Use the same definitions of $U,d_F,d_G,p$ as before. Each link has its own clock. Each shared cell is subtracted once, in the indicated order. Define the entropy deficit and the individual conditional informations by

$$
 X=\sum_{j=1}^{n-1}S(\rho_{j:j+1})-\sum_{j=2}^{n-1} S(\rho_j)-S(\rho),
 \qquad x_j=I(j:j+2,\ldots,n\mid j+1).
$$

Then $X=\sum_{j=1}^{n-2}x_j$ by telescoping the suffix entropies. No independence of steps is assumed. If $X=0$ the corrected sequence agrees with $U$ at every time. Conversely equality of that sequence with $U$ on a neighborhood of zero gives $X=0$ by differentiation. This statement uses the global flow. The mere availability of pair descriptions still cannot exclude a many-body contribution.

**At one time.** Put $m=n-2$ and let $D$ bound the dimensions of the $m$ cells peeled from the left. Then

```math
 \max(d_F^2,d_G^2,p)\le
 \frac{\sinh^2(\pi t)}{\pi^2}\,
 2(1+\beta)m X \log\left(1+\frac{8mD}{\beta X}\right).
```

The zero case uses continuity. To prove it, replace only the rightmost remaining suffix clock at each stage, starting with the full state. The substitution is

$$
 \rho_{j:n}^{it}\quad\longrightarrow\quad
 \rho_{j:j+1}^{it}\rho_{j+1}^{-it}\rho_{j+1:n}^{it}.
$$

The preceding product cancels from each error norm because it is a unitary on the left. For any suffix difference $A$, $`\|A\sqrt\rho\|_2^2=\mathrm{tr}(\rho_{j:n}A^\dagger A)`$ by partial trace. The errors thus cost at most the sum of the corresponding **local** distances, with no change of input required. Squaring, Cauchy–Schwarz costs a factor $m$. Concavity of $x\log(1+k/x)$ for $k>0$ gives the display. The reverse bound uses $d_G(t)=d_F(-t)$ as before. This argument needs no permutation of noncommuting clocks.

**An exact integral with no chain length factor.** Define $`a(t)=\|\rho^{1/2+it}-T_{1/2+it}\|_2`$. Then

$$
 X=\frac{\pi}{2}\int_{\mathbb R}\left[
 \frac{d_F(t)^2}{\sinh^2(\pi t)}+
 \frac{a(t)^2}{\cosh^2(\pi t)}
 \right]dt\ \ge\
 \frac{\pi}{2}\int_{\mathbb R}\frac{p(t)}{\sinh^2(\pi t)}dt .
$$

This applies the [strip identity in Yang, Eq. (4.49) and Lemma G.4](https://arxiv.org/pdf/2609.09019) to the full chain. Indeed $`h(z)=1-\mathrm{Re}\,\mathrm{tr}(\rho^{1-z}T_z)`$ is bounded and harmonic for $`0\le\mathrm{Re}\,z\le1/2`$, with $h(0)=0$ and inward derivative $X$. The left boundary value is $d_F^2/2$. The right value is $a^2/2$ because $`\|T_{1/2+it}\|_2=1`$. To check that normalization, trace $T_z^\dagger T_z$ over the first cell. The middle factors reduce to $\rho_2^{-\bar z}\rho_2\rho_2^{-z}=I$. Repeat from the left until a normalized pair remains. The strip derivative formula gives the equality. The inequality uses $p\le(d_F^2+d_G^2)/2$ and the even weight. At zero the apparent singularity is removable.

For three cells the same identity follows from the resolvent proof. Apply Plancherel in $\log s$ separately to $s h(s)$ and $`\sqrt{s}\,T^{1/2}h(s)`$ in the split integral for $x$ in section 3, where $T$ there denotes the superoperator. Their unnormalized Fourier transforms have norms $\pi d_F(t)/|\sinh(\pi t)|$ and $\pi a(t)/\cosh(\pi t)$ respectively. The latter follows from $\int_0^\infty s^{-1/2-it}(s+y)^{-1}ds=\pi y^{-1/2-it}/\cosh(\pi t)$.

**Only local gates needed for the lower bound.** Pick a minimum delay $\tau>0$. Draw signed times on $|t|\ge\tau$ with density proportional to $1/\sinh^2(\pi t)$. The unit-normalized mean click probability $\bar p$ satisfies $X\ge (\coth(\pi\tau)-1)\bar p$. If there is an upper time cutoff $T_{\max}>\tau$, sample only up to it and replace 1 by $\coth(\pi T_{\max})$. This design avoids extremely short delays. A one-sided lower bound for the click probability gives a one-sided lower bound for $X$. It requires the stated common calibration and cannot establish an upper bound from silence alone.

**Five-cell benchmark.** The [script](overlap.py) sets $\rho$ proportional to $\exp(0.45\sum_{j=1}^4 Z_j X_{j+1})$ on five qubits. The three terms of $X$ are 0.0048504810, 0.0042763667 and 0.0046119543 nats. At $t=0.5$ the actual $d_F^2$ is 0.005554096. Squaring the sum of the three separately calculated local distances gives 0.019246476. The information-only bound with $\beta=0.2$ gives 0.51849364. The order click probability is 0.003739533. Independent quadrature splits $X=0.0137388020$ into 0.0030693485 from the clock and 0.0106694535 from the other boundary. The local order test alone witnesses 0.0017946626 nats via the integral. The model shows both the gap between the estimates and what a finite observer could access with additional coherent controls.

## Context and limits

[Tai Hsuan Yang, Eqs. (4.39)–(4.52) and Appendix I](https://arxiv.org/pdf/2609.09019) derives an integrated finite-time estimate for the corresponding ordered amplitudes and a fixed-time estimate for instantaneous modular flows. Here the operations are frozen at the initial marginals. The two weighted resolvent tails give a direct fixed-time bound and the sharp small-information generator asymptote. [Willy Nilsson](https://certxiv.org/abs/certxiv:2612.00093/a-sharp-spectral-bound-for-conditional-information-fluctuations) treats the distinct problem of a sharp coefficient at fixed spectral condition number. These derivations do not establish historical priority.

All results here are written mathematics and numerical checks. Even full agreement of the corrected paths is compatible with missing global interactions. To infer a physical common time one must independently establish which operation the clock performs, what information the preparation contains, and why the world should allow the proposed comparison.
