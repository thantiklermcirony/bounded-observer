# Independent numerical check of the two phase-source bounds

**Bounded Observer · R343 · Audit of the 122-point example**

[Audit program](audit.py) · [Report](audit.txt) · [Printed data and provenance](../Inside-R341/Sources.md)

This replay uses the archived witnesses but no fitting code, phase tables, probability predictions or verification routines from the primary calculation. It implements a second floating-point route. The directed checks in [copies.py](copies.py) and [relative.py](relative.py) remain the quantitative certificates.

## Inputs and what the bounds mean

Each spin is an equatorial pure state $(|0\rangle+e^{i\phi}|1\rangle)/\sqrt2$. The absolute model supplies identical copies with a fixed measurement reference. The relative model supplies two independent product registers at angles $\theta+\phi$ and $\theta$. Its effect is invariant under a common phase change. Register sizes and the binary effect are fixed across the scan. All 122 processed probabilities must be matched within three printed error bars at every point.

| Model | Excluded by numerical lower bound | Achieved by numerical upper bound |
|---|---|---|
| Absolute | 1034 copies need over 3.02297 bars | 1035 copies fit within 2.99921 bars |
| Relative | 4137 spins under any fixed split need over 3.00297 bars | Two registers of 2069 fit within 2.99942 bars |

A successful smaller machine could ignore additional copies. In the relative model, adding a spin to one register and ignoring it preserves invariance. Hence the exclusions apply downwards. These conclusions are specific to the stated preparations, operations, printed angles and tolerance. The numbers do not measure the spin counts used by the laboratory.

## How the checks differ

For the absolute model form the symmetric-basis amplitudes directly. For each input angle the entry at excitation count $h$ is

```math
\sqrt{2^{-n}\binom nh}\,e^{i(h-n/2)\phi}.
```

For the upper test write the resulting array of columns as $J R$ by thin QR factorization. Transform the supplied yes matrix $Y$ to the effect $(R^{-1})^\dagger YR^{-1}$ in the orthonormal basis $J$. Check its eigenvalues and apply it to every input.

For either lower test the supplied weights determine a Hermitian sum of signed input density matrices. The maximum weighted yes probability over all effects is the sum of its positive eigenvalues, since the effect can project onto its positive eigenspace. The script computes this sum in the QR basis independently of the supplied dual matrix, and compares with the dual matrix bound. For a relative input take $\theta=-\phi/2$ at each point, allowed by the invariance assumption. Swapping basis labels on the second register turns its negative half-angles into positive half-angles up to global phase. The unrestricted optimization for these aligned inputs is a relaxation, so a failure there also rules out the invariant task for any split.

For the relative upper test form each total-excitation sector $r$ directly. Its columns have entries

```math
2^{-m}\sqrt{\binom mh\binom m{r-h}}\,
e^{i(h-r/2)\phi}.
```

The active basis consists of the actual excitation pairs $(h,r-h)$. A common rotation changes all entries of a sector by the same phase. Set $X$ to the sector array at the ideal grid, $Y$ to the array at the printed angles and $J=X(X^\dagger X)^{-1/2}$. Use the fixed effect $J E J^\dagger$ with the supplied even or odd matrix $E$ for this sector. The computation forms $J^\dagger Y$ directly and sums the yes probabilities over the sectors. It does not fold frequencies, replace the printed angles by the ideal grid in the input, or pair complementary sectors. It checks $|r-m|\le320$ and takes the effect zero elsewhere. The tail has probability below $10^{-20}$ by the fair-coin concentration bound. The primary proof keeps a slightly narrower window with its own tail allowance.

From the R343 folder run **python -B audit.py PATH_TO_R341**. A second argument can specify a separate witness directory. The script uses NumPy with assertions enabled.

