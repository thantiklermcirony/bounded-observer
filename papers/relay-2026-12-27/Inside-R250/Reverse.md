# One final reading, with a reversible detector

**R250 · How a record changes the experiment**

[Guide](README.md) · [Independent trials](Test.md) · [Circuit and resource calculation](reverse.py) · [Results](reverse.txt)

A small return probability is expensive to detect by independent trials. An observer with a much stronger ability can do better. The observer must keep every alternative coherent, reflect on a prepared state and a return flag, and run the entire experiment in reverse. The price moves from resets to control.

## 1 · Keep the setting

Let $V$ be a unitary that prepares a uniform superposition over the $N$ step and port pairs and performs the monitored experiment **coherently**. Keep an orthogonal tag for every pair. Route the visible results to distinct reversible banks as in [the experiment](Test.md). The last step and initially visible cases remain in the denominator. Let $\Pi$ project onto the return banks. Starting from a known ready state $e$, we have $`\|\Pi V e\|^2=R`$ because the setting tags and distinct detection times are orthogonal.

**Failed first version.** A superposition of input ports without an independent port tag generally probes a coherent wave. In the three-hidden-mode example it gave 0.056531781 instead of the desired 0.029841095. The [replay](reverse.txt) retains that failure as a negative control. The extra record changes which mathematical question is asked. It need never be read.

## 2 · Recycle the apparatus before the final reading

Use two reflections and define

```math
 T=(2ee^*-I)V^*(I-2\Pi)V,\qquad \sin^2\alpha=R,\quad 0\le\alpha\le\pi/2.
```

In the span of the normalised returning and nonreturning parts of the prepared state, transported back through $`V^*`$, the product rotates by angle $2\alpha$ up to choice of orientation. This follows by writing $e=(\cos\alpha,\sin\alpha)$ with the returning direction second. The endpoint cases follow directly.

Prepare a length-$`M`$ index in the uniform state. In branch $k$ apply $T^k$ to $e$ for $`0\le k<M`$. Undo the uniform index preparation and ask only whether that index is zero. Call zero the quiet result. Its probability is the squared norm of the average of the rotated states,

$$
 P_0=\left|\frac1M\sum_{k=0}^{M-1}e^{2ik\alpha}\right|^2
 =\frac{\sin^2(M\alpha)}{M^2 R}\le \frac1{M^2R}\quad (R>0).
$$

For $R=0$ it is exactly one. Thus $M=\lceil\sqrt{20/L_D}\rceil$ suffices to make a quiet answer have probability at most 5% for every device of capacity at most $D$ under the specified assumptions. This is a hypothesis test. A quiet answer does not prove an exact zero.

This is the zero outcome of standard [amplitude estimation, Brassard, Høyer, Mosca and Tapp, §4](https://arxiv.org/pdf/quant-ph/0005055#page=13), applied to the first-return dimension bound. The [formal file](Record.lean) checks cancellation of the geometric sum and the scalar tail estimate. The operational identification of the rotation remains on paper.

## 3 · Count what the observer pays

One implementation uses $M-1$ stages controlled on $k$ reaching the corresponding stage. Each uses one $V$ and one $`V^*`$. The two reflections can be controlled while the calls to $V$ and $`V^*`$ remain unconditional, since they cancel on branches where the intervening flag reflection is disabled. This requires a phase reference throughout. The coherent bank and work registers persist through the stages. There are no intermediate measurements or fresh apparatus resets. After the final reading, state restoration for another independent experiment remains a separate task.

| Tested maximum $D$ | Sufficient independent trials using $3/L_D$ rounded up | Sufficient coherent calls counting both directions | Extra binary index qubits |
|---:|---:|---:|---:|
| 538 | 7 | 12 | 3 |
| 34,432 | 50 | 36 | 5 |
| 51,648 | 1,089 | 170 | 7 |
| 61,977 | 91,126 | 1,558 | 10 |
| 68,863 | 356,618,791,059,364 | 97,518,378 | 26 |

The table uses conservative lower endpoints for $L_D$. The independent column deliberately uses the simple sufficient inequality $e^{-3}<0.05$. Direct binomial thresholds are tighter. In particular five silent trials already reject the 538-mode budget. A coherent call includes uniform setting preparation or its inverse and the reversible tester. An ordinary trial implements one random setting. These columns measure different physical operations.

A length-$`N`$ setting tag needs a space of dimension $N$, or 17 binary qubits for this example, in addition to the index. Controlled routing, time, the possible $nW$ detection paths, inverse implementation, reflection and storage beyond the final report all matter. Any bath learning a path would need to be reversed as well. Having access to a fixed receiver does not supply these abilities.

The [large-array calculation](Test.md) gives independent trial scaling proportional to $\delta^{-5}$ for a small missing fraction $\delta$. This coherent construction uses order $\delta^{-5/2}$ full calls at fixed error tolerance. The comparison concerns the specific test and order of limits given there. It is not a lower bound on every observer strategy.

## 4 · Accuracy can dominate

Suppose the norm distance between the actual final pure state before the index reading and its ideal value is at most $\xi$. The quiet probability is then at most $(1/(M\sqrt{L_D})+\xi)^2$ under the small-capacity hypothesis. With $M^2L_D\ge128$ and $\xi\le1/8$ this is below 5%. In the perfectly silent model the probability of a spurious nonzero result is at most $\xi^2$.

A sufficient worst-case error budget adds the operator-norm errors at each call and gate by telescoping. For the last row, the conservative tolerant construction uses 246,704,154 full calls. Even with all other gates ideal, equal per-call errors would need to be bounded around $5\times10^{-10}$ to certify the stated total by that argument. This is a sufficient specification, with no claim that a present device achieves it. A common, fixed calibration offset with an exact corresponding inverse is a distinct case handled by recalculating the actual return floor.

The practical first target remains the two-step device. The simulation implements the full setting register, three choices of hidden dimension and an inverse Fourier measurement. It also checks 200 random complex unitaries. No physical run is reported.
