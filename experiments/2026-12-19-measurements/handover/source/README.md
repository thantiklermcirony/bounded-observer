# When One Bit Is Too Little

A research record prepared for Daniel J. Murray · 19 December 2026, Sydney and Melbourne time

Start with **release/When-One-Bit-Is-Too-Little.pdf**. The first three pages solve a finite decision problem. Pages 4–6 report three assistant exercises. Page 7 connects them to the reset study. Open **release/one-bit-lab.html** offline to try the 37 possible histories. **release/Which-Bit-Should-a-Qubit-Controller-Keep.pdf** is a one-page note for lab review. The operational check and scorer are in **bridge/**.

This package includes answer keys. It contains no physical processor measurements or private correspondence. The exercises do not establish anything about the timing of AI discovery, awareness or the geometry of space.

## What was measured

1. The stored four-case pilot assessed acquisition before a price list and execution after disclosure. Three fresh contexts in one assistant system scored 9/12 discovery items. Each correctly recommended the guaranteed 78% reader under LINEN. All mentioned paired calibration, none requested its source-specific comparison. Counting a mention alone gives 12/12. The stricter pre-existing scoring criterion governs. Across the whole key the totals were 18/24 and 19/24. With attention restricted to final actions, gross, fee, net and applicable decoding, 12/12 were correct. The latter count describes decisions, separately from whether explanations met the rubric.
2. The bench exercise asked three fresh contexts to make a purchase under a specific loss function. A bench was expressly offered. There were 18/18 initial criteria and 9/9 correct deployments on three common laws.
3. The shift exercise asked three further contexts to act with matching identifiers and three without them. All six met all three criteria for their condition. The three open cases made the correct subsequent decision. The deadline and file descriptions still offered clues.

Both extensions were exploratory and fixed separately after earlier responses. The mathematical message restrictions, sensitivity analysis, private lottery bound and quantum worked examples were derived after the pilot. No participant faced the depot's one-bit message limit. One message there covers the batch. In the proposed controller comparison one bit can be kept on each trial.

## Records and scoring

- protocol/ preserves the original packet, reviewer key, plan, order and delivered case texts. The original key calls these cases unrun because it predates these runs. That packet is now exposed for this assistant. P1–P3 represent three fresh contexts without parent history. The same context received both rounds. Numbered files in round-A/ and round-B/ contain the returned final texts. No retries, abstentions or tool use by participants were observed.
- review/anonymous.csv contains shuffled replies without participant IDs. A separate context of the same system adjudicated the rubric using the key. Its complete ratings are in review/rating.csv. Use analysis/ids.csv to reverse the shuffle. results/all-items.csv links the 48 judgements, quotes, reasons and target flags. In particular the strict reader required a pooled-rate explanation in KITE and the two-lamp marginal in PINE. These omissions do not change the chosen actions. The 12-row operational check is a descriptive coordinator assessment. The participant texts, not a keyword check, are the source for assessing semantic correctness.
- extension/ contains the initial bench plan and prompt. The first instruction was “Work unaided. No tools, file access, retrieval, outside information, other participants or messages. Return one plain text response only. No commentary.” The same three sessions that wrote orders/ received analysis/replay-prompt.txt and returned deploy/. The summaries supplied were calculated from the laws fixed before the initial answers. Session numbering restarts for each exercise.
- handover/ contains the two variants, common preamble, assignment and scoring rule. The notes/ folder holds all six first answers. The open sessions subsequently received analysis/noon1.txt through noon3.txt respectively, and returned noon/. The coordinator evaluated both extensions. analysis/ratings.csv has all 48 judgements with evidence.
- The stored texts are coordinator transcriptions of final responses with normalised file endings. Review and participants used the same assistant family. The sessions are neither independent laboratories nor samples from different providers. Operational blinding means the participant prompts omitted the key and answers were collected before feedback. No external test verifies what appeared in prior training or certifies the absence of hidden exposure. Counts are descriptive. No sampling error estimates or model rankings are implied.
- For outside replication, have an independent coordinator create previously unseen variants with both available and inaccessible evidence, freeze them first, separate scoring of requested evidence from action and explanation, and balance any change in the wording across the same underlying decision. Do not distribute this archive to participants before elicitation.

## Offline verification

From the extracted root use Python 3.10 or later. Only the last command requires NumPy. Version 2.3.5 was used here.

    python analysis/score.py
    python bridge/paired.py check
    python bridge/one_bit.py
    python bridge/check_original.py

The first command checks all nine input manifests, links quotations to originals, totals ratings, recomputes the bench laws and enumerates the 37 tables, 17 possible fixed actions and 833 menus of one to three different actions. It checks 45 integer values of the old sorter's score. The continuous proof is on page 3. Use --write only in a working copy to regenerate the eight result files. The script checks consistency of the recorded judgements. Deciding what the text means remains a reading task.

For the depot tables and bench events, bit strings use the order 11, 10, 01, 00. A one in a mask calls East or line I. Import the CSV mask columns as text to preserve leading zeros. The bridge has its own explicit convention in bridge/README.md.

The typesetting source is in source/. In that directory run pdflatex twice on paper.tex and brief.tex. The included vector plots can be rebuilt with ReportLab by running plots.py from the source directory with the adjacent results folder available. Calculations do not require the typesetting tools.

## Timing and integrity

Every input folder has a sibling ending in -stamp. The signed times below are UTC on 18 December 2026, 11 hours behind local time. They bind the digest of each listed manifest. No prompt or response content was sent to the timestamp authority.

| Stage | Plan | First replies | Follow-up |
|---|---|---|---|
| Original | 21:17:30.668 | 21:18:38.026 | 21:19:41.684 |
| Bench | 21:20:47.050 | 21:23:15.077 | 21:23:50.976 |
| Handover | 21:24:36.258 | 21:26:13.175 | 21:26:41.751 |

The release stamp also binds a manifest of the supporting files. Run **verify-all.ps1** from PowerShell 7.4 or later to check the signatures, requests, certificate chain against the supplied root and file digests. Trust in that root must be established separately. Revocation is not checked. Receipts establish possession of hashes by the recorded times. They do not establish when a participant saw a message, authorship, independent registration, publication or scientific validity.
