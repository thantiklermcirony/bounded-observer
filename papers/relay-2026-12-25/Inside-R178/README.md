# What a clock can reveal about a hidden field

**Daniel John Murray · Bounded Observer · R178 · Ongoing research**

[Open the offline experiment](index.html) · [Three-setting proof](Short.md) · [Two-path experiment](Pulse.md) · [Lean source](PulseLaw.lean) · [Reproduce the results](Checks.md)

A clock can end with the same reading after two different histories. Can another part of the world remember which came first? If so, can someone inside that world learn about it using only the clock and the device that drove it?

R177 gave an exact obstacle. Add extra classical fields whose interaction with a scalar clock depends on their gradients. Start those fields constant. They can stay constant, leave every visible solution unchanged, yet have different speeds for small signals. Watching the same history for longer cannot settle which equations govern those signals.

R178 studies a change of access. Quantize a finite set of those small oscillations and prepare their ground state. A changing clock rate alters the balance between the two terms in their Hamiltonian. It can create pairs even while the mean field remains zero. The apparatus can record this as **missing work or a change of interference**. For a concrete model we can bound how much recoil the apparatus suffers.

## Try to fool the test

Extract the folder and open [index.html](index.html) in a browser. No server or network is needed. The two tabs run different examples.

1. **Three pulses.** The simulated energy response gives a middle ratio of 1.32326. In the stated frequency band even allowing 10% error on each response, any common speed gives less than 1.113. Choose **Try a false positive**. A single faster oscillation gives 1.32658 outside the band. Choose **Shorten pulse** and the apparent second speed disappears.
2. **Two paths.** Run the same two clock settings in reverse order. One proposed field gives full visibility. Two other fields that match two ideal response coefficients give 0.518896 in this finite comparison. Remove the delay and both predictions are 1. The displayed numbers are model predictions.

## What the calculation changes

The clearest lesson concerns the choice of the next observation. With unknown wavelengths, two different theories can give the same response at **every duration** at two rates selected in advance. Yet two exact scans can recover every active coupling and wave number if we use the first to choose the second. The first scan tells us how little we may change the clock setting before the spectral lines could cross. This makes the observer's choice part of a precise identification theorem. It costs exact resolution of the entire first spectrum.

| Question | Result and its boundary |
|---|---|
| [Can three finite pulses distinguish speeds?](Short.md) | A straight-line test with a finite error budget. It needs a known upper band and a work meter. |
| [What if the wavelengths are unknown?](Blind.md) | Exact imitations, two adaptively chosen spectra, and a three-setting shape test even with different gains and time units. Weak-response curves require ideal data. |
| [Can one scan predict other experiments?](OneScan.md) | Three weighted integrals predict coefficients in scattering, expansion and interference if the calibrated spatial lists and couplings match. |
| [Can interference identify the spectrum?](Pulse.md) | With a known common mode list, $2r+1$ exact response coefficients identify a proposed spectrum of $r$ distinct positive couplings against any finite positive competitor. Each coefficient requires limits. |
| [Can a finite drive implement the interference test?](Drive.md) | A positive time-independent Hamiltonian, a clock and a position check give a conditional visibility error below 0.014. The drive has over 15 trillion sites. |
| [Can it also measure work?](Meter.md) | Energy conservation bounds the error in a related three-plateau apparatus. The sufficient statistical budget is $10^{43}$ trials per setting. This is an existence argument at extreme cost. |
| [Can a single visible bit suffice?](Budget.md) | A different autonomous contact model produces a delayed passage. Its readout needs timing selection, a long track and a channel above threshold. |
| [What does changing geometry do?](Expansion.md) | Exact continuum transparency requires $a^4(1+bp^2)$ constant in the specified comparison. Expansion itself can produce excitation even without clock coupling. |
| [Does scattering see the same coupling?](Scattering.md) | The leading inclusive cross section measures the sum of squared couplings in the flat scattering model. Higher moments require additional coherent control. |

## Where the main question stands

The common input is the R177 interaction $\tfrac12 Z^T B Z$ with $Z_i=g^{-1}(dT,dU_i)$, standard scalar kinetic terms and a positive semidefinite matrix $B$. The eigenvalues $b$ control the squared speed $1/(1+bp^2)$ on a homogeneous clock of rate $p$. The papers specify their own extensions. The finite drive supplies a **chosen** spatial control law. The scattering vacuum and the expanding background are distinct. The tests do not jointly derive those inputs.

The classically invisible family therefore has experimentally distinguishable members **within these models**. Zero coupling, lack of access, a mode driven by a multiple of one fixed number operator, or a missed frequency band can defeat the inference. Resolving active normal modes also leaves open how they are grouped into particle species.

The next physical question is whether the clock, source and apparatus can all arise from the same dynamical law, with the metric responding to the energy used. Recoil is accounted for in the finite drive. The drive's gravitational field, the preparations and the selection of the interaction itself remain open. Nothing in this package is measured evidence for additional fields or for a unique dynamics of nature.
