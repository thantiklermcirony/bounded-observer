# A 120-state alarm on eleven levels

**R157 · Proposed simulator experiments · No new laboratory measurements**

[Main argument](README.md) · [Static apparatus](check.py) · [Reproduce the calculations](bench.py) · [Numbers and exact matrix entries](bench.txt)

The smallest two-axis example in the main paper appears to require 120 states. **Eleven suffice to reproduce its entire alarm record from the specified input**, with one fixed encoding shared by the reference and every value of the shift. A published cesium simulator has sixteen levels. That makes a specific experiment worth considering.

A second test uses all sixteen levels to amplify the three-turn example in R156. It gives a much larger signal and a way to read out the sign of a small shift. Both tests concern synthetic Hamiltonians. Neither experiment would establish an extra mass in nature.

## 1. Hardware that has already run comparable operations

Anderson and colleagues controlled all sixteen ground-state spin levels of cesium-133 using phase-modulated radiofrequency and microwave fields. They measured magnetic sublevel populations and reported a robust randomized benchmark fidelity of 0.982(2) for full maps using 600 microsecond waveforms. [Physical Review Letters 114, 240401 (2015)](https://doi.org/10.1103/PhysRevLett.114.240401) · [Figures 2–4 and methods](https://arxiv.org/pdf/1410.3891#page=2).

Lysne and colleagues used this platform for repeated simulated time evolution. Their apparatus allowed 12 ms of simulation. In the conventional control comparison they used 150 phase steps of 4 microseconds each, reaching 20 maps. Their much longer sequences used another technique that allows a change of basis. Coherent errors accumulated differently under repeated and randomized controls. [Physical Review Letters 124, 230501 (2020)](https://doi.org/10.1103/PhysRevLett.124.230501) · [Control methods and Fig. 3c](https://arxiv.org/pdf/1911.02694#page=2).

Neither paper reports the preparations and readouts below. Their benchmarks establish useful time and dimension scales. They provide no error bound for these particular waveforms.

## 2. One encoding for the entire static family

Take the [main script](check.py) with two spatial directions and one rest level. There are 30 ports each carrying four internal amplitudes. Write $G_\delta$ for the physical matrix after dividing by the script's integer scale, $P$ for the alarm projection and $r$ for the root. The matrix is affine in the shift.

Start a basis with $r$. For each basis vector $v$ apply each of $G_0,G_{1/2}$. Split each result into its alarm and complementary components. Subtract projections onto the basis accumulated so far, retaining nonzero remainders as new vectors. Repeat to exhaustion. All entries stay rational if vectors are left unnormalized.

The [exact calculation](bench.py) ends with eleven orthogonal vectors. It verifies that both matrices map every vector back into the span, and that four of the eleven vectors lie wholly in the alarm, with the other seven wholly outside. This proves invariance under $P$ and under

$$
G_\delta=G_0+2\delta(G_{1/2}-G_0).
$$

Let $V$ have the normalized vectors as columns. For $g_\delta=V^\dagger G_\delta V$, $p=V^\dagger P V$, and $e_0$ the first coordinate, the identity $G_\delta V=Vg_\delta$ gives

```math
\|P e^{-itG_\delta}r\|^2=\|p e^{-it g_\delta}e_0\|^2
```

for every time and shift. Inductively each generated vector belongs to every common invariant subspace containing the root, so eleven is minimal **for this joint invariant-subspace construction**. A device tasked only with reproducing some probabilities might be smaller.

To reconstruct the normalized matrices, divide each listed upper triangle entry by the square root of the product of the corresponding two squared norms in [the transcript](bench.txt). Reflect across the diagonal and set omitted entries to zero. Indexing starts at zero. The alarm reads the sum of populations at indices 4, 7, 8 and 10. Five unused cesium levels can be spectators.

**Why the alarm is silent.** In this basis the reference leaves the root inside levels 0 through 3. A shift opens exactly one link from that group to the rest, between levels 2 and 4. It also changes couplings beyond that link. The shortest path to any alarm is $0\to1\to2\to4$. Its three normalized matrix elements multiply to $\sqrt{2}\delta$. Squaring the leading Taylor amplitude gives alarm probability $\delta^2t^6/18+O(t^8)$, since the matrices are real and the probability is even in time. The reduction turns a cancellation in the large network into a directly identifiable coupling.

**The missing experiment.** In one calibrated basis, prepare level zero and iterate a fixed full propagator for a simulated time step of 4.3, padding with an identity on the five spectators. A global phase is immaterial. Measure the alarm at each depth on fresh ensembles. Randomly interleave the two blinded programs.

| Repetitions | Simulated time | Reference | Shift 1/2 |
|---:|---:|---:|---:|
| 1 | 4.3 | 0 | 0.001671 |
| 2 | 8.6 | 0 | 0.020007 |
| 3 | 12.9 | 0 | 0.043833 |
| 4 | 17.2 | 0 | 0.069298 |
| 5 | 21.5 | 0 | **0.098535** |

The endpoint uses five maps, nominally 3 ms of waveforms. Simulated time is dimensionless. The step was chosen after inspecting the ideal time curve. The probabilities come from an order-760 rational Taylor calculation on the original graph with the script's truncation bound below $10^{-17}$ before rounding. Direct numerical propagation of the smaller matrix agrees within $10^{-11}$ at the checked times.

This compression uses knowledge of the test family. It sacrifices direct access to the original graph's individual wires. Programming the reduced propagators would test the predicted alarm dynamics and the reliability of the readout. A stronger experiment would independently implement the couplings and hide the shift from the analyst. A general unknown device need not have this reduction.

## 3. A stronger signal from the three-turn example

For the separate R156 model, label sixteen states by four bits numbered from zero. The signed toggle $\Gamma_j$ flips bit $j$ with sign $(-1)^k$ where $k$ counts lower bits set. Write $f$ for the all-ones state, $v_i$ for the state with only bit $i$ missing and

$$
H_0(p)=\Gamma_0+\sum_{j=1}^3p_j\Gamma_j,\qquad
H_\delta(p)=H_0(p)+\delta|f\rangle\langle f|,\qquad E(p)=\sqrt{1+\sum_jp_j^2}.
$$

Start empty. Use the three successive momenta

$$
(0,1,1),\quad (0,-1,0),\quad (0,1,-2)
$$

for durations $\pi/(2E)$ each. The squared energies are 3, 2 and 6. Before each step at most two bits are set, so the incoming state evolves as under the reference. The three coefficient rows $(1,p)$ are mutually orthogonal and omit coordinate 1. In their signed-toggle product all contractions vanish, leaving the determinant on coordinates 0, 2 and 3. Its absolute value is 6, exactly the product of the normalizers. The result is $v_1$ up to phase. Interchanging axes 1 and 2 gives $v_2$.

This uses a wider preparation menu than the uniform R156 experiment. For any normalized three-step output $v$, the full-set amplitude vanishes. The variance of $H_\delta(p)^2$ is then $w(p)=\delta^2|\langle f|H_0(p)v\rangle|^2$. Thus

$$
\frac{w(e_i)+w(-e_i)}2-w(0)=\delta^2|\langle v_i|v\rangle|^2\le\delta^2.
$$

The new preparation attains the upper bound on its chosen axis. At shift 1/2 this is **1/4**, eight times the original targeted word's contrast. This optimum concerns one axis, this perturbation and the zero center.

### Measuring a return instead of four energy moments

After preparing $v_i$, choose the final setting $e_j$ independently, for $i,j$ in 1, 2. Repeat the same quarter-period propagator at this setting $2n$ times. Measure the population $R_{ij}$ in the prepared state. Time is $T=n\pi/\sqrt2$.

Only the span of $f$ and $b=H_0(e_j)f/\sqrt2$ feels the shift. In that ordered basis the two diagonal entries are $\delta,0$ and the off-diagonal entries are $\sqrt2$. The orthogonal complement returns with phase $s=(-1)^n$. With $\Omega=\sqrt{2+\delta^2/4}$, the amplitude to return from $b$ to $b$ is

$$
r=e^{-i\delta T/2}\left(\cos(\Omega T)+i\frac{\delta}{2\Omega}\sin(\Omega T)\right).
$$

The squared overlap of $v_i$ with $b$ is 1/2 for matching axes and zero otherwise. Therefore $R_{ii}=|(s+r)/2|^2$ and the crossed cells return with probability one.

At $n=6$ the shifted model gives **0.004996** on each matching axis and **1** on each crossed axis. The reference gives 1 everywhere. Use the contrast

$$
C=(R_{12}+R_{21}-R_{11}-R_{22})/2.
$$

It rises from zero to **0.995004** for the shift 1/2. This cancels additive row and column effects. The three preparation maps, twelve repeated maps and one optional analysis map total 9.6 ms at the cited conventional timings. The detector can use a fixed analysis map per row to project onto the same laboratory level.

**A weak shift has a better readout.** Define $g_i=(-1)^{i+1}v_0$. For the matching axis the amplitudes on $v_i,g_i$ after evolution are $(s+r)/2,(s-r)/2$. Project onto the two states $(v_i\pm i_{\mathrm{imag}}g_i)/\sqrt2$, where $i_{\mathrm{imag}}$ is the imaginary unit. The difference in their probabilities is

```math
Q_{ii}=-s\,\mathrm{Im}\,r=\delta T/2+O(\delta^3)
```

at fixed $n$, with zero in crossed cells. This changes sign under shift reversal while return probabilities stay even. At shift 0.01 and $n=6$ the phase-sensitive difference is **0.066594** against a return deficit of **0.001110**. This advantage costs phase calibration. The [numerical check](bench.txt) compares direct sixteen-component evolution with both formulas.

## 4. What could fool the test?

**A basis mismatch can erase the entire effect.** Suppose the final propagator alone is conjugated by a permutation swapping labels 13 and 1, and 11 and 2, where bit $j$ has weight $2^j$. All final eigenvalues remain correct. The two prepared states now act as single-bit inputs in the readout basis. Both return perfectly for every tested time, even with the shift. This is why independently matching only eigenvalues per map fails. Use common-basis control or explicitly compensate every change of basis.

**Control fidelity is a separate measurement.** Under an illustrative independent depolarizing model with pure-state fidelity 0.982 per full map, the sixteen-map contrast is multiplied by $(1-16(1-0.982)/15)^{16}$, leaving about 0.730. Randomized benchmarking alone does not justify this noise model. Repeat with independently optimized waveforms, reference and shifted runs, known input superpositions and direct checks on leakage and phase. A setting-dependent coherent error can imitate a shift. Retain all outcomes, including failures, and specify how loss enters the denominator before collecting data.

**How precise must the experiment be?** Prespecify one primary endpoint per experiment. Assume independent bounded readings in $[0,1]$ with $N$ runs per cell. One fresh ensemble can count as one run. A shared field error defeats counting atoms as independent repeats. If every cell mean differs from its predicted value by at most $b$, the systematic allowance for either contrast is $2b$. Applying Hoeffding's inequality to the weighted sum gives these separate two-sided 95% sampling radii.

| Endpoint | Radius | Illustrative design | Radius plus bias allowance | Half the ideal separation |
|---|---|---|---:|---:|
| Static difference at 21.5 | $\sqrt{\log(40)/N}$ | 5,000 per arm, $b=0.01$ | 0.04716 | 0.04927 |
| Three-turn $C$ at $n=6$ | $\sqrt{\log(40)/(2N)}$ | 200 per cell, $b=0.05$ | 0.19603 | 0.49750 |

These are conditional design thresholds. The bias allowances need independent verification. They do not follow from the cited experiments. No multiplicity adjustment is included for additional endpoints. The repeated-time curves and sign reversal provide cross-checks. A failure to distinguish the programs would first question control, encoding and readout. A success would demonstrate sensitivity to these programmed alternatives. Discrete returns alone cannot uniquely recover an unknown continuous Hamiltonian or replace R156's general moment test.

Run **python bench.py** beside [check.py](check.py) with Python 3.10 or later. Both scripts use only the standard library.
