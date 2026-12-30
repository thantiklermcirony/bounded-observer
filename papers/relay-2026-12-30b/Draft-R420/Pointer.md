# A pointer that can measure the rate of its own stop

**Daniel John Murray · Bounded Observer R420 · 30 December 2026 · Written derivation and proposed test**

[Guide](README.md) · [Three copies](Triangle.md) · [Calculation](pointer.py) · [Output](pointer.txt) · [Scalar proofs](Pointer.lean)

An experimenter starts a machine and reads one small pointer after a random interruption. Nobody records the waiting times. Can the observers recover how fast the interruptions occurred, as well as what was moving inside?

**Yes in a specified finite model.** An exponential stopping rate cancels out of a ratio of pointer readings except as a single factor. The ratio measures that rate in units of the pointer coupling. No lower bound on the unknown system's level gaps is needed for the exact identity. The stop must be independent of the system. A timing distribution of arbitrary shape is a different problem.

## 1. Encode an oriented difference using one static generator

Use three identical product preparations as in [the triangle experiment](Triangle.md), with free generators $H_1,H_2,H_3$ acting on the three factors. Couple them to a two-level pointer initialized in the $+1$ eigenstate of Pauli $Z$. For known drive $l>0$, detuning $u$ and real coefficients $x,y>0$, take
$$
 \mathcal H=h(H_1+H_2+H_3)\otimes I
 +\tfrac12\big(xH_1+yH_2-(x+y)H_3-uI\big)\otimes Z
 +\tfrac l2 I\otimes X .
$$
Here $h$ is a common baseline. Taking $h>(x+y)/2$ makes all three conditional coefficients of $H$ positive in both pointer branches. Neither branch needs reverse free evolution. The interaction commutes with the sum of equal bare system energies. It uses controlled rates of the unknown generator, an important physical assumption. It does not require a projector matched to the preparation.

Tracing out the copies leaves a classical mixture of pointer evolutions with
$$
 D=x E_1+y E_2-(x+y)E_3,\qquad
 d=D-u,\qquad K_d=(d Z+l X)/2,\qquad \Omega=\sqrt{d^2+l^2}.
$$
The $E_i$ are independent draws from the visible energy distribution. This follows from the joint spectral decomposition of the three commuting $H_i$. Coherences between different energy tuples disappear upon the partial trace. The common baseline is invisible, and shifting the energy origin changes no pointer statistic.

Exponentiating the two-by-two matrix gives the conditional Bloch components at time $t$,
$$
 X_t=\frac{ld}{\Omega^2}(1-\cos\Omega t),\quad
 Y_t=-\frac{l}{\Omega}\sin\Omega t,\quad
 1-Z_t=\frac{l^2}{\Omega^2}(1-\cos\Omega t).
$$

## 2. Self-calibration with finite random waits

End each trial with an independent exponential stop at unknown rate $r>0$ common to the pointer readings at a given setting. Use identically distributed fresh trials for the three Pauli tests or a fixed informationally complete measurement. Denote the three mean values by $`X_*,Y_*,Z_*`$. Put
$$
 w^2=r^2+l^2,\qquad A=\mathbb E\frac1{w^2+d^2},\quad J=\mathbb E\frac d{w^2+d^2}.
$$
Using the exponential averages of the sine and cosine gives

```math
 X_*=lJ,\qquad Y_*=-lrA,\qquad 1-Z_*=l^2 A .
```

As $A>0$ we can recover both the stop rate and the complex response,

```math
 \boxed{r=\frac{-lY_*}{1-Z_*}},\qquad
 \boxed{w\mathbb E\frac1{w+\mathrm i d}
   =\frac{w^2}{l^2}(1-Z_*)-\mathrm i\frac w l X_*}.
```

At $u=0$ this is exactly the input to the [finite stopping argument](Triangle.md) with effective rate $w$. Use distinct drives and a common rate, or infer the rates and keep distinct effective widths. Unbounded increasing drives always yield an unbounded sequence of widths. Exact averages at finitely many settings then determine the visible spectrum up to translation when $x,y$ are known. With coherent preparation circles the [normalized spacings](Triangle.md) can also be inferred for nonscalar compression. The three-system state appears only in the distribution of the oriented difference. The pointer furnishes the readout.

The long-time Cesàro mean gives the same response with $r=0$. It is a limit. The exponential version requires no infinite wait. Neither protocol obtains exact probabilities in a finite number of trials. An incorrect trigger model can yield a plausible inferred rate. Repeat across preparations and detunings that share the same trigger. An inferred rate that changes beyond error is evidence against that combined specification. Agreement alone does not prove the stop law.

## 3. A finite-count test with only the pointer population

For a concrete alternative, use the four nominal equal-weight spectra in [the trial note](Trial.md). Take $x=y=1$. Use two detunings 29 and 33, the same drive $l=0.01$, and a fresh hidden wait uniform on $[0,1000]$ each time. Here the uniform law is trusted. This test needs only a $Z$ measurement and does not use the exponential formula. Count the number of flips from $+1$ to $-1$. Among the $6^3=216$ equally weighted nominal triples the exact counts with $E_1+E_2-2E_3=u$ are

| Candidate | 29 | 33 |
|---|---:|---:|
| A | 2 | 0 |
| B | 0 | 0 |
| 17−A | 2 | 2 |
| 17−B | 0 | 2 |

At each setting perform 3,500 trials. Call the resonance present on **four or more flips**. The two decisions identify the candidate. The time-averaged conditional flip probability over $[0,T]$ is
$$
 \frac{l^2}{2(l^2+d^2)}
 \left(1-\frac{\sin(\Omega T)}{\Omega T}\right).
$$
Allow an absolute error of at most $0.001$ in every nominal detuning difference $d$, including any spectral error. Each of the three independent preparation weights at any of the six nominal levels must be at least $0.95/6$. The six levels exhaust the possible outcomes. Allow a further $0.00002$ additive error in the trial's flip probability.

Since $\Omega T\ge10$, the parenthesis is between 0.9 and 1.1. With two resonant triples their total mass is at least $0.95^3/108$. Their $|d|\le0.001$ gives mean flip probability above 0.0035 even after error. If neither exists every $|d|\ge0.999$ and the probability is below 0.000076. The [exact binomial calculation](pointer.txt) gives a false negative bound below 0.001865 per setting and a false positive bound below 0.000169. Counting either error by a union bound gives **less than 0.374%** risk for the two decisions. The per-trial bounds must hold conditional on all preceding results. A hidden defect shared across trials can invalidate this guarantee. Small raw rates make the readout-error budget demanding. Select a single protocol in advance. The [separate timed experiment](Trial.md) has different tolerances and uses fewer preparations.

## 4. What remains outside

[Probe-qubit spectroscopy](https://arxiv.org/abs/1210.6310) and [resonance-based spectrum estimation](https://arxiv.org/abs/1108.5902) have prior literature. The specific calculation here combines three weighted copies, the cancellation of an unknown exponential rate, and reconstruction of the distribution that generated the differences. No claim of priority is made.

This machine is time independent during each run. Its measured quantities concern one internal pointer. It still assumes a supply of identically prepared systems, the stated controlled couplings and measurement axes, a reset and an independent stop or suitable averaging. The absolute drive sets a scale. The result recovers an unknown rate relative to that scale. It does not derive the existence of such controls from boundedness.

[Compiler report](Pointer-log.txt) · [Three-copy tests](triangle.txt) · [Exact stopping checks](cauchy.txt). The formal statements cover scalar identities, a rational kernel identity, a moment recurrence and the final risk arithmetic. The quantum reduction, positivity certificate and probabilistic model are written arguments. No laboratory observations were used.
