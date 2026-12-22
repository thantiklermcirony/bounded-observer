# Reproducing the internal comparison and clock predictions

[Guide](README.md) · [Interactive calculation](index.html) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Extract all folders together and enter Measurement. The initial guide and chart work offline. The calculations were run with Python 3.12.14 on Windows, assertions enabled. The numerical dependencies used here were

    python -m pip install numpy==2.3.5 scipy==1.17.0 python-flint==0.9.0 numba==0.63.1 llvmlite==0.46.0 mpmath==1.3.0
    python -B verify.py
    python -B verify.py --lean --full --previous

Set OPENBLAS_NUM_THREADS and OMP_NUM_THREADS to 2 to reproduce the tested setup. The Lean option uses Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e with its compiled dependencies on LEAN_PATH.

The default checks include all available manifest hashes, chapter link destinations, the protocol and sampler fingerprints, 538 distinct stream seeds, histogram totals, spin block dimensions, analysis of stored data, chart values, numerical rankings and Lean log checks. The full option also repeats the small-system controls, energy predictions, sharing probabilities, length fits, continuum equations, response calculations, and **one complete stream from each simulation method**. The verifier uses exact text comparisons in the tested environment. Library, processor or rounding differences may affect numerical outputs, especially long Monte Carlo streams. The Lean option independently recompiles both files with warnings treated as errors. The previous option runs the default [Charge verifier](../Charge/verify.py). The remaining older chapters have their own instructions.

## Audit trail

| Contents | What to check |
|---|---|
| [Initial plan](Plan.md) · [sampler](worms.py) · [settings](simulate.py) | The plan covers the first charge comparison. Exploration used separate seeds. The later comparisons, ratios, follow-ups and diagnostic thresholds were developed during analysis. This was not externally preregistered or blind. |
| [Charge calculation](analyze.py) · [results](analyze.txt) · [predictions](predict.py) · [levels](predict.txt) | 108 main streams and 18 changed tilts. Energy levels reuse the [earlier phase enclosure](../Charge/finite.py). The probability ratio is exact in equilibrium. Estimated costs have finite sample and model errors. |
| [Small systems](controls.py) · [results](controls.txt) · [length fit](ruler.py) · [results](ruler.txt) | Transfer and quadrature checks, then a test of the proposed energy-dependent change of length. |
| [Two rings](pair.py) · [probabilities](pair.txt) · [connected range](inside.py) · [reconstruction](inside.txt) | Separate conditional questions for transfers of one and two, followed by a new sample of every center through 16. One missing side count in the original data and both origin follow-ups are included. |
| [Dilation](response.py) · [response](response.txt) · [ratio](shape.py) · [comparison](shape.txt) | Paired sizes and a change of ordering predicted by the two collision laws. The last two lines use the repeated large rings. An undefined split is kept as nan. |
| [Spin ruler](size.py) · [first runs](size.txt) · [longer analysis](recheck.py) · [results](recheck.txt) | Independently seeded spin estimates. The larger widths use twice the spatial sites at the same time extent. This differs from the charge dilation, which doubles both dimensions. |
| [Continuum calculation](scale.py) · [output](scale.txt) · [sources](Scale.md) | Checks the numerical interpretation of a published discrepancy. The older raw data are unavailable here. |
| [Reconstruction](Sharing.lean) · [log](Sharing-log.txt) · [probabilities](Canonical.lean) · [log](Canonical-log.txt) | Eight checked results in each file. The formal statements cover algebraic and probability identities under explicit hypotheses. The physical interpretation, sampler, gravity model and [analytical upper bound](Upper.md) are separate arguments. |

## Simulation records

The charge records are JSON lines with parameters, attempted step count and four successive histograms. Parameters are width, time steps, coupling, nominal inverse mass, selected charge, tilt in mass units, warm-up count, retained count, replicate index and seed. A closure includes a rejected start. The 426 charge streams have 113,112,000 retained closures in total. The 112 spin records contain parameters, lags and block averages for cluster size and seven correlation estimates. They cover 49,920,000 retained cluster updates. Successive updates are correlated. Neither total represents independent trials.

| Run | Streams | Records and generator |
|---|---:|---|
| Initial charge | 108 | [streams.txt](streams.txt) · [simulate.py](simulate.py) |
| Changed tilts | 18 | [offsets.txt](offsets.txt) · [offsets.py](offsets.py) |
| Doubled boxes | 54 + 18 | [dilate.txt](dilate.txt) · [dilate.py](dilate.py) · [large.txt](large.txt) · [large.py](large.py) |
| Repeated sparse rows | 12 | [retune.txt](retune.txt) · [retune.py](retune.py) |
| Connected comparisons | 204 + 12 | [interval.txt](interval.txt) · [interval.py](interval.py) · [origin.txt](origin.txt) · [origin.py](origin.py) |
| Independent spins | 32 + 32 + 48 | [clusters.txt](clusters.txt) · [clusters.py](clusters.py) · [double.txt](double.txt) · [double.py](double.py) · [longer.txt](longer.txt) · [longer.py](longer.py) |

To regenerate **every** recorded stream, run these commands in Measurement with the separate unused filenames shown and compare each output to the named original above. The generators refuse to overwrite an existing file. Full generation uses several CPU threads and may take considerably longer than verification. The archive does not bundle interpreters, libraries or research dependencies.

    python -B simulate.py --out fresh-streams.txt
    python -B offsets.py fresh-offsets.txt
    python -B dilate.py fresh-dilate.txt
    python -B large.py fresh-large.txt
    python -B retune.py fresh-retune.txt
    python -B interval.py fresh-interval.txt
    python -B origin.py fresh-origin.txt
    python -B clusters.py fresh-clusters.txt
    python -B double.py fresh-double.txt
    python -B longer.py fresh-longer.txt

The records are sufficient for the specified analyses. The underlying microscopic paths were not retained. The full replay verifies calculations and selected numerical streams. It does not recreate all 538 streams or independently validate the physical hypotheses.
