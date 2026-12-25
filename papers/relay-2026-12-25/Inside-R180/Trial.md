# Two clocks that weigh the same at rest

**Daniel John Murray · Bounded Observer · R180 · Finite discrimination test**

[Guide](README.md) · [Law](Limit.md) · [Response and error estimates](Readout.md) · [Exact checks](trial.py) · [Transcript](trial.txt)

One hidden oscillator can react slowly and another very quickly. Give the faster one a weaker coupling so that their effects on a stationary clock agree exactly. Even unlimited static inverse-inertia measurements cannot tell them apart. A finite comparison between two copies of the clock's visible register can.

This is a proposed test of two explicitly specified Hamiltonians. All numbers below are calculated. No apparatus was run. A failure under the stated idealizations would challenge these dynamics or the assumed preparations.

## Same calibration at every load

Use the Hamiltonian of [Limit §1](Limit.md) with $\hbar=1$. There is one oscillator, initially in the free vacuum. Compare $k=1$ with $k\ge1000$, in each case setting $b=1/k$. At every positive bare inertia $M$ both models give exactly

$$
 F(M)=\mathbb E\frac{1}{M+Z^2/2}
$$

for a standard normal $Z$. Now set $M=1$, write $F=F(1)$ and $A=(1+Z^2/2)^{-1}$. Integration by parts gives
$\mathbb E[(Z^2-1)A]=2-3F=\mathbb E[Z A']=-2(F-\mathbb E A^2)$.
Thus the static variance is $V=1-F/2-F^2$.

The interval $`0.757<F<0.758`$ can be certified using only rational operations. On normalized even Hermite levels $0,2,\dots,2L$, the multiplication operator $X=1+Z^2/2$ has diagonal $d_j=1+(4j+1)/2$ and squared couplings $g_j=(2j+1)(2j+2)/4$ to the next level. With $z_{L+1}=0$ compute $z_j=1/(d_j-g_j z_{j+1})$ downward. For the compressed solution $u$ to $Xu=\Omega$ the vacuum component is $z_0$ and the residual $r=\Omega-Xu$ lies only at level $2L+2$. Back substitution gives $`\|r\|^2=\prod_{j=0}^L g_j z_j^2`$. Since $r$ is orthogonal to $u$ and $X\ge1$,

```math
 0\le F-z_0=\langle r,X^{-1}r\rangle\le\|r\|^2 .
```

At $L=64$ the width is below $2\times10^{-12}$. In particular $V>0.046$. For every fixed $k$, the normalized weak response in [Readout (1)](Readout.md) tends to $V$ as $t\downarrow0$. All nonzero lines are at least $2k$, so $R(t)\le V/(kt)^2$ for $t>0$. Taking $k$ to infinity first loses the whole variance. The two orders of limits differ by $V$.

## A finite decision using the registers alone

Prepare the equal-path register of Readout. Give one arm momentum $p=1/2$ for $t=1$ then undo the impulse. Prepare two independent copies identically, including the relative phase. Discard the clock and hidden systems, and test the registers for antisymmetry. With central momentum zero the one-register density matrix $\rho$ has equal diagonal entries and off-diagonal element $C/2$ up to conjugation. The swap expectation on two copies is $`\mathrm{tr}\,\rho^2`$, so the antisymmetric event has probability

```math
 P=\frac{1-\mathrm{tr}\,\rho^2}{2}=\frac{1-|C|^2}{4}.
```

**Slow.** The normalized second Hermite polynomial is $(Z^2-1)/\sqrt2$. Keeping this one line gives
$\sqrt{R(1)}\ge(3F-2)\sin(1)/\sqrt2>0.159$ using $\sin(1)\ge5/6$. The finite impulse error from Readout (2) is at most $5/64$. Therefore $\sqrt P>(0.159-5/64)/16$.

**Fast.** Let $\psi(t)$ be the kicked hidden state. The Hamiltonian $H_0+D_p$ preserves even parity and $`\|(H_0+D_p)\psi(t)\|\le p^2/2`$ by energy-norm conservation from the vacuum. Since $`\|D_p\|\le p^2/2`$, we have $`\|H_0\psi(t)\|\le p^2`$. The even-sector gap is $2k$. Hence $\sqrt{1-|C|^2}\le p^2/(2k)$ at any time and $\sqrt P\le1/16000$.

**Normalizable packets.** Use identical pure initial packets supported in $|u|\le\sigma=10^{-6}$ in momentum. In the two arms compare $D_u,D_{u+p}$ with $D_0,D_p$. The bound on the maximizing velocity gives a uniform multiplier difference at most $(p+\sigma)\sigma$ on either arm. After undoing the kick the central comparison leaves the original packet as a common factor. Integrating the generator difference for one unit of time gives a state norm error at most $(p+\sigma)\sigma$ per copy. Projecting the joint state onto the antisymmetric register space cannot increase the error, so the change in $\sqrt P$ is less than $2\times10^{-6}$ for the pair. In particular

$$
 \sqrt{P_{\rm slow}}>0.0049,\qquad \sqrt{P_{\rm fast}}\le0.000065.
$$

**Decision.** With 220,000 independent fresh pairs, report slow if any antisymmetric event occurs. The probability of missing slow is bounded by $\exp[-220000(0.0049)^2]<0.006$. The probability of falsely reporting slow under fast is at most $220000(0.000065)^2<0.001$ by the union bound. The count is sufficient, with no claim of optimality.

## What would have to be built?

The comparison needs a calibrated momentum-dependent kinetic coupling, independent vacuum resets, a coherent impulse and its reversal, matched register phases, narrow packets and a joint register measurement. In particular, an uncontrolled background probability per pair comparable with the fast bound could dominate the second error budget. A finite test of these two alternatives does not distinguish a truly infinite frequency from all sufficiently fast finite ones. The separate [contact paper](Contact.md) tests a different pair of spectra at a fixed load.
