# How much can clock calibration change the answer?

## Exact theorem for a fixed factorization

Use the [stationary shell](README.md) with two distinct, equally likely signal labels $k_0,k_1$. The two clock-body states have the same body amplitudes $c_j$, distinct body loads $a_j$ and positive integer momenta $p_{sj}=\sqrt{E-k_s-a_j}$. Define $w_j=|c_j|^2$, $`w_*=\max_j w_j`$. The signal register itself is inaccessible.

First measure the clock by a normalized POVM on a circle covariant under $p^2$, using a **single fixed calibration** for both labels. Observe the time outcome $t$ and then allow an arbitrary body decision depending on $t$. Do not keep the post-measurement clock or any additional clock-instrument outputs. For a given clock calibration optimize the body decision. Over all such clock calibrations the possible optimum success rates are exactly

```math
\boxed{\left[\tfrac12,\ \frac{1+\sqrt{1-d^2}}{2}\right]},\qquad
d=\max(0,2w_*-1).
```

No postselection is required. The two endpoints hold at every reading. The claim excludes procedures that also reveal clock momentum or arbitrary joint measurements on the clock and body. For example, a joint measurement of $p^2+A$ distinguishes $k_s$ perfectly. The [separate readout audit](../Readout/README.md) treats other detector restrictions.

## Proof

**Bound for any covariant clock.** In the finite occupied clock basis, covariance implies an effect density proportional to the unitary translates of a positive seed with diagonal one. To see this, multiply each matrix-element measure by the opposite of its translation phase. The result is invariant, hence proportional to Haar measure. Normalization fixes the diagonal, and positivity fixes the seed to be positive semidefinite. Its Gram vectors $v_p$ can be chosen so that a purification of the conditional body state is

```math
|\chi_s(t)\rangle=\sum_j c_j e^{ip_{sj}^2t}|j\rangle|v_{p_{sj}}\rangle,\qquad \|v_p\|=1.
```

Indeed a clock matrix element between $p_{sl}$ and $p_{sj}$ supplies the factor $\langle v_{p_{sl}}|v_{p_{sj}}\rangle e^{i(p_{sj}^2-p_{sl}^2)t}$. Each clock marginal is uniform and both labels retain equal prior weight.

A unitary on one purification's auxiliary system can align the two vectors for an index of largest weight. The corresponding overlap term has magnitude $`w_*`$. The other terms total at most $`1-w_*`$ in magnitude. Hence these purifications have overlap at least $d$ in magnitude. Even with access to both the body and the auxiliary register the optimal equal-prior decision for the two pure states has success at most $(1+\sqrt{1-d^2})/2$, from diagonalizing the two-projector difference. Any body-only test is available on that larger space.

**Reachability.** Take the rank-one clock bra with entries
$$b_p(t)=\exp[i(p^2t+\delta_p)].$$
The effects $`b(t)^\dagger b(t)\,dt/(2\pi)`$ sum to identity by orthogonality of distinct integer squared frequencies. The two conditional body vectors have overlap magnitude
$$
\left|\sum_j w_j e^{i(\delta_{p_{1j}}-\delta_{p_{0j}})}\right|.
$$
The common time factor drops out. Any desired list of relative phases is possible. Draw an edge $p_{0j}^2\to p_{1j}^2$ for each $j$. Every edge has the same nonzero signed length $k_0-k_1$ on the real line. Each vertex has at most one incoming and one outgoing edge because the $a_j$ are distinct. The finite graph therefore consists of paths. Choose a starting phase for each path, then add the desired differences in sequence. This constructs one instrument without knowing the actual label.

The attainable resultant lengths for vectors of lengths $w_j$ are $[d,1]$. One proof starts with one vector. Adding length $b$ to a connected interval $[l,u]$ of attainable lengths gives all lengths from $\max(0,l-b,b-u)$ to $u+b$ by varying the original length and the included angle. Induction gives the stated interval. The pure-state decision formula proves the theorem.

**Where the physical choice enters.** This is a calibrated change in clock effects while the prepared state is fixed. Rephasing coordinates in both state and effects would leave all results unchanged. The underlying freedom in covariant clock states is explicit in [Chataignier and colleagues, equation 37](https://arxiv.org/pdf/2409.06479#page=13). The path construction quantifies what that freedom can do in this binary inference problem.

## Two levels and a calibration budget

With two equally occupied levels, choose $\delta_p=\gamma p^4$. The two relative phases differ by $2\gamma(k_1-k_0)(a_1-a_0)$ up to the sign convention for differences. Taking

```math
|\gamma|=\frac{\pi}{2|k_1-k_0|\,|a_1-a_0|}
```

gives perfect separation at all times. This is a programmed momentum-dependent phase correction. It is not obtained from the free Hamiltonian by simply waiting.

By contrast an affine phase $\delta_p=b+c p^2$ leaves the success at chance. If a rank-one seed has wrapped phase errors of magnitude at most $\epsilon\le\pi/4$ from such an affine phase, the overlap is at least $\cos(2\epsilon)$ by projection on the mean direction of the permitted arc. Thus success is at most $(1+\sin(2\epsilon))/2$. Allowing unknown detector phases while assigning meaning to a phase difference can therefore give a spurious inference.

## Small example with overlapping clock support

Take $E=49$, $k_0=0$, $k_1=24$, $a_0=0$, $a_1=24$, and equal real amplitudes. The clock rows are $(7,5)$ and $(5,1)$. Load 24 is available as $4^2+2^2+2^2$ in independent relative rotor pairs.

| Measurement | Equal-prior success |
|---|---:|
| Clock momentum alone | $3/4$ |
| Canonical angle $e^{ip\phi}$, body test conditional on $\phi=\pi/2$ | $1$ |
| Canonical angle averaged uniformly with outcome-dependent optimal body test | $1/2+1/\pi$ |
| Canonical quadratic time $e^{ip^2t}$, body test at any $t$ | $1/2$ |
| Quadratic time with $\delta_7=\delta_1=\epsilon,\ \delta_5=-\epsilon$ | $(1+\sin(2\epsilon))/2$ |

The angle overlap is $|\cos\phi|$. The fixed-angle row describes a conditional density. A point on a continuum has zero probability. A normalized eight-angle discretization includes the exact angle because all three momenta differ modulo eight.

An explicit three-outcome **projective** clock measurement uses the orthonormal bras
$$
3^{-1/2}(e^{iu},1,-e^{-iu}),\qquad u=0,2\pi/3,4\pi/3
$$
in order $7,5,1$. This is the discrete quadratic clock orbit since $(p^2-25)/24=(1,0,-1)$, with the last entry rephased. Each outcome has probability $1/3$ under both labels and gives orthogonal body states proportional to $(e^{iu},1)$ and $(1,-e^{-iu})$. The clock setting and the decision rule still have to be physically implemented.

For comparison, the positive crossing-rate model in [the audit](README.md) gives mean speeds proportional to 6 and 3, changing the pooled event prior to $2/3$ for the first label. This differs from the normalized phase protocols. The [standard-library script](check.py) checks the examples, including six distinct levels with overlapping clock supports. [Results](results.txt) use Python 3.12.
