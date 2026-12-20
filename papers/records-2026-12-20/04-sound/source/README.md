# How the Star Answers

Daniel J. Murray's Bounded Observer project, independent research draft prepared for review, 19 December 2026.

Start with paper.pdf. The opening page gives the question. Section 4 contains the acoustic reconstruction formula. Section 6 revisits the strong comparison model in When the Clocks Move. Section 8 isolates the hidden-channel loophole. Section 10a gives a short six-qubit demonstration. All numerical and circuit records are synthetic. No earlier kit is required.

## Scope

The argument assumes the spherical geometric and radial mass laws, comoving clock prescription, conserved particles and a barotropic equation of state. The anomaly f is an algebraic function of q, U, R, M. These assumptions exclude spatial derivatives in f, history and extra fields. The path uses a family of preparations, and the rest argument requires a regular momentarily resting profile, or an independent zero baseline.

The microscopic argument assumes two actual acoustic branches, a local translation-invariant unitary update on a frozen one-dimensional patch, and an identification of site and tick scales with physical units. It does not derive this correspondence. A third channel at a different phase gives an explicit counterexample to the claim that bounded unitarity alone forces acoustic reciprocity. The measurement bound additionally requires a visible pair at zero wave number, the stated range and drift bounds, full visible collection, calibrated preparations and independent trials. See sections 9 and 10 before interpreting the numerical budgets.

The two supplemental routes have separate premises. The splicing bound assumes independently replaceable histories at fixed coefficients and a bounded range of output rates. The frame argument assumes a common linear radial stress rule across stress and boost calibrations. Neither follows from finite capacity alone.

## Repeating the numerical records

Reference environment for the wave and shell studies was Python 3.12.14 on Windows with NumPy 2.3.5 and ReportLab 4.4.9. Run in a copy of the extracted folder with assertions enabled. Tables, diagrams and circuit programs are regenerated locally. The original text logs under *-run.txt are supplied for comparison. Small platform-dependent floating-point differences are expected.

    python -m pip install numpy==2.3.5 reportlab==4.4.9
    python pulses.py --csv traces.csv
    python inverse.py
    python scan.py
    python walks.py
    python loss.py
    python cuts.py
    python diagrams.py

* pulses.py evolves the finite linearized shell stencil and verifies its differentiated coefficients by a complex step. The discretization uses a periodic uniform patch in proper distance. The 4096-cell traces at five times are included. The alternating mode grows for the outward rival. This is an important limit on the numerical construction.
* inverse.py integrates the signed peak speeds at four independent frozen states. The transfer coefficient is used to generate each simulated data set, and the estimator infer reads only peak data, known quadrature nodes and the endpoint. path.csv contains the peak data. The experiment is in-model validation.
* scan.py uses star_motion.py, included unchanged from the previous kit. The latter is a dependency and need not be run directly. scans.csv contains selected material labels and times. flags.csv contains every flagged face and time in these runs. The scan applies the continuum symbol to stored finite-grid states. It does not demonstrate convergence at a free boundary.
* walks.py checks unitarity, finite support, Fourier phases, the real-space circuit and packet motion. bands.csv records phase slopes. The waves in these walk examples match a principal symbol, not an entire nonlinear star.
* loss.py computes the integrated loss, annulus estimate and statistical budgets. loss.csv contains the simulated family. A large loss can exist at zero acoustic drift. A missing result cannot be used to infer an anomalous work term.
* cuts.py checks the boost formulas on rational examples, exhausts the finite sharpness example over every word through r=7 and tests a delayed one-bit counterexample. The 2r factor is attained by r left sites paired with r right sites. With c=h, d=hD, give the left site command minus its bit and the right site command its bit. The left response is D times the right bit and the right response is minus D times the left bit. Setting every bit to one gives prefix 2rhD while each pair balances.

## Six-qubit demonstration

Use a separate Python environment for this optional test. Reference versions were Qiskit 2.6.3 and NumPy 2.5.5.

    python -m pip install qiskit==2.6.3 numpy==2.5.5
    python echo.py

The twelve .qasm files are plain OpenQASM 2. Each name specifies the walk (pair or hidden), input (0 or 1) and variant (one, echo, tag). The program parses each file, removes only its final measurements, and computes the ideal statevector. It verifies amplitudes against a separate real-space model for one tick and probabilities against the interference formulas for returns. No device or account is accessed.

Read bit strings in echo.csv as q5 q4 q3 q2 q1 q0. The low pair is the channel. The next pair is position mod 4. q4 is scratch and q5 is the tag. For a one-step test count q1=1 as outside the visible pair, checking separately that channel 3 is unoccupied. For either return test sum the two probabilities whose last five bits are all zero, ignoring the flag. The echo includes reversal of input preparation. The tagged circuit copies q1 to q5 before reversal. No mid-circuit readout is necessary. Hardware noise, compiler simplifications, preparation and readout would require additional controls before any physical interpretation.

## Formal checks

The toolchain is leanprover/lean4:v4.37.0-rc2 with mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The checks used a locally installed build at that revision. With elan and lake, initialize dependencies using the pinned configuration. The first two compiled local modules are needed for Bridge.lean.

    lake update
    lake exe cache get
    lake env lean -o Acoustic.olean Acoustic.lean
    lake env lean -o Index.olean Index.lean
    lake env lean Cut.lean
    lake env lean Frames.lean
    lake env lean Rest.lean

For the final check make sure the current directory is on the Lean path as well as mathlib. In PowerShell use the following in the same directory.

    $env:LEAN_PATH = (Get-Location).Path + [IO.Path]::PathSeparator + $env:LEAN_PATH
    lake env lean Bridge.lean

On a POSIX shell use LEAN_PATH=.:$LEAN_PATH lake env lean Bridge.lean. The supplied *-audit.txt files record 29 checked declarations with standard Lean axioms. Acoustic checks the principal algebra and derivative comparison. Index checks the extreme lag, monomial and signed integer results. Bridge joins the slope and path implications. Rest checks the zero baseline from the differentiated constraints. Cut proves the nonlinear splice bound, including the finite boundary count. Frames proves the boosted stress identities and flux selection. The Fourier reduction, complex analysis bound, physical interpretation of characteristic speeds and observational assumptions are paper arguments.

## Rebuild the paper

After running diagrams.py with its tables present, use a LaTeX installation with Latin Modern and the packages named in start.tex.

    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex

The package includes all source material for the new paper. SHA256SUMS.txt lists the original files before any local rerun. The manuscript links the background literature at the relevant claims.
