# Polarization in spectral bands of one trip

**Bounded Observer R570 · Conditional mathematical result for review**  
[Unfiltered hands](Hand.md) · [Midpoint](../Draft-R569/Cut.md) · [Finite checks](bands.py) · [Output](bands.txt)

A single relative door supplies any fixed number of disjoint color subspaces. Every one retains the hand imbalance and the concentration estimates of [Hand](Hand.md). No eigenbasis chosen from the measured tuple enters the definition. A small public random shift gives room to approximate the spectral boundaries. Even without the shift, the polarization and cancellation results below hold.

## 1. Construction and claim

Use the hypotheses and notation of [Hand §1](Hand.md), including $N=q^2$. In the paired color space at site A take

$$
 V=U_1 U_5^\dagger,\qquad W=V\otimes\bar V,\qquad X=(W+W^\dagger)/2 .
$$

For eight bands take $r=8$ in the following construction. Any fixed positive integer $r$ works. Set

$$
 a_j=-1+(4j-3)/(2r),\qquad b_j=a_j+1/r,\qquad
 I_j=[a_j+\delta,b_j+\delta],\qquad P_j=1_{I_j}(X),\quad 1\le j\le r .
$$

The intervals have width $1/r$, with gaps of the same width. The rest of the spectrum is unused. A shift with $|\delta|\le 1/(16rq)$ keeps all bands strictly inside $(-1,1)$. Thus each excludes the vector $\Omega=\mathrm{vec}(I_q)/\sqrt q$ and indeed the whole fixed subspace of $W$. The same conclusions hold for any fixed disjoint closed intervals of positive width strictly inside $(-1,1)$ with shifts tending to zero.

Let $`N_j=\mathrm{Tr}\,P_j`$ count paired colors, and let $H_j$ be the unnormalized $4$ by $4$ partial trace of the occupation matrix $C_A$ on this subspace. In block notation,

```math
 (H_j)_{ik}=\mathrm{Tr}_{\rm color}\big(P_j(C_A)_{ik}\big),\qquad
 \frac{H_j}{N_j}=
 \begin{pmatrix}\alpha_j I_2&R_j\\R_j^\dagger&d_j I_2\end{pmatrix}.
```

With probability tending to one on the baseline path, simultaneously for all bands,

```math
 \frac{N_j}{q^2}\to c_j=\frac{\arccos a_j-\arccos b_j}{\pi}>0,
 \qquad
 \alpha_j\to p_j,\quad d_j\to1-p_j,\qquad
 0<p_j\le\frac{102913}{523181}<\frac15 .
```

The scalar diagonal blocks and quaternionic symmetry of $R_j$ are exact when $N_j>0$. The unnormalized cross block obeys

```math
 N_j\big(\|R_j\|_{\rm op}+|\alpha_j+d_j-1|\big)
 \le q^{-1+o(1)}=o(\sqrt{N_j}).
```

In particular, the two pairs of eigenvalues of $H_j$ are separated by at least $3N_j/5$ for sufficiently large good tuples. Each pair has multiplicity two since $R_jR_j^\dagger$ is scalar. The original hand bases already have the asserted mean imbalance.

## 2. Boundaries, rank and the angular limit

Take the commuting approximation of Hand, marked by a superscript $0$. The operator error $`\|X-X^0\|`$ is at most twice the door error $\epsilon=q^{-21+o(1)}$. In its common basis the eigenvalues of $X^0$ are $\cos(x_{a1}-x_{b1})$ over ordered color pairs. The empirical angle differences tend weakly to normalized Haar measure on the four-torus. Every endpoint of an interval has zero limiting mass. The ordered eigenvalues of $X$ and $X^0$ differ by at most the operator error by the min-max principle. This gives the rank limit, uniformly over the indicated small shifts.

**Optional guard distance.** To keep every band boundary more than $q^{-4}$ from the spectrum of $X$, choose $M=2^{\lceil3\log_2 q\rceil}$ and a uniform integer $t$ in $[0,M-1]$ independently of the tuple. Use the single public shift

$$
 \delta=\frac{t-(M-1)/2}{8r q M}.
$$

Given a spectral value and one endpoint, at most $1+16rM/q^3\le1+32r$ choices hit its forbidden interval. Conditional on any tuple the failure probability is at most $2r q^2(1+32r)/M=O_r(q^{-1})$. No measured eigenvalue is needed. The same event puts every endpoint at least $q^{-4}/2$ away from the commuting spectrum at large sizes. Thus $P_j$ and $P_j^0$ have equal ranks. In mixed eigenbases of $X$ and $X^0$, with eigenvalues $u,v$, the matrix entries of their spectral projection difference are those of $X-X^0$ times

$$
 \frac{1_{I_j}(u)-1_{I_j}(v)}{u-v}
$$

with zero used at equality. The factor has modulus at most $q^4$ on this event. Consequently $`\|P_j-P_j^0\|_F\le q^4\sqrt N\,\|X-X^0\|\le q^{-16+o(1)}`$.

**Without the guard.** One still has $`\|P_j-P_j^0\|_F=o(q)`$. Discard eigenvectors within a fixed distance $\eta$ of either endpoint for both matrices. On the remaining mixed entries the factor is at most $1/\eta$. The sum of squared discarded entries is at most a constant times the number of discarded rows and columns by the operator bound on projection differences. Divide by $N$ and take $\eta\downarrow0$ after the large-size limit, using the rank argument. This weaker conclusion suffices for the limiting occupations.

## 3. Cancellation at the actual open midpoint

The color antiunitary given by entrywise conjugation followed by exchange of the two color indices fixes $W$, $X$ and every $P_j$. Together with spin reversal this is the symmetry of [Hand §2](Hand.md). Thus partial trace with $P_j$ preserves the quaternionic constraint, including scalar diagonal blocks.

For the sharper cancellation we may keep the **actual** $P_j$ throughout. In the commuting basis its diagonal weight on $|a,\bar b\rangle$ equals its weight on $|b,\bar a\rangle$ by the color antiunitary. Only diagonal weights enter a trace against the commuting finite midpoint $Q^0$, which is block diagonal over ordered pairs. By Hand §2 the cross blocks on opposite pairs cancel and each pair has site trace two. It follows that even with these weights, the cross block of the partial trace of $Q^0$ vanishes and the full site trace is $2N_j$. No comparison of eigenvectors or gaps is needed here.

By [Hand §3](Hand.md), $`\|Q-Q^0\|_{\rm op}\le q^{-3+o(1)}`$. A partial trace with a projection of rank $N_j$ has operator norm at most $N_j$. This proves the cross estimate in §1. In fact the same proof applies to any color projection fixed by the color antiunitary, even one depending on the tuple. Such a general projection need not have the polarization of §4.

## 4. How large is the imbalance?

To obtain mean limits replace $Q$ by the commuting growing-band projector and $P_j$ by $P_j^0$. Each replacement costs $o(1)$ after division by $N_j$, by [Cut §2](../Draft-R569/Cut.md), §2 above and Frobenius Cauchy–Schwarz. Write $g(\theta)$ for half the spin trace of the upper A block of the eight-dimensional growing-band projector of Hand §4. The limit $p_j$ is the normalized Haar average of $g$ conditional on $\cos\theta_1\in[a_j,b_j]$. The moving boundary has zero limiting mass. This average is strictly positive. Indeed $g$ is real analytic on the connected torus by the uniform transfer gap and the contour integral of the resolvent. It is nonnegative, equals $1/2$ at coincidence, and hence cannot vanish on a nonempty open band.

The same gap as in Hand gives $g\le bh/(h^2-x)$, where $b=3/4$, $h=5+b$, and

$$
 x=\left|1+e^{i\theta_1}+\sum_{k=2}^4 e^{i\theta_k}\right|^2 .
$$

Given $\theta_1$, put $u=|1+e^{i\theta_1}|^2\le4$. Averaging over the other three independent phases gives $\mathbb E x=u+3\le7$. The endpoint chord of the convex bound on $[0,25]$ already gives $p_j\le241/989<1/4$.

A fourth moment keeps the same tail constants as Hand. The sum $Z$ of the three independent phases is circular with $\mathbb E|Z|^2=3$ and $\mathbb E|Z|^4=15$, since exactly $2\cdot3^2-3$ ordered products have cancelling exponents. Expanding the square of $x$ gives $\mathbb E x^2=u^2+12u+15\le79$. Therefore

$$
 \frac{bh}{h^2-x}=\frac b h\left(1+\frac{x}{h^2}
       +\frac{x^2}{h^2(h^2-x)}\right),
 \qquad
 p_j\le \frac b h\left(1+\frac7{h^2}
       +\frac{79}{h^2(h^2-25)}\right)=\frac{102913}{523181}.
$$

This estimate is uniform in the first angle. The mean upper occupation is low in each band even though individual modes can have large occupations.

## 5. Consequences for the collective spins

Tensor each of the two hand-spin triples in [Hand §1](Hand.md) with $P_j$ in place of the full color identity. These are $2r$ commuting copies of the angular momentum algebra because their one-particle supports are disjoint. For either copy in band $j$ the longitudinal mean is $N_j(d_j-\alpha_j)/2$ and both transverse means are $o(1)$. The rank in the generating-function proof of Hand §5 is now $2N_j$. For the total spin label $s$ and its longitudinal component $m$, the same proof gives

```math
 \Pr(m<N_j/4)\le e^{-N_j/4096},\qquad
 \Pr(s-m\ge K)\le e^{-N_j/4096}+2e\,e^{-K/16},\qquad 1\le K\le N_j .
```

All bounds hold jointly by a union bound for fixed $r$. Nothing here factorizes the state over bands or supplies their controlled rotations. The random boundary estimate addresses spectral resolution. The cost and accuracy of implementing any selected operation remain separate questions.

**Finite controls.** The [script](bands.py) constructs an eight-color phase list with all eight bands occupied and one pair exactly on an unshifted boundary. It perturbs the doors, counts all 512 candidate shifts and tests a fixed shift chosen independently of the perturbed spectrum. The [output](bands.txt) also reports conditional quadrature using both signs of the first angle and an eight-point periodic grid on each remaining angle. The small matrices deliberately stress a boundary. The frequency of collisions in this example is not an estimate of equilibrium probabilities.
