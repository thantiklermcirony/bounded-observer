# The Thirty-Fourth Carrier

Research draft 10.0 prepared for Daniel John Murray's Bounded Observer project. 19 December 2026.

Start with paper.pdf. Pages 2–3 distinguish a functioning memory from a carrier protected against emission. Pages 4–7 give the complete example, including the proof of the 33 to 34 change. Pages 8–9 derive the energy inequality from shared recoil and explain the experimental limitation. Pages 10–14 prove the conditional result for finitely many wave components. Pages 15–18 give finite tests, a literature comparison and a counterexample. Page 19 lists the sources.

## How to interpret the result

The original finite matrix law permits an observer to detect a surplus and return to service. The surplus comes from a prepared moving source. A fully closed cycle restores the energy as well as the state. No vacuum work is claimed.

The stronger result assumes that coasting carriers have a smooth locally positive definite energy Hessian, that independent copies can share recoil, and that a whole family of regular radiation configurations is kinematically excluded for all group sizes. It also requires limiting velocities that attain the maximal projected wave speeds in six senses, both signs of three linearly independent axes. For the classification we take a homogeneous continuous model with finitely many internal wave components and an affine Hermitian generator. Each tested charge block has both signs somewhere. Pair tests must cover arbitrary momenta within those blocks. Six limiting velocities do not mean six observations suffice to establish the theorem.

The analytic argument distinguishes these premises from the existence of a bounded record. The number 34 describes one ideal model at momentum 3 per carrier with a charged pair. Neither that number nor the numerical agreement in the simulated waves is independent evidence that nature chooses the premises. No new hardware data, detector events or scattering amplitudes are included.

## Repeat the numerical work

Unpack in a new directory. The tested versions were Python 3.12.14, NumPy 2.3.5 and ReportLab 4.4.9. Only the plots require ReportLab. Keep assertions on and run the following from the unpacked directory.

    python -m pip install numpy==2.3.5 reportlab==4.4.9
    python observer.py
    python threshold.py
    python copies.py
    python axes.py
    python bench.py
    python diagrams.py

Each of the first five scripts following installation prints PASS and regenerates a table. Compare with the corresponding *-run.txt. The sixth script regenerates carriers.pdf, memory.pdf, thresholds.pdf and many.pdf. The scripts import definitions from one another. Keep the files together and run them in this order.

| Program | Rows | Check |
|---|---:|---|
| observer.py | 15 | The six stages of a 144-state gate, conserved quantities, a stationary clock history, the effect of keeping an external record, and 31 repeated changing cycles at each setting. |
| threshold.py | 26 | Rational brackets for single and pair thresholds, a separate numerical optimization, explicit noncollinear balanced events and unweighted state density. No detection efficiency or transition rate enters this density. |
| copies.py | 180 | Ten per-carrier momenta and 18 group sizes. Optimizes the transfer and separately tests a fixed transfer of 10 with equal and opposite sideways kicks in even groups. Zero in the internal first-count function is printed as never. |
| bench.py | 6 | Rational certificates for 33 versus 34, and the momentum 15 configuration for 34. The last two rows use published beam and photon energies in GeV. The speed differences are dimensionless threshold estimates. |
| axes.py | 162 | 144 finite polynomial comparisons and 18 controls for a slower third axis. Each finite interval uses the full set of sampled signed frequencies. Additional console checks recover the matrix parameters in a rotated basis and predict 12 diagonal projections using axis velocities alone. |

For the accelerator scales see Hohensee et al. at https://arxiv.org/abs/0904.2031 and CODATA 2022 at https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf . These are summary inputs from the literature. No raw event data were analyzed.

To typeset the paper with an installed TeX distribution, run this twice after generating the figures.

    pdflatex -interaction=nonstopmode -halt-on-error paper.tex

## Mathematical verification

Four Lean files contain 28 selected results. Use Lean and Lake with the toolchain and Mathlib revision pinned by the files in the archive. Dependency preparation may require network access. The preparation run used the corresponding installed Mathlib build.

    lake update
    lake exe cache get
    lake env lean Memory.lean
    lake env lean Crowd.lean
    lake env lean Sharing.lean
    lake env lean Prices.lean

Compare the *-audit.txt reports. Memory checks nine results on the cyclic gates, energy estimates and tags. Crowd checks eight results on bounds, exact arithmetic for the 34-carrier event and finite recoil. Sharing checks four statements including the intermediate value construction when given the curvature and continuity bounds. Prices checks seven statements including the real quadratic rigidity argument and the charge-offset example. No extra proof assumptions or unfinished declarations were found in the audits. Interpret every theorem subject to its written hypotheses. The matrix classification, spectral interpretation and physical accessibility arguments remain on paper.

## Integrity

The package includes the complete sources, two-run validated tables and logs, the paper and four vector figures. Repeated runs of the five numerical programs agreed on the same machine. Floating-point details may vary with libraries and hardware. The file SHA256SUMS.txt covers every other archive entry. Check it before regenerating any files, for example with GNU coreutils.

    sha256sum -c SHA256SUMS.txt
