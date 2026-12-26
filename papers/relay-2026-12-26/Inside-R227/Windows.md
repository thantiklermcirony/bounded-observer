# Read once, after writing

**Daniel John Murray · The Bounded Observer · R227 · Analytical and numerical draft**

[Guide](README.md) · [Main theorem](Pointers.md) · [Finite reconstruction](windows.py) · [Comparison](index.html)

Phase rates at an event are not sitting in a register at the end of the experiment. Here is a way of retaining their averages with a finite number of pointer tags. The trade-off is severe. Reducing the size of a time window shrinks the signal written into it while the geometric reconstruction takes derivatives of the inferred rates.

## 1 · Switch with a wave, keep the source unchanged

Retain the counter $(t,p)$ and comoving labels from [Pointers §4](Pointers.md). For each non-reference component $i$ use a finite bank of initially equatorial two-level pointers with conserved excited populations $q_{ij}=1/2$. Use energy per particle
$$
 e=m+b n^{1/3}+\lambda\left[
      \Phi_0^2(p^2+1/4)+
      \sum_{i=1}^{13}\Phi_i^2\sum_j B_j(t) q_{ij}\right].
$$
Each weight is a nonnegative function of the counter, with $\sum_j B_j=1$. Use a spare pointer for the complement of the measured windows. The projectors commute with each other throughout. For the classical counter,

```math
 U(p)=-\lambda\sum_i\Phi_i^2\sum_j B'_j(t)q_{ij}=0.
```

Thus $p=1/2$ persists, $U(t)=\lambda\Phi_0^2$, and the total energy and its derivatives with respect to density and fields agree **exactly** with the ungated solution. This includes the reference channel. The source is unaffected by the number of windows in this ideal Hamiltonian. This uses the mean-field treatment of quantum populations. Branch-dependent quantum recoil of the classical counter is outside this description.

Take $B_j(t)=B((t-jh)/h)$ on the selected interior indices, where
$$
 B(u)=\tfrac12(1+\cos\pi u)\quad (|u|\le1),\qquad B(u)=0\quad(|u|>1).
$$
The full integer translates form a partition of unity and $B$ is even, nonnegative, continuously differentiable and integrates to one. The spare weight for a finite subset is therefore nonnegative. The primary spacetime solution remains analytic for the initial data of Pointers. The windows require only ordinary integration on it. Use only windows fully traversed since preparation.

The phase in a finished tag on material line $\mathbf y$ is

```math
 \theta_{ij}(\mathbf y)=h\int_{-1}^1 B(u)\,r_i(jh+hu,\mathbf y)^2\,du .
```

It stops changing exactly when the counter has passed $(j+1)h$. Future changes of the fields cannot reverse the counter because its velocity is a nonnegative square. Labels need not share a synchronized final proper time. A later cut through the fluid after all selected windows have closed suffices, as long as the material remains identifiable and isolated. On a compact smaller patch where $\Phi_0$ stays nonzero there is a common positive interval of completed counter values. This interval can be small. The result makes no promise of long-term stability of the fluid.

The spare pointer need not be read. A bank for $K$ time windows uses $13(K+1)$ two-level tags per element plus the reference counter. It is an idealization to vary the number of exactly degenerate inactive tags at fixed rest energy. Any one finite design can include a rest contribution in $m$, but the required fabrication, entropy and noise costs across a sequence of larger devices are not determined by this model. One can use the counter on a bounded canonical chart for the finite operating interval. The calculation does not assign a finite number of distinguishable states to a classical real coordinate.

## 2 · What is recorded physically

Use a basis transported with the material. An isolated tag with phase $\theta$ has $-\langle\sigma_y\rangle=\sin\theta$. Impose $0\le\theta\le\pi/4$ by restricting window size for a bounded signal or calibrate an unwrapping procedure separately. A single inspection of one two-level state does not give an exact phase. To discuss statistical readout, assume independent samples of each tagged preparation with the same phase to the required resolution. Counts from different material lines require bounds on variation across the sample. The estimates below are conditional on that access.

For a total of $K_{\rm read}$ reported entries, measure the binary observable on $N$ independent copies per entry. The elementary exponential bound for a mean of independent values in $[-1,1]$ gives simultaneous error at most
$$
 \sqrt{2\log(2K_{\rm read}/\delta)/N}
$$
except with probability $\delta$. For example the centred moment generating function is at most $\exp(t^2/2)$ by integrating the variance of the exponentially tilted binary variable twice. Optimize the exponential moment and sum both tails over the entries. Clip to $[0,1/\sqrt2]$ before taking arcsine. This makes the phase error at most $\sqrt2$ times the displayed bound. Independent outcomes within each entry suffice for this bound. The final inspection can be destructive. No previous tag has to be read during the write.

## 3 · Recovering a local metric with finite resolution

Assume compact interior margins, strictly positive ratios bounded away from zero, bounded derivatives through at least order six, a fixed well-conditioned nonvanishing minor in the thirteen-row solve and a uniform nondegeneracy margin for the inferred metric. Use a uniform mesh of comparable step $h$ in the material labels and counter coordinate. Here $h$ denotes a numerical step, not the conformal metric. Let the absolute phase error be bounded by $\epsilon$.

* Estimate $r_i$ by $\sqrt{\hat\theta_{ij}/h}$. An even normalized window gives a smooth averaged squared ratio with bias $O(h^2)$ also after taking up to three derivatives. This follows from Taylor's theorem applied to those derivatives. The square root is smooth within the stated margins. The bounded, potentially rough, additional error is $O(\epsilon/h)$ for sufficiently small $\epsilon/h$.
* Use second-order centred differences to form the first and second derivatives, and the null line normalized by fixing one coefficient. Its smooth bias is $O(h^2)$ and its additional error is $O(\epsilon/h^3)$. One more centred difference of the solved principal tensor is needed in (2) of Pointers. The smooth $O(h^2)$ error retains this order after the extra derivative since the consistency estimate also holds for derivatives of the underlying smooth stencil, with a common normalization. The rough error can grow to $O(\epsilon/h^4)$.
* The inverse matrices remain bounded for sufficiently small perturbations by the assumed margins and continuity of matrix inversion. Hence the logarithmic gradient error is $O(h^2+\epsilon/h^4)$. Integration over paths of bounded length using second-order quadrature, followed by the algebraic conversion to the metric, gives the same order in a fixed overall unit.

Balancing these contributions gives $h$ proportional to $\epsilon^{1/6}$ and error of order $\epsilon^{1/3}$. This is an upper estimate for this particular procedure, with constants depending on the solution. It is not a minimax lower bound. The independent binary readout estimate would require order $h^{-12}\log(2K_{\rm read}/\delta)$ samples per entry to support that balance. A local mechanism can be mathematically identifiable and still be prohibitively expensive to read.

## 4 · An independent replay

To test the inversion against a known answer use a prescribed conformal wave example, separate from the self-gravitating initial data. Set $a=e^\eta$, $g=a^2(d\eta^2-d\mathbf x^2)$, comoving trajectories, $\Phi_0=1/a$ and $\lambda=1$. Use $t=1-e^{-\eta}+0.15x$ as the counter with a tilted starting slice. It obeys $U(t)=\Phi_0^2$. Take the other fields to be $\Phi_i=r_i/a$ where each $r_i$ is one plus $0.34$ times one of
$$
 \eta,x,y,z,\qquad
 \eta^2+x^2,\ \eta^2+y^2,\ \eta^2+z^2,\qquad
 \eta x,\eta y,\eta z,xy,xz,yz .
$$
Each polynomial solves the flat wave equation. Conformal covariance gives the common potential $-R_g/6$. These are independent gradients and trace-free quadratic jets. This example does not solve (4) of Pointers with the chosen material source. It tests the reconstruction from stored data, including an off-diagonal coordinate metric.

On $x=y=z=0$ the exact ratio of $\sqrt{g_{tt}}$ at counter values $1/2$ and $1/4$ is $9/4$. [The script](windows.py) integrates the window functions numerically and solves (1)–(3) using only the synthetic phase samples and material coordinates. It holds the true metric aside for error evaluation.

| Counter step | Reconstructed ratio with exact phase inputs up to quadrature | Largest gradient error | Gradient error with bounded phase perturbation $10^{-10}$ |
| ---: | ---: | ---: | ---: |
| 1/16 | 2.2861570 | 0.0510906 | 0.0510545 |
| 1/32 | 2.2588354 | 0.0120084 | 0.0126185 |
| 1/64 | 2.2521960 | 0.0029594 | 0.0271703 |
| 1/128 | 2.2505482 | 0.0007373 | 0.4844654 |

The deterministic perturbation oscillates between samples. At the finest spacing the inferred endpoint ratio can still look good because errors cancel in the integral. The local gradient has deteriorated dramatically. Checking only the final ratio would conceal the failure.
