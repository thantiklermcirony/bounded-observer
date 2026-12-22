[All studies](../../ORDER.md) · [Original source](../../collection/Measurement/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproducing the internal comparison and clock predictions

[Guide](README.md) · [Interactive calculation](../../collection/Measurement/index.html) · [Verifier](../../collection/Measurement/verify.py) · [Manifest](../../collection/Measurement/SHA256SUMS.txt)

Extract all folders together and enter Measurement. The initial guide and chart work offline. The calculations were run with Python 3.12.14 on Windows, assertions enabled. The numerical dependencies used here were

    python -m pip install numpy==2.3.5 scipy==1.17.0 python-flint==0.9.0 numba==0.63.1 llvmlite==0.46.0 mpmath==1.3.0
    python -B verify.py
    python -B verify.py --lean --full --previous

Set OPENBLAS_NUM_THREADS and OMP_NUM_THREADS to 2 to reproduce the tested setup. The Lean option uses Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e with its compiled dependencies on LEAN_PATH.

The default checks include all available manifest hashes, chapter link destinations, the protocol and sampler fingerprints, 538 distinct stream seeds, histogram totals, spin block dimensions, analysis of stored data, chart values, numerical rankings and Lean log checks. The full option also repeats the small-system controls, energy predictions, sharing probabilities, length fits, continuum equations, response calculations, and **one complete stream from each simulation method**. The verifier uses exact text comparisons in the tested environment. Library, processor or rounding differences may affect numerical outputs, especially long Monte Carlo streams. The Lean option independently recompiles both files with warnings treated as errors. The previous option runs the default [Charge verifier](../../collection/Charge/verify.py). The remaining older chapters have their own instructions.

## Audit trail

| Contents | What to check |
|---|---|
| [Initial plan](Plan.md) · [sampler](../../collection/Measurement/worms.py) · [settings](../../collection/Measurement/simulate.py) | The plan covers the first charge comparison. Exploration used separate seeds. The later comparisons, ratios, follow-ups and diagnostic thresholds were developed during analysis. This was not externally preregistered or blind. |
| [Charge calculation](../../collection/Measurement/analyze.py) · [results](../../collection/Measurement/analyze.txt) · [predictions](../../collection/Measurement/predict.py) · [levels](../../collection/Measurement/predict.txt) | 108 main streams and 18 changed tilts. Energy levels reuse the [earlier phase enclosure](../../collection/Charge/finite.py). The probability ratio is exact in equilibrium. Estimated costs have finite sample and model errors. |
| [Small systems](../../collection/Measurement/controls.py) · [results](../../collection/Measurement/controls.txt) · [length fit](../../collection/Measurement/ruler.py) · [results](../../collection/Measurement/ruler.txt) | Transfer and quadrature checks, then a test of the proposed energy-dependent change of length. |
| [Two rings](../../collection/Measurement/pair.py) · [probabilities](../../collection/Measurement/pair.txt) · [connected range](../../collection/Measurement/inside.py) · [reconstruction](../../collection/Measurement/inside.txt) | Separate conditional questions for transfers of one and two, followed by a new sample of every center through 16. One missing side count in the original data and both origin follow-ups are included. |
| [Dilation](../../collection/Measurement/response.py) · [response](../../collection/Measurement/response.txt) · [ratio](../../collection/Measurement/shape.py) · [comparison](../../collection/Measurement/shape.txt) | Paired sizes and a change of ordering predicted by the two collision laws. The last two lines use the repeated large rings. An undefined split is kept as nan. |
| [Spin ruler](../../collection/Measurement/size.py) · [first runs](../../collection/Measurement/size.txt) · [longer analysis](../../collection/Measurement/recheck.py) · [results](../../collection/Measurement/recheck.txt) | Independently seeded spin estimates. The larger widths use twice the spatial sites at the same time extent. This differs from the charge dilation, which doubles both dimensions. |
| [Continuum calculation](../../collection/Measurement/scale.py) · [output](../../collection/Measurement/scale.txt) · [sources](Scale.md) | Checks the numerical interpretation of a published discrepancy. The older raw data are unavailable here. |
| [Reconstruction](../../collection/Measurement/Sharing.lean) · [log](../../collection/Measurement/Sharing-log.txt) · [probabilities](../../collection/Measurement/Canonical.lean) · [log](../../collection/Measurement/Canonical-log.txt) | Eight checked results in each file. The formal statements cover algebraic and probability identities under explicit hypotheses. The physical interpretation, sampler, gravity model and [analytical upper bound](Upper.md) are separate arguments. |

## Simulation records

The charge records are JSON lines with parameters, attempted step count and four successive histograms. Parameters are width, time steps, coupling, nominal inverse mass, selected charge, tilt in mass units, warm-up count, retained count, replicate index and seed. A closure includes a rejected start. The 426 charge streams have 113,112,000 retained closures in total. The 112 spin records contain parameters, lags and block averages for cluster size and seven correlation estimates. They cover 49,920,000 retained cluster updates. Successive updates are correlated. Neither total represents independent trials.

| Run | Streams | Records and generator |
|---|---:|---|
| Initial charge | 108 | [streams.txt](../../collection/Measurement/streams.txt) · [simulate.py](../../collection/Measurement/simulate.py) |
| Changed tilts | 18 | [offsets.txt](../../collection/Measurement/offsets.txt) · [offsets.py](../../collection/Measurement/offsets.py) |
| Doubled boxes | 54 + 18 | [dilate.txt](../../collection/Measurement/dilate.txt) · [dilate.py](../../collection/Measurement/dilate.py) · [large.txt](../../collection/Measurement/large.txt) · [large.py](../../collection/Measurement/large.py) |
| Repeated sparse rows | 12 | [retune.txt](../../collection/Measurement/retune.txt) · [retune.py](../../collection/Measurement/retune.py) |
| Connected comparisons | 204 + 12 | [interval.txt](../../collection/Measurement/interval.txt) · [interval.py](../../collection/Measurement/interval.py) · [origin.txt](../../collection/Measurement/origin.txt) · [origin.py](../../collection/Measurement/origin.py) |
| Independent spins | 32 + 32 + 48 | [clusters.txt](../../collection/Measurement/clusters.txt) · [clusters.py](../../collection/Measurement/clusters.py) · [double.txt](../../collection/Measurement/double.txt) · [double.py](../../collection/Measurement/double.py) · [longer.txt](../../collection/Measurement/longer.txt) · [longer.py](../../collection/Measurement/longer.py) |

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
