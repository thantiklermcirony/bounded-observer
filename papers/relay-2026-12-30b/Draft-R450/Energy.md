# Where does the detector's energy come from?

**R450 · Consequence and finite test**

[Detector and assumptions](Main.md) · [Calculation](detector.py) · [Results](detector.txt) · [Lean](Detector.lean)

## A sharp mean energy limit

Let $G(W)$ be the supremum of the increase of the laboratory expectation of $C$ in one unit of time under the reference flip process, over all finite laboratories, starts and constant $C$ with spectral width at most $W$. This quantity measures net energy acquired during the interval. It omits preparation, switching, extraction and reset. It is not a work yield.

For no jumps, evolution by $C$ preserves its expectation. For any other path the increase cannot exceed $W$. Hence $G(W)\le W(1-e^{-\lambda})$. The [ready-state detector](Main.md) starts at zero energy and satisfies $aQ\le C\le WQ$, so its expected gain lies in $[aP,WP]$. At $b=2\pi$, $m=\lfloor\sqrt{W/2}\rfloor$ and $a=W-(m-1)b$ for sufficiently large $W$, we have $P\to D=1-e^{-\lambda}$ and $a/W\to1$. Thus
$$
 \boxed{\lim_{W\to\infty}G(W)/W=1-e^{-\lambda}.}
$$
At finite $m$ the attainable lower bound is

```math
 G(W)\ \ge\ a\left[D-(D-q)/m-2\pi\lambda q/(mb)\right]_+,\qquad
 q=(1-e^{-2\lambda})/2 .
```

This energy calculation explains how an ideal jump with no specified power source can become an arbitrarily expensive physical assumption.

## A source with a finite energy supply

Take a closed total Hamiltonian $C+R+V$. Let $R\ge0$ be the source Hamiltonian measured from its lower bound, and let $|\langle V\rangle|\le g$ at both endpoints. Assume conservation of the total mean with all expectations finite. The source can have unbounded spectrum. Start the lab in the same ready state and write $E=\langle R\rangle_0$. At the readout,
$$
 aP_{\rm closed}\le \langle C\rangle_1
 = E-\langle R\rangle_1+\langle V\rangle_0-\langle V\rangle_1
 \le E+2g.
$$
For absolute error at most $\epsilon$ on this single binary question it is necessary that
$$
 E+2g\ \ge\ a(P-\epsilon).
$$
Consequently $\liminf_{W\to\infty}(E+2g)/W\ge D-\epsilon$ along any family fitting the detectors above. Any supplied work during the interval must also be counted on the source side. This is a necessary condition. Paying that cost does not establish a working simulation.

## A finite place to look for failure

For one pointer level ($m=1$) the test just asks whether the qubit ended in the minus state. At gap $a$, the fresh prediction is exactly $q$. A source with the stated bounds and no extra work must instead give at most $(E+2g)/a$. At unit mean rate this puts the crossing at
$$
 a > \frac{E+2g}{0.432332358\ldots}.
$$
Above this gap the two exact predictions are incompatible. With a total comparison allowance $`\eta<q`$, require $a>(E+2g)/(q-\eta)$ for separation by more than $\eta$. Use upper bounds on available energy and lower bounds on the actual gap. Independently fix the reference rate in a calibration condition. An observed frequency must have its own sampling interval and preparation, drift and readout allowances. If the source is itself changed when the gap changes, estimate its budget in each setting.

If the only permitted repair is to make the Poisson rate depend on $a$, exact compatibility at $a>2(E+2g)$ requires
$$
 \lambda(a)\le -\tfrac12\log(1-2(E+2g)/a).
$$
The right side decreases as $(E+2g)/a$ to leading order at fixed source budget. Other possible changes include non-Poisson statistics, modified jump operators, an external drive or an incorrect accounting boundary. The inequality does not select among them.

In the [simulation](detector.txt) with 16 pointer levels and a mean of one event, the fresh departure probability is 0.6203615. The mean detector energy gain is 0.5979889 times its width. The one-level detector already suffices for the finite exclusion above. Many levels show how close the larger energy limit can be approached.

This calculation assumes ordinary quantum dynamics and a conserved total energy in the source model. It supplies a test of those premises together with the proposed effective noise law. It supplies no measured energy budget for a physical instrument.
