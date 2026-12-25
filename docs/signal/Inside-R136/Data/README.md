[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R136/Data/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Does the same light give the right push, heat and count?

**Daniel John Murray · Bounded Observer R136 · Reanalysis of published calibrations**

[Offline calculation](../../../../papers/signal-2026-12-25/Inside-R136/Data/check.py) · [Results](../../../../papers/signal-2026-12-25/Inside-R136/Data/check.txt)

A mirror can feel the expected force even if the assigned energy per photon is wrong. Two independent experimental questions separate the possibilities. For a narrow band write

$$
q=\frac{cp}{E},\qquad f=\frac{E}{h\nu}.
$$

The first ratio links the directional energy ledger to mechanical momentum. The second determines when a frequency ratio is an energy gain. We found numerical checks on both, in different bands and apparatus. None measures reciprocal kinetic costs between moving observers.

## 1. The same beam on a force balance and a calorimeter

NIST reflected light from a mirror on a mass-calibrated balance into PTB's water-cooled absorber. PTB's calibration went through a transfer standard to a cryogenic radiometer. Both groups measured a monitor's response in volts per watt. Their power estimates use different physical inputs. [Rogers et al., Metrologia 61, 025006, equations 1–2, sections 2–4 and Tables 1, 5](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=956830).

Let $R_T,R_F$ denote the thermal and force responsivities. With the experiment's reflection correction $r$, angle $\theta$, force $F$ and thermal power $P_T$, the comparison estimates

```math
q_{\rm eff}=\frac{R_T}{R_F}=\frac{cF}{2r\cos\theta\,P_T}.
```

The inverse order matters because responsivity divides by power. The force instrument uses the conventional momentum rule to report watts. Testing those watts against independently calibrated heat keeps the comparison informative. Interpreting the result as $q$ requires ordinary reflection, angular projection, negligible uncorrected path losses and accurate response models.

At **2 kW**, the reported responsivities give $749.3/754.6=0.9930$. Applying the published 1.32% expanded comparison width to the inverse ratio, then inverting the endpoints, gives approximately **0.9801 to 1.0062**. All four power settings include unity by this procedure. Their shared calibrations preclude treating them as four independent standards. Laser wavelength varied with power across roughly 1058–1068 nm. This was no controlled frequency scan.

## 2. Does a suspended mirror actually move that far?

At LIGO Hanford, one method calibrated a voice coil through motion driven by a 1047 nm laser. A second used a calibrated frequency modulation of the interferometer laser, equivalent at low modulation frequency to $\Delta L/L\simeq-\Delta\nu/\nu$. We extracted the dashed lines directly from the published vector figure. [Goetz et al., Classical and Quantum Gravity 27, 084024, equations 1–3, Fig. 6 and section 3](https://dcc.ligo.org/public/0006/P0900155/006/P0900155publishedCQG.pdf#page=9).

If the real photon displacement is $q$ times the predicted displacement, holding everything else fixed, the coil coefficient inferred through photons is $A_{\rm true}/q$. The ratio $A_{\rm frequency}/A_{\rm photon}$ cancels the common plot normalization.

| Hanford arm | Ratio of plotted means | Squared ratio |
|---|---:|---:|
| H1 x | 1.014 | 1.029 |
| H2 x | 0.972 | 0.945 |
| H2 y | 0.963 | 0.927 |

H1 y has a fitted curve because a single beam deformed the mirror. The other arms still span **5.36%** from minimum to maximum relative to the minimum. Frequency-dependent electronics, rotation, optical power and different operating configurations remain possible contributors. These are effective calibration ratios, with no new confidence interval. For a sinusoidal displacement amplitude $x$ at angular frequency $\omega$, ordinary slow mechanics gives peak kinetic energy $m\omega^2x^2/2$. The squared column illustrates the sensitivity of that inference. No calorimetric measurement of the mirror's kinetic energy was made here.

## 3. A separate check using photon pairs

An efficiency estimated from corrected coincidences per trigger, $\eta_C$, uses a count of partners. Conventional substitution uses $\eta_S=\dot N_{\rm clicks}h\nu/P_T$. With one partner per true trigger, corrected optical losses, representative sampling and consistent detector response, $f=\eta_C/\eta_S$. This interprets the published comparisons as effective narrow-band calibrations. Spectral integration and the source model matter.

* At 633.2 nm the four signed relative differences average to $a=0.006275$ relative to the pair result. Thus $f=1/(1-a)=1.0063$. The detector was deteriorating. We retain the average quoted width 0.01725 without reducing it for repetition. [Migdall et al., Table 2 and discussion](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=104041#page=4).
* Near 702 nm the authors define $b=2(\eta_S-\eta_C)/(\eta_S+\eta_C)$ and report $0.0014\pm0.0014$ for the mean in the paper's results. Hence $f=(2-b)/(2+b)=0.9986$. [Polyakov and Migdall, Eq. 4, Fig. 4 and section 5](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=841045#page=7).

For the nominal frequency ratio **1.109**, combining these summaries gives an illustrative energy ratio **1.117**, spanning **1.097–1.139** when each input moves by one listed width. This sensitivity calculation assumes transferable band calibrations. The studies used different detectors and finite passbands. It provides neither a joint confidence interval nor a moving-frame test.

## 4. A falsifiable gap

Rescale both $E$ and $p$ by a positive function $g(\nu)$. The force-to-heat ratio survives everywhere, while the gain for a fixed photon count changes by $g(\nu')/g(\nu)$. Take $`x=(\lambda-500\,{\rm nm})/(10\,{\rm nm})`$ and $g=1+0.1\max(0,1-x^2)^2$. This changes only 490–510 nm. Starting from conventional values, with a 750 nm reference and 500 and 1125 nm outputs, the frequency factors multiply to **1** and the energy factors to **1.10**. This is a counterexample to identification from these summaries alone. It has no claim to fit all spectroscopy or interactions.

**Decisive next comparison.** Measure transferred energy per independently counted packet at the reference and both shifted frequencies, in the relevant frames. Check the two gains separately. Even a power law $E\propto\nu^s$ preserves a reciprocal frequency product for every $s$. Measure impulse independently at the same settings and account for the supports. A calibration inherited from the thermal instrument cannot independently verify that instrument. [Williams et al., Eq. 15 and Table 2, explicitly identify such a forced unity comparison](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=928121#page=7).

Run `python check.py` offline. The script includes the transcribed inputs. To verify the extracted ordinates against the exact linked LIGO file, pass its local PDF path as the sole argument.
