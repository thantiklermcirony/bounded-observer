# Reconstructing the complex two-particle scattering amplitude

**Daniel John Murray · The Bounded Observer · R205 · 26 December 2026**

[Guide](README.md) · [Packet construction and errors](Scattering.md) · [Lean proof](Phase.lean) · [Replay](phase.py) · [Results](phase.txt)

A motion test can establish that two systems have the same masses, spins and multiplicities, yet miss an interaction. Conversely, reporting a change in a collision gives just one number. We can go further and recover both parts of a transition amplitude from four probabilities.

## 1 · What is assumed

Use the hypotheses and the constants of [Scattering §§1–3](Scattering.md). In particular take an isolated massive shell, ordinary local commutativity, and the indicated smooth packets with disjoint velocity supports **within** each pair. Suppose the local apparatus can implement the effects of finite coherent sums of the indicated products, with common phases for the early and late packets. These are more demanding observations than counting particle momenta.

For two pair states $v,w$ define

```math
 x=W_+v,\qquad y=W_-w,\qquad
 C(v,w)=\langle x,y\rangle=\langle v,S_{22}w\rangle,
 \qquad S_{22}=W_+^*W_- .
```

Here $W_\pm$ are the two-particle isometries, and the scalar product is linear in the second argument. Use the finite operators $A=P_+(v,T)$ and $B=P_-(w,T)$ constructed from the calibrated local sources. Write $u=A\Omega$, $z=B\Omega$. Then $`\|u-x\|\le a`$, $`\|z-y\|\le b`$, using the two finite-time bounds, each $O(T^{-3})$ for fixed packets. Choose $L>0$ bounding $`\|A\|+\|B\|`$, such as the sum of the two product weight bounds, of order $T^3$.

## 2 · Four binary measurements

For $\lambda=1,-1,-i,i$ use the effect $`(A+\lambda B)^*(A+\lambda B)/L^2`$. It lies in a bounded room containing the finite set of supports. The success probability is $`p_\lambda=\|u+\lambda z\|^2/L^2`$. Retain both settings in each difference. Polarization gives

$$
 C_T=\frac{L^2}{4}\left[p_1-p_{-1}+i(p_{-i}-p_i)\right]=\langle u,z\rangle .
$$

The sign of the imaginary part follows from the scalar product convention. Expanding in the two endpoint errors yields

```math
 |C_T-C(v,w)|\le a\|w\|+b\|v\|+ab .
```

If each probability is estimated with a simultaneous absolute error at most $e$, including bias, the additional complex error is at most $L^2e/\sqrt2$. These algebraic steps and the single-effect comparison are checked in [Phase.lean](Phase.lean). Controlling the four calibrated effects is a separate physical requirement. Independent overall phases on the two endpoints would corrupt the complex answer.

## 3 · What can be recovered

The indicated pair states have dense linear span. The amplitudes on all pairs determine the entire bounded operator $S_{22}$ by sesquilinearity and continuity, even if its norm is below one on some vectors. This does not determine the separate outgoing channels responsible for lost probability. Unitarity of this block is not an input.

If two proposed two-particle operators differ in common one-particle coordinates, some choice of these packets gives a nonzero difference $d$ in the complex amplitude. For this pair choose the finite times separately so each deterministic endpoint allowance is below $|d|/4$. Then make the probability contributions smaller than $|d|/4$ as well. The two predicted sets of possible estimates are disjoint. When comparing to identity the target is $\langle v,w\rangle$. Its calibration error must be added if the reference overlap is estimated. This is a conditional finite distinction for every fixed difference, with no universal finite list sufficient for arbitrary unknown interactions.

## 4 · Resource cost in the ideal limit

A direct bounded-variable estimate at fixed confidence needs order $L^4$ trials per setting to keep the sampling contribution fixed. The small probabilities permit an improvement. Suppose both packets have norm at most one and $a,b\le1$. Then each $p_\lambda\le16/L^2$. With independent unbiased trials the sample frequency from $N$ trials has variance at most $16/(NL^2)$. By Chebyshev and a union bound,

$$
 \Pr\big(\max_\lambda|\widehat p_\lambda-p_\lambda|\ge e\big)
 \le 64/(NL^2e^2).
$$

For fixed complex sampling target $\epsilon$ use $e=\sqrt2\epsilon/L^2$. Then $N\ge32L^2/(\alpha\epsilon^2)$ per setting gives failure probability at most $\alpha$. With the specified $L$ this grows as $T^6$. A calibrated nonzero bias needs its own allowance and an adjusted variance bound. A fixed absolute precision floor can make going to later times counterproductive.

[The calculation](phase.txt) uses synthetic vectors and the known one-dimensional example in [Scattering §5](Scattering.md). Equal probabilities for the outgoing momenta can coexist with different complex amplitudes. It is the coherent reference built into the measurements that distinguishes them. The analysis describes an observation sufficient to learn an interaction, leaving open which interaction a universe with observers must have.
