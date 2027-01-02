# Maintaining the public edition

For [R554–R570](papers/relay-2027-01-02/R554-R570.md), preserve the [checked collection](papers/relay-2027-01-02/CHECKS.md) and archive. Run **python -B papers/relay-2027-01-02/verify.py**, **python -B branches/computing/weight_recovery.py** and the proof index build before the site builds below. Rebuild the interactive pages with **python -B site/build_records545.py**, **python -B site/build_records553.py** and **python -B site/build_records570.py** after the R500 build. Check the separate profile with **python -B site/build_observation.py --check --profile ../profile/README.md**. Preserve the dated [software snapshot](branches/computing/2027-01-02.md) and [priority clarification](docs/reconstruction-prior-work.md).

For [R546–R553](papers/relay-2027-01-01b/R546-R553.md), retain the archived study copies and [verification notes](papers/relay-2027-01-01b/CHECKS.md). Use python -B site/build_records553.py for the interactive comparison, then rebuild discovery and check site/verify.py. Check the short profile separately using the --profile option on site/build_observation.py. Keep the dated software register separate from later review status.

For [R363–R411](papers/relay-2026-12-30/README.md), keep all dated study folders with their replay receipts and [manifest translations](papers/relay-2026-12-30/CHECKS.md). Run `python -B papers/relay-2026-12-30/verify.py --portable` and `python -B branches/computing/memory.py`. Verify the [archive](papers/Bounded-Observer-R363-R411.zip) against the [digest](papers/Bounded-Observer-R363-R411.zip.sha256). Refresh proofs/build_index.py before site/build_observation.py and site/build_programme.py. Keep the branch’s dated proposal statuses separate from acceptance or release.


Run **python -m pip install numpy==2.3.5 scipy==1.16.2** in the verification environment before **python site/verify.py**. The R356 two-spin calculation uses NumPy even during the portable replay. R369 also imports SciPy through R368. The hosted build uses Python 3.12.

For [R334–R362](papers/relay-2026-12-29/README.md), verify the [archived edition](papers/Bounded-Observer-R334-R362.zip) against its [digest](papers/Bounded-Observer-R334-R362.zip.sha256) and run **python -B verify.py** from the collection. Follow the [replay guide](papers/relay-2026-12-29/CHECKS.md). Keep the R334 proof copy in R335 for replay. Count it once. R361 and R362 are checked review drafts. Run **python -B docs/relay334/build.py --check** and **python -B .github/scripts/formulas.py --check** from the root for the [reading copies](docs/relay334/README.md). Update the [overview](docs/programme-overview.md), [order](docs/reading-order.md), [proof guide](proofs/relay334.md) and website together. Keep the two proposed R362 experiments separate.

For [R327–R333](papers/relay-2026-12-28c/README.md), run **python -B verify.py** inside that collection, compare the [combined archive](papers/Bounded-Observer-R327-R333.zip) against its [digest](papers/Bounded-Observer-R327-R333.zip.sha256) and follow the [replay instructions](papers/relay-2026-12-28c/CHECKS.md). Keep the embedded R331 copy in R332 for reproducibility. Index those files once under R331. Run **python -B docs/relay327/build.py --check** to verify the [four reading pages](docs/relay327/README.md) against both originals. The [proof guide](proofs/relay327.md) covers 280 declarations across 20 sources. Update the [overview](docs/programme-overview.md), [reading order](docs/reading-order.md) and site/relay327.py together.

For [R309–R326](papers/relay-2026-12-28b/README.md), preserve the dated study files and receipts. Run `python -B verify.py` from `papers/relay-2026-12-28b/` and compare the [collection ZIP](papers/Bounded-Observer-R309-R326.zip) with its [SHA-256 digest](papers/Bounded-Observer-R309-R326.zip.sha256). Follow the [reproduction guide](papers/relay-2026-12-28b/CHECKS.md) for the individual studies. Keep the [28 Lean files and 355 statements](proofs/relay309.md), [reading order](docs/reading-order.md) and [programme overview](docs/programme-overview.md) aligned with the [collection guide](papers/relay-2026-12-28b/R309-R326.md). Preserve the [R326 figure data, attribution and analysis order](papers/relay-2026-12-28b/Inside-R326/Sources.md) so readers can distinguish the failed initial prediction from the exploratory fits.

For [R252–R308](papers/relay-2026-12-28/README.md), keep the study files and receipts byte-identical. From the collection run **python -B verify.py** and check the [archive](papers/Bounded-Observer-R252-R308.zip) against its [digest](papers/Bounded-Observer-R252-R308.zip.sha256). Keep the [programme overview](docs/programme-overview.md), [formal coverage](proofs/relay252.md) and [reading order](docs/reading-order.md) aligned with the ledger. The new group is defined in **site/relay252.py**. Run **python -B docs/relay252/build.py --check** to check the [GitHub reading copies](docs/relay252/README.md) against their originals.

For [R237–R251](papers/relay-2026-12-27/README.md) preserve the [study files and receipts](papers/relay-2026-12-27/CHECKS.md), [collection ZIP](papers/Bounded-Observer-R237-R251.zip) and [digest](papers/Bounded-Observer-R237-R251.zip.sha256). Run **python -B verify.py** from that collection. Keep the R245 PDF identical in the study and its site copy. Use the [proof directory](proofs/relay237.md) and individual study guides for full numerical, Lean and browser replays. The README panels for this repository and the separate profile are generated by **python -B site/build_observation.py --profile ../profile/README.md** when those checkouts are siblings.

For [R192–R236](papers/relay-2026-12-26/README.md) preserve the [original files and receipts](papers/relay-2026-12-26/CHECKS.md) and [combined archive](papers/Bounded-Observer-R192-R236.zip) with its [digest](papers/Bounded-Observer-R192-R236.zip.sha256). Keep the [R236 correction](papers/relay-2026-12-26/CORRECTIONS.md) visible. Run **python -B verify.py** from the collection for the cross-check. Use the individual guides for the calculations, Lean and browser tests. R194 has no browser experiment. See the [new proof guide](proofs/relay192.md).

For [R141–R191](proofs/relay141.md) keep every study, its guide, archive and digest together in papers/relay-2026-12-25. From each Inside-R directory run **python -B verify.py --portable** for the inventory. Use each Checks.md for replay instructions and the scope of the Lean checks.

Keep the combined releases under papers. [R188–R191](papers/relay-2026-12-25/R188-R191.md) has four interactive studies, a [ZIP](papers/Bounded-Observer-R188-R191.zip) and [digest](papers/Bounded-Observer-R188-R191.zip.sha256). Keep the R190 energy correction next to the R189 result. [R182–R187](papers/relay-2026-12-25/R182-R187.md) has six experiments, a [ZIP](papers/Bounded-Observer-R182-R187.zip) and [digest](papers/Bounded-Observer-R182-R187.zip.sha256). Preserve the original study files and recreate the six navigable copies with **python -B site/build_programme.py**. [R176–R181](papers/relay-2026-12-25/R176-R181.md) has a [ZIP](papers/Bounded-Observer-R176-R181.zip) and [digest](papers/Bounded-Observer-R176-R181.zip.sha256). Preserve the [R165–R175 guide](papers/relay-2026-12-25/R165-R175.md), [archive](papers/Bounded-Observer-R165-R175.zip) and [digest](papers/Bounded-Observer-R165-R175.zip.sha256) alongside it.

For R176–R181 mirror each supplied index.html under the matching Inside-R directory in site/records. Keep its experiment script intact when adding navigation and discovery metadata. [R177](papers/relay-2026-12-25/Inside-R177/Checks.md) includes a separate exact replay. After placing all six studies and guides, run **python -B proofs/build_index.py** to regenerate the proof directory. Run **python -B site/verify.py** after the site builds below.

The earlier experiments start at Inside-R166/turns.html and continue in Inside-R167 through Inside-R175 with index.html. Of the three additions R162–R164, only [R163](papers/relay-2026-12-25/Inside-R163/Checks.md) ships a browser experiment. Keep the [two-profile study](papers/relay-2026-12-25/Inside-R164/Profiles.md) and its replay with R164. For the [IDA lab](apps/ida-lab/README.md) the Pairings, Wear, Asking, Pause, Invitation, Frozen and Silence directories each have a portable verifier. Preserve the original archives, digests and receipts. The [Invitation study](apps/ida-lab/Invitation/README.md) ships in **IDA-Choice.zip** and extracts to **IDA-Choice**. The earlier [Choice study](apps/ida-lab/Choice/README.md) is separate. The observation builder prepares the interactive pages and checks their bodies. [Frozen](apps/ida-lab/Frozen/README.md) contains the uncertainty analysis. [Silence](apps/ida-lab/Silence/README.md) includes a standalone experiment. Each extracts under its original IDA-prefixed name. Preserve these names in the ZIP files. The [coordination](apps/ida-lab/Coordination/README.md) and [timing](apps/ida-lab/TimingReplay/README.md) tests are separate. Keep the pinned Timing/check.py beside the rehearsal. Run **python -B apps/ida-lab/TimingReplay/replay.py** on the invented records.

The [R128–R140 collection](papers/signal-2026-12-25/README.md) includes its own [verifier](papers/signal-2026-12-25/verify.py) and an [editorial record](papers/signal-2026-12-25/EDITORIAL.md). Keep the original study archives and combined copy distinct. Run **python -B papers/signal-2026-12-25/verify.py --portable**. The [proof directory](proofs/signal.md) counts the already indexed IDA copies only once. Rebuild the proof index before running **python site/build_observation.py --profile ../profile/README.md**. The study metadata and chart are in **site/signals140.py**. The publication build generates navigable copies in [docs/signal](docs/signal/README.md).

For [R117–R127](papers/records-2026-12-25/README.md), run **python -B papers/records-2026-12-25/verify.py --portable** from the repository root. The [reproduction directory](papers/records-2026-12-25/CHECKS.md) lists each source and saved report. Keep every individual study together with its ZIP, digest, guide and replay log. The full collection has its own [receipt](papers/Bounded-Observer-R117-R127.zip.sha256).

**site/holding.py** describes the 25 December reading routes. After rebuilding **proofs/build_index.py**, the same **site/build_observation.py** command below refreshes both dated editions and the profile. The 25 December formatted copies live in [docs/holding](docs/holding/README.md). The [IDA lab](apps/ida-lab/README.md) has its own scope and reproduction instructions.

For [the observation series](papers/observation-2026-12-24/README.md), verify the release with **python -B papers/observation-2026-12-24/verify.py --portable**. The [scope of each replay](papers/observation-2026-12-24/CHECKS.md) is distinct from the integrity checks. Preserve the complete ZIP and digest.

Add completed study titles and summaries in **site/observation.py**. After rebuilding the proof index, **python site/build_observation.py** refreshes the marked introduction in README.md and renders the [GitHub reading copies](docs/observation/README.md) with safe math delimiters. The archived texts retain their original bytes. The formula checker scans the reading copies, and the portable verifier checks the source digests. To refresh a separate checked-out profile, add **--profile ../profile/README.md**. Check the study numbers, date, limits and front-page illustration when extending the series. The optional **--check** flag verifies the generated text without writing.

For [R78–R101](papers/return-2026-12-24/README.md), run `python -B papers/return-2026-12-24/verify.py --portable` from the repository root. Use [CHECKS.md](papers/return-2026-12-24/CHECKS.md) for the scope of that check and separate replay instructions. Preserve the [R101 archive](papers/Bounded-Observer-R101.zip), the dated research paths and the [interactive entry](site/records/R101/Explore/index.html). Rebuild [the proof index](proofs/README.md) after the complete source tree is in place.

The [R101 circuit analysis](papers/return-2026-12-24/R101/Map/README.md) has two levels of replay. From its directory, run `python -B check.py` on the packaged moments or `python -B check.py --source PATH` on the original archive or extracted data directory. Keep the Google Quantum AI attribution, CC BY 4.0 notice, transformation notes, member hashes and separate circuit answers together. Preserve the initial plan, revision and failed timing and reverse-correlation tests. The [R98 study](papers/return-2026-12-24/R98/Hardware/README.md) has different source data and credits.

For [R41–R77](papers/measure-2026-12-24/README.md), run `python -B papers/measure-2026-12-24/verify.py --portable` from the repository root with Python 3.12. The [reproduction guide](papers/measure-2026-12-24/CHECKS.md) separates the publication checks from numerical and Lean replays. Preserve the R77 ZIP and digest alongside the short reading paths.

For [R37–R40](papers/motion-2026-12-23/README.md), run `python -B papers/motion-2026-12-23/verify.py` with NumPy. The portable check verifies the inventory and saved reports. Use --lean in the documented environment to rebuild all four studies.

For [R23–R36](papers/renewal-2026-12-23/README.md), run `python -B papers/renewal-2026-12-23/verify.py` from the repository root with NumPy and SciPy. The website checks the inventory with --portable and compares the 12 PDFs. The --lean replay requires the documented Mathlib environment. Keep the neighbouring R22 apparatus in place.

The repository serves [The Bounded Observer](https://thantiklermcirony.github.io/bounded-observer/). The existing Pages workflow runs on main. Use one reviewed commit for a presentation update. Keep original predictions, release history and failures available through [History](https://thantiklermcirony.github.io/bounded-observer/history.html).

## Change the source first

| Area | Source | Output |
|---|---|---|
| Front page and reading order | README.md, site/edition.py, site/navigation.py and site/edition.css | GitHub entrance and generated pages |
| Diagram and identity | site/media/draw.py, site/edition.py, site/media/moment.svg | Committed SVG and PNG assets |
| Claims and outcomes | registry/claims.json | docs/claims.md and searchable evidence |
| Theorems | Original Lean packages and separate proofs/echo/ and proofs/ida/ models | proofs/index.json, proof guides and searchable declarations |
| Applications | registry/branches.json and observatory/catalog.json | Observatory and branch routes |
| IDA | branches/ida/questions.json, site/ida.html, site/ida.js, site/ida.css, site/ida-return.html, site/ida-lab.html, apps/ida-lab/ and branches/ida/ | Run **python branches/ida/verify.py --sync** before rebuilding. Check the PDF, figures, links and examples against the current research record. |
| AI and discovery | llms.txt, site/discovery.py and site/build_discovery.py | Canonical URLs, sharing cards, sitemap and current reading context |

Keep the paper archives in place. The [edition notes](docs/edition.md) link the dated corrections and previous snapshot. For a new mathematical release, follow [AGENTS.md](AGENTS.md) and the relevant manifest policy. Keep checksum receipts and private working material out of the public web export.

## Rebuild and check

Use Python 3.11+ and Node 20+ from the repository root. Regeneration writes the checked-in pages. Run it when their sources change. The proof directory indexes existing declarations without compiling the libraries.

~~~sh
node --test site/mapmaker.test.mjs
python registry/validate_claims.py
python docs/link_theorems.py
python proofs/build_index.py
python site/build_observation.py
python site/build_evidence.py
python site/build_programme.py
python site/build_records500.py
python site/build_reading.py
python site/build_discovery.py
python site/verify.py
node site/bo.test.mjs
node --test site/ida.test.mjs site/ida-return.test.mjs
node --test site/search.test.mjs site/inside-core.test.mjs site/valley-world.test.mjs site/radiation-model.test.mjs
~~~

Run **python site/verify.py** alone for a read-only check of the saved edition. It checks the claim, branch, catalogue and proof records, the release inventories, generated pages, local targets, research example and static Lean audit lists. A changed atlas also needs site/build_evidence.py and a comparison with Git. Check the staged files, especially the dated results and any newly generated pages.

Use **python proofs/build_index.py --check --verify-echo --verify-ida** with the pinned Lean toolchain for the separate echo and IDA models. The three older proof libraries have their own workflows and dependency pins. See [verification receipts](proofs/receipts.md). A source check alone does not replay Lean proofs. The toolkit and IDA test jobs are defined in [.github/workflows/tests.yml](.github/workflows/tests.yml).

## Check the detector studies · 23 December 2026

Keep the sibling folders in [R16–R18](papers/memory-2026-12-23/README.md) together. Each verify.py runs its numerical replay by default. The site check verifies saved files and reports with --portable and checks the public PDF copy. Follow the study instructions for a clean local Lean replay with the R15 prerequisites.

## Check the boundary and memory supplement · 20 December 2026

Run `python -B papers/inside-2026-12-20/check_release.py` from the repository root. The [18-paper guide](papers/inside-2026-12-20/README.md) describes the inventory, statement references and [phase counterexample](papers/inside-2026-12-20/CORRECTION.md). For the optional offline calculations, follow the [replay instructions](papers/inside-2026-12-20/CHECKS.md) and [paper 18](papers/inside-2026-12-20/18-boundary/README.md), then append `--full`. Keep the reduced public editions, original digests and [separate Lean guide](papers/inside-2026-12-20/PROOFS.md) together.

The site check validates all file digests and replays the standard-library clock examples with `--portable`. Run the numerical checks separately before a research release. The [two-site control](papers/clock-control-2026-12-20/README.md) and [three-tick test](papers/clock-control-2026-12-20/BALANCE.md) share an inventory. Run `python -B papers/clock-control-2026-12-20/verify.py --full` to check these and the [moving-boundary supplement](papers/clock-control-2026-12-20/FRONTS.md) with NumPy and SciPy available. The [proof directory](proofs/control.md) lists nine declarations for the gap test, fourteen for the circuit, six for the pressure comparison and the conditional response theorem, five for the finite uniform response, three for the timing test, sixteen on resolution and memory, five on the [face tests](papers/clock-control-2026-12-20/FACES.md), eight on [neighbouring rooms](papers/clock-control-2026-12-20/ROOMS.md), sixteen on [stability and angles](papers/clock-control-2026-12-20/ORDER.md), ten on [propagation of a pulse](papers/clock-control-2026-12-20/Pulse.md), eleven on [closed routes](papers/clock-control-2026-12-20/Relay.md), five on [binary records](papers/clock-control-2026-12-20/Ray.md), six on [the finite quantum walk](papers/clock-control-2026-12-20/Quiet.md), fourteen on [passive responses and measurement](papers/clock-control-2026-12-20/Passive.md), twelve on [the quiet subspace](papers/clock-control-2026-12-20/QuietSpace.md), fourteen on [two meters](papers/clock-control-2026-12-20/Pair.md), twelve on [time and energy](papers/clock-control-2026-12-20/EchoClock.md), fourteen on [record limits and recoil](papers/clock-control-2026-12-20/ParityRead.md), twenty-six on [light, recoil and frequency dependence](papers/clock-control-2026-12-20/LightTest.md), fifteen on [clock return and detector probabilities](papers/clock-control-2026-12-20/ReturnTest.md), twenty-two on [shared readings and local propagation](papers/clock-control-2026-12-20/LocalSignal.md), twenty-four on [gravity and the free surface](papers/clock-control-2026-12-20/MetricBody.md), eight on [two delays](papers/clock-control-2026-12-20/ClockInterval.md), seventeen on [closed receivers and their references](papers/clock-control-2026-12-20/Reference.md), twenty-five on [conserved paths](papers/clock-control-2026-12-20/Diamond.md) and [exchange](papers/clock-control-2026-12-20/MoversAgree.md), eighteen on [forward labels and transfers](papers/clock-control-2026-12-20/FourWays.md), twenty-four on [lawful phases](papers/clock-control-2026-12-20/LawPaths.md), sixteen on [balance and mass](papers/clock-control-2026-12-20/HiddenMass.md), fifteen on [the joint source law](papers/clock-control-2026-12-20/JointLaw.md), fifteen on [stationary curvature and sampling](papers/clock-control-2026-12-20/SkyPause.md) and twenty on [amplitudes and ranks](papers/clock-control-2026-12-20/AreaNotice.md). Preserve the measurement citations and source instructions in [SixRates](papers/clock-control-2026-12-20/SixRates.md) and [SirenData](papers/clock-control-2026-12-20/SirenData.md). The original DESI vectors and LIGO–Virgo archives are external. Retain the CC BY-SA 4.0 credit, terms and data provenance for the adapted pulsar projection moments and results in [BoundStars](papers/clock-control-2026-12-20/BoundStars.md), its script, output and illustrated guide. The original external CSV is optional for a fresh projection. Retain the MICROSCOPE table credit, license and scope in [the satellite note](papers/clock-control-2026-12-20/Measured.md) and in its calculation. The [sky comparison](papers/clock-control-2026-12-20/DISPERSION.md) and the [directional calculation](papers/clock-control-2026-12-20/ORIENTATION.md) include adapted LVK results under CC BY 4.0. Keep the attribution and source links with the table. Build InsideKernel in the dated One Law project first. The later controls include [three carriers](papers/clock-control-2026-12-20/EnergyTransport.md), [the wave test](papers/clock-control-2026-12-20/WaveSources.md), [the measuring room](papers/clock-control-2026-12-20/MaterialRead.md), [one bit](papers/clock-control-2026-12-20/Question.md), [a future reader](papers/clock-control-2026-12-20/SelfMap.md) and [a shared reference](papers/clock-control-2026-12-20/Copies.md). The [clock crossing](papers/clock-control-2026-12-20/SlowClock.md) and [travelling source](papers/clock-control-2026-12-20/TravellingSource.md) extend the readout. To compile the thirty-eight Lean files, run `python -B papers/clock-control-2026-12-20/proofcheck.py` with the pinned Lean toolchain and matching Mathlib environment.

[Silicon comparison](papers/clock-control-2026-12-20/Observed.md) adapts the credited Figure 3 counts under CC BY 4.0. Keep the attribution, method and original data link with the table. The routine check is offline. To recheck the 24 rows against the source archive use `python -B papers/clock-control-2026-12-20/Observed.py --verify-data`. The [parity study](papers/clock-control-2026-12-20/ParityRead.md) uses eight of those rows and sixteen further rows from the same source and licence. Check all 40 distinct rows with `python -B papers/clock-control-2026-12-20/ParityRead.py --verify-data`.

## Check the 20 December supplement

Run `python -B papers/records-2026-12-20/verify.py` from the repository root. The [reproduction guide](papers/records-2026-12-20/CHECKS.md) identifies the boundaries of this check. Preserve the dated sources, archives and hashes. New scientific revisions belong in their own dated directory.

## Offline reading order and catalogue

Update [the ordered guide](docs/reading-order.md) with the result, premises, limits and links for each new study. Stage the files intended for the release. Then run `python -B docs/build_library.py` to rebuild the offline catalogue from the Git index and the ordered guide from its Markdown source. Stage the HTML and run `python -B docs/build_library.py --check`. Extract a full repository archive to keep the relative links working. Open [the offline library](docs/library.html) and choose Reading order to browse the tables.

## Preview and deploy

Run **python -m http.server 8000 --bind 127.0.0.1 --directory site** and open [the local preview](http://127.0.0.1:8000/). Check the homepage, diagram, proof search, links between claims and proofs, the reading pages and mobile navigation. For an isolated rendering of what ships, use **python site/export.py ../observer-preview** with a fresh destination. This excludes generators and test scripts.

After the authorised push to main, review [Actions](https://github.com/thantiklermcirony/bounded-observer/actions). The [site workflow](.github/workflows/pages.yml) verifies and exports the presentation, while the tests and proof workflows run separately. A successful deployment alone establishes no proof status. If Pages needs setup, select GitHub Actions under Settings → Pages following [GitHub’s instructions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

To roll back a published change, use [git revert](https://git-scm.com/docs/git-revert) on the release commit and publish the resulting correction through normal review. Preserve the original commit history.

## R452–R500 and the research file index

The R500 reading copy in papers/relay-2026-12-31 keeps Markdown display corrections and an explicit independence example separate from the archived original. Preserve both and their digests. For local development, rebuild the combined index after changes in the dated collections and before rebuilding the website.

~~~sh
python -B registry/build_research_index.py --older papers/relay-2026-12-30b --newer papers/relay-2026-12-31 --new-prefix papers/relay-2026-12-31 --through 500 --write registry/studies-R412-R500.json
python -B site/build_records500.py
python -B site/check_review500.py
~~~

[Research checks](papers/relay-2026-12-31/CHECKS.md) describe the compiler setup. The release check verifies the original ZIP, reading copy, all 49 study manifests and receipts and the combined index. Formal recompilation and numerical replay are separate.

## R501–R545

The [research directory](papers/relay-2027-01-01/R501-R545.md), [study index](registry/studies-R501-R545.json) and [proof index](proofs/relay501.md) have separate roles. The [review ZIP](papers/Bounded-Observer-R501-R545-review.zip) preserves original study bytes. Verify its [digest](papers/Bounded-Observer-R501-R545-review.zip.sha256) separately. Follow the [replay guide](papers/relay-2027-01-01/CHECKS.md) for external inputs and toolchain requirements. After refreshing the proof directory and observation panels, run **python -B site/build_records545.py**, regenerate the programme and discovery pages and run **python -B site/verify.py**. Preserve the earlier directories.
