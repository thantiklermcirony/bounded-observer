# What it costs to watch a single site

**Daniel John Murray · Bounded Observer R423 · 30 December 2026 · Written result for review**

[Guide](README.md) · [Matching construction](Port.md) · [A larger memory](Spin.md) · [Calculation](budget.py) · [Output](budget.txt)

Suppose the visitor asks whether the excitation has left its launch site. The unknown setting changes only the energy at that site. The more reliably the device must stay put throughout an interval when the signal is off, the harder it is to leave for a whole range of on settings.

## 1. The contract

Let $P=|s\rangle\langle s|$ project onto one launch vector, $Q=I-P$. No limit is imposed on the finite dimension. In units where the signal slope is one take

```math
 H_d=\begin{pmatrix}d&b^\dagger\\ b&A\end{pmatrix},
 \qquad g=\|b\|,\qquad A=A^\dagger .
```

A fixed extra site energy is absorbed by subtracting a scalar from the whole generator. The initial state is $|s\rangle$, the yes effect is $Q$, and the visitor makes one binary inspection. Put $S_d(t)=|\langle s|e^{-itH_d}|s\rangle|^2$. During $[3T/4,T]$ require

* $S_d(t)\ge1-\epsilon$ whenever $|d|\le\delta$,
* $S_d(t)\le\epsilon$ whenever $|d-1|\le\delta$.

Fix $0<\delta\le1/8$ and $0<\epsilon<1/2$. Assume $`\|H_0\|\le J`$ after scalar centering, on the subspace occupied from the launch. A budget uniform in $d$ on both bands suffices too.

**Result.** For fixed positive band width and a fixed norm budget accommodating the construction in [Port](Port.md), the minimum duration has order

$$
 T=\Theta\left(\frac{\log(1/\epsilon)}{\epsilon}\right)
 \quad\text{as }\epsilon\downarrow0 .
$$

This conclusion is for this preparation and this survival readout. Rank one alone, a single signal qubit, and a signal supported on one lattice site are different restrictions. [Spin](Spin.md) illustrates the distinction.

## 2. A log integral for every finite bath

In the entire upper half-plane use the analytic amplitude

$$
 F_t(z)=e^{itz}\langle s|e^{-itH_z}|s\rangle
       =\langle s|e^{-it(H_0-zQ)}|s\rangle .
$$

At $\Im z=y>0$, the shifted evolution loses norm at rate $`2y\|Q\psi\|^2`$ for the squared norm, and $|F_t|\le1$. For real $x$ its squared modulus is $S_x(t)$. At $z=iy$, the bath vector is

```math
 v(t)=-i\int_0^t e^{-(y+iA)(t-u)} b F_u(iy)\,du .
```

Thus $`\|v(t)\|\le g/y`$ and $|\partial_t F_t(iy)|\le g^2/y$ since the diagonal at the site is zero in the shifted frame. We have $|F_t(iy)|\ge1-g^2t/y$.

For $y>g^2t$, apply Jensen's inequality for analytic functions on the disk to $F_t(iy(1+w)/(1-w))$ centered at $w=0$. On circles of increasing radius the mean of $-\log|F|$ is at most its value at zero. These quantities are nonnegative. Fatou's lemma and the boundary substitution $x=-y\cot(\theta/2)$ give

```math
 \int_{\mathbb R}\frac{y}{\pi(x^2+y^2)}
             [-\log|F_t(x)|]\,dx
 \le -\log |F_t(iy)| .
```

Possible real zeros are allowed. Multiply by $\pi y$ and increase $y$ to infinity. Monotone convergence on the left and $-y\log(1-g^2t/y)\to g^2t$ on the right give

```math
 \boxed{\int_{\mathbb R}-\log S_x(t)\,dx\ \le\ 2\pi g^2t .}
```

In particular the pass band at a single time requires

$$
 \delta\log(1/\epsilon)\le \pi g^2 t .
$$

No finite-band approximation to the bath or lower bound on its level gaps entered the log integral. Physically it puts a budget on the product of the width of the signal range and the depth of the suppression in the original state.

Energy versus selectivity through logarithmic integrals is a familiar theme of inverse scattering. See [Epstein on minimum-energy pulse synthesis](https://pubmed.ncbi.nlm.nih.gov/15040975/). The argument here is for the stated matrix model and is given explicitly. No general novelty claim is made.

## 3. Stable absence restricts coupling

Only $d=0$ is needed here. If the excitation stays at the site to error $\epsilon$ throughout a window of length $w$, then for every $0\le h\le w$,

$$
 1-S_0(h)\le 4\epsilon .
$$

Indeed compare two times $t,t+h$ in the window. Project $U(-t)U(t+h)|s\rangle$ onto $Q$ and split the intermediate state by $P+Q$. The two norm contributions are bounded by $\sqrt{1-S_0(t)}$ and $\sqrt{1-S_0(t+h)}$. This is a statement about separate possible inspections, with no sequence of measurements imposed on the launch.

Take two independent energy draws $E,E'$ from the launch spectral measure of $H_0$. Their difference has second moment $2g^2$, by applying the centered operator to the launch vector. For $`0<h\le\pi/(2J)`$, one has $|(E-E')h|\le\pi$, so

$$
 1-S_0(h)=\mathbb E[1-\cos((E-E')h)]
           \ge \frac{4g^2h^2}{\pi^2}.
$$

This uses the chord bound for sine on $[0,\pi/2]$. Hence $g^2\le\pi^2\epsilon/h^2$ for $h=\min(w,\pi/(2J))$. The argument works for any inspection interval of positive length. It also works from just the two off-state times separated by that $h$.

## 4. Put the two observations together

For a fractional window, $w=T/4$. Since $g^2$ is the launch variance at zero, $g\le J$. The pass-band condition alone forces $T$ to diverge for fixed $\delta,J$. Eventually $T/4\ge\pi/(2J)$, whence $g^2\le4J^2\epsilon$ and

$$
 \boxed{T\ge\frac{\delta}{4\pi J^2}
                 \frac{\log(1/\epsilon)}{\epsilon}.}
$$

With any fixed nonzero read duration the same order follows for a window ending at $T$ by retaining $h$ in the bound, provided $T$ can grow. A successful design at a single exact instant can evade the off-state step. An exactly specified on value ($\delta=0$) evades the integral step. If the unknown energy is $\lambda d$ for a **fixed** $\lambda>0$, replace $\delta$ in the integral lower bound by $\lambda\delta$. Freely shrinking the physical calibration with the target accuracy changes this problem.

The matching [chain](Port.md) sets $g$ of order $\sqrt\epsilon$ and lets a suitable band absorb the on-state excitation. It places the visitor at the port. An event measured only at a distant site need not imply the off-state survival requirement. However the same lower bound holds if reliable local retention when off is itself required and the remote on event annihilates $|s\rangle$. That event has probability at most $1-S_d(t)$.

## 5. Why this matters to a bounded observer

There are two ways of stating the task. Require a particular excitation to be missing, or require some record to say that a particular setting was present. Different devices can answer the second question without satisfying the first. The rest of this study examines the physical memory and propagation cost of that freedom.

The proof above is analytic. [The numerical controls](budget.txt) check the log integral on finite intervals and the short-time inequality. The infinite-line and uniform-in-time conclusions do not rest on the grid.
