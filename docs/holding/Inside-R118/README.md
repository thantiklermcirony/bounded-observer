[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R118/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# When can an observer read a signal and still give it back?

**Daniel John Murray · Bounded Observer R118 · 25 December 2026 · Ongoing research**

[Try the experiments](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R118/index.html) · [Accuracy theorem](Rates/Frontier.md) · [Nine-level test](Rates/Decision.md) · [What Lean checked](Checks.md)

Two signals can be perfectly distinguishable on paper yet impossible to read perfectly with a finite clock. Give the observer more clock energy range and the failure probability falls. **The way the two signals respond to a small change of time predicts how rapidly that failure disappears.** In the model below, the leading price of an optimal binary decision can also pay for returning the physical signal with the right label.

A separate result changes how far this can take us toward a universal law of motion. A localized interaction can compare two unequal velocities and restore a quantum record when the carriers encounter one another. A requirement of sustained access during a long free flight is stronger. We can tell these cases apart.

## 1. A number that can be checked now

The source chooses a plus or minus phase with equal probability. The reader receives one unit-gap quantum signal or two identically signed copies. Its independent clock can occupy energies across a width of eight signal gaps. All resources supplying a time reference must be counted. The measured answer is a classical bit.

| Task | Least probability of a wrong answer |
|---|---:|
| One signal | 2.447174% |
| Two copies of the same sign | 0.540252% |

For two copies the best error lies between 0.005402521174376 and 0.005402521174377. [Lean checks both endpoints](../../../papers/records-2026-12-25/Inside-R118/Rates/Decision.lean) of the finite population optimization. The [written quantum argument](Rates/Decision.md) reduces all allowed clock placements to that optimization. With the same clock an explicit operation can return the correct label, both signals and the clock to their target state with joint error below 0.585%. Retune the clock for that harder task and the optimum full error is 0.581440%.

**When can a reader give the signal back on every correct answer?** The [exact criterion](Rates/Joint.md) tests whether the distribution of energy on correct decisions can be produced by adding two independent energies, the original signal and a final residual. For one signal this works at the best possible accuracy for every even integer width in gaps. It fails for every odd width. With two copies at width eight the return of the signals costs about six extra failures in ten million trials. Restoring the clock too costs substantially more.

The [moving reader](Gate/README.md) performs the operation as a carrier crosses one link. At the earliest time allowed for full accuracy under a pointer coupling limit, even a two-site reader can attain it. At half that time the [best possible error](Gate/Speed.md) is still 25.27%.

These are predictions for a specified apparatus under ordinary quantum mechanics. No experimental observations are claimed.

## 2. The general law

Let $G,H$ be two orthogonal pure signals on the same finite energies with the same populations and different phases. The signal Hamiltonian is $Q$. Look at the overlap when one signal is shifted slightly in time. In units $\hbar=1$, define $k$ and $|a|>0$ by the first nonzero term
$$
            |\langle H|e^{-itQ}|G\rangle|=|a||t|^k+o(|t|^k).
$$
Suppose the reader should leave $H$ unchanged and make a specified change of label on $G$. The two desired labels have absolute overlap $\lambda<1$. Require return of the corresponding signal as well as its label. With clock energy width $W$, let $e_H,e_G$ be the two probabilities of failing those joint tests. The sharp large-width boundary under the [energy and control assumptions](Rates/README.md) is
$$
 \boxed{\inf\big(\sqrt{e_H}+\sqrt{e_G}\big)
          \sim \frac{(1-\lambda)|a|\sqrt{C_k}}{W^k}.}
$$
The constants $C_k$ do not depend on the energy spacings of the pair. Every division of the leading cost between the two inputs is attainable. A completely protected input can be returned exactly. If the errors are shared equally and the labels are orthogonal, the optimal average joint error and the optimal decision error alone both have leading term $|a|^2 C_k/(4W^{2k})$.

For the single sign the first nonzero term is linear. For two copies it is quadratic. Thus doubling the width at large width divides the best error by about four in one case and sixteen in the other. Counting more signals at a **fixed** width gives a different law.

| Read the argument | What it establishes |
|---|---|
| [Finite energy identity](Rates/README.md) | A strictly positive finite-width error floor when one alternative is protected exactly. |
| [Sharp limit](Rates/Sharp.md) | A variational coefficient for every order, including energies without a common unit. |
| [Two-signal solution](Rates/Two.md) | $C_1=4\pi^2$, $C_2\approx11215.128924$ and the limiting clock shapes. |
| [Sharing the error](Rates/Frontier.md) | The attainable boundary, actual sign readout and simultaneous return. |
| [Many copies](Rates/Copies.md) | A fixed reference width and growing signal supply. |
| [Finite optimization](Rates/Finite.md) | Gram matrices, small exact cases and the difference between clock return and signal return. |
| [Exact records](Access/Records.md) and [small errors](Information/README.md) | Which distinctions can survive without disturbance and how much a nearly untouched signal can reveal. |

## 3. Does a reliable observer need a single speed?

**An encounter alone is insufficient.** A [finite-range continuous-time lattice interaction](Collision/README.md) performs a relative-velocity comparison as a fast packet passes a slow one. On the specified balanced encoding it returns the assignment, quantum information and incoming wave shape in the asymptotic free comparison frame. The outgoing carriers take away two copies of a flag. The construction consumes blank registers and uses matched couplings. It does not provide a perfect time-selective gate. It also fails a different comparison using a literal delay.

**A sustained moving experiment imposes more.** In [the transport test](Transport/README.md) an observer compares applying a small momentum change before and after free motion. This gives a finite bound on the chance that both carriers remain accessible to one laboratory. With narrowing, flight-dependent free packets and a laboratory growing sublinearly in flight time, a nonvanishing chance of access forces equal central group velocities. A single fixed packet can disperse out of reach even if the speeds match. A bound pair can stay together with unequal free dispersions. The [spatial calculation](Access/README.md) translates these facts into limits on repair fidelity.

For a positive homogeneous branch, energy divided by momentum and the directional derivative of energy coincide. The two corresponding tests of speed then agree. For general dispersive signals they can disagree. The [bridge to the cone test](Geometry.md) identifies precisely where the assumptions about the waves enter.

## 4. Where the argument stops

Born probabilities, energy conservation, the signal family and the operational demand for return are inputs. The global accuracy law permits highly selective control within an energy sector. The moving reader realizes these gates by a spatially local yet internally complex coupling. The encounter test uses a different local Hamiltonian. In particular no argument here forces a living observer to require permanent access to two freely separating waves.

The next physical question is which of the required rotations the same microscopic couplings can implement across all inputs, with imperfect preparation and loss. A derivation of a unique underlying dynamics, particle content, gravitational response or subjective experience does not follow from these results.
