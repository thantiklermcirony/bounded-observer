# Can a receiver tell that a message changed before it changed?

**Daniel John Murray · The Bounded Observer · R241 · Real-time test of a proposed quantum sector**

[Guide](README.md) · [Scattering calculation](Quantum.md) · [Finite experiment](index.html) · [Numerical checks](prefix.py)

The problem with zero delay has a formulation in terms of real observations. Compare two histories up to a cut through the signal. If the outputs before the cut can depend on what the sender chooses afterwards, the channel has failed a basic timing test.

This gives an alternative to assuming the complex-frequency hypothesis of [Quantum §4](Quantum.md). It has its own cost. We need a well-defined, passive response to controllable signals, and the ability to compare the causal order of input and output against the **same** metric light ray. A recorder that sees only a narrow frequency band need not have these properties. For earlier work on causal transmission and wavefronts see [quant-ph/9802069](https://arxiv.org/abs/quant-ph/9802069).

## 1 · A finite test before any limit

Align time $u$ with the free right-moving light path. Write $F$ for a real linear forward channel, $P$ for restriction to $u\le0$ with zero extension, and $Q(h)$ for a nonnegative loss into a specified alternative channel. Work with squared $L^2$ norms, or a finite table of time samples with fixed positive weights. Require

```math
 \|Fh\|^2+Q(h)\le\|h\|^2,\qquad PF=PFP .
```

The second relation says the future part cannot influence the prefix. For a whole input $h$, put $x=Ph$ and measure the signed correlation

$$
 R(h)=2\langle x,h-Fh\rangle .
$$

Expansion of a square gives

```math
 \boxed{Q(x)+\|x-Fx\|^2\le
 R(h)+2\langle x,PF(I-P)h\rangle .}
```

Causality kills the last term. The result needs no group velocity, no translation symmetry, and no frequency continuation. If the correlation is measured with error at most $\epsilon$, an independent lower bound $q_0$ on $Q(x)$ gives a finite violation test. Whenever $q_0>R_{\rm measured}+\epsilon$, the future-dependent output norm is at least $`(q_0-R_{\rm measured}-\epsilon)/(2\|x\|)`$, assuming the other premises hold. Calibration, unobserved incoming energy and using different time references can each invalidate the inference.

[Lean](Record.lean) checks the scalar inequalities after expansion. The cutoff $x$ can be a mathematical test input. If the channel is defined only on a restricted family with no extension to $x$, this proof does not apply.

## 2 · A receiver with a finite time window

Use the linear ramp $x_L(u)=1+u/L$ on $[-L,0]$, zero elsewhere. Continue it in $h_L$ by the reflected ramp for $`0<u<L`$. A later inverted copy of the triangle can enforce zero area after the trial. The prefix norm squared is $L/3$. Assume translation symmetry and define $\widehat x(k)=\int x(u)e^{iku}du$.

Suppose the alternative channel takes at least a fraction $q$ of the input spectral power across a measured band $`0<k_0<k_1`$ and its negative reflection. This means an integrated spectral lower bound as in §4. Direct integration gives

```math
 \widehat x_L(k)=\frac1{ik}-\frac{1-e^{-ikL}}{L(ik)^2},\qquad
 R(h_L)\ \ge\ Q(x_L)\ \ge\
 \frac q\pi\left(1-\frac{2}{L k_0}\right)_+^2
 \left(\frac1{k_0}-\frac1{k_1}\right).
```

Here $s_+=\max(s,0)$. The observer need only compare the input and output on $[-L,0]$ for the correlation. The loss measurement is a separate calibration. The bound presumes the full channel inequality even though it uses only one band for the loss. Filtering the measured forward wave can itself create a precursor.

**A deliberate negative control.** A two-state unitary mixer at each real frequency has $F(k)=\cos(kd)$, $A(k)=i\sin(kd)$. The forward response averages a delay and an advance. On $[\pi/(4d),3\pi/(4d)]$ at least half the power changes channels. For $L\ge d$ the measured triangle residual is

$$
 R=d^2/L-d^3/(2L^2).
$$

At $L=20d$ this is $0.04875d$ while the finite causal lower bound is above $0.10d$. The violation exposes the advance. This is a constructed response.

**A passing control.** Split into two branches, delay one by $d$, then recombine losslessly. For relative weight $0<\eta<1$ the forward multiplier is $1-\eta+\eta e^{ikd}$ and the exchanged amplitude is $\sqrt{\eta(1-\eta)}(1-e^{ikd})$. Now $R=\eta(d-d^3/(3L^2))$ for $L\ge d$. The spectral exchange costs $(1-\eta)R$. The rest is exactly the squared forward discrepancy.

## 3 · An exact delay identity on the real line

Suppose $F$ has multiplier $F(k)$, $|F(k)|\le1$, $F(-k)=\overline{F(k)}$, with

$$
 F(k)=1+i d k+o(k)
$$

at real zero. Pick any real $b\in H^1(\mathbb R)$ equal to $\exp u$ on $u\le0$. Now use $h_L=b(u/L)$, $x_L=Ph_L$. By Plancherel and rescaling $k$ by $1/L$,

```math
 \|(I-F)h_L-d h_L'\|_2=o(L^{-1/2}).
```

Indeed $(1-F(k)+idk)/k$ is bounded globally and tends to zero at the origin. After rescaling, the integrable weight is $k^2|\widehat b(k)|^2$. Since $`\|x_L\|_2=\sqrt{L/2}`$ and $2\langle x_L,h_L'\rangle=1$, the residual tends to $d$. On the other hand, prefix causality and $\widehat x_L(k)=(1/L+ik)^{-1}$ give

```math
 R(h_L)=2\langle x_L,(I-F)x_L\rangle
 =\frac1\pi\int_{\mathbb R}\frac{1-\mathrm{Re}\,F(k)}{k^2+L^{-2}}\,dk .
```

Monotone convergence proves the **sum rule**

```math
 \boxed{d=\frac2\pi\int_0^\infty\frac{1-\mathrm{Re}\,F(k)}{k^2}\,dk}.
```

In particular, zero forward delay requires $F=1$ almost everywhere and leaves no room for loss. This conclusion requires full real-frequency input and output channels, with the asymptotic expansion only near zero. The complex half-disk argument uses a different set of premises and can restrict attention to a finite energy range.

## 4 · When is this the quantum scattering channel?

Take the autonomous longitudinal model of [Quantum](Quantum.md) with the usual stable one-particle asymptotic modes. Normalize free propagation to identity in the same metric coordinates. Prepare a single incoming left particle of species two with smooth normalized packet $g(p)$ compactly supported at positive momentum magnitude $p$. Superpose an infinitesimal incoming right coherent displacement of species one with real derivative profile $h(u)$. For compact smooth zero-mean profiles the positive-frequency amplitude is proportional to $\widehat h(k)/\sqrt k$ and is normalizable.

Read the change of the outgoing free right current of species one to first order in the displacement. The reference branch ends in just the left target with no right quanta. The annihilation part of the current between this bra and the scattered first-order ket selects precisely one outgoing right quantum and the unchanged left species. The creation part gives the conjugate in the reverse matrix element. Separate conservation of left and right total momentum fixes the elastic momenta. The derivative normalization cancels between input and output. Consequently for $k>0$,

```math
 F(k)=\int |g(p)|^2 f(4kp)\,dp,\quad
 q(k)=\int |g(p)|^2 |A(4kp)|^2\,dp,\qquad
 |F(k)|^2+q(k)\le1 .
```

Here $f=S_{12\to12}$ and $A=S_{12\to21}$. The inequality follows from unitarity and the square of an average being bounded by the average square. Extend $q$ evenly. Then $Q(x)=\int q(k)|\widehat x(k)|^2dk/(2\pi)$ is the energy-weighted exchange contribution with this normalization. This is a response of the unconditioned current. Selecting only a subset of outgoing trials can invalidate it.

**Where causality enters.** Require that the displacement and readout can be realized as limits of local operations preserving separated $u$ supports. An input change with later $u$ on a far incoming sheet and an earlier readout with smaller $u$ on a far outgoing sheet are spacelike separated since their $v$ ordering is opposite. Local commutation then forbids a change in that earlier reading. One precise sufficient hypothesis uses bounded local approximants to the Weyl operators, with the relevant iterated limits of their products and differentiable limiting expectations. The spacelike identity holds before taking those limits. Ordinary existence of an abstract scattering matrix does not guarantee such local control.

Compact smooth zero-mean profiles are dense on either half-line in $L^2$. Approximate by smooth compact functions and spread a compensating integral over a sufficiently long interval on the same side. The norm cost tends to zero. Thus the bounded forward multiplier inherits $PF=PFP$. This extension justifies the cut and the exponential without treating a mathematical step as an implementable quantum pulse.

If $f(s)=1+i\xi s+o(s)$ on the positive real axis then $d=4\xi\langle p\rangle$. Insert the packet average in §3, interchange the nonnegative integrals, and set $s=4kp$. The same positive factor cancels on both sides. We obtain

```math
 \boxed{\xi=\frac2\pi\int_0^\infty\frac{1-\mathrm{Re}\,f(s)}{s^2}\,ds
 \ \ge\ \frac1\pi\int_0^\infty\frac{|A(s)|^2}{s^2}\,ds } .
```

The inequality uses $`2(1-\mathrm{Re}\,f)\ge1-|f|^2\ge|A|^2`$. This factor uses the two signs of the real current's Fourier transform. It makes no identification between negative invariant energy and a crossed scattering reaction.

## 5 · What fails, and what survives

R240's trace response has $A(s)=i g s/8+o(s)$ with $g\ge1/T$ and $\xi=0$ under leading matching. The exchange integral over even a small positive interval contradicts that slope. The model cannot retain **all** the specified properties. The contradiction survives a reduction of the demanded classical capacity.

A fixed-pair split law and a polarization-independent delayed law evade this particular leading contradiction in different ways. Their complete quantum scattering amplitudes have not been established by this test. The bound also does not show that a gravitating station has access to asymptotic channels or sharp, freely chosen local operations. One way to defeat the argument would be to derive a reduced sector with extra massless channels that change the leading response, or a different physical timing reference. These changes would have to be demonstrated in the same experiment.
