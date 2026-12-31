# One finite room and one binary record

[What is certified](README.md) · [Three labels](Three.md) · [Four labels](Four.md) · [Simulation](rooms.txt) · [Exact binomial checks](counts.txt)

This test needs the correct **list of possible paths**. It does not require the phases to be sampled from an ideal real distribution, a stored record of all paths, or an independently measured cubic displacement moment. A path list is genuine physical information.

## The finite representation

Suppose each input column of a fixed lossless device has coherent outputs $V(k)=\sum_{n\in S}V_n e^{in\cdot k}$. The input under test has dimension $d$ and the columns form an isometry at every phase. The target $U$ has the same support allowance. Use a finite abelian group $G$ of positions with homomorphism $\pi:\mathbb Z^3\to G$ one-to-one on $S$. A localized launch sends label $n$ to position $\pi(n)$. Unitarity follows by Fourier diagonalization over the characters of $G$ whenever the full device is unitary on the torus. Every distinct allowed arrival in a tested column then has its own position.

| Device | $d$ | Allowed displacement set $S$ | Position map | Full dimension before reference |
|---|---:|---|---|---:|
| One column | 1 | $`\{0,e_1,e_2\}+\{0,e_3\}`$ | $(n_1+2n_2\bmod 3,n_3\bmod 2)$ | $6\cdot3=18$ |
| Two-column block | 2 | $`\{-1,0,1\}^3`$ | $n\bmod 3$ in each coordinate | $27\cdot4=108$ |

Both maps use exactly $|S|$ positions, the smallest possible for distinct labels. We do not infer that every test needs that many positions. For the second device, replacing any one side by two positions creates an exact ambiguity. Reflect its corresponding phase $k_j\mapsto-k_j$. This reverses the winding, while the **entire** periodic matrix agrees because $0$ and $\pi$ are fixed modulo $2\pi$. Every number of repetitions of that matrix, even with controls between uses, remains indistinguishable. [The direct replay](rooms.py) checks all three reflections.

**Internal timing.** The four-label table of [Four](Four.md) has consecutive factors
$$
 G_0=D(Z_z)R(-t),\qquad G_1=D(Y_y)R(-b),\qquad
 G_2=R(t)D(X_x)R(b).
$$
With the reversible transition $T|j,\psi\rangle=|j+1\bmod 3,G_j\psi\rangle$, its third power from phase zero implements the table and restores the clock, on every output. The 324-dimensional finite matrix is checked directly. This still requires an initialized phase and readout at the specified return. The same construction schedules the finite gates of the larger cone device with a correspondingly larger clock.

## Decision rule

Prepare the localized launch, maximally entangling its $d$ input labels with an untouched reference for $d=2$. Apply the candidate once, then a **separately calibrated** inverse target on the full output and positions. Test return of the entire starting state including reference. Count every attempt. An equivalent procedure projects directly onto the known target output. The return probability is
$$
 p=\left|\frac1d\sum_{n\in S}\mathrm{tr}(U_n^\dagger V_n)\right|^2 .
$$
This probability concerns the full comparison. The selected pair has its own separate return probability. The correct target has return one even when most of its raw outputs lie outside the selected pair.

Suppose the target's selected amplitudes have least singular value at least $\Delta$ everywhere, using column length for $d=1$. A candidate with any selected zero or rank loss, or with a different winding, must obey
$$
 p\le \left[1-\frac{1-\sqrt{1-\Delta^2}}{d|S|}\right]^2 .
$$

**Proof.** Choose a constant phase on $V$ making the overlap real nonnegative. This does not affect the index. The total squared Frobenius discrepancy of the coefficients is $2d(1-\sqrt p)$. At every phase the squared operator discrepancy is at most $|S|$ times this by Cauchy–Schwarz. If the straight interpolation of selected blocks were nonsingular throughout, its winding would be preserved. So for some phase and unit input the selected components of the two outputs cancel in a convex combination. Their mutual real inner product is nonpositive. The contribution from the remaining outputs is at most $\sqrt{1-\Delta^2}$ since the first has selected norm at least $\Delta$ and the other is a unit vector. The full squared discrepancy is therefore at least $2(1-\sqrt{1-\Delta^2})$. Combine the bounds.

Use independent launches and a separately warranted bound on absolute error of the binary return probability. Declare agreement of the winding if **at most three returns fail**. A miss is inconclusive.

| Model | $\Delta^2$ | Null return at most | Error allowance | Launches | False declaration below | Power at ideal target above |
|---|---:|---:|---:|---:|---:|---:|
| Three labels | $1/9$ | 0.98103 | 0.001 | 600 | 0.55% | 99.66% |
| Four labels | $(2-\sqrt2)/4$ | 0.99719 | 0.0002 | 4,000 | 0.75% | 99.09% |

The risks are per preselected test. [counts.py](counts.py) rounds the null upwards, adds the error allowance and evaluates the probability of zero to three failures by exact rational arithmetic. It subtracts the allowance from perfect return for the power check. These are design calculations. Noise, state preparation, the inverse, timing and detector bias have to fit the stated budget. A shared error in the forward and inverse devices can defeat the test if it invalidates calibration.

## What cannot be inferred internally

A finite cyclic matrix alone does not determine its lift. Even for a large room of side $L$, replacing $x$ by $(1+L)x$ in a winding-one family produces the identical finite periodic device, with new winding $1+L$ on the continuous labels. More strongly the degree-zero construction of [Balance](Balance.md) can match any finite menu with a larger support. The initial path bound cannot be proved from these returns alone. It is justified here by an explicit gate and clock construction. This is different from asking an unknown system to certify its own microscopic reach by sampling its low outputs.

The eight-state [cone construction](Cones.md) uses a larger support. The two tests here do not certify that device. See [its own finite witness](Witness.md).
