# When two return probabilities determine a dispersion law

**Daniel John Murray · Bounded Observer · R338 · Conditional mathematical result**

[Guide](README.md) · [Clock](Clock.md) · [Simulations](returns.py) · [Formal scope](Checks.md)

Can a reader infer the form of a law of motion by asking whether a known state has returned? For affine finite Hermitian generators in three controls, **two probabilities at each of ten settings** decide whether the centered generator squares to a scalar for every setting. If the measured quadratic has three independent directions and a positive minimum, a massive dispersion law follows. Its metric and mass are measured parameters.

## 1. The two-wait criterion

Use units with $\hbar=1$. Prepare a $D$-level system with a reference in

$$
|\Phi\rangle=D^{-1/2}\sum_{j=1}^D |j\rangle|j\rangle.
$$

Isolate the reference. Apply $U=e^{-itH}$ to the first system and test the projection onto the original joint state. In another run wait twice as long. Expanding the inner product gives

```math
p=|\mathrm{Tr}\, U/D|^2,\qquad
r=|\mathrm{Tr}\, U^2/D|^2.
```

Complete preparation, reference, reproducible generator and global return test cost resources. A single energy eigenstate would make every test pass. An equivalent normalized trace measurement suffices.

Require $t>0$ with known width bound $t(\lambda_{\max}-\lambda_{\min})<\pi/2$ at each setting. A scalar energy offset has no effect. Projecting onto the midpoint of the short arc gives $p>1/2$. The wait can vary between settings.

**Theorem.** Write $`K=H-(\mathrm{Tr}\,H/D)I`$. Then

$$
\Delta=\sqrt r-(2p-1)\ \ge 0,\qquad
\Delta=0\quad\Longleftrightarrow\quad K^2=q I .
$$

At equality $q=(\arccos\sqrt p/t)^2$. The two energies have equal multiplicities if $q>0$. A scalar generator gives $q=0$.

**Proof.** Rotate the eigenphases together until their mean is positive real. Write the results as $x_j+i y_j$. Bars denote the uniform average over eigenvectors. Then $\bar x=\sqrt p$, $\bar y=0$ and

$$
\sqrt r\ \ge\ \overline{x^2-y^2}=2p-1+2\overline{(x-\bar x)^2}.
$$

Equality with $2p-1$ forces constant $x$. Conversely constant $x$ makes the imaginary part of the second moment zero and the real part nonnegative. The phases then lie at angles $\pm\arccos\sqrt p$. The vanishing mean sine forces equal counts if they differ. The mean direction lies within the original short arc, so these are the actual energy differences from a common center multiplied by $t$, without extra turns. The center is the mean energy. Conversely a traceless Hermitian matrix squaring to $qI$ has precisely this spectrum.

The inequality also follows from the triangle inequality for the angle between rays at times $0,t,2t$. The equality case with a full trace probe is what matters here. [Return.lean](Return.lean) checks the finite real moment argument. The spectral interpretation is on paper.

## 2. From ten settings to a law

Suppose $H(p)=H_0+\sum_{i=1}^n p_i H_i$ with Hermitian coefficients. Here $p$ denotes a real control vector. These coordinates need no assigned metric. Write $K_i$ for the centered coefficients and $F(p)=K(p)^2-\mathrm{Tr}(K(p)^2) I/D$. Each entry is at most quadratic. Test

```math
0,\quad \pm e_i,\quad e_i+e_j\quad(i<j).
```

Zero and the opposite samples give the constant, linear and pure square terms. Subtract the single-axis values from a pair and add the constant for each mixed coefficient. Thus $F$ vanishes identically exactly when all tests pass. This design of $(n+1)(n+2)/2$ settings suffices. We make no minimality claim.

The same interpolation reconstructs the scalar quadratic from the measured $q$ values. Polarizing gives, with $i,j$ including the constant term,

$$
K_iK_j+K_jK_i=2G_{ij}I,\qquad G_{ij}=\mathrm{Tr}(K_iK_j)/D .
$$

The matrix $G$ is a positive semidefinite real Gram matrix under the normalized trace. With the control submatrix $g>0$ and $b_i=G_{0i}$, complete the square,

```math
q(p)=m^2+(p-p_*)^Tg(p-p_*),\qquad
p_*=-g^{-1}b,\qquad m^2=G_{00}-b^Tg^{-1}b\ge0.
```

For singular $g$ remove its null directions first. They have zero centered matrix by positivity. Where $p$ represents momentum and $\omega$ represents frequency this gives $(\omega-\ell(p))^2=q(p)$. The affine trace $\ell(p)$ is invisible to these probabilities. A phase reference is needed to determine it. Even a strong tilt is allowed.

For three independent directions and $m>0$, orthogonalization gives four anticommuting Hermitian involutions, one at the minimum and three for the slopes. Pair the first two and the last two. Multiplying each pair by $i$ gives two commuting involutions. A member of either pair flips its own sign label and preserves the other. The four simultaneous sign spaces have equal dimension. Starting from a basis in one sign space and using the flips generates four-dimensional blocks. Their matrices are fixed by the signs and anticommutation. Thus the Dirac algebra follows, possibly repeated. Particle statistics, relativity of observers and interacting fields remain open.

## 3. What approximate returns buy

Use normalized Hilbert–Schmidt norm $`\|L\|_2=(\mathrm{Tr}\, L^\dagger L/D)^{1/2}`$. Put $\delta=t(\lambda_{\max}-\lambda_{\min})$ or a known upper bound below $\pi/2$. Choose $a$ such that the angles $t(\lambda_j-a)$ are the rotated angles up to sign. Set $Z=(H-aI)^2$ and $`s=\|Z-\bar Z I\|_2`$ with $`\bar Z=\mathrm{Tr}\,Z/D`$. Then

```math
s\le \frac{\sqrt{2\Delta}}{t^2\mathrm{sinc}\,\delta},\qquad
\mathrm{sinc}\,\delta=\sin(\delta)/\delta
```

with value one at zero. Indeed the absolute derivative of $\cos(t\sqrt z)$ is at least $`t^2\mathrm{sinc}\,\delta/2`$ on the squared interval. Compare pairwise differences and use that the variance is half the mean squared pair difference.

For an explicit centered bound let $u=\sqrt{\bar Z}$. If $u=0$ there is no defect. Otherwise let $\epsilon_j$ be the sign of $\lambda_j-a$, choosing either sign at zero. The root mean square difference of $\lambda_j-a$ from $\epsilon_j u$ is at most $s/u$ by factoring a difference of squares. Since the mean sine vanishes and sine is Lipschitz,

```math
|\bar\epsilon|\sin(tu)\le ts/u,\qquad
|\mathrm{Tr}\,H/D-a|\le (1+1/\mathrm{sinc}\,\delta)s/u.
```

Changing the shift to the mean energy changes the traceless part of the square by at most twice this last displacement times $u$. Hence

```math
\|F\|_2\le (3+2/\mathrm{sinc}\,\delta)\frac{\sqrt{2\Delta}}{t^2\mathrm{sinc}\,\delta}.
```

This estimate needs no gap between the two groups. Propagate individual bounds through the interpolation formulas by the triangle inequality. The error grows outside the tested region. Short waits suppress the signal as well as preventing aliasing. Repetitions with uncertainty intervals give bounds. A finite number of clicks cannot certify exact equality.

## 4. How to fool this observer

* At unit wait the spectrum $(-0.2,0.2,-0.2,0.2+2\pi)$ passes perfectly and violates the centered square law. The width promise matters.
* In a massive Dirac example add $p_1(p_1^2-1)I_2\otimes Z$ in the basis of [Clock](Clock.md), with $Z$ the Pauli matrix. This vanishes at all ten settings. At $p=(1/2,0,0)$ the mass term has a nonscalar anticommutator with this addition. The law fails there. The affine promise matters.
* Different sectors can each pass and have different metrics. A test on their combined space is stronger and can fail. Time dependence or an imperfect reference can also change the probabilities.

On a periodic lattice the full generator is generally trigonometric. This theorem applies to an affine generator or its validated leading approximation. It tests the instantaneous response to each control. Memory for unknown sequences is stricter. [Memory](Memory.md) explains the obstruction from opposite orientations. [Speeds](Speeds.md) gives a setting where the two requirements coincide.
