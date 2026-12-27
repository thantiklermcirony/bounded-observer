# How much of an unknown wave reaches a receding observer?

**Daniel John Murray · R262 · A one-dimensional classification and an exact collection formula**

[Guide](README.md) · [Time and distance](Crossover.md) · [Optimal setting](Optimum.md) · [Several launch sites](Source.md) · [Replay](spectrum.py)

Suppose the microscopic update is reversible and identical everywhere. At each tick a wave can move left or right by one link. A receiver starts $L$ sites away and recedes by one site every two ticks. Does a route to the receiver imply that an arbitrary unknown state can reach it reliably?

The answer depends sharply on the speed of the main wave. We derive the complete lifetime probability matrix for the specified walk. Its two eigenvalues measure the easiest and hardest inputs. We assume the line, clock, quantum amplitude law and detector protocol. Nothing here derives them from boundedness.

## 1 · Why one real parameter suffices

Use the Hilbert space of square-summable two-component amplitudes on the integers. Assume one time-independent unitary step

$$
(U\psi)(x)=A\psi(x-1)+B\psi(x+1)
$$

with both matrices nonzero. No on-site term is allowed. Comparing shift coefficients in $U^\dagger U=UU^\dagger=I$ gives

$$
A^\dagger A+B^\dagger B=AA^\dagger+BB^\dagger=I,\qquad
A^\dagger B=AB^\dagger=0.
$$

The ranges are nonzero, orthogonal and span two dimensions. Both have rank one. In their output basis, the two nonzero rows make a unitary matrix followed by a right and a left translation. Factor that matrix as

```math
e^{i\gamma}D_\delta C D_\rho,\qquad
D_\omega=\mathrm{diag}(e^{i\omega},e^{-i\omega}),\qquad
C=\begin{pmatrix}c&s\\s&-c\end{pmatrix},
\qquad 0\le c\le1,\quad s=\sqrt{1-c^2}.
```

The moduli of the entries have this form by unitarity. The phases of three nonzero entries fix the angles and orthogonality fixes the fourth. At zero entries simply match the two surviving phases. Conjugate by the on-site basis change $e^{-i(\delta+\rho)x}D_\rho$. The shift phases cancel, leaving the real coin $C$ up to global phase. All position cuts commute with the basis change. Output phases and the input basis can change, while the singular values of the recorded map are invariant. This is consistent with the established one-parameter classification. [Unitary equivalence of quantum walks](https://arxiv.org/abs/1401.0196).

A wave with one component at each site cannot realize both nonzero directions in this strict class. Orthogonality would force one scalar to vanish. Allowing idle steps, larger internal spaces, long links or spatially varying controls changes the class.

## 2 · The receiver and the meaning of probability

Launch a single excitation at zero with unit input $(a,b)$. After each shift at tick $n$, transfer the amplitudes at $x\ge L+\lceil n/2\rceil$ into fresh orthogonal output modes, leaving zero there. Assume $L\ge1$ is an integer. No reflection or return is allowed. This can be realized by swaps with empty modes. Each finite experiment needs only finitely many sites and outputs. The lifetime quantity is the limit of those experiments.

No arrival is possible on an odd tick because the boundary advances. At even tick $2j$ only the right component at $L+j$ can reach it. Write $y_j$ for that amplitude. Parity forces $j\equiv L\pmod 2$. Thus the first two possible ticks are $2L$ and $2L+4$.

Let $Y$ take the input to the full sequence of recorded amplitudes. Its Gram matrix $G_L=Y^\dagger Y$ lies between zero and the identity by norm conservation. The extremal eigenvalues $p_-,p_+$ are the minimum and maximum probabilities of collection. A direct count measures this probability for a prepared state. For exact heralded transfer of an unknown state one must keep coherence between output modes. If $p_->0$, an output filter $`\sqrt{p_-}\,Y^+`$ using the inverse on the range and zero on its complement has norm at most one. Applied after a non-vacuum check it returns every input with success probability $p_-$. No exact universal filter can exceed the least input probability. On a lost-excitation branch the receiver has only vacuum, which cannot supply an arbitrary unknown state. Neither statement bounds approximate estimation or repeated transmissions.

## 3 · Transform of the complete arrival record

Take $`0<c<1`$. For $0<|q|<1$ choose

$$
q=z/\beta^2,\qquad
\beta-\beta^{-1}=c(z-z^{-1}),\qquad |z|>1,\qquad w=z(\beta-cz)/s.
$$

To see that the branch exists uniquely, put $\alpha=1/z$. The polynomial

$$
c^2 q(1-\alpha^2)^2=\alpha(1-q\alpha)^2
$$

has one root in the open disk counted with multiplicity. At $q=0$ this is immediate. A root on $|\alpha|=1$ with $0<|q|<1$ would give $\beta=cz(1-\alpha^2)/(1-q\alpha)$ and $\beta^2=z/q$. This eigenvalue of $\mathrm{diag}(z,z^{-1})C$ would have modulus greater than one despite unitarity. Continuity of the root count proves the assertion. The root in the disk is simple.

For the remaining amplitudes at tick $n$, the functional $\sum_x z^x (1,w)\psi_n(x)$ grows by $\beta$ before the next removal. This follows by multiplying the row into the shifted coin. Through even tick $T$,

```math
a+wb=z^L\sum_{j\le T/2}q^j y_j+
\beta^{-T}\sum_{x<L+T/2} z^x(1,w)\psi_T(x).
```

The last term is bounded by a fixed multiple of $|q|^{T/2}$ by Cauchy–Schwarz and the surviving norm bound. The generating function is therefore

$$
\boxed{\qquad \sum_{j\ge1}q^j y_j=z^{-L}(a+wb).\qquad}
$$

The power series has square-summable coefficients. Parseval at radii increasing to one gives the lifetime Gram matrix by integration of the boundary values. For completeness the radial series converge in squared mean by dominated convergence on the coefficients. Their almost everywhere limit along a subsequence agrees with the continuous branch limits below except at the finitely many transition points.

## 4 · A real quadrature without quartic root choices

Take $q=e^{-i\theta}$ and use symmetry under conjugation and $q\mapsto-q$. It suffices to cover $0\le\theta\le\pi/2$. Write $z=e^{2v+ik}$, $\beta=e^{v+i\phi}$, $\theta=2\phi-k$, $0\le k\le\pi/2$. Define

$$
K=0\quad(c\le1/2),\qquad K=\arccos(s/(\sqrt3 c))\quad(c>1/2).
$$

**Propagating interval.** For $`0\le k<K`$, use $v=0$, $\phi=\arcsin(c\sin k)$ and $J=d\theta/dk=2c\cos k/\cos\phi-1$. This interval exists exactly where the positive group velocity $\phi'$ exceeds $1/2$. On it the derivative of $\log q$ with respect to $\log z$ is $-J<0$, so inward radial continuation from the circle gives $|z|>1$. This selects the correct branch even when other roots on the circle exist.

**Damped interval.** For $`K<k\le\pi/2`$ put $S=\sin^2 k$, $D=c^{-2}+4S$ and

$$
X=\frac{D+\sqrt{D^2-16S}}8,\quad
v=\mathrm{arcosh}\sqrt X,\quad
\cos\phi=2c\sqrt X\cos k,\quad
\sin\phi=c\frac{2X-1}{\sqrt X}\sin k.
$$

These formulas follow by equating real and imaginary parts of $\sinh(v+i\phi)=c\sinh(2v+ik)$ for $v>0$. The unit-circle identity for $\phi$ gives $4X+S/X=D$. The left side increases for $X\ge1$ and the selected root exceeds one. It therefore continues the unique disk branch. Differentiate that identity and the two trigonometric formulas to obtain

$$
J=\frac{4X(X-1)+(8X+1)S}{4X^2-S}.
$$

This is positive and bounded by 3. The two pieces meet continuously in $\theta$ when $K>0$, though their derivatives can jump. The full interval maps increasingly from zero to $\pi/2$. At the opposite half-circle $(q,z,\beta)\mapsto(-q,-z,-\beta)$ leaves $w$ unchanged. The exact answer is

```math
G_L=\frac2\pi\int_0^{\pi/2}e^{-4Lv}J
\begin{pmatrix}1&\Re w\\\Re w&|w|^2\end{pmatrix}dk .
```

The [calculation](spectrum.py) also reconstructs individual signed rows by Fourier inversion. It compares them to direct stepping in 24 trials through tick 256. [Results](spectrum.txt).

## 5 · Three ranges and their endpoints

For $`0<c<1/2`$ the minimum $v_0=\mathrm{arcosh}(1/(2c))$ occurs at $k=0$. Indeed $X$ increases with $S$. Both extremal probabilities are exponentially small. Their common exponential rate is $e^{-4v_0}$ per site. An upper bound follows by removing that factor. For a lower bound integrate on any interval near zero with $v\le v_0+\epsilon$. Its matrix integral without the exponential is positive definite because the row $(1,w)$ varies. For instance the identity $s z^{-2}w^2+c(1+z^{-2})w-s=0$ forbids a constant $w$ on a varying interval. Let $\epsilon$ tend to zero. For the R261 setting $c=0.4$ the rate is $1/16$.

For $c=1/2$ only the point $k=0$ has zero damping. The [critical calculation](Crossover.md) proves $p_+\sim 2L^{-3}/(3\pi\sqrt3)$ and $p_-\sim7L^{-5}/(32\pi\sqrt3)$. For $`1/2<c<1`$ the whole interval $[0,K)$ survives as $L\to\infty$. Its integral is positive definite by the same varying-row argument. [Optimum](Optimum.md) evaluates it and finds its best worst-case setting.

At $c=0$ the coin reverses the motion every tick so nothing reaches this receiver. At $c=1$ the right component reaches it with certainty and the left one never arrives. A completely transparent direction can coexist with a completely hidden one.

## 6 · What is already known

Moving absorbers and critical velocities have prior literature. [Kwek and Setiawan](https://doi.org/10.1103/PhysRevA.84.032319) consider survival with moving boundaries. [Molla and Goswami](https://arxiv.org/pdf/2211.01942#page=2) use a shifted detector in a discrete walk. [Meidan, Barkai and Kessler](https://arxiv.org/pdf/1903.05907#page=15) study a stroboscopic moving detector in a tight-binding system, with a transition in first detection. [Sunada and Tate](https://arxiv.org/pdf/1108.1878#page=4) treat the free walk near its propagation front. The powers here refer to distance, ordered singular directions and repeated removal at a specified receding cut. Free occupancy and return to a moving point answer different questions. We claim no priority for the general phenomenon.
