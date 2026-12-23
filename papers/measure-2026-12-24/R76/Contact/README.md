# What if a rejected wave can try again?

**R76 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [Meter](../Meter/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Contact.lean) · [Compiler](Lean-log.txt)

A smaller transmitted wave can mean that some amplitude went back the way it came. If that returning wave can encounter the first probe again, we must include all the reflections before predicting the result of putting two probes together. Doing so gives an independent route to the factor
$$
K=(I+i\lambda M)^{-1}
$$
in the active exchange of [the meter](../Meter/README.md). The result here is a stationary transmission amplitude. Its use in a clock Hamiltonian requires an additional physical argument.

## 1. Lossless contact

Take two identical ports with a common finite internal space. At one frequency normalize the travelling waves to flux. Let $a,b$ be the right-moving and left-moving amplitudes on the left and $c,d$ the same on the right. Thus $a,d$ are incoming. Specify a linear, reflection-symmetric, lossless scattering law

```math
\begin{pmatrix}b\\c\end{pmatrix}
=S\begin{pmatrix}a\\d\end{pmatrix},\qquad
S=\begin{pmatrix}R&T\\T&R\end{pmatrix},\qquad S^\dagger S=I.
```

The empty connection exchanges the ports. Its odd input $(v,-v)$ acquires a minus sign in this ordering. Require that the contact leave this channel unchanged. Then $R-T=-I$ and $q=a+b=c+d$. The even block $2T-I$ is unitary, so
$$
2T^\dagger T=T+T^\dagger .
$$
For scalar $T=u+iv$, this is $u^2+v^2=u$. It ties attenuation to phase. In particular $T=0$ is allowed by losslessness alone.

For invertible $T$, multiply on the left by $(T^\dagger)^{-1}$ and on the right by $T^{-1}$. Then $T^{-1}+(T^{-1})^\dagger=2I$. Equivalently there is a unique Hermitian reactance $X$ with
$$
T=(I+iX)^{-1},\qquad R=T-I=-iXT .
$$
Conversely any Hermitian $X$ works. The even channel has unitary matrix $(I-iX)(I+iX)^{-1}$, the odd one has matrix $-I$. Finite eigenvalues give strictly positive transmission probability in every eigenchannel. If the odd-channel condition is dropped, two independent unitary parity blocks are possible. For example a pure transmission phase $T=e^{i\eta}I,\ R=0$ violates it for nontrivial $\eta$.

## 2. Why strengths add

Since $q=T(a+d)$, the contact can be written as

```math
\begin{pmatrix}c\\d\end{pmatrix}
=\begin{pmatrix}a-iXq\\b+iXq\end{pmatrix},\qquad q=a+b.
```

Here the two stacked entries on each side are the two directions at that position. The sum $q$ is conserved across the contact. At the very same plane apply a second contact $Y$ to the two directions emerging in this transfer description. The second change uses exactly the same $q$. The combined contact therefore has reactance $X+Y$, **even when $X$ and $Y$ fail to commute**. The order independence concerns this special contact operation. The two transmission matrices need not commute. Multiplying them would discard the returning waves.

Let a strength $s\in\mathbb R$ vary continuously from the empty connection at zero. Suppose two contacts at the same plane with strengths $s,t$ act like strength $s+t$ for every input. Invertibility near zero follows from continuity. Subdivide any finite $s$ into enough equal pieces in that neighborhood. The finite-reactance composition just proved guarantees invertibility of the result. Thus $X$ is continuous everywhere and satisfies the additive equation, giving $X(s)=sX(1)$. Continuity and the physical choice of addition both matter. For example $X(s)=s^3 I$ is lossless and continuous but violates the specified composition.

One can also ask what is required to recover a whole operator setting $M$. Allow additive Hermitian settings with the same continuity and composition law. Require covariance under internal basis changes and free transmission on the kernel of each setting. The map $M\mapsto X(M)$ is then real linear. For a rank-one projector $P$, $X(P)$ annihilates its orthogonal complement and is Hermitian, so $X(P)=\lambda_P P$. Covariance makes the coefficient common to all rank-one projectors. Spectral decomposition now gives $X(M)=\lambda M$ throughout this internal space. Kernel transparency excludes an otherwise possible $X(M)=\mathrm{Tr}(M)I$. Alternatively, testing a single scalar family requires calibrating its generator $X(1)$ separately.

For $M=\sigma_y/2$ and $\lambda=1$, transmission of spin zero has output $0.8|0\rangle+0.4|1\rangle$. This gives a transmission probability of $0.8$ and a flip probability of $0.2$ conditional on transmission. The remaining probability $0.2$ is reflected. The meter paper's roughly $`98\%`$ **clock completion** is a different observable, computed by evolving its entire generator. In particular a reverse Hamiltonian hop requires $K^\dagger$, whereas transmission from the other side of this mirror-symmetric contact uses $K$ again.

## 3. One realization and a spacing test

At fixed wave number $k>0$ take free waves $ae^{ikz}+be^{-ikz}$ on the left and $ce^{ikz}+de^{-ikz}$ on the right. Impose continuity of the wave at zero and
$$
\psi'(0^+)-\psi'(0^-)=2kX\psi(0).
$$
The imaginary part of $\psi(0)^\dagger X\psi(0)$ vanishes, so the current is continuous. Substituting the two waves gives $a-c=iXq$, exactly the transfer above. A fixed boundary coefficient $G=2kX$ gives $X=G/(2k)$ when the wave number is changed. The construction supplies no frequency-independent gain for free.

Now separate the contacts by a distance $L$. Put $p=e^{ikL}$ and let $U$ be the total left-to-right transmission with the free single pass phase $p$ divided out. With zero incidence from the right, the right-moving wave just after the first contact obeys $y=T_X a+p^2R_X R_Y y$. Therefore
$$
U=T_Y(I-p^2 R_X R_Y)^{-1}T_X,\qquad
U^{-1}=I+i(X+Y)+(p^2-1)XY .
$$
The inverse exists since the two finite contacts have reflection norms below one. The $XY$ term remembers the order. Matching the propagation phase modulo $\pi$ restores the addition law. By flux conservation $`\|U\|\le1`$, and subtracting inverses gives

```math
\|U-T_{X+Y}\|\le 2|\sin(kL)|\,\|X\|\,\|Y\| .
```

| Scalar pair | Transmission probability at zero gap | At a quarter wavelength |
|---|---:|---:|
| $+1/2,+1/2$ | $1/2$ | $4/5$ |
| $+1/2,-1/2$ | $1$ | $4/9$ |

The second case is especially useful. Even exact cancellation at contact can fail at finite separation. Scanning the gap tests the proposed reflection mechanism. An observed amplitude at one setting alone would leave other implementations possible.

## Scope

This derivation assumes two coherent ports, a phase convention fixed by free transmission, a transparent odd channel, and an independently meaningful addition of coincident probe strengths. The magnitude and sign of $\lambda$ remain inputs. It does not supply the idle response $(I+M)^{-1}$, which can even amplify a negative eigenchannel beyond the passive transmission bound. It makes no identification of the contact with a gravitational field.

[Lean](Contact.lean) proves the scalar characterization, the inverse-sum algebra in a ring, composition on an additive group, real linearity along a continuous strength, boundary matching and scalar phase identities. The operator classification and finite-gap norm argument are written proofs. [The checks](results.txt) solve the boundary and internal wave equations directly for 60 pairs including 48 noncommuting cases and 240 finite separations. These are model calculations.
