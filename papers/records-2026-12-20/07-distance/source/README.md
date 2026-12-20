# How Far Apart Are Two Records?

Research draft 7.0 prepared for Daniel J. Murray's Bounded Observer project, 19 December 2026. Start with paper.pdf. Page 1 gives the harbour example, pages 6–7 give the sharp count for scalar information, and page 19 states the independent physical test. The figures are embedded in the paper.

## Read the conclusions with their conditions

The sharp count refers to the correction to half the scalar curvature of a statistical metric at a point in three dimensions. The visible frame is known. All hidden conditional first derivatives vanish at that point. Each query returns one exact limiting coefficient D(u,v) from the difference between two affinities, one full and one coarse. A coarse observer without access to those full comparisons cannot obtain it. Eight are sufficient and necessary for arbitrary families in this model. The lower bound uses a deterministic worst-case adversary in Section 6. It does not count shots, raw probabilities, finite-step contrasts or adaptive approximate estimates. Nine resolve three sectional corrections. No optimality claim is made for that task.

The evolution tables use a separate cost and a common step. They identify directed influences under the stated dynamical and preparation assumptions. A link need not encode a physical length. The static-clock tests assume the Lorentz proper-time law. The two qubit circuits deliberately implement the comparison between two designed alternatives. None of the files contains processor data, observations of spatial curvature, or a derivation of Einstein's field equation from positivity alone.

## Reproduce the calculations

Unpack into a new folder. Save an untouched copy if you want to compare the regenerated files. Run from the folder containing the scripts. The tested environment was Python 3.12.14 with NumPy 2.3.5. ReportLab 4.4.9 is needed only for regenerating the figures. No circuit service, account, network or device is used by the calculations. Leave Python assertions enabled.

    python -m pip install numpy==2.3.5 reportlab==4.4.9
    python twins.py
    python eight.py
    python nine.py
    python circuits.py
    python relay.py
    python quantum.py
    python exact.py
    python shots.py
    python radar.py
    python reunion.py
    python diagrams.py

Each of the ten test programs finishes with PASS. The packaged *-run.txt files are console captures. Random seeds are fixed. Small differences in floating-point outputs or linear algebra across operating systems and libraries are expected. Two runs in the preparation environment were compared byte for byte for the tables, circuit files and test logs. PDF creation dates may change.

| Program | Key output | Check |
|---|---|---|
| twins.py | twins.csv and two 19-row overlap matrices | Sections 2, 3, 7, 8. The first three columns of each overlap file label settings at step 0.05. B0 through B18 follow the same ordering. |
| eight.py | eight.csv | Section 5. Eight-pair operator identity and 130 finite-step estimates with both signs. Imports nine.py and twins.py. |
| nine.py | nine.csv | Three plane corrections on 26 families at five step sizes, also compared with a 14-direction design. |
| circuits.py | circuits.csv and 12 OpenQASM 2 files | Section 9. Simulates the emitted gate text in basis order q1 q0. Centre, same, cross and reverse pairs at three settings. The trials95 column counts ideal trials to see at least one nonreturn, blank if impossible. |
| relay.py | relay.csv | Sections 10–11. Rational inversion of 52 cases. Only the four six-site cases are tabulated. |
| quantum.py | quantum.csv and oneport.csv | The 64-state tetrahedral dictionary, signed transfer and single-receiver recovery. Absolute phase has no physical significance. |
| exact.py | exact-run.txt | Section 13. Integer verification with denominators tracked separately. This rational witness and the numerical chain in shots.py use different gate angles. |
| shots.py | shots.csv | Section 14. Forty simulated data sets at each of five budgets in each of two cases. Each budget is per preparation and duration. Imports quantum.py. |
| radar.py | radar.csv | Section 16. Two locations, 12 anchors, three readouts and three propagation or detector conditions. Indices start at zero. |
| reunion.py | reunion.csv | Section 17. Two locations, ten directions and eight scales, with opposite gates paired. Imports radar.py for the synthetic metric and comparison values. |

## Check the selected algebra

The Lean toolchain and Mathlib revision are pinned in lean-toolchain and lakefile.toml. With elan and Lake installed, run the following from this folder. Initial dependency setup may download Mathlib and its build cache. The preparation checks used the installed Mathlib build at the pinned revision.

    lake update
    lake exe cache get
    lake env lean Hidden.lean
    lake env lean Pair.lean
    lake env lean Local.lean
    lake env lean Relay.lean
    lake env lean Phase.lean
    lake env lean Echo.lean

Compare output with the six *-audit.txt files. The 54 audited declarations use the usual logical axioms listed there. No placeholder proof or project-specific axiom is used. Hidden covers weighted algebra and bounds (13), Pair covers directional, pair and circuit identities (9), Local covers the eight and nine comparisons, two radii and the reunion factorization (4), Relay covers affine recovery (5), Phase covers commutation and uniqueness up to phase (3), and Echo covers calibration and contraction (20). These are selected steps. The differential geometry, adaptive lower bound and genericity proof are written arguments. No formal proof of the physical hypotheses is claimed.

## Rebuild and verify

Run pdflatex -interaction=nonstopmode -halt-on-error paper.tex twice with a recent LaTeX distribution and Latin Modern installed. The four supplied figure PDFs allow rebuilding without ReportLab. To check the original download before rerunning programs, compare SHA256SUMS.txt to the unpacked files, for example with the following command where GNU coreutils is installed.

    sha256sum -c SHA256SUMS.txt

Background sources and the relation to earlier working drafts are given in Section 19 of the paper.
