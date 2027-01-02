# Independent contributions inside one open stack

**R569 · Conditional mathematical derivation for independent review**  
[Transfer and boundary state](../Draft-R566/Fock.md) · [Force moments](../Draft-R567/Matrix.md) · [Joint readout](../Draft-R567/Records.md) · [Matched reference](../Draft-R568/Reference.md) · [Finite checks](cut.py) · [Output](cut.txt)

The open determinant already has a positive representation with many fermion modes. Use the state it assigns to the middle of the stack. Restricting access to a single site gives independent occupation numbers in a suitable basis and a Gaussian fluctuation with the transverse covariance of R566. A second, calibrated choice of accessible modes gives an exactly tracial subsystem and the sharp R567 recording law. Access to its complementary modes also supplies the R568 counterexample. These statements use one correlated pure state. They require neither new draws of the doors nor an external tensor product of independent mixed carriers.

The representation and the accessible operations matter. The scalar determinant alone does not establish physical access to a cut, control over its modes, a lifetime for the records or an identification of the extra layer coordinate as physical time.

## 1. What the open weight supplies

Use the unmarked five-door model, spin size two and the whole open determinant of [Fock §1](../Draft-R566/Fock.md). Use its notation $B,C,T$, set $n=4q^2$, and let $E_-,E_+$ embed the lower and upper hands into the one-particle space of dimension $2n$. The open boundary fills the lower hand. For an even number $L$ of layers the normalized midpoint state is the unit wedge of the columns of $T^{L/2}E_-$. In fact each half of the open amplitude is the exterior power of $T^{L/2}$ applied to the lower wedge, times a positive scalar. This scalar cancels in normalization. Odd $L$ admits the same mathematical midpoint using positive square roots, which would require an extra half-step for an actual insertion. One may instead restrict to even lengths.

Define

$$
 U_\pm=T^{\mp L/2}E_\pm(E_\pm^\dagger T^{\mp L} E_\pm)^{-1/2},\qquad Q=U_-U_-^\dagger.
$$

Both maps are isometries and their ranges are orthogonal by cancellation of the two opposite powers. Write $\Psi$ for the unit wedge of $U_-$, $d\Gamma(D)$ for the sum of a one-particle matrix over the occupied slots, and $\langle\cdot\rangle$ for expectation in $\Psi$. Wedge inner products give the exact ordered formula

$$
 \left\langle\prod_j e^{t_j d\Gamma(D_j)}\right\rangle
 =\det\left(U_-^\dagger\left(\prod_j e^{t_j D_j}\right)U_-\right).
$$

Thus the mean of $d\Gamma(D)$ is $\mathrm{Tr}(QD)$ and the ordered covariance for $D,E$ is $\mathrm{Tr}(QD(I-Q)E)$, by differentiating the logarithm. Here $\mathrm{Tr}$ is unnormalized. For an isometry $J$ embedding the accessible one-particle modes, diagonalize $J^\dagger QJ$ with eigenvalues $p_i$. Occupations of these modes are independent binary variables with probabilities $p_i$. Indeed the joint generating function obtained by acting diagonally in these modes is $\prod_i(1-p_i+p_i z_i)$ by the determinant identity $\det(I+XY)=\det(I+YX)$. The reduced density is diagonal in this occupation basis. To see this, decompose the occupied columns into orthonormal modes on each side by singular value decomposition. Each occupied vector splits as $`\sqrt{p_i}\,e_i+\sqrt{1-p_i}\,f_i`$, where the $e_i$ lie in the accessible subspace and the $f_i$ in the complement. In the two equal-size halves used below the bases can be completed also for $p_i=0,1$. Wedge expansion gives orthogonal complementary configurations. This is the standard [free-fermion correlation matrix construction](https://arxiv.org/abs/cond-mat/0212631).

**Gaussian limit criterion.** For a fixed finite list of one-particle matrices of bounded operator norm the order-$`k`$ Taylor coefficients of the log determinant above are $O_k(q^2)$. The compressed product is within $1/2$ of identity on a fixed small complex polydisc, and the matrix logarithm there has bounded norm, so the bound follows by its trace and Cauchy's formula. After division of each generator by $q$, all coefficients of degrees $k\ge3$ vanish in the limit. With zero means and a convergent real symmetric covariance, exponentiation gives ordinary Gaussian pairings in every fixed ordered word. One can repeat arguments in the list to obtain any specified order. Equivalently the same proof works for bounded parameters in these scaled exponentials. Only the projected one-particle covariance remains to be found.

## 2. The actual midpoint approaches a smooth filled band

For the asymptotic claims take $b=3/4$ and the baseline regime of [Matrix](../Draft-R567/Matrix.md) with $\beta=q^{96}$. Use a common frame with fifth door identity and a commuting approximation from [Polynomial](../Draft-R566/Polynomial.md) with angular labels $x_a$ and combined Frobenius error $\epsilon=q^{-21+o(1)}$. The empirical labels converge weakly to normalized Haar measure on the four-torus by the growing Fourier window. Their pair differences do too. The following estimates hold in probability.

On the approximate tuple write $T^0=\bigoplus_{a,c}T(x_a-x_c)$ in the phase-pair basis. Each block has eight internal coordinates, two hands, two sites and two spin values. Write $P(\theta)=1_{(1,\infty)}(T(\theta))$ and $P_0=\bigoplus_{a,c}P(x_a-x_c)$. By [Fock §3](../Draft-R566/Fock.md), $\log T(\theta)$ has four positive and four negative eigenvalues, all separated from zero by at least $-\log b>0$. In particular the projector is smooth even at zero. We claim

```math
 \|Q-P_0\|_F/q\longrightarrow0 .
```

This statement does not require closeness of each occupied subspace at a collision. Use the function
$F(l)=\log\det(E_-^\dagger T^l E_-)$
for the actual tuple. It is the logarithm of a positive sum of exponentials by expansion of the wedge in the eigenbasis. Thus $F'(L)=\mathrm{Tr}(Q\log T)\ge F(L)/L$ since $F(0)=0$. The derivative also follows by differentiating the compressed determinant. Moreover $F(L)=\log w_L-L\log\det B$.

The two terms in $F(L)$ change by $o(q^2L)$ from the commuting approximation. The open inverse there costs $O(b^{-L})$ and $\epsilon b^{-L}=o(1)$, so the log determinant comparison of [Window §2](../Draft-R566/Window.md) applies. For $B$ use $B\ge bI$. Also $`\|\log T-\log T^0\|_{\rm op}=O(\epsilon)`$ by the bounded positive spectral interval and fixed transfer formulas. For a commuting block at nonzero phase, the open log weight divided by $L$ converges to the ring growth rate $\log\det B(\theta)+\mathrm{Tr}(P(\theta)\log T(\theta))$. Convergence is uniform outside every fixed neighborhood of zero by bounded-rank closure of the stack and the uniform bounds on the open and periodic inverses there. At all phases the per-layer logarithms remain uniformly bounded by the bounded positive spectra of $T,B$ and their inverses. The fraction of pair differences in an arbitrarily small closed neighborhood of zero is asymptotically bounded by its Haar volume. It follows that $F(L)/L=\mathrm{Tr}(P_0\log T^0)+o(q^2)$. Now

```math
 (-\log b)\|Q-P_0\|_F^2
 \le\mathrm{Tr}((P_0-Q)\log T^0)=o(q^2).
```

The inequality counts missing occupancy in positive modes and excess in negative modes. The upper bound uses the preceding convexity inequality. This proves the claim without propagating a small transfer error through exponentially many amplification factors.

Let $H$ be the internal projector selecting site A in both hands and both spins. Its lift to all phase pairs is denoted by the same letter. Write $C_A=HQH$ on this site. Then

```math
 q^{-2}\mathrm{Tr}\, C_A(1-C_A)\longrightarrow
 \gamma=\int_{\mathbb T^4}\mathrm{Tr}_8[P(\theta)H(1-P(\theta))H]\,d\theta_{\rm norm}>0 .
```

Replacement of $Q$ by $P_0$ costs $o(1)$ by normalized Frobenius Cauchy–Schwarz. The integral then follows by continuity. At $\theta=0$ the growing modes are site-symmetric on the upper hand and antisymmetric on the lower hand, each with two spins. The integrand is one there and nonnegative everywhere. Since each $p_i(1-p_i)\le1/4$, at least a constant times $q^2$ modes have occupation probabilities bounded away from zero and one. The exact independence in §1 is conditional on the tuple, and the occupation basis need not be known to an observer. In particular these are resources of the state. They are not a claim about independent successive measurements of one mode.

## 3. A paired color pulse on one site

Take the Hermitian $q$ by $q$ matrices $B_f$ of [Matrix §1](../Draft-R567/Matrix.md) for fixed smooth momentum tests. Write

$$
 K_f=B_f\otimes I-I\otimes\overline{B_f},\qquad
 D_f=H\otimes K_f,\qquad Z_f=q^{-1}d\Gamma(D_f),
$$

where in the tensor formula $H$ denotes just the eight-dimensional projector. A phase $e^{iu K_f}$ is exactly the paired action of $e^{iu B_f}$. The insertion selects one site and treats the hands and spins alike. It is covariant under independent changes of frame at the two sites since $B_f$ transforms in the left frame of site A. It is a specified insertion in the open amplitude, not part of the scalar weight by itself.

**Exact centering.** Use the [source spin tables](../Draft-R560/reference/spin_holds_it.py) built from real combinations of $I,i\sigma_x,i\sigma_y,i\sigma_z$. The antiunitary given by complex conjugation followed by $i\sigma_y$ on spin and exchange of the two color indices fixes each spin table, each paired transport, the transfer and the occupied projector. It fixes $H$ and negates every $K_f$. Thus $\mathrm{Tr}(QD_f)=0$ since the trace is real and goes to its negative under conjugation. The ordered covariance is real by the same symmetry. This statement holds even on the original noncommuting doors.

**Two consequences of the R567 comparison.** Write $V_i=U_iU_5^\dagger$ and $V_i^0$ for the diagonal approximants. Put $\tau_q=\mathrm{Tr}/q$. For each fixed monomial $V^k$ in the four relative doors in a specified order, with negative powers allowed,

```math
 q^{-1/2}\|[V_i^0,B_f]\|_F\to0,\qquad
 \tau_q((V^0)^k B_f)\to0 .
```

To apply [Matrix §§2–3](../Draft-R567/Matrix.md), first take the actual doors in both expressions, clip the matrix argument to the Frobenius ball of radius $q$, take absolute value where needed and cap the tests at one. They have force Lipschitz constant $O(q^{-1/2})$ and door constant $O_k(\sqrt q)$ by telescoping. Clipping changes neither input with appreciable probability by the operator norm bounds for the force and its Gaussian proxy. Replace the force by the commuting Gaussian, then the doors by their approximants with negligible error. The Gaussian has diagonal zero, giving the second assertion. The conditional expected squared first expression before capping is

```math
 q^{-2}\sum_{a,c}|e^{i(x_{ai}-x_{ci})}-1|^2\, s_{ff}(x_a-x_c) ,
```

where $s_{ff}$ is the diagonal variance profile in Matrix and $x_{ai}$ is coordinate $i$ of label $x_a$. Outside a fixed multiple of the scale $a=m^{-1/10}$ around zero the smooth compact test is zero before truncation, and its truncation tail beats every inverse power of $m$. Inside, the extra squared chord is $O(a^2)$ and the row sums are bounded after division by $q$. This proves the first assertion. Changing actual doors to their approximants in the original expressions also costs $o(1)$. No differentiation of the selected frame occurs.

**Covariance.** Extend $K_f$ by identity on internal indices. The first assertion gives
$`\|[P_0,K_f]\|_F/q\to0`$
by uniform approximation of the continuous block symbol by trigonometric polynomials. For a single character the diagonal multiplier is $(V^0)^k\otimes\overline{(V^0)^k}$, and the commutator estimate follows by the product rule. All one-particle norms are bounded with probability tending to one. We can therefore replace $Q$ by $P_0$ and commute $K_f$ past $P_0$ in the covariance, incurring $o(1)$ after normalization. Put $`w(\theta)=\mathrm{Tr}_8 P(\theta)H(1-P(\theta))H`$. Then

```math
 \langle Z_f Z_g\rangle
 =q^{-2}\sum_{a,c}w(x_a-x_c)(K_fK_g)_{ac,ac}+o(1)
 \longrightarrow 2\gamma V(f,g).
```

To see the limit, the same-index products of the two left factors give $`(B_f B_g)_{aa}`$. The average of the scalar weight over $c$ tends to $\gamma$ uniformly in $a$ by fixed Fourier polynomial approximation and weak convergence of the labels. The right product gives the conjugate trace, with the same real limit by Matrix. The two mixed terms involve $`(B_f)_{aa}\overline{(B_g)_{cc}}`$ and its exchanged version. Approximate the scalar weight by a finite Fourier polynomial and use the second assertion above for each of the two resulting normalized single traces. The mixed terms vanish.

Consequently $Z_f/\sqrt{2\gamma}$ has the ordinary Gaussian joint moments with covariance $V(f,g)$. The argument uses the actual noncommuting force. Replacing the doors by exactly commuting ones before forming $B_f$ would instead give zero. The same limiting reconstruction on conserved currents is available as in [Carriers §4](../Draft-R567/Carriers.md), after the same clock and smearing choices. There is no extra independent copy assumption here.

**A silent control.** If the paired pulse is applied equally on both sites in the common reference frame, replace $H$ by $I$. The integrand is identically zero. The same normalization now gives vanishing fluctuations. A nontrivial record depends on the cut. Equivalently, applying the two site operations separately gives perfectly anticorrelated fluctuations at leading order. This last comparison identifies the two frames by the fifth door.

## 4. A simultaneous record at the site

The readout on site A alone has a simultaneous RMS error upper bound $O(q^{-1/2})$ for any fixed pair of the tests. For $u\in\mathbb R$, put $E=e^{-iuD_f/q}D_g e^{iuD_f/q}-D_g$. Its norm is $O(|u|/q)$ by integration. The antiunitary in §3 fixes the exponential and negates $E$, so $\mathrm{Tr}(QE)=0$. The vector norm of the change in the second observable in the midpoint state satisfies

```math
 \|(e^{-iu Z_f} Z_g e^{iu Z_f}-Z_g)\Psi\|^2
 =q^{-2}\mathrm{Tr}\,QE(1-Q)E=O(u^2/q^2).
```

This is a state-dependent estimate. It does not assume traciality. Use [the finite pointer](../Draft-R567/Route.md) with a phase scale $\alpha=c/q$ for small constant $c$ since $`\|Z_f\|,\|Z_g\|\le Cq`$ on the occupied sector. Use a Fourier register of size the first power of two at least $q^{3/2}$ for each reading. The first error costs $O(1/(\alpha M))$ and the second at most this order plus $O(\alpha M/q)$ by the displayed bound for $u=k\alpha$ and $`0\le k<M`$. Both vanish as claimed. The fixed normalization $\sqrt{2\gamma}$ changes constants only.

For annular tests the binary exposures use $|u|/q=O(q^{-1/2})$ at the one-particle level. If site-selective paired routes and their coherent exterior powers are available, [Pulse §5](../Draft-R567/Pulse.md) also controls discretization. Use $q^5$ cycles at the original $\beta=q^{96}$. With $D=\sqrt{\beta/q}$ and $\eta=O(q^{-47}\sqrt{\log q})$, the error terms $D\eta^2,q^5\eta,D^2\eta^2/q^5$ give operator error at most $q^{-4+o(1)}$ per pulse including the Fourier factors. Pairing costs at most a factor of two. The exterior power costs at most $4q^2$ by telescoping the tensor power before antisymmetrization. The $O(\log q)$ controlled pulses therefore change the isometry by $q^{-2+o(1)}$. Since both output tables and targets are bounded by $O(q)$, the induced change of either RMS error is $o(q^{-1/2})$. This uses an ideal clock and memory and says nothing about a practical coherent lifetime. No matching lower bound is claimed for the actual site reduction.

## 5. Exact equal occupancies after calibration

This is a second, different accessible algebra. The two hands in the model are identified by the shared site, spin and color basis. Using the isometries from §1 define

$$
 W=(U_-+U_+)/\sqrt2,\qquad W'=(U_- -U_+)/\sqrt2.
$$

These are orthogonal complements and $W^\dagger QW=(W')^\dagger QW'=I/2$ for every tuple and length. Thus the accessible $W$ modes are exactly in the normalized trace state on $2^{4q^2}$ occupation configurations. This is a calibrated mode split. Computing the two isometries requires the transfer or equivalent knowledge, and the 50–50 choice is an input. The two original sites need not be maximally mixed. This construction also works for any pure Slater state at half filling with an identification between occupied and empty subspaces. It does not single out these five doors.

In this algebra for a traceless Hermitian $X$ define

```math
 A_X=\frac1{\sqrt2 q}\,d\Gamma\big(I_4\otimes(X\otimes I-I\otimes\bar X)\big).
```

Write $\mathfrak t$ for the normalized trace on the accessible Fock algebra. The compression $I/2$ gives exactly

$$
 \mathfrak t(A_X)=0,\qquad
 \mathfrak t(A_X A_Y)=\tau_q(XY),\qquad
 i[A_X,A_Y]=\frac1{\sqrt2 q} A_{i[X,Y]} .
$$

Indeed the covariance is one quarter of the one-particle product trace after scaling, and the commutator follows by differentiating the exterior representation. For $X=B_f$ and $Y=B_g$ this yields the ordinary Gaussian law by §1 with the R567 limiting covariance, now without the angular localization argument.

**Sharp noise in this algebra.** For orthogonal unit tests put $A=A_X$, $B'=A_Y$, $C=i[A,B']$, $h=q^{-1/2}$ and $`T_*=C/h^2=A_{i[X,Y]}/\sqrt2`$. By [Matrix](../Draft-R567/Matrix.md) the operator norms of $X,Y$ are bounded in probability, with $\tau_q((i[X,Y])^2)\to2$. The last two identities and §1 give

```math
 \mathfrak t(T_*^2)\to1,\qquad
 T_*\ \longrightarrow\ \mathcal N(0,1)\ \text{in tracial law},\qquad
 \|[A,T_*]\|_{2,\mathfrak t}+\|[B',T_*]\|_{2,\mathfrak t}=O(1/q)
```

on events with probability tending to one, with convergence of the moments understood in probability. In the last bound, the double commutators of $X,Y$ have bounded norm on these events. Bounded second moments also give $`\mathfrak t|T_*|\to\sqrt{2/\pi}`$.

The infimum $`e_*`$ of the larger tracial RMS error for one joint apparatus on the $W$ modes satisfies

```math
 e_*=(2\pi)^{-1/4}q^{-1/2}(1+o_{\Pr}(1)).
```

For precision about the extension of [Records §§2–4](../Draft-R567/Records.md), its witness and apparatus use only the tracial input and the estimates just given. Put $\delta=h^{1/2}$. For a uniform upper bound $`e_*=O(h)`$ use the Gaussian pointer there with width $h$, since $`\|C\|_{2,\mathfrak t}=O(h^2)`$. In the witness proof choose $`H_*=\mathrm{clip}(T_*/\delta,-1,1)`$. Then $`\mathfrak t(H_*T_*)\ge\mathfrak t|T_*|-\delta/4`$. After division by $h^2$, the linear error terms are $`O(e_*/\delta)`$ by the displayed commutator bounds. Hence $`2(e_*/h)^2\ge\mathfrak t|T_*|-O(\delta)`$. For the reverse bound use the adapted Gaussian pointer with variance function $s(t)=\max(|t|,\delta)/2$ and coupling $e^{-ipA/h}$. After division by $h$ the leading squared errors are $`\mathfrak t s(T_*)`$ and $`\mathfrak t(T_*^2/(4s(T_*)))`$, both at most $`\mathfrak t|T_*|/2+\delta/2`$. Commuting the pointer across $A,B'$ costs $O(h^2/\delta)$ before division by $h$. The integrated second derivative term costs $`O(\|[A,C]\|_{2,\mathfrak t}/(h^2\delta))=O(h^2/\delta)`$ by the same Gaussian fourth-momentum integral as Records. This gives the other inequality. The calibration and arbitrary measurement assumptions are essential to this sharp coefficient.

**A built-in reference.** The original wedge has occupied vectors $`(W_j+W'_j)/\sqrt2`$. Its expansion pairs every accessible bit string with its complement at amplitude modulus $2^{-n/2}$. The exterior signs can be absorbed into the partner basis. The resulting pure state is exactly the matched reference of [R568](../Draft-R568/Reference.md) in those labels. In particular, for number-preserving observables the mirrored transpose on the complement can also be taken number preserving. Access to both sides permits zero single-preparation noise for two questions by §1 of that note. The lower bound above holds when only the $W$ algebra is available. The preparation and the measured system marginals have not changed.

## 6. Checks and remaining inputs

The [program](cut.py) compares the direct open determinant with the midpoint norm for six finite tuples, verifies both cuts, checks the antiunitary and the paired pulse, and for $q=2$ sums all $2^{16}$ calibrated occupations. A separate uniform-grid calculation estimates $\gamma$ from the eight by eight growing-sector projector. The side-20 grid gives approximately 0.02790036. These are numerical checks and quadrature, not certified bounds on the integral.

For a deterministic control on a uniform four-angle grid of side $m_0\ge4$, use as a test matrix the sum of a one-step shift in the first index and its inverse divided by $\sqrt2$. Its normalized second moment is one. In the growing projector, shifting either of the two color indices changes the relative angle by one grid step. The two shifts and their reverses give the mean of $`2\mathrm{Tr}_8(P(\theta)H(1-P(\theta+2\pi e_1/m_0))H)`$, since the two directions have equal averages by cyclicity and translation. This tends to $2\gamma$ for one site and zero for both. The side-20 values are 0.05656 and 0.00350. This illustrates the mechanism with a prescribed shift, not an equilibrium force sample.

The two cuts answer different questions. The fixed site gives a nonzero covariance and an instrument upper bound with no adaptive mode selection. The calibrated cut supplies a tracial state and a sharp restricted error, together with a reference that defeats it if available. Neither guarantees that an internal observer can prepare this midpoint in real time, choose the allowed algebra or persist through the required reads. The positive transfer fixes the Euclidean insertion rule. A dynamical explanation of the access restriction remains open.
