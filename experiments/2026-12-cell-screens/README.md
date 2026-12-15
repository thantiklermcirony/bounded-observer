# Cell-screen tests, 14 December 2026

Six tests of how perturbation effects carry between cell lines and how two perturbations combine,
run on public single-cell screens. Each test had its rule written down before its test data were
read. Most of them went against the rule that was being tested. They are kept here as they came out.

## How far the record can be trusted

- Each protocol in `protocols/` was written before the data it names as unread were opened. It
  states what had and had not been read at the time.
- The protocols were written in one analysis session on 14 December 2026 and were **not**
  committed to a public repository before the tests ran. The order of events rests on the session
  record and on the checksums below, not on a public timestamp. This folder was added to the
  repository on 15 December 2026, after the results were known.
- Every protocol records the SHA-256 checksum of the code it froze. The files in `code/` match
  those checksums; the table at the end lets anyone check.
- Before each rule was frozen, the routine was run on simulated data with a known law planted in
  it, to confirm that the test could return either verdict. Those runs are the
  `*_instrument_checks.csv` files.
- The raw screens are public and are not copied here. The two largest derived tables (one row per
  knockdown pair, about 0.8 MB each) are left out; every summary and verdict table is in
  `results/`.

## Data

| Screen | GEO accession | Used for |
| :--- | :--- | :--- |
| Genome-scale CRISPRi knockdowns in Jurkat and HepG2 | GSE264667 | Carry-over between two cell lines: 521 open knockdowns, 555 sealed |
| CRISPR activation pairs | GSE133344 | How two perturbations combine |
| CRISPRi knockdown pairs | GSE146194 | How two perturbations combine |
| Titrated CRISPRi guides | GSE132080 | Dose series |
| Three-gene combinations | GSE90546 | How two and three perturbations combine |
| Drug-combination sci-Plex, A549 cells | GSE206741 | How two drugs combine |

## The tests and how they came out

### 1. Does the same knockdown preserve the distance between two cell lines?

Rule: `protocols/gap_test_protocol.md`. If a knockdown acted on both lines as one invertible
operator, the projective distance between the two lines' records would be unchanged, and matched
knockdowns would stand out from mismatched ones.

**Not supported.** Matched knockdowns were not told apart from mismatched ones by this measure:
area under the curve 0.52 (0.49 to 0.54), permutation p = 0.12, 521 open knockdowns
(`results/gap_test_summary.csv`, primary row).

### 2. Is a knockdown the same move in each line's own frame?

Rule: `protocols/atlas_transfer_protocol.md`, with one dated amendment. Written after test 1
failed.

On the open half, reading each line in its own frame did not recognise the matched knockdown
better than the raw read-out did: 0.831 against 0.829, difference 0.002 (-0.005 to 0.010)
(`results/atlas_transfer_summary_genes.csv`, primary row). The matched knockdown is recognisable
either way.

### 3. Sealed-half confirmation

Rule: `protocols/sealed_confirmation_protocol.md`. Nine questions, one per idea, fixed on the open
half and then read once on the 555 sealed knockdowns (`results/confirmation_verdicts.csv`).

| Item | Idea | Sealed value (interval) | Verdict by the frozen rule |
| :--- | :--- | :--- | :--- |
| E1 | One operator, read in each line's own frame | 0.73 (0.66 to 0.80) | REFUTED |
| E2 | What sets the size of a response | 0.45 (0.40 to 0.50) | own units |
| E3 | Own frame is the better way to carry a response | 0.12 (0.10 to 0.13) | SUPPORTED |
| E4a | A fitted change of frame carries more than the fixed rules | 0.23 (0.20 to 0.27) | SUPPORTED |
| E4b | Even a fitted change of frame falls short | 0.33 (0.29 to 0.38) | FALLS SHORT |
| E5 | Carry-over depends on what was knocked down | 0.29 (0.23 to 0.35) | SUPPORTED |
| E6 | The raw, additive chart is not the lawful one (detection share) | 0.65 (0.62 to 0.67) | RAW CHART REJECTED |
| E6 | The raw, additive chart is not the lawful one (expression counts) | 0.86 (0.82 to 0.90) | RAW CHART REJECTED |
| E7 | The same knockdown is recognisably the same in both lines | 0.84 (0.82 to 0.86) | SUPPORTED |
| E8 | Cells do not all shift together (Jurkat) | 0.21 (0.19 to 0.22) | SUPPORTED |
| E8 | Cells do not all shift together (HepG2) | 0.12 (0.10 to 0.13) | SUPPORTED |
| E9 | A line's resting fluctuation predicts its own response (Jurkat) | 0.07 (0.05 to 0.10) | NOT A PREDICTOR |
| E9 | A line's resting fluctuation predicts its own response (HepG2) | 0.09 (0.05 to 0.12) | NOT A PREDICTOR |

In plain words: a knockdown is recognisably the same in both lines, but it is not carried from one
line to the other by one unscaled operator, and not by a fitted linear map either. The size of a
response is set in each line's own units. A line's resting fluctuation does not predict its own
response.

### 4. In which chart do two perturbations add?

Rule: `protocols/composition_test_protocol.md`. Reference law: effects add in the log-odds chart.

**Not supported.** Over all entries, "the larger single effect alone" predicted the pair better
than log-odds addition did: difference in mean deviance -0.078 (-0.117 to -0.045)
(`results/composition_test_results.csv`).

### 5. Independent action within a gene's own range

Rule: `protocols/bound_law_protocol.md`. Written after test 4.

**Refuted** on the frozen CRISPRi pair screen: "the larger single effect alone" was better.
**Undecided** on the dose series: the charts were not separated
(`results/bound_law_verdicts.csv`).

### 6. How much does a second push add? Dose-controlled drug pairs

Rule: `protocols/drug_pair_protocol.md`. Written after test 5, to remove the possibility that
weaker knockdown in pairs explained its result.

**Refuted toward winner-takes-all.** The second drug added -0.06 (-0.27 to 0.05) of what
independent action predicts (`results/drug_pair_results.csv`).

Across the four pair screens, the pair delivered between 0.62 and 0.92 of the summed single
effects, in every chart tried (`results/second_push_share_four_screens.csv`).

## What these results do and do not bear on

They are tests of particular coordinates and carry-over rules on destructive single-cell
snapshots. They do not test the rescue-window relation, which needs the same cells followed over
time. They are recorded in the [claims ledger](../../docs/claims.md) as `f-logodds-additivity`,
`f-one-operator`, `f-fluctuation-response` and `t-own-units`.

## Files

- `protocols/`: the seven frozen documents, as written.
- `code/`: the analysis libraries the protocols froze.
- `results/`: verdict tables, summaries, instrument checks, and `environment.lock.json` (the
  software versions).
- `figures/`: the five figures made from these results.

## Checksums of the code

```sh
sha256sum code/*.py
```

| File | SHA-256 |
| :--- | :--- |
| `code/chartlib.py` | `8accf38aa246b721f00cf258b8d6ac78fd3c1ee932156c1878c3887141c787a1` |
| `code/combolib.py` | `abf8078bedc6433269e5bad2edfef0311ff5eab67cf6c7dca1a84508045bf655` |
| `code/complib.py` | `3cbdbc71e4d711611850f50f7717255009d4d140aa0e8a10d336f93aa070612f` |
| `code/confirmlib.py` | `65af70da41a1d2f60a0bc00574b4752a2c92791014ad14bf4d77333a989ce9e9` |
| `code/engine2.py` | `5fd1673a46ccc8fd3020f3ab350a62da3783d4d3f8cfd9e686aab03ea61c1c24` |
| `code/englib.py` | `37acb177171889744307ed7bd89da69985ebdf7b36a3806e87ccade5852af20b` |
| `code/frozen3.py` | `5676f8662b4bf409cd5e2ba5ba368b98232d658fa89a2b66572083286650a707` |
| `code/frozen4.py` | `01016188dbe99a6115cd6b7bd5195e0e498a51f76d982a041a3c2a705b94840a` |
| `code/frozen5.py` | `f02863d1b27beb7aa9bac21750c326c5146c2c45a22bd1a573dbbcc6303908f4` |
| `code/genelib.py` | `98768a3ab8d0f37cecbcf42a17f6555edd8ff7bcc3ff2d4f5900a97e29332457` |
| `code/kappalib.py` | `d33edb41ed71ce47977bdb00247458db29ac3549feb5a4e5cfc88ce9716424d6` |
| `code/kappalib2.py` | `a03df5accdd9f9feef4b706c2801e52a77162e0433e864fb1ce80e2181964ef4` |
| `code/mvlib.py` | `d90a71bbcaf629e5740bafd5b4c41d2446751b042a3110802f4855a1b098225f` |
| `code/passlib.py` | `0bf37174feaecf0588a6f99aab85334ac3c061f6fafdbb66853cdbdf7b06c1a4` |
| `code/passlib2.py` | `f2d117e30b9c32a678c5ca4205828e8f2b6e26bcfbcd4c9651458512f82a6c9f` |
| `code/postlib.py` | `083d298c78fa385fe428f568564f3456d4be79ebd79143f540a0c823d5ce1747` |
| `code/proglib.py` | `f3cd301e6eb4a9de12c27fbf09432b1a20ad5db27acf98e4da54689c8a04cc9c` |
| `code/tplib.py` | `9e3d3c6b2df85194df1210b60487a8cbf4201120a509b8efa4a5da5d66bd1e9a` |
