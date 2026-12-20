# The Experiment You Cannot Choose from Your Evidence

Working paper 0.1 · 19 December 2026 · prepared for Daniel J. Murray

Start with **The-Experiment-You-Cannot-Choose.pdf**. Open **measurement-lab.html** locally for two interactive examples. No web connection is required for the calculations. Page 3 gives the sharp decision boundary. Pages 6–8 report the two archive tests. This package contains answer keys.

## Most important caution

The adaptive rule improved over a training-selected fixed second feature. It also lost to using elevation alone on average across the four forest areas. The two comparisons answer different questions. The trials charge one feature regardless of its actual monetary cost. The archive experiments do not change physical instruments. These results do not verify a claim about consciousness, physical geometry or gravity.

## Outside evaluation

The next folder is a **new, unrun** pilot. Use an evaluator who has not read the paper, solutions or earlier session. Give the participant only round-1.txt, save their response, then release round-2.txt. Reserve reviewer.md for the coordinator. The two-stage procedure distinguishes what the participant requests spontaneously from how it uses supplied information. The questions remain related to the work in the paper. A serious external comparison needs fresh cases and independent evaluators.

The launch packet distributed separately contains the questions and delivery instructions only. Do not send both rounds to a participant at once. There is no automatic upload, agent execution or third-party testing.

## Reproduce the study

Use Python 3.10 or later without optimisation from the extracted root folder. Tested under Python 3.12.14 on Windows. A complete archive replay can take several minutes. The calculations use only the standard library. All underlying data are included. Duplicate the extracted directory before changing scripts or replacing prior results.

    python verify.py
    python frozen/devices.py my-packets
    python score.py my-synthetic
    python value.py my-synthetic/decomposition.csv
    python landsat.py source/landsat.zip my-satellite
    python transfer.py source my-forest
    python stop.py my-stop.csv

Use fresh output directories. The first command verifies the supplied manifest and checks the response and result tables without re-running every fit. The next commands repeat the actual analyses. Compare my-synthetic with evaluated, my-satellite with satellite and my-forest with forest. The supplied independent.py and area_audit.py are separate implementations from other contexts of the same system. They overwrite independent.txt and area_audit.csv when run, so run them in a copy. The latter checks the full forest/areas.csv file against the original archive and adds descriptive diagnostics. The original experimental code never needs access to the network.

## Evidence and timing

- frozen contains the original plan, exact devices, participant instructions and generator. stamp verifies these five files. A fixed-seed draw deliberately balances ten construction families. The short packet includes variant zero in each family. The two short submissions are byte-identical because both sessions returned the same rows. Neither is an independent replication by another model. The participant allowed local computation submitted 40 answers. Its scratch calculations were not retained.
- testers contains response transcripts. The two unaided contexts were asked to use only the instruction text and short packet, return plain rows and use no tools. The calculation context received only file locations for the instructions and full packet and was permitted local calculations. Blinding was by instruction, not cryptographic isolation. Text transcripts were copied from returned content. Every assigned item was included. The benchmark is small, synthetic and saturated.
- evaluated contains population values in units of 1/64 above the unaided half-correct baseline and the scoring breakdown. The scorer enumerates the four binary decodings and all 256 masks. scores.txt and values.txt give the main outputs. The late-context decomposition is explanatory.
- transfer-plan and transfer-stamp preserve the geographic extension, the first plan and the exact satellite method. The extension was created after the positive Landsat replay. The forest analysis changes datasets and features. It tests a procedure across held-out areas rather than transfer of a satellite classifier.
- hard-plan and hard-stamp cover the follow-up prose challenge and its rubric, created after the first agents solved the tables. Both raw responses in testers/calibration-1.md and testers/calibration-2.md earned each item on the five-point rubric. Both describe the missing joint law, derive the sharp interval, supply both feasible examples, recommend the reference and give the signed threshold. Scoring was by the preparing assistant. No independent blind panel was used.
- Post-result comparisons in stopping.csv and area_audit.csv were added to test robustness. The field test used no assistant predictions on individual rows. The example interface reports archived outcomes and should not be used to reselect a rule for evaluation on the same records.

The three timestamp folders each contain verify.ps1 for PowerShell 7.4+, the receipt, original query, exact manifest and certificates. Run the verification script within each folder without moving the sibling plan files. Verification uses a custom local trust store and does not install certificates or check revocation. Independently compare the trust anchor with [FreeTSA](https://www.freetsa.org/index_en.php) before relying on its signature. Included root SHA-256 over DER is A6379E7CECC05FAA3CBF076013D745E327BBBAA38C0B9AF22469D4701D18AABC. Only hashes and nonces were submitted. These private timestamps support file existence at the recorded times and establish neither authorship, public priority, registration nor the time of data access.

## Original data and rights

The source folder includes the two unmodified ZIP distributions. Both datasets are distributed by UCI under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). Derived scores, centre-pixel subsets, binning, tables, visualisations and policy comparisons are transformations for this study. The authors and UCI do not endorse the study.

- A. Srinivasan (1993), [Statlog (Landsat Satellite)](https://doi.org/10.24432/C55887). [UCI source](https://archive.ics.uci.edu/static/public/146/statlog+landsat+satellite.zip). SHA-256 7c54e0e11c872a1b0b647da370d596dcb06746159cce4121d92ccd70b7d7ce3c.
- J. Blackard (1998), [Covertype](https://doi.org/10.24432/C50K5N). [UCI source](https://archive.ics.uci.edu/static/public/31/covertype.zip). SHA-256 89a975c2457cd48e824238ae43c5a3cb762e42c4b4078d9b44a4514055105f6d.

The manuscript sources live in manuscript. Build paper.tex with pdfLaTeX in that directory. The vector figures are included. To regenerate them run figures.py from the kit root with ReportLab and copy the four figure PDFs into manuscript. The underlying research programme is [The Bounded Observer](https://github.com/thantiklermcirony/bounded-observer).
