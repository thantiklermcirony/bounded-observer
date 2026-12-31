# One finite list can replace three independent marks

[R503 guide](README.md) · [Central theorem](Shared.md)

**Mathematical note for review · R503**

[Reproducible checks](draw.py) · [Transcript](draw.txt)

An observer can use up to three different labels of an exchangeable finite clock, never read a numerical time and never trigger the same label twice. The four comparisons from R502 need corrections. In a three-slot example the uncorrected score reports perfect agreement or even a negative squared error. The correction leads to a second test with a different property. It can vanish exactly for a spin moving on a finite schedule. On a complete matrix factor the very same test has an unavoidable error of order $N^{-4}$ for a generator with at least three distinct energies. That discrepancy tests the discrete rule and the observables offered, and cannot exclude multi-level physics.

## 1. What the clock supplies

Use the R502 finite quantum Markov model with fresh faithful reset $\rho$ and the same time-homogeneous Heisenberg evolution $\Phi_t$ on every trial. A sign is a Hermitian involution read by the sharp Lüders rule. A first and a last sign supply

```math
C_{XY}(s,t)=\tfrac12\rho\Phi_s(\{X,\Phi_{t-s}Y\}),\qquad s\le t .
```

Extend by bilinearity. Fix a tested sign $A$ and a candidate $`D=i[H_*,A]`$ and allow the signs needed to expand $D$. Then $`\{A,D\}=0`$. In particular $C_{DA}(s,s)=0$. Write $v_t(X)$ for Gram vectors with the above inner products. To see they exist, add each new time $t$ after $s$ with old component $v_s(\Phi_{t-s} X)$ and a fresh orthogonal component accounting for the positive Schwarz defect of $\Phi_{t-s}$. The semigroup law supplies all previous cross terms, so every finite table is positive.

Suppose one source supplies $N\ge3$ slots with times $`0\le t_1<\cdots<t_N`$ and exchangeable labels. Consequently, conditional on a list, each requested set of $k$ distinct labels gives a uniform $k$-subset, for $k=1,2,3$. It is enough to have these marginal laws. The physical list may fluctuate arbitrarily across trials if each setting samples the same ensemble, independent of the read choices, with the stated conditional apparatus law. A common fixed list also works. No actual rank or label need be recovered. Denote the ordered arrivals among $k$ requested distinct labels by $U_{1:k},\ldots,U_{k:k}$. Write $U=U_{1:1}$. The following computations are conditional on the list and extend by averaging. If slots can coincide physically, assume tied reads can be ordered with zero elapsed time. With strictly separated slots no such operation is needed.

Use the following means in separate trials. Put $J(t)=\rho\Phi_t(D^2)$.

```math
\begin{aligned}
g&=\mathbb E C_{AA}(0,U),\\
b_k&=\mathbb E C_{AD}(0,U_{1:k}),& j_k&=\mathbb E J(U_{1:k})\qquad (k=1,2),\\
c_2&=\mathbb E C_{DA}(U_{1:2},U_{2:2}),\\
h_k&=\mathbb E C_{DD}(U_{1:k},U_{2:k})\qquad (k=2,3).
\end{aligned}
```

Write $p=1/N$. The exact R502 squared score of the empirical clock, drawing its slots **with** replacement, can be reconstructed from the **distinct** requests above:

```math
\begin{aligned}
S_N={}&2-2g+p b_1+(1-p)(b_2-c_2)\\
&+\tfrac13\left[(1-p)(1-2p)h_3+
\tfrac32 p(1-p)(j_2+h_2)+p^2 j_1\right].
\end{aligned}
```

**Proof.** Two independent uniform indices coincide with probability $p$. Their coincident middle term in $C_{DA}$ vanishes. Three independent indices are all distinct with probability $(1-p)(1-2p)$ and all equal with probability $p^2$. With the remaining probability $3p(1-p)$ they use exactly two slots. The earlier slot is duplicated half the time, giving $j_2$. A duplicated later slot gives $h_2$. This proves the formula. In particular the two equal-time means enter through one scalar combination, which can be sampled by a classical setting mixture. When $D^2$ is scalar the equal-time values are known, including for any single spin. Otherwise it suffices to measure single-time expectations of $D^2$ by expansion in available signs. A coherent simultaneous two-read operation is unnecessary under that control assumption.

To verify positivity write $a_i=v_{t_i}(A)$, $d_i=v_{t_i}(D)$ for $i\ge1$, and use index 0 for the reset. With independent uniform quantiles giving the empirical slot $i=\lceil Nu\rceil$, square the residual $a_i-a_0-\int_0^u d_{\lceil Ns\rceil}ds$ and integrate in $u$. The four nonconstant terms have exactly the order-statistic weights above. Completing the square in each bin gives

```math
S_N=\frac1N\sum_{j=1}^N\left\|a_j-a_0-p\sum_{i<j,\ i\ge1}d_i-\frac p2d_j\right\|^2+\frac{p^2}{12}j_1.
```

Even the first square is strictly positive when $D\ne0$. Indeed $a_1$ is a unit vector perpendicular to $d_1$ and $a_0$ is unit, so the distance is at least $`\sqrt{1+p^2\|d_1\|^2/4}-1`$. Finite time, faithfulness and injectivity of $\Phi_{t_1}$ ensure $d_1\ne0$.

## 2. What extra information is necessary

These counterexamples concern particular settings. They do not exclude recovery using other calibrated observables.

**Four comparisons are insufficient.** Take a tracial rotating spin with $a(t)=(\cos t,\sin t)$ and $d(t)=k(-\sin t,\cos t)$, achievable with $A=X$ and $`H_*=-kZ/2`$. Use three slots of phases $(0,\pi,\pi/2)$ or $(0,\pi,3\pi/2)$, adding whole periods for increasing positive times. Both have $g=b_2=c_2=0,\ h_3=-k^2$. Even $h_2=-k^2/3$ and $j_1=j_2=k^2$ agree. But $b_1=\mp k/3$. The uncorrected expression gives $2-k^2/3$ for both. At $k=\sqrt6$ it vanishes. At $k=3$ it equals $-1$, while the corrected scores are $2$ and $8/3$.

**The two-slot derivative correlation matters.** In that spin, add a common fair phase of zero or $\pi$ to either $(0,0,0)$ or $(0,0,\pi)$ in each trial. Again add whole periods to keep the slots distinct. In both ensembles $g=b_1=b_2=c_2=0,\ h_3=k^2$ and the equal-time terms agree. But $h_2$ is $k^2$ or $-k^2/3$.

**Some diagonal information is essential for nonscalar $D^2$.** Consider four visible spins numbered 0 through 3 and one hidden sign $Z_h$. The reset is tracial on the visible spins times a hidden state $(I+\delta Z_h)/2$ with $|\delta|<1$. Use only the menu $A=X_0,\ Y_0,\ Y_0 Z_h$, and $D=Y_0+Y_0 Z_h$ from $`H_*=-Z_0(I+Z_h)/2`$. At times 1, 2, 3 let the actual unitary cyclically translate each visible spin to the next. Such a continuous evolution exists by a Hermitian logarithm of the four-cycle. The hidden spin stays fixed. Every single sign is fair. Every allowed two-read trial at distinct times among 0,1,2,3 has independent fair outcomes since the visible operators are on different tracial spins. This holds even if the ranks of both readings are supplied. But $D^2=2(I+Z_h)$ gives $j_1=j_2=2(1+\delta)$ and hence different answers. Access to $Z_h$, or equivalent diagonal information, resolves the example.

**The source size also matters.** On a spin take the phase at slot $i$ to be $2\pi i+\pi B_i$ for independent fair bits $B_i$. Requesting up to three distinct slots gives the same phase law for every $N\ge3$. The four means and the extra cross means vanish for $k=1$, with $j_1=j_2=1$. Yet $S_N=2+(3N-1)/(6N^2)$. Thus unlabelled distinct arrivals alone cannot give the empirical score when $N$ is unknown.

## 3. A different comparison that can pass exactly

The continuous score measures change even inside a single finite bin. Instead test the integral of the **trapezoidal** derivative across the observed slots, using the reset sign as the initial endpoint:

```math
R_j(A)=a_j-a_0-p\left(\tfrac12 d_0+\sum_{i=1}^{j-1}d_i+\tfrac12 d_j\right),\qquad
T_N(A)=\frac1N\sum_{j=1}^N\|R_j(A)\|^2 .
```

This also uses at most three distinct labels and two reads. Put $e=\mathbb E C_{DA}(0,U)$, $f_k=\mathbb E C_{DD}(0,U_{1:k})$. Then
$$
T_N(A)=S_N-\frac{p^2}{12}j_1-p e+
\frac p2\big[p f_1+(1-p)f_2\big]+\frac{p^2}{4}J(0).
$$
Indeed expand the earlier bin-centered sum after subtracting $p d_0/2$ from each residual. The average accumulated derivative assigns slot $i$ the weight $(N-i+1/2)/N^2$, half its probability of being earliest from two independent draws. Also $\langle a_0,d_0\rangle=0$.

Let the tested signs span a real space $V$ invariant under $`B=i[H_*,\cdot]`$. Use $Z=I-pB/2$, $Y=I+pB/2$ and $G=YZ^{-1}$, a Cayley transform. The inverse exists since $B$ is skew for the tracial matrix inner product. Write $F_j$ for the map $X\mapsto v_{t_j}(X)$, with $F_0$ the reset. Subtract consecutive residuals with $R_0=0$. Every score vanishes exactly when
$$
F_j Z=F_{j-1}Y,\qquad\text{equivalently}\qquad F_j=F_0G^j .
$$
At a zero, projecting onto the reset space and using faithfulness gives $`\Phi_{t_j}|_V=G^j`$. For random lists these equalities must hold almost surely. In a full visible matrix algebra they suffice as well, as shown next.

## 4. A genuine obstruction for more than two energies

Assume a full visible factor $M_d\otimes I$ is spanned by the tested Hermitian signs and $`H_*`$ belongs to it. For example, one can offer all Pauli words of several measured spins. At zero score the first return equals $G$ on that factor. As a Cayley transform of a commutator, $G$ preserves the visible trace and its Hilbert–Schmidt norm. The Schwarz defect is then positive with zero trace for every visible operator. The map is multiplicative there. For instance, in a Stinespring representation $`\Phi(F)=W^*\pi(F)W`$, the defect is the square of $`(I-WW^*)\pi(F)W`$ in the form $`X^*X`$. Vanishing gives multiplicativity. This also proves that $`\Phi_{t_j}|_V=G^j`$ suffices, since the equal-time covariances and the cross products with the reset then give $F_j=F_0 G^j$.

On complex matrix units in an energy basis, the proposed step acts by
$$
G(E_{ab})=g_{ab} E_{ab},\qquad
g_{ab}=\frac{1+i x_{ab}}{1-i x_{ab}},\qquad
x_{ab}=\frac{E_a-E_b}{2N}.
$$
Multiplicativity requires $g_{ab}g_{bc}=g_{ac}$. Clearing denominators gives $x_{ab}x_{bc}x_{ac}=0$ for every triple. Therefore **zero is attainable on this full factor exactly when the proposal has at most two distinct energies**. For gap $\Delta>0$, use the physical evolution generated by $`H_*`$ in suitable units and equally spaced times with step $2\arctan(\Delta/(2N))/\Delta$. This realizes $G$ on the whole algebra. The scalar case is static. On a proper subspace the conclusion need not hold. In particular, separate single-spin tests can miss the product inconsistency.

This obstruction applies to the particular linear commutator proposal and trapezoidal update. It does not impose a ban on multi-level Hamiltonians. A different proposal using a frequency-dependent step can evade it.

## 5. How large must the disagreement be?

Use a tracial reset on the entire finite carrier and an orthonormal basis of visible Hermitian signs for normalized trace. Take $T_{\rm tot}=\sum_A T_N(A)$, a sum rather than an average over basis signs. For each energy triple and $`m=1+(N-1)\|G-I\|`$ with the induced tracial Hilbert–Schmidt operator norm,
$$
\boxed{
T_{\rm tot}\ \ge\
\frac{1}{3Nm^2}\sum_{j=1}^N |g_{ab}^j g_{bc}^j-g_{ac}^j|^2 .
}
$$
The estimate allows arbitrary hidden multiplicity and any unital completely positive actual time maps consistent with the R502 Gram model.

**From cumulative errors to return errors.** Write $L_j=F_j-F_0G^j$. The difference identity gives $L_j=L_{j-1}G+(R_j-R_{j-1})Z^{-1}$. Summing by parts,

```math
L_j=R_j Z^{-1}+\sum_{i<j}R_i Z^{-1}(G-I)G^{j-i-1}.
```

Since $G$ is unitary on the tracial operator space and $`\|Z^{-1}\|\le1`$, the Euclidean norm across times of the column Hilbert–Schmidt errors is at most $m$ times the corresponding residual norm. This follows by the triangle inequality applied to the shifted sequences for each lag.

**From return errors to a broken product.** Fix one time $t_j$. Take a Stinespring isometry $W$ for $\Phi_{t_j}$ and write $K(X)=\pi(X)W-WG^j(X)$. With normalized Hilbert–Schmidt norm on maps out of the full carrier, $`\|K(X)\|=\|L_j(X)\|`$ for Hermitian $X$ by expansion of the square. The complex-linear map $K$ therefore has

```math
\sum_A\|L_j(A)\|^2=d\sum_{a,b}\|K(E_{ab})\|^2
```

by Parseval on the complex visible operator space. Expanding $\pi(E_{ab})K(E_{bc})+K(E_{ab})G^j(E_{bc})-K(E_{ac})$ leaves exactly $W(g_{ac}^j-g_{ab}^j g_{bc}^j)E_{ac}$. The three errors enter with multipliers of operator norm at most one. The norm of $W E_{ac}$ is $1/\sqrt d$. For three distinct indices the sum of the three squared errors is therefore at least $|g_{ac}^j-g_{ab}^j g_{bc}^j|^2/(3d)$. A repeated index gives a zero bound. Summing over times proves the result.

**Sharp exponent.** For fixed distinct energies and $\Omega=\max E_a-\min E_a$, put $u=E_a-E_b$, $v=E_b-E_c$. The phase of $g_{ab}g_{bc}/g_{ac}$ near zero is $uv(u+v)/(4N^3)+O(N^{-5})$ by expanding the arctangent. Also $m\le1+\Omega$. The lower bound is consequently of order $N^{-4}$ with a strictly positive leading coefficient. For a matching upper order, use the physical evolution generated by $`H_*`$ at times $j/N$. Standard trapezoid error follows by integrating the linear-interpolation remainder on each interval. For an interval of length $p$, the integral of the absolute error is at most $p^3/12$ times the supremum norm of the second derivative of the integrand. Here the integrand is the evolved derivative of a sign, whose second derivative has normalized Hilbert–Schmidt norm at most $\Omega^3$. Summing over intervals, squaring and summing over all $d^2$ signs gives
$$
T_{\rm tot}\le \frac{d^2\Omega^6}{144 N^4}.
$$
Thus the best possible score for a fixed full multi-level proposal scales exactly as $N^{-4}$. This separates a finite integration-rule mismatch from an empirical failure of the proposed dynamics. All calculations here are mathematical or synthetic.
