# A sign test with two three-level references

**Bounded Observer · Supplement to R414 · 30 December 2026 · Proposed test, no apparatus run**

[Measurement premise](../Draft-R414/Direction.md) · [Copy count](../Draft-R414/Three.md) · [Dense matrix simulation](readout.py) · [Output](readout.txt)

## Before collecting any measurements

The target is the predicted contrast of a specific joint readout when the two references share a delay, and its loss when their delays become independent. Standard quantum mechanics also predicts these values. This would test the preparation, measurement interface and applicability of the model. It cannot distinguish the whole Bounded Observer programme from ordinary quantum theory.

Use a degenerate path qubit carrying $(|0\rangle+s i|1\rangle)/\sqrt2$ with an independently assigned, balanced hidden sign $s=\pm1$. Supply two noninteracting three-level systems with energies $0,1,2$ in common units, each prepared as
$$
  (|0\rangle+e^{-it}|1\rangle+e^{i\phi-2it}|2\rangle)/\sqrt3 .
$$
Keep the assigned sign and delay settings inaccessible to the detector. Compare common and independently drawn delays from the same five equally spaced points around the circle. Keep this setting separate from the path phase. A phase source is explicitly supplied at preparation. Establishing these states with no external clock remains open.

## Observable and predicted readings

Take $u=|11\rangle$, $v=(|02\rangle+|20\rangle)/\sqrt2$. Define $J=i(|v\rangle\langle u|-|u\rangle\langle v|)$, with zero on the remaining directions. On the path use Pauli $Y$. The joint detector $B=Y\otimes J$ is a real matrix and preserves total energy since $u,v$ both have energy two. Read $+1,-1,0$ using projectors $(B^2+B)/2,(B^2-B)/2,I-B^2$. Include **every** valid trial in the denominator, including outcome zero.

With $\Delta=t_1-t_2$ the two reference amplitudes along $u,v$ are $e^{-i(t_1+t_2)}/3$ and $\sqrt2 e^{i\phi-i(t_1+t_2)}\cos\Delta/3$. Thus

```math
 \mathbb E[sB]=2\sqrt2\,\sin\phi\cos\Delta/9,\qquad
 \Pr(|B|=1)=(1+2\cos^2\Delta)/9 .
```

| Preparation | Mean signed outcome | Fraction with nonzero outcome |
|---|---:|---:|
| Shared delay, $\phi=\pi/2$ | +0.31426968 | 1/3 |
| Shared delay, $\phi=-\pi/2$ | −0.31426968 | 1/3 |
| Shared delay, $\phi=0$ | 0 | 1/3 |
| Independent uniform delays, $\phi=\pi/2$ | 0 | 2/9 |

A common shift cancels. The independent control loses contrast because $\mathbb E\cos\Delta=0$. The zero outcome matters. Reporting only successful projections would change the quantity being tested. At the positive shared setting, taking the detector sign and guessing randomly on zero gives success $0.65713484$. It attains the optimum in this model.

## A possible decision rule

Randomize settings before each independent launch. Record outcomes, delays, sign and losses for each trial. Establish an independent upper bound on systematic bias, including state preparation, effective measurement, label leakage and missing outcomes, before using the ideal target as a reference. A device with no such check can test an implementation but cannot support a claim about an invariant detector.

For example, at 10,000 independent launches per setting the four signed sample means simultaneously differ from their expectations by at most $\sqrt{2\log(800)/10000}\approx0.03657$ except with probability 0.01 or less. This is the bounded-variable exponential estimate for values in $[-1,1]$. The moment generating function of a centered variable is at most $\exp(t^2/2)$ since its log has second derivative equal to a tilted variance at most one. Apply Markov to both tails and sum over four settings. Add the independently justified systematic allowance to the interval. Departure beyond the combined allowance challenges the specified model. Check calibration and uncontrolled timing before interpreting a disagreement. With arbitrary sign-dependent loss, give each missing outcome the full interval $[-1,1]$ in the full sample mean and report the resulting range.

Exact resonance is a physical premise. If the top energy is detuned from two units, this particular effect no longer commutes with the exact Hamiltonian. Turning it on anyway provides an extra resource. No numeric tolerance for that resource is assumed.

The simulation checks the three projectors on 18 basis states and calculates Born probabilities for 40 parameter settings plus two mixtures. Run `python -B readout.py` with NumPy. There are no human data or hardware measurements in this supplement.
