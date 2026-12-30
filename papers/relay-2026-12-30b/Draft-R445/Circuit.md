# What happens if we skip the switch?

**Daniel John Murray · Bounded Observer R445 · Synthetic checks**

[Theorem](Main.md) · [Two lists](Sampling.md) · [Calculation](fourier.py) · [Output](fourier.txt)

Two register uses need to act like independent choices. If the label drawn at launch is used for both, each use can look correct in isolation while the combined experiment is wrong.

The [calculation](fourier.py) uses a two-qubit laboratory with a reproducible complex control. The second qubit is the port. For each specified interaction it computes the ideal surviving density matrix and the new warning block after every visit. A separate calculation expands the plan of marked visits, the single shared threshold, the marker records and the physical program register. It compares both blocks at every time. Earlier warning blocks are frozen.

For this finite check take $H=\lceil N/2\rceil$. Switch when elapsed visits plus recorded ones first reaches $H$. The first segment lasts at most $H$ visits. The second has at most $N-\lceil H/2\rceil$ visits. With rank $r=2^H$ and program dimension $m=\max(r,2^{N-\lceil H/2\rceil})$, binary digits of the current label can supply every sign string for that segment. There is no list compression in this test. It uses a finite split depending on recorded outcomes to stress the gate at different times.

Unmarked steps apply a diagonal unitary with entries $1$ and $e^{-i\theta}(c'+i\omega\sqrt{1-c'^2})$, for a fair sign $\omega$. Averaging that sign gives the unmarked channel. At the switch the Fourier operation acts on the label alone. A separate array index represents the sum over launch columns for the density matrix calculation. It costs no second physical register. Different plans, marker histories and threshold cells are summed incoherently, as happens on tracing their orthogonal labels.

For the four cases, the largest absolute discrepancy in any tested matrix entry was below $3\times10^{-12}$ with the Fourier gate. Omitting it gave errors from about 0.0062 to 0.0785. In the equal dimension and rank examples, both individual label distributions remain uniform when the gate is omitted. The missing independence matters. In the unequal example the second list also loses access to some labels. These are matrix entry differences, with no optimization over final measurements.

The [hard cutoff calculation](Limit.md) is separate. It proves a positive minimum excess for one specified event using rational arithmetic. The [Lean file](Marker.lean) checks the scalar marker constraints, reconstruction, a drift inequality and the allocation of the two rates. The asymptotic sampling, operator arguments and the causal minimization are written proofs for review.
