# Sources and editions for papers 01–17

[Package guide](PACKAGES.md) · [Recheck the files](CHECKS.md) · [Exact source digests](catalog.json)

These working papers were prepared for Daniel John Murray’s Bounded Observer project with OpenAI Codex assistance in analysis, mathematics, drafting and collation. Preserve the title and date printed on each manuscript. No independent review, endorsement by the source providers, clinical validation or new human experiment is claimed.

The repository uses [MIT for original code](https://github.com/thantiklermcirony/bounded-observer/blob/main/LICENSE) and [CC BY 4.0 for original text and figures](https://github.com/thantiklermcirony/bounded-observer/blob/main/LICENSE-CONTENT) within their respective scopes. Data providers retain their rights. Preserve original credits and indicate changes. The PDFs include embedded subsets of typefaces used to render the reports. The optional renderers refer to locally installed fonts.

## Which editions are here?

Sixteen papers match their original PDFs byte for byte. Paper 03 uses a revised figure on page 4. Archives 04–17 match their original ZIPs. Three smaller public editions carry the suffix **-public**. Each includes the original file digests in `ORIGINAL.sha256`, a new inventory in `MANIFEST.sha256` and an explanation above its historical README. The [catalogue](catalog.json) names every changed, omitted and added file, and records separate hashes for the public and original archives.

* **01** omits six basis arrays carrying redshift columns from the supernova catalogues. Forecasts, analysis weights, summary results and the code for reconstruction remain. Catalogue data are obtained from their providers by the optional full replay.
* **02** removes individual affect differences and sleep scores from the result tables. **03** removes per-person sleep summaries, paired scores and sorted epoch counts. The illustrations show sign totals in 02 and two group means with resampling intervals in 03. The revised rendering script for 03 is report_public.py. Neither contains raw recordings. The published protocols and file digests identify public inputs. The revised checkers work on the retained quantities. The original scripts are included for comparison.
* **16 and 17** contain predecessor ZIPs required by their verifiers. Those copies do not count as additional papers or evidence.

## Sources of observations

Cite the original release as well as the particular reanalysis. Links, methods, version details and data transformations are also documented inside each package.

**01 and 09 · Astronomical distances.** The [DESI Collaboration’s DR2 analysis](https://doi.org/10.1103/tr6y-kpc6) and [supplementary data](https://doi.org/10.5281/zenodo.16644577) underpin the distance estimates. The supplementary release specifies [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). In 09 the 13 compressed estimates and their covariance are the unchanged files from the [pinned Cobaya BAO collection](https://github.com/CobayaSampler/bao_data/tree/bb0c1c9009dc76d1391300e169e8df38fd1096db/desi_bao_dr2). The model comparisons are new calculations. Credit the DESI Collaboration and consult its [acknowledgements and terms](https://data.desi.lbl.gov/doc/acknowledgments/). The [Dark Energy Survey release](https://github.com/des-science/DES-SN5YR) supplies the external supernova inputs for [DES-Dovekie](https://arxiv.org/abs/2511.07517) and [DES-SN5YR](https://arxiv.org/abs/2401.02929).

**02 and 03 · Separate studies of reports, choices and signals.** The affect and trust analyses use the studies by [Vanhasbroeck and colleagues](https://doi.org/10.1080/02699931.2021.1891863) and [Aidenberger and colleagues](https://doi.org/10.1371/journal.pone.0232674). Their source archives are external. The sleep analyses contain information from [Sleep-EDF Database Expanded 1.0.0](https://physionet.org/content/sleep-edfx/1.0.0/) by Bob Kemp and colleagues, available under the [Open Data Commons Attribution License 1.0](https://opendatacommons.org/licenses/by/1-0/). Cite [Kemp et al.](https://ieeexplore.ieee.org/document/867928/) and [PhysioNet](https://doi.org/10.1038/s44360-026-00096-z). The two papers reuse parts of one archive. Neither measures experience during sleep.

**03 · Other inputs.** Aggregate reset counts are derived from [Cao and colleagues](https://doi.org/10.5281/zenodo.22719098), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The evidence ledger records the counted channels, transformations and other sources, including [NASA Kepler](https://archive.stsci.edu/kepler/), [SILSO, World Data Center, Royal Observatory of Belgium, Brussels](https://www.sidc.be/SILSO/), and the University of Glasgow’s driven bead data. Original recordings remain with the providers.

**03, 05 and 08 · Water levels.** Credit the [NOAA Center for Operational Oceanographic Products and Services](https://api.tidesandcurrents.noaa.gov/api/prod/). Its [terms](https://tidesandcurrents.noaa.gov/disclaimers.html) describe the public-domain status of government information except where separately marked. The selected, converted or encoded records, calculations and artificial costs are research uses. The authors’ interpretations are not official NOAA products.

**04, 06, 07 and 08 · Materials and environmental records.** These providers identify the following releases as [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The source notes inside each ZIP detail the selection and changes.

| Paper | Provider | Use |
|---|---|---|
| 04 | [Bodek and coauthors, version 2](https://doi.org/10.6084/m9.figshare.28797692.v2) | Selected grain-motion summaries and fits |
| 06 | [gowen22s and Gowen et al.](https://doi.org/10.5281/zenodo.15510389) | Comparisons using selected published means |
| 07 | [Saccone et al.](https://doi.org/10.5281/zenodo.8250892) | Selected and recoded tracks |
| 08 | [Nicolaus and Gerland](https://doi.org/10.1594/PANGAEA.945286) | Selected radiation measurements over sea ice |
| 08 | [Cromwell et al.](https://doi.org/10.7288/V4/MAGIC/19558) | Selected volcanic rock measurements and derived tests |

**10–17 · Models and proposed tests.** Consult the papers’ cited sources for comparison values. The calculations and displays describe particular mathematical systems. No new detector readings or collisions were collected for these papers.
