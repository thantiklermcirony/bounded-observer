# Predictions, written before opening the data

Written on 15 December 2026. None of the files below has been downloaded or opened. Only the summary tables that the
authors printed for these machines have been used so far (they are in `machines.json`).

The question is whether "no run starts fresh" is a fact about ten qubits on one machine, or about machines.

**Files** (Zenodo record 21775462, version 7, August 2026, CC BY 4.0)

| File | Size | What it adds |
|---|---|---|
| `results_pittsburgh.zip` | 4.1 MB | 10 qubits of another IBM Heron machine, 30 jobs |
| `results_brisbane_Feb24.zip` | 3.2 MB | 10 qubits of an older IBM machine, 20 jobs |
| `results_brisbane_Mar24.zip` | 3.8 MB | 10 more, 22 jobs |
| `viv-gar.zip` | 10.6 MB | one job on IQM Garnet that was missing from the version used so far |

**Method.** `past.py` as it stands, with nothing tuned. Its fingerprint (SHA-256) is at the end of this page. Only the part
that reads the files will be new. "Worth" is the number `slip` returns: how much better the fit gets, in units of noise,
when the run before may push a switch. On Torino the five qubits with a switch gave 53, 846, 126, 144 and 457. The other
five gave 2, 29, 3, 7 and 10. The line is drawn at 40.

| | Prediction | It fails if | My odds |
|---|---|---|---|
| 1 | **Runs remember.** In each of the three IBM sets, at least 8 of 10 qubits depend on the run before at more than 5 standard errors. No qubit depends on the run after at more than 4. | fewer than 8 in any set, or any qubit beyond 4 | 19 in 20 |
| 2 | **The same switch on another machine.** On at least 3 of Pittsburgh's 5 worst qubits (5, 151, 115, 111, 130) the run before pushes a switch (worth 40 or more), and on at most 1 of the other 5. | fewer than 3, or more than 1 | 2 in 3 |
| 3 | **Two roads to one number.** Where prediction 2 holds and the changes between jobs are large enough to read a slip from them, the slip read from the memory alone and the slip read from the changes agree within their ranges. | any clear disagreement | 3 in 4 |
| 4 | **The past writes part of the failure.** On at least 2 of those 5 worst qubits, wiping the last three runs takes away at least a quarter of W. | fewer than 2 | 3 in 5 |
| 5 | **No switch where nothing fails.** On Brisbane at most 2 of 20 reach worth 40, and only qubits 24 (February), 67 or 81 (March). | more than 2, or any other qubit | 2 in 3 |
| 6 | **Garnet stays plain.** In the missing job no qubit shows a switch, and the left-over 1 agrees with the other twelve jobs within 4 standard errors on all 11. | any that does not | 9 in 10 |
| 7 | **Downwards again.** Every switch found under prediction 2 lowers the frequency. | one that raises it | 3 in 5 |

**What would sink the account.** If prediction 1 fails on Pittsburgh, the reading "no run is the first" is not general.
If none of the five worst Pittsburgh qubits shows a switch driven by the past, it is a fact about Torino, not about machines.

**For anyone with access to a machine**, two more, which need new runs:

* **Choose the past.** Put three runs that must end in 0 before every test run: W must move to the value that `past.py`
  gives for "past wiped". Put three that must end in 1 before it instead: W must grow. Do both in one job, shuffled.
* **Change one number.** IBM's public settings for Torino put 250 microseconds between runs. Double the wait. If the memory
  fades with time, what the run before hands on must fall to what two runs before hand on now. If it fades only when the
  qubit is used, it must stay as it was. Either way the failure must not shrink below its "past wiped" value.

**A correction, made the same day and before any of the files was opened.** The first version of this page told the reader
to keep the runs whose last three answers happened to be 0. `past_truth.py` shows on made-up qubits that this can mislead.
If a switch comes in long spells of its own, three 0s in a row may only mean that a spell is on. The past must be chosen,
not picked out afterwards. The seven predictions above are untouched. On the same made-up qubits the method they use gave
66% where the truth was 68%, and within 4 points of the truth where the past did nothing.

**Fingerprints**

`past.py` c3b89ed4241bc4f0bce3d4bafb667ec6de45d7f093dcc98de2cd1b56102bba44
`torino_switch.py` ba3446158413d30bcbb1465913c47526da724957b805158f14666f84efa97a25

## Added on 16 December 2026, with none of the files on this computer

**The judge is written and locked too.** `blind_test.py` turns each of the seven sentences into yes or no. What the
sentences left open is settled in its first lines. It has been tried only on data we knew. Torino's jobs, dressed up as
the unknown machines, pass. The same jobs with the places in the list shuffled give nothing. Switches planted in
"Brisbane" make prediction 5 fail, as they should.

**A slip on this page.** The worths quoted above for Torino (53, 846, 126, 144, 457) came from an older script that
divided by a larger noise. The number that `slip` returns, which is the rule here, gives 82, 1503, 325, 543 and 1375 for
those five, and 3, 30, 3, 8 and 10 for the rest. The line stays at 40. The judge prints the older, stricter number too, and
says so if it would change a verdict.

**How strong is the test?** We drew 30 jobs from Torino's 40, 24 times, and judged them as if they were Pittsburgh's.
Predictions 2 and 4 passed every time, 7 passed 21 times, and 3 only 11 times. So prediction 3 is strict: it can fail
where nothing is wrong, and the odds given for it above, 3 in 4, were too high. The rule stays as it is.

**One more rule, written just after 5 in the morning, with none of the files here yet.** The page of version 7 says that
the numbering of the circuits in the Pittsburgh files was corrected. The tables used so far, and so the list of
Pittsburgh's five worst qubits, come from version 6. The new files will be read with the numbering they carry. If they
give other tables than the printed ones, that will be reported. The predictions will still be judged on the five qubits
named above.

`blind_test.py` a56f91868c27105285c0e8a8ed8ccd4bd00c72ff9965a934b1bfd8bd8ab8829a
`two_roads.py` b6b91bbdc262210add014e89fe89cc0ab6a78df7ab45b3f0c3243541c03b5c67

## Result, 16 December 2026: three failed, two passed, two could not be tested

The files arrived at 5:05 in the morning, with the fingerprints shown on Zenodo's page. They give back the authors' printed
tables to eight decimal places. `blind_test.py` was run once, unchanged.

| | Prediction | Verdict | What came out |
|---|---|---|---|
| 1 | Runs remember | **Failed** | Beyond 5 standard errors: 2 of 10 on Pittsburgh, 5 of 10 on Brisbane in February, 9 of 10 in March. One qubit also reached 4.01 for the run *after*, where the limit was 4 |
| 2 | The same switch on another machine | **Failed** | No switch on any Pittsburgh qubit. The largest worth is 13, and the line was 40 |
| 3 | Two roads to one number | Not tested | There was no switch to test it on |
| 4 | The past writes part of the failure | **Failed** | On one of the five worst qubits (111). The rule asked for two |
| 5 | No switch where nothing fails | **Passed** | The largest worth on Brisbane is 22 |
| 6 | Garnet stays plain | **Passed** | The largest worth is 10, the largest gap 2.3 standard errors |
| 7 | Downwards again | Not tested | There was no switch to test it on |

Both conditions under "What would sink the account" have been met. **So "no run is the first" is not general, and the switch
that the last answers help to set is a fact about Torino, not about machines.**

**Is it a blind spot of the method?** Three checks, all made after the verdicts, say no.

* *The order of the runs is right.* Pittsburgh's job list holds 30 different orders, but all 30 result files hold the last
  one. The answers fit that order in every job (contrast 0.985 to 0.988, where a wrong list gives 0.05 or less). So one
  list was run 30 times.
* *A Torino-like memory would have shown.* Planted in Pittsburgh's own circuits and order, it was found in 60 of 60 tries.
* *No order is needed to see it.* On Pittsburgh, repeats of one setting inside a job differ by about what chance gives
  (0.98 to 1.11 times). On Torino's five worst qubits it is 2.0 to 4.6 times.

**What is left of the wider claim** (looked at after the verdicts, so it changes none of them). Prediction 1 asked about one
kind of mark only: a 1 that was not wiped, so that the next run starts wrong. By that measure the run before shows, beyond 5
standard errors, on 37 of the 51 qubits looked at so far. We then asked again with no shape assumed, letting every setting
change in its own way after a 1. That gives **44 of 51**: all 10 on Torino, 10 of 11 on Garnet, 18 of 20 on Brisbane and 6 of
10 on Pittsburgh. The run *after* stays within about 3 standard errors on all of them. Two qubits show no clear mark at all,
62 on Pittsburgh and 96 in March. By this measure too, prediction 1 would have failed on Pittsburgh.

**Memory and failure part ways.** Brisbane has the strongest memory (on qubit 81 a 1 before takes 5% off the share of 0s) and
hardly fails. Pittsburgh has the faintest (0.3% at most) and fails clearly, by about the same amount in every job. So the
cause of Pittsburgh's failures is something steady, and it is open.

**A count put right, 17 December 2026.** Three of Brisbane's qubits (18, 24 and 70) are in both of its sets, from February and from
March 2024. So the 30 qubits of this test are 27 different ones, measured in 30 sets of runs, and the 51 looked at so far are 48.
The verdicts were made set by set, and none of them changes.
