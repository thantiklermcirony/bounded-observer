# When the strongest short-time signal forces the interaction

**Daniel John Murray · Bounded Observer R405 · 30 December 2026 · Working theorem**

[R404 experiment](../Draft-R404/Hidden.md) · [Site coupling](../Draft-R404/Site.md) · [Checks](root.py) · [Log](root.txt)

R404 put a very specific interaction into the model. A visible qubit at a root couples through three Pauli matrices to three hidden directions with exactly equal strength. Here we start with an arbitrary finite Hamiltonian. **Maximizing a measurable short-time coefficient at fixed initial departure rate forces that interaction on the launch sector.** A stationarity condition then makes the sector invariant. The equality hypothesis is substantive. Observation alone does not maximize the coefficient.

## 1. The experiment

Take a $d$-level visible system, $d\ge2$, in a maximally entangled state $\Phi$ with an isolated reference, and independent hidden memory in state $\rho$. Work with $\hbar=1$ and the same time-independent Hermitian $H$ on the visible system and memory for both pulses. The target comparison is identity, including any frame choice needed to make this true. A time-dependent generator after a frame change does not in general obey this theorem.

Use [the three R404 correct probabilities](../Draft-R404/Hidden.md) for equal durations $t$. They are $a(t)$ after one pulse, $c(t)$ for a fresh pair inserted after the first pulse with the hidden marginal preserved, and $f(t)$ after two uninterrupted pulses. Thus $f(t)=a(2t)$. No loss is allowed here. Define
$$
 G(t)=a(t)+c(t)-1-\sqrt{f(t)},\qquad
 \mu=\lim_{t\downarrow0}\frac{1-a(t)}{t^2},\qquad
 \gamma=\lim_{t\downarrow0}\frac{G(t)}{t^4}.
$$
For $m=d^2-1$ the assertion is
$$
 \gamma\le (1-1/m)\mu^2 . \tag{1}
$$
Both sides scale together if all times are rescaled. For $\mu>0$ the ratio $\gamma/\mu^2$ is independent of the clock unit. The right side is attainable for each $d$. This concerns coefficients at the origin. A single finite pulse cannot establish equality. [Finite sampling](Steps.md) gives an exact clock counterexample and an interpolation bound.

## 2. Exact finite-time identity

Use any traceless Hermitian basis $F_i$, $1\le i\le m$, with $\mathrm{Tr}(F_iF_j)/d=\delta_{ij}$. Write
$$
 e^{-itH}=I\otimes B+\sum_i F_i\otimes C_i .
$$
Let $x$ purify $\rho$, with every hidden operator extended by identity on the purifying system. Define $u=B^2x$, $v=\sum_i C_i^2x$, $y=u+v$, $z=u-v$, $`r=\|y\|=\sqrt f`$ and $k=1-1/m$. The agreeing amplitudes after the two pulses are $y$ in the unperturbed experiment and $z$ when the sign on the disagreeing sector is reversed at the intermediate boundary. The latter reversal is a proof device and need never be performed. Thus $`\|z\|\le1`$.

The one-pulse hidden state, retaining the purification, is the sum of the outer products of $Bx$ and of all $C_i x$. Fresh-pair agreement is therefore $`\|u\|^2+\sum_i\|B C_i x\|^2`$. The identity $B^\dagger B+\sum_i C_i^\dagger C_i=I$ follows by tracing unitarity over the visible system. With

```math
 E=\sum_{ij}\|C_j C_i x-\delta_{ij}v/m\|^2
```

we obtain

```math
 G=\|u\|^2-\sum_{ij}\|C_j C_i x\|^2-r
   =\mathrm{Re}\,\langle y,z\rangle-r+k\|v\|^2-E.
```

Expand $2v=y-z$ and complete the square. For $r>0$ this gives

```math
 \frac k4(1-r)^2-G=E+
 \frac{k+(2-k)r}{4}(1-\|z\|^2)
 +\frac{(2-k)r}{4}\|y/r-z\|^2. \tag{2}
```

At $r=0$ set the final term to zero. Each term is nonnegative. This finite inequality is convenient although [the optimization over histories](../Draft-R404/Arc.md) can be strictly stronger at a fixed final disagreement.

## 3. The deficit is a sum of squares

Write
$$
 H=I\otimes K+Z,\quad Z=\sum_i F_i\otimes V_i,\quad
 S=\sum_i V_i^2,\quad
 J_i=[K,V_i]+\sum_{j,l}\frac{\mathrm{Tr}(F_i F_j F_l)}{d}V_jV_l.
$$
All $V_i$ and $K$ are Hermitian. The $J_i$ are the traceless visible coefficients of $[I\otimes K,Z]+Z^2$. Put $`\|L\|_\rho^2=\mathrm{Tr}(L^\dagger L\rho)`$. Then $\mu=\mathrm{Tr}(S\rho)$ and

```math
 \boxed{
 k\mu^2-\gamma =
 \sum_{i,j}\|V_j V_i-\delta_{ij}S/m\|_\rho^2
 +(1+1/m)\|S-\mu I\|_\rho^2
 +\frac12\sum_i\|J_i\|_\rho^2 .} \tag{3}
```

Indeed $C_i=-itV_i+O(t^2)$ and $B=I-itK-t^2(K^2+S)/2+O(t^3)$. This gives $`1-a=\sum_i\|C_i x\|^2=\mu t^2+O(t^3)`$, $r=1-2\mu t^2+O(t^3)$ and the first term of (3) from $E/t^4$. Also $y/r-z=-2t^2(S-\mu I)x+O(t^3)$. The amplitudes in the disagreeing sector after the intermediate sign reversal are
$$
 \left(C_i B-B C_i-\sum_{j,l}\frac{\mathrm{Tr}(F_i F_j F_l)}d C_j C_l\right)x
   =t^2 J_i x+O(t^3).
$$
Their squared norms sum to $`1-\|z\|^2`$. Divide (2) by $t^4$ and take the limit. This proves existence of the coefficient, the identity and (1).

## 4. What equality forces

Assume $\mu>0$, set $g=\sqrt\mu$, and let $P$ be the support of the hidden state. Equality in (1) is equivalent to
$$
 V_j V_i \xi=\delta_{ij}\frac{\mu}{m}\xi,\qquad [K,V_i]\xi=0
 \quad(\xi\in P). \tag{4}
$$
The first two squares in (3) give the product identity. In the last square the basis-product term then vanishes because $\sum_i F_i^2=mI$. This follows by adjoining identity to the normalized orthogonal basis and evaluating the sum of adjoint products using normalized matrix units. The reverse implication follows by substitution.

The maps $`T_i=\sqrt m\,V_i|_P/g`$ are isometries with mutually orthogonal images by (4) and Hermiticity. These images are also perpendicular to $P$. For any $i$ choose $j\ne i$. Every $\eta\in P$ is a multiple of $V_j^2\eta$, and $V_j V_i\xi=0$. Move one factor of $V_j$ to the other side of the inner product. This proves $\langle\eta,V_i\xi\rangle=0$. In particular

```math
 \dim H_{\rm hidden}\ge d^2\mathrm{rank}\,\rho .
```

A full-rank initial hidden state is incompatible with positive $\mu$ and exact saturation.

Identify $P$ with a root label $|0\rangle$ times $P$, and $T_i P$ with $|i\rangle$ times $P$. This is a physical isometry of a subspace. On the direct sum of these spaces
$$
 V_i=\frac g{\sqrt m}(|i\rangle\langle0|+|0\rangle\langle i|)\otimes I_P .
$$
The asserted action on **all** the vector copies follows directly from (4). Hermiticity rules out any other coupling from this sector by the $V_i$.

If $K$ preserves $P$, in particular if $[K,\rho]=0$, then $KT_i\xi=T_i K\xi$ by (4). Thus $K$ is the same spectator operator on every copy and the whole sector is invariant under $H$. In this case the dynamics on the launch sector has been identified up to a hidden isometry, a common hidden evolution and completely unvisited sectors. It rotates between the root and $\Omega\xi=m^{-1/2}\sum_i F_i\xi\otimes|i\rangle$ at speed $g$. The orthogonal exterior degrees undergo just the common hidden evolution. The phase of the vector copy changes a factor of $-i$ in the pulse to the real convention in [Arc](../Draft-R404/Arc.md). Consequently, for all real $t$, with $u=\cos(gt)$,
$$
 a(t)=u^2,\quad f(t)=\cos^2(2gt),\quad
 c(t)=u^4+(1-u^2)\left(\frac{m-1+u}{m}\right)^2. \tag{5}
$$

These predictions use no fitted parameter beyond $\mu$ and the supplied visible dimension. The model attains (1) for every $d$ by taking one root, $m$ exterior labels and $K=0$. If $\mu=0$, the scale is absent. For example $Z=0$ gives equality with no rotation. No dimension claim is made in that case.

## 5. Stability without a spectral gap

Suppose $[K,\rho]=0$ and put $\Delta=k\mu^2-\gamma$. Then
$$
 |a(t)-\cos^2(gt)|\le 2\Delta\min\left(\frac{t^4}{3},\frac{3t^2}{\mu}\right). \tag{6}
$$
This bound requires no smallest hidden eigenvalue or upper bound on the hidden dimension. It applies to actual coefficients. Inferring them from finite times has a separate error budget.

Take the standard purification $x=\mathrm{vec}\sqrt\rho$. Subtract $K^T$ acting on the purifying system from $H$. This changes no accessible statistics. Write $\widetilde H$ for the resulting Hamiltonian. The adjusted hidden part annihilates $x$ by stationarity. With $\xi=\Phi\otimes x$, $\widetilde H\xi=Z\xi$ is orthogonal to the entire agreeing sector and

```math
 \langle \widetilde H^2\rangle_\xi=\mu,\qquad
 R=\|(\widetilde H^2-\mu I)\xi\|^2=
 \|S-\mu I\|_\rho^2+\sum_i\|J_i\|_\rho^2\le2\Delta .
```

Compare the actual state to $\psi_t=\cos(gt)\xi-i\sin(gt)\widetilde H\xi/g$. This comparison vector is normalized. Its residual in the Schrödinger equation is $i\sin(gt)(\widetilde H^2-\mu I)\xi/g$. Integrate in the actual unitary frame. For $E_t=e^{-it\widetilde H}\xi-\psi_t$ this gives

```math
 \|E_t\|^2\le R\min(t^4/4,t^2/\mu).
```

In the spectral measure of $\widetilde H^2$ at $\xi$, the real part of $\langle\xi,E_t\rangle$ is the difference between the mean of $\cos(t\sqrt\lambda)$ and its value at the mean. Its absolute value is at most $Rt^4/24$, since the second derivative in $\lambda$ is bounded by $t^4/12$ using $|\sin u-u\cos u|\le |u|^3/3$. A second bound is $Rt^2/\mu$. Expand in $\sqrt\lambda-g$ to first order. The quadratic remainder is at most $t^2(\sqrt\lambda-g)^2/2$. For the linear term use $2g\langle\sqrt\lambda-g\rangle=-\langle(\sqrt\lambda-g)^2\rangle$, $|\sin(gt)|\le |gt|$ and $(\sqrt\lambda-g)^2\le(\lambda-\mu)^2/\mu$. Finally expand the squared agreeing projection. Its error is bounded by $`2|\mathrm{Re}\,\langle\xi,E_t\rangle|+\|E_t\|^2`$. This proves (6). The same argument at $2t$ bounds the uninterrupted endpoint.

The [control estimate](Control.md) extends stability to full sequences of measurements and replacements, with a weaker dependence on the deficit.

## 6. A counterexample if the starting sector moves

Take two banks of root and vector labels, indexed by 0 and 1. Start in bank 0 at its root. In bank 0 take the interaction just derived at $g=1$. In bank 1 multiply that interaction by $\lambda>0$. Take $K$ to exchange the two roots at rate 1 and corresponding vectors at rate $\lambda$, with no other terms.

The product identities on the starting vector hold, and $KV_i x=V_i Kx$ because both vectors have coefficient $\lambda/\sqrt m$ in bank 1. Hence $\mu=1,\gamma=k$ exactly. But $K$ moves the root into the other bank. In the order root 0, root 1, active vector 0, active vector 1 the actual generator is

```math
 \begin{pmatrix}
 0&1&1&0\\
 1&0&0&\lambda\\
 1&0&0&\lambda\\
 0&\lambda&\lambda&0
 \end{pmatrix}.
```

The only nonzero eigenvalues are $\pm\sqrt{2(1+\lambda^2)}$. At $\lambda=\sqrt7$ and $t=\pi/2$ the entire launch returns exactly while (5) predicts zero agreement. Thus a maximal coefficient alone does not select the whole future. No device in this example receives a test announcement.

One way to replace stationarity would be to verify the **same** $\mu>0$ and saturation at launches spanning the hidden orbit generated by $K$. Equations (4) are linear on these starting vectors and hence hold on their joint span. If that span is invariant under $K$, section 4 goes through. The ability to prepare and verify such launches is another resource.

## 7. What survived the change of direction

The short-time signal and equal strengths refer to a specified visible algebra. For a qubit they select three directions because the traceless Hermitian qubit matrices span three real dimensions. This is an internal count. It is not a derivation of three spatial dimensions, an elementary particle spectrum or an observed universal law. In [the site model](../Draft-R404/Site.md) the coefficient is $2/3-\rho_{\rm walk}/2$ in the chosen units. The same deficit that limits this inference contains the propagation into the rest of the network. A real web can fall short of the maximum for a physical reason.

[Root.lean](Root.lean) checks supporting identities and the orthogonal-label argument under the product relation. All matrix examples are synthetic. The complete operator arguments are written proofs. A decisive empirical use would need independent measurements at several calibrated times, estimates of the short-time remainder, a stable reference and verification that the hidden preparation was preserved. No such physical comparison has yet been made.
