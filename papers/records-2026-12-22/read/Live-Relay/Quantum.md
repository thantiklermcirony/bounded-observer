[All studies](../../ORDER.md) · [Original source](../../collection/Live-Relay/Quantum.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the incoming field carry a bit before the detector tries to store it?

[Guide](README.md) · [Gravitational cost](Focus.md) · [Exact profile calculation](../../collection/Live-Relay/quanta.py) · [Output](../../collection/Live-Relay/quanta.txt)

The [classical sign symmetry](Equations.md) gives two solutions with identical metrics and opposite records. This fact does not guarantee that quantum inputs representing the two signs are distinguishable. Here are two necessary tests on preparations. The quantum and gravitational steps are explicitly separated.

## 1. A closed coherent pulse

Quantize the free, incident, transverse zero mode in its affine null coordinate $u$ on a full line. This uses the incoming vacuum and canonical normalization of [Equations](Equations.md). The two-copy polarization is a normalized collective mode. Assume the other inputs and references are independent of the encoded sign. The two inputs are coherent states of that mode with opposite real mean derivative $\pm c(u)$ supported on $[0,L]$. Use a closed pulse $\int c=0$. The incident energy above vacuum in this mode is $`I=\int c^2\,du`$. The open reference pulses in the classical simulation cannot simply be assumed to be full-line coherent states. Their nonzero integral would cause an infrared divergence. One can include compensating tails later, identical under both hypotheses, with energy counted separately.

With $[a_\omega,a^\dagger_{\omega'}]=\delta(\omega-\omega')$, take the positive frequency term of $X$ to be $`\int_0^\infty\sqrt{\hbar/(4\pi\omega)}\,a_\omega e^{-i\omega u}\,d\omega`$ and add its adjoint. For $\tilde c=\int c(u)e^{i\omega u}du$ this gives occupation density $|\tilde c|^2/(\pi\hbar\omega)$, consistent with energy $I$ by Parseval. If $C(u)=\int_{-\infty}^u c(s)ds$, then $C$ vanishes outside the segment. Cauchy–Schwarz in Fourier space and the Dirichlet Poincaré inequality give

```math
 N=\frac1{\pi\hbar}\int_0^\infty \omega|\widetilde C|^2d\omega
 \le\frac{\|C\|_2\|c\|_2}{\hbar}\le\frac{LI}{\pi\hbar}.
```

The two coherent states have squared overlap $\exp(-4N)$ by expanding in the number basis of the occupied wave packet. By [binary quantum discrimination](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=5), their optimal equal-prior success is $(1+\sqrt{1-e^{-4N}})/2$. No common subsequent quantum channel, detector or feedback can improve it. For desired success $p>1/2$ a necessary condition is

```math
 \frac{LI}{\hbar}\ge-\frac\pi4\log\!\left[1-(2p-1)^2\right].
```

For the actual closed pulse in [Four](Four.md) at unit amplitude and duration, $I=1024/3003$ and
$$
 \pi\hbar N=\frac{3365888}{1576575}
       -\frac{1458176}{525525}\log 2 .
$$
One way to reproduce this uses the log kernel $`-\iint c(u)c(v)\log|u-v|\,du\,dv`$. Insert an exponential regulator in the frequency integral, subtract a constant using $\int c=0$, and integrate the cosine kernel to obtain $-\frac12\log[(u-v)^2+\epsilon^2]$ up to a constant. Its limit is integrable. [quanta.py](../../collection/Live-Relay/quanta.py) integrates the piecewise polynomial autocorrelation against this logarithm by rational arithmetic and checks it by a separate quadrature.

The profile has $`N=0.197579642\,LI/\hbar`$. Thus 90% success needs $LI/\hbar\ge1.29271$ approximately for this profile, even allowing the optimal global measurement. The shape-independent bound for closed coherent pulses is 0.80240. These requirements apply to the **bit**, without certification of any curvature error bar. They cannot be converted to SI energy without a physical normalization and transverse area.

## 2. More general inputs with limited time access

Here is a separate bound that makes no coherent-state assumption. It illustrates why a positive energy generator and localized access matter. Energy-duration limits have a long history, including [Margolus and Levitin](https://arxiv.org/abs/quant-ph/9710043) and [Bousso's communication bound](https://arxiv.org/abs/1611.05821). This argument bounds a two-state decision in a specified access model.

Let translations of the incident algebra be implemented by a positive generator $P$, with $\langle P\rangle=I_i$ on input $i=0,1$. Assume the final decision pulls back to a measurement on the input interval of length $L$ and common auxiliary systems. When that input interval is translated back by $L$, its joint restriction with those auxiliaries must agree between hypotheses. This explicitly rules out early side information. It is insufficient to check the same mean field alone. Purify each full input, translating only the incident system. By the spectral theorem,
$$
 |1-\langle e^{-iPL/\hbar}\rangle_i|\le LI_i/\hbar .
$$
Thus each decision probability differs from its translated version by at most $\sqrt{2LI_i/\hbar}$ using the pure-state trace distance. The translated probabilities agree, so the achievable discrimination advantage $2p-1$ is bounded by their two deviations added together. With $\bar I=(I_0+I_1)/2$,
$$
 \bar I L/\hbar\ge(2p-1)^2/8 .
$$
Neither infinite listening outside the input interval nor unpriced earlier memories satisfy these hypotheses. This inequality uses the positive total generator, without any pointwise quantum energy condition.

## 3. Conditional link to focusing

Restore $8\pi G_{\rm N}$ in the null constraint, keeping the unit coordinate torus. If the classical coherent excess stress sources the mean metric with the specified vacuum and other loads subtracted, [Focus](Focus.md) gives

```math
 D_u=4\pi G_{\rm N}\int c^2/r\,du\ \ge\
     4\pi G_{\rm N}I/r_+
```

for the contribution of the encoded mode. In particular a closed coherent sign pulse with fixed advantage needs a slope loss at least proportional to $G_{\rm N}\hbar/(Lr_+)$. The same inequality for arbitrary quantum states would additionally need a relation between the translation generator and a suitable nonnegative excess flux. This is not automatic for renormalized quantum stress.

The classical computation includes gravitational response throughout the collision. The quantum test prices an incident preparation and uses common-channel data processing. A theory of the quantum state of the metric during that collision is still missing. No simultaneous exact quantum-gravitational dynamics is claimed. A detector that listens to distinguishable gravitational side information before the chosen interval would be a different experiment.
