# What does it cost an observer to be surprised?

**Daniel John Murray · Bounded Observer programme · R81 · 24 December 2026 · Ongoing local research**

[Explore the clocks](Demo/index.html) · [The assembled apparatus](Together/README.md) · [Hidden-input audit](Together/Audit.md) · [Combined Lean file](Together/Together.lean) · [Reproduce](Checks.md) · [R80](../R80/README.md)

A measuring machine can produce a convincing notebook when its source is known in advance. What changes if the source presents it with something it could not predict?

Change three private signs. Keep the energy of every incoming pair unchanged. The same 1,417-cell bath that permits 14 certain resets of the known experiment now gives **less than one chance in three million** of 14 successful writes and resets together. The observer has to put the information left in its measuring head somewhere.

The word *surprise* here has a specific meaning. The writer lacks access to a physically encoded preparation label. It can see the current record, and must preserve that record faithfully. Nothing in this result requires awareness or establishes a theory of subjective experience.

## The strongest test

The calibrated apparatus makes one of 192 reports per round. It must transfer each report into a new, initially mixed archive cell, discharge its battery unit and restore the complete head. Count every launch. Protect an independent copy of the actual letter for verification. Vary the source after calibration.

| Same meter, same bath, same energy | Known source | Hidden signs |
|---|---:|---:|
| Best first transfer and reset | 100% | 86.2241% |
| Best chance of all 14 transfers and resets | 100% | Between 0.00003200% and 0.00003232% |
| Bath cells needed for certainty across 14 | 1,417 | 11,276 |

The [exact sequential solution](Online/README.md) narrows the hidden 14-round optimum to about $3.229919\times10^{-7}$ when old records are sealed. A smaller test shows what the right to consult the past can buy. With six bath cells and two incoming hidden bits the joint success ceiling is **17/27** with the first letter sealed and **35/54** when the writer may consult it.

The table concerns the data operations conditional on the clock completing them. It allows the writer to be optimized separately in the two columns. The integrated example also pays for timing. The [one-round protocol](Together/Audit.md) offers the quicker test. The hidden choices and audit are separate physical inputs. If the equipment could export unwanted information into either of them, the bound would change.

## Where the original law comes back

Give a clock $n+1$ equally spaced energies. Start blank and ask once at any phase between $\theta_0$ and $2\pi-\theta_0$. Let $u_n$ be the square root of its best guaranteed ready probability when one transition can write the answer. With $r=\sin(\theta_0/2)$ the [sharp optimum](Window/README.md) is

```math
 u_n=\tanh(n\,\mathrm{artanh}\,r),\qquad
 u_{n+m}=\frac{u_n+u_m}{1+u_n u_m}.
```

This is the original bounded addition law obtained from a measurement problem. Here we can derive the entire optimal energy distribution and specify the times at which a competitor must be challenged. A second proof covers arbitrary bounded spectra over the full late-time window. It separates the finite clock, which recurs, from an optimum requiring an infinite spectrum.

There is a revealing limit to this result. If a device needs several successive transitions, even knowing the entire allowed energy range and spacing can leave its performance almost undetermined. With nine allowed levels, a one-step design guarantees 99.939% readiness through the middle two thirds of a period. With eight required steps, the ceiling falls to one in 65,536. The latter device can still be perfect at the midpoint. [Three query times](Depth/README.md) suffice to separate a specific two-step design from all devices requiring three or more steps within the calibrated model.

The law appears elsewhere as a comparison of the odds of two directions in time. A [finite reversible substitute](Law/README.md) can reproduce five visits to a detector exactly. At the sixth it must repeat its first pair of marks. Independent operation predicts a 56/81 chance of a difference. These examples explain how the same law can constrain observations without selecting a unique physical dynamics.

## Reading order and dependency map

| Study | Question | Result and boundary |
|---|---|---|
| [1 · Window](Window/README.md) | How well can one operation expose a permanent-looking answer? | Optimal return spectrum, a bounded composition law and a finite list of test times. The complete answer gate is supplied. |
| [2 · Depth](Depth/README.md) | How does the order of operations limit it? | All eight depths certified within $2\times10^{-14}$ on one nine-level problem. The clock spectrum and physical depth condition are inputs. |
| [3 · Fuel](Fuel/README.md) | Where does the previous content of a new archive cell go? | A finite bath can preserve unused room across many writes. In a 16-letter control, uniform mixing within the same energy sectors lowers 14-write success from 100% to 3.26%. |
| [4 · Flow](Flow/README.md) | Can reversible motion protect a finished record? | A quantum coordinate escaping to unbounded separation can. Perfect transfer at minimum scattering phase range selects a quadratic angular spectrum within a restricted class. The incoming motion and scaling law are supplied. |
| [5 · Law](Law/README.md) | Can the observer tell which way time ran? | Occupancy alone can hide a directional circulation. With physical marks the cost of guessing the direction depends on the size of the phase reference. |
| [6 · Together](Together/README.md) | Can the same machine run repeatedly? | One fixed head, one finite supply and 140 operations. A finite clock or a separate expanding design exposes the completed archive with probability above 0.999999 in its respective reading window. |
| [7 · Audit](Together/Audit.md) | What if the head cannot predict the incoming state? | Conditional output ranks raise the reset cost. The bound requires preserving the audited labels and protecting the verification channel. |
| [8 · Looking back](Online/README.md) | What is the value of access to the previous record? | A spectral recurrence determines the optimal reset probability. In a two-round example, access is worth exactly 1/54. |

The first three analyses and the assembly use standard quantum dynamics and specified Hamiltonians. The expanding version trades finite clock recurrence for unbounded radial escape. The separate direction test uses a stationary open detector as one comparison and a prepared finite tape as another. The detector is not hidden in the finite machine.

## What has and has not closed

The [R80 apparatus](../R80/Capture/README.md) could retain an answer by adding an irreversible switch. Here a finite reversible construction can do the job for a specified interval. It accounts for the prepared measuring head, energy sectors, charged cells, archive, clock, the order of work and the readout. It eventually reverses. The other construction fixes its Hamiltonian throughout and does not need the switch, but requires a noncompact coordinate. Neither produces fresh resources indefinitely.

The calculation gives a conditional explanation for why the observer's own information about the source can matter even when energy readings agree. It supplies no general derivation of quantum composition, the spectrum of matter, Einstein gravity, cosmic initial conditions, life or consciousness. The unbounded coordinate models a separation, with no assumed identification with the scale factor of our universe.

The next physical question is whether the same interaction can generate both the signal carrying the unknown information and the apparatus coupling used to identify it. All the clock constructions still install the operations in advance. An explanation of a particular interaction should survive a competing implementation with matching calibration data, distinguish the two on a held-out reading and account for the cost of that comparison within its own dynamics. This is the gap between selecting an optimal instrument and selecting a world.

These are proofs, calculations and proposed experiments. There are no measured data or historical priority claims in this release. The [verification guide](Checks.md) states which arguments Lean covers.

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
