# One loop

**Daniel John Murray** · The Bounded Observer · Working paper, 16 December 2026, corrected the same day after a blind test, and once more on 17 December

*Why the passes passed, what that turned up, and what to build with it. The page `one_loop.html` shows the same in pictures. The sequel, `WHAT_A_LOOP_LEAVES.md`, asks what a loop can leave over.*

## In short

- **Nearly all the passes share one reason.** A loop can be counted from outside, over everything that goes through it, or from inside, over the small record it passes. The two counts agree. That gives both the size of a hidden record and the edge, where something never fades.
- **On one machine, the past sets a switch.** A quantum computer is tested by repeating short runs, and each is taken to start fresh. On the first 21 qubits we checked, none does. On five of them, all on IBM's Torino, the last few answers help to set a hidden switch. By our estimate that writes 30% to 67% of a failure that its discoverers say needs urgent explanation.
- **On other machines, our claim failed a blind test.** We wrote down seven predictions and then opened the files of 27 more qubits on two other IBM machines, three of them measured twice. Three predictions failed, two passed and two could not be tested. The switch is a fact about Torino, and not about machines. By a wider measure, chosen afterwards, some memory of the run before shows in 44 of 51 sets of runs, all ten of Torino's among them.
- **A memory can listen to its own loops.** In a model, a memory that is told nothing, but keeps a diary of its checks, finds out where its hidden switches are. Its edge moves from 20% of parts towards the 50% of a memory that is told. Lean checks what such a diary can tell, and what it cannot.
- **The odds.** Change one sign in the rules and no quantum record passes any more. Even so, no pass here favours this account over ordinary quantum theory, and no pass of this kind ever can.

Nothing here has been reviewed. **[Lean]** means machine-checked, **[D]** worked out here and awaiting review, **[H]** a bet.

## 1. One reason for the passes

Something goes out, passes through a small record, and comes back. Let $A$ be how the world writes on the record and $B$ how the record answers. Then

$$\det(1+zAB)=\det(1+zBA).$$

The left side counts the loop from outside and may be a huge table. The right side counts it from inside and is as small as the record. Rule 1, *no starting point*, is why they agree. The identity is known as Sylvester's. *Outside* means outside the record here. Both counts are made inside the world, by someone who goes out and comes back. Two readings follow.

| Reading | What it says | Theorem |
| --- | --- | --- |
| **Size** | The signed sums stop at the size of the record, if the loop uses every part of it. So a hidden record can be measured from outside, without seeing it | `count_from_outside` |
| **Edge** | At $z=-1$ the sum is zero exactly when something comes back as it went out. There some push is never answered, and something never fades | `edge_is_root` |

The passes in `LEAPS.md` and `PATTERNS.md` are nearly all one of these two readings, or the question beside the second: does less come back, or more?

| Where | What goes round | The record it passes through | What the loop gave | What was at risk |
| --- | --- | --- | --- | --- |
| Colour | A light goes in, a match comes out | The kinds of colour signal in the eye | Size 3, and 2 if colour-blind | Shuffled numbers fail |
| Pupils' marks, 1904 | Ability in, six marks out | One hidden ability | Size 1, roughly | Shuffled marks fail. Later data need more |
| Two questions | Ask A then B, or B then A | The state left by the first answer | A balance: equal answers keep their total | It broke in a third poll |
| IQM's Garnet | Prepare, then read | What one pulse leaves in the next | A fifth number where four should do | Predicted blind on 11 qubits |
| IBM's Torino | One run, then the next | A switch set partly by the last answers | A fifth number, and where it comes from | Predicted blind, and reached by two roads |
| A full record | Push, and wait for the answer | Any record | The edge | Proved |
| A learning machine | Examples in, answers out | 40 adjustable numbers | The edge, at exactly 40 examples | Known as double descent |
| A small dose | The same loop, slightly leaky | The same 40 | Less comes back, so the edge is blunted | A model |
| The rescue window | A system returning to itself | Two to six parts | How close the edge is | A model. The true window was usually shorter than the formula says |
| What lasts | Each part feeds the next | A loop that feeds itself | More comes back. Two states of rest need such a loop, if every part fades by itself and every push keeps its direction | Proved, and 600 made-up networks |
| Courses after trauma | A mind returning to itself | Loops of symptoms | Less, edge and more give the four known courses | Agrees with 54 studies. Not proved |
| A shared world | My view, your view, my view | The group | All end at one view, if each round shrinks every difference by at least a fixed share | Proved |
| AI trained on AI | Output becomes lesson | The model | Nothing new comes in, so rare cases fade | Shown by others |
| A bounded observer | The world, its record, the world | The observer | Two worlds that look alike: an illusion | Proved |

**Why that matters.** These are not fourteen separate confirmations. We read nearly all of them as one identity, or as the question beside it. Some rest on data, some on models and some on proofs. So the passes tell us less about the kernel than their number suggests, and more about where to look. If a loop ought to close and does not, something was not counted. Sections 3 to 5 follow that up.

## 2. What are the odds?

How likely was it that rules this simple would lead here? That is four questions.

| Question | Answer | What it means |
| --- | --- | --- |
| Could the rule have been a different one? | Give every way of joining $n+1$ trips a plus or a minus. Two choices give zero on every quantum record of size $n$, out of $2^{(n+1)!}$ **[Lean]**. For size 2 that is 2 of 64. For size 3, 1 in 8.4 million. For size 4, 1 in $7\times10^{35}$ | The rule is forced. The two are one rule with every sign turned over |
| How many made-up worlds do the rules let in? | Let staying put leave the size $n$, and every other trip a whole number from $-n$ to $n$. On six shuffles, 4 of 3,125 such worlds of size 2 pass, and 6 of 16,807 of size 3. On 24 shuffles, 8 of $2.7\times10^{19}$ of size 3 | Those that pass are exactly the quantum ones |
| Could the passes on real data be luck? | Five tests that passed, taken together: 1 in $4\times10^{13}$, after paying for the ideas tried on the way to each. The tests that failed are not counted | No. The patterns are in the data |
| Do the passes favour this account over ordinary quantum theory? | The odds do not move | Both expect every result in this paper |

So the number of ways to miss is as enormous as it feels, and it can be counted. But nobody drew the rules from a hat. They were chosen by people who already knew quantum theory, so there is no lottery that was won. What the count shows is how sharp the rules are: change one sign, and no quantum record passes any more.

The last row will not improve with more passes. For finite records the rules and quantum theory are proved to be the same worlds (`rules_iff_quantum`). Only a result on which the two differ could move those odds. This account has no record of infinite size, and no uncertainty without a partner somewhere inside that holds the missing part. Ordinary theory allows both.

What the account can do is choose the next question. Rule 1 says that a loop has no first step. A test of a qubit assumes that every run has one. That is how section 3 began.

## 3. Is any run the first?

### The assumption

`PATTERNS.md` tells of a puzzle: qubits that fail a basic test, and published papers that settle on no cause. The test repeats short runs and takes each as a fresh start. Its authors name that as an assumption. They shuffled their circuits to avoid effects of memory.

A job on Torino is a ring. Each of 200 circuits runs once, then all of them again, 10,000 times round. So each circuit always follows the same other circuit, and the first follows the last. We asked the counts alone which circuit came before each one. They named the right one for 200 of 200 places.

### What one run hands to the next [D]

- **All of the first 21 qubits remember the run before.** The effect is 6 to 97 standard errors strong, on ten qubits of Torino and eleven of IQM's Garnet. As a control we asked about the run *after*. Nothing can remember that, and nothing did ($-1.5$ to $1.0$).
- **On Garnet the memory is plain.** A little of the last 1 is left over, 0.2% to 2.0%. That cannot cause Garnet's failures, as shown below.
- **On Torino's five worst qubits it also pushes the hidden switch.** Of the other five, one (55) shows a weak push. The rest show none.
- **The answer is what is handed on.** All circuits use the same four pulses and only their phases differ. We measured the push for each of the twenty circuits that can come before. How often that circuit ends in 1 explains 94% to 98% of the differences on four of the five, and 58% on qubit 12, where the push is small.
- **The memory follows the switch.** In jobs where the switch is busy, the run before pushes 1.3 to 2.9 times as hard (links 0.43 to 0.90).

| Qubit | Switch on after 0, 0, 0 | Switch on after 1, 1, 1 | $W$ as measured | $W$ with the past wiped | **Part of the failure written by the past** |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | 0.7% ± 0.1 | 1.4% ± 0.2 | −166 | −97 ± 14 | **42% ± 9** |
| 23 | 1.1% ± 0.2 | 4.9% ± 0.2 | −288 | −97 ± 15 | **67% ± 5** |
| 42 | 0.9% ± 0.2 | 2.4% ± 0.2 | −95 | −46 ± 11 | **52% ± 11** |
| 122 | 5.0% ± 0.6 | 8.8% ± 0.4 | −197 | −138 ± 15 | **30% ± 7** |
| 124 | 3.3% ± 0.4 | 7.3% ± 0.3 | −233 | −136 ± 17 | **42% ± 6** |

$W$ is in units of 0.00001 and should be zero. "Wiped" means that the last three runs had all ended in 0.

### Two ways to carry the past [Lean]

A run can carry the past in where it *starts*, or in how it *goes*. Its first half prepares the qubit, and its second half reads it. A wrong start is a secret that only the first half knows. If the qubit has only its two levels, such a secret never shows in this test, as long as it has nothing to do with which second half follows (`secret_of_preparations`). That is what shuffling the circuits is for. So what Garnet hands on, a left-over 1, cannot be why Garnet fails. On Torino's five worst qubits the past sits outside the qubit and pushes on every pulse **[D]**, so both halves of the run feel it. That can show (`shared_secret_shows`), and it does.

**Minds have been asked the same two questions.** People who judge one picture after another also carry the last trial into the next.

| Question | On Torino's five | In people |
| --- | --- | --- |
| Is it the last question that is handed on, or the last answer? | The answer, clearly on four of the five | The answer, in a new study and four older ones. The last picture did not attract in any of them |
| Does it move where the next one starts, or how it goes? | How it goes | How it goes. In six data sets this explained the differences between people |

Other studies of people disagree on the first line, so it is not settled. Nothing is shared here but the shape of the test: a row of trials, each taken for a fresh start.

### Two roads to one number [D]

While the switch is on, every pulse slips by the same angle. We had read that angle from how the tables change between jobs, where the order of runs plays no part. The memory inside a job gives it a second time, from data the first road does not use.

| Qubit | Slip per pulse, from the changes between jobs | From the memory alone |
| ---: | ---: | ---: |
| 12 | −0.95 (−1.00 to −0.90) | −0.72 (−0.95 to −0.42) |
| 23 | −0.85 (−0.90 to −0.78) | −0.80 (−0.85 to −0.72) |
| 42 | −0.88 (−1.05 to −0.70) | −0.80 (−0.93 to −0.68) |
| 122 | −0.47 (−0.68 to −0.25) | −0.60 (−0.72 to −0.50) |
| 124 | −0.72 (−0.75 to −0.68) | −0.78 (−0.82 to −0.70) |

Angles are in radians, and ranges hold 95% of fresh draws of the 40 jobs. On all five the difference is within error. In plain units the qubit runs about 2 to 5 MHz too low.

### Can counts alone tell? [Lean]

The public files hold counts, not the runs one by one. But a fair lot chose what came before each circuit, so the counts work like a trial with random groups. **If the counts differ between two choices of what came before, the past acts, whatever is hidden and however long it lasts** (`trace_means_memory`). Two such choices are enough to say what would be seen after a sure 0, as long as the hidden thing does not also change how the run before ends (`chosen_past_from_counts`).

We also tried this on made-up qubits, where the experiment itself can be done: put three runs that must end in 0 before every test run.

| Made-up qubit | Truly written by the past | From counts, our method | By picking out runs that followed 0, 0, 0 |
| --- | ---: | ---: | ---: |
| A 1 pushes the switch on | 68% | 66% | 61% |
| The switch comes by chance | 2% | −2% | −2% |
| It comes in long spells | −2% | −1% | **−207%** |
| By chance, and a 1 is left over | −8% | −6% | −7% |

The last column is a warning. If a switch comes in long spells, three 0s in a row may only mean that a spell is on. Lean holds an example in which the past does nothing. Yet all the runs that happened to follow a 0 show one answer, while after a chosen 0 only half of them would (`sorting_misleads`). **To learn what your past does to you, let a fair lot choose some of it.** Trials in medicine rest on the same rule.

### The blind test [D]

Is this a fact about machines, or about Torino? Before opening four more files we wrote down seven predictions, our odds, and what would sink the account. The program that judges them was locked first and run once. `patterns/PREDICTIONS.md` has the whole record. Brisbane has two sets of ten qubits, from February and from March 2024. Three qubits are in both and count twice here.

| | Prediction | Verdict | What came out |
| ---: | --- | --- | --- |
| 1 | Runs remember, on at least 8 of 10 qubits in each set | **Failed** | 2 of 10 on Pittsburgh, 5 and 9 of 10 on Brisbane. One qubit also reached 4.01 standard errors for the run *after*, where the limit was 4 |
| 2 | Pittsburgh's worst qubits have the same switch | **Failed** | No switch on any of them |
| 3 | There too, two roads lead to one slip | Not tested | There was no switch |
| 4 | The past writes part of Pittsburgh's failure, on at least two qubits | **Failed** | On one |
| 5 | No switch on Brisbane, where little fails | **Passed** | None |
| 6 | Garnet's missing job stays plain | **Passed** | It does |
| 7 | Every new switch lowers the frequency | Not tested | There was no switch |

**Could the method have missed it?** Hardly. A memory like Torino's, planted in Pittsburgh's own circuits, was found in 60 of 60 tries. So the switch that listens to the last answers belongs to Torino.

**What is left of the wider claim.** Prediction 1 asked about one kind of mark only, a left-over 1. By that measure the run before shows in 37 of 51 sets of runs. Afterwards we asked again and let every setting change in its own way. That gives 44 of 51: all 10 on Torino, 10 of 11 on Garnet, 18 of 20 on Brisbane and 6 of 10 on Pittsburgh. By this wider measure the run *after* stays within about 3 standard errors on all of them.

**Memory and failure part ways.** Of the new machines, Brisbane has the stronger memory and hardly fails. Pittsburgh has the faintest and fails clearly, by about the same amount in every job. Its cause is something steady, and it is open. Garnet's tail from pulse to pulse is a lead: it points the right way on all ten qubits (link 0.83). In a freer version of the model the link drops to 0.39, so it is not an answer.

### What it may be [H]

A defect beside the qubit could take up its energy, hold it for a while, and pull the qubit's frequency down while it does. IBM's public settings put 250 microseconds between runs on Torino. The push fades within two to four runs, so such a defect would hold its charge for about 0.15 to 0.55 thousandths of a second. Defects that are charged by use and remember it were reported in 2026. What is left after wiping has another cause.

### What could be wrong

- It is one machine. Our blind test did not find the switch on two others, and nobody else has checked it. IBM retired Torino in April 2026, so the machine can no longer be asked.
- "Wiped" is worked out with a straight line for each setting. No job was run that way.
- $W$ does not come from drift between jobs: worked out inside single jobs it is the same. Qubit 23 is the strongest case and qubit 12 the weakest.
- The slips of the first road were known before we looked at the second.

## 4. A floor that needs no story

If some answer always comes, a record of four numbers that is shown five things must have an illusion: two mixtures with nothing in common that look the same **[Lean]** (`illusion_exists`). If no two such mixtures look the same, some runs went through something larger. Take the two that are hardest to tell apart. How far they still differ in the chance of an answer is a floor on the share of such runs, whatever the cause (`clean_share`).

It takes twenty short circuits. Of 48 qubits on four machines, 25 needed something more. The highest floors are on Torino: 1.10% of the runs on qubit 124, and 0.93% on qubit 23. On Garnet the highest is 0.61%, on Pittsburgh 0.36% and on Brisbane 0.16%. Of 2,000 made-up qubits with ordinary faults and nothing hidden, none was accused.

The same program knows nothing about qubits. Given the colours of light from ytterbium atoms, it finds that mass and nuclear size do not explain them, and that one more number is still not quite enough. Its misfit, 25.4, is the one found by the physicists who published the data in 2022.

## 5. A memory that listens to its own loops

Section 3 says that hidden switches leave marks in the loops. Can a machine then find its switches by itself?

Take a quantum memory made of many parts. Some have a switch on, and in each round those flip with a chance of one half. The memory sees only its checks. Each check says whether an odd number of its parts flipped. Nobody tells it which parts are bad. It may keep a diary of the last rounds of checks.

### What is proved [Lean]

- **A closed region looks even in every round.** If a hurt part crosses the border of a set of checks, the set looks odd in exactly half of the possible rounds (`closed_iff`, `half_of_the_rounds`). A diary of $K$ rounds misses it once in $2^K$ (`diary_misses`).
- **An endless diary tells exactly which checks belong together.** No more and no less (`diary_is_regions`).
- **What is left unknown is a loop** (`left_is_a_loop`). It does no harm if every repair stays inside the regions and no region goes all the way round the memory (`kept_unless_it_goes_round`).

Finding those regions takes the same kind of sum as finding the size of a hidden record: which rows of a table follow from the others **[D]**.

### What the model shows [D]

The edge is the share of switched-on parts beyond which a larger memory no longer helps. These are toric codes of 8, 16 and 24 parts across.

| Observer | Edge |
| --- | ---: |
| Sees only this round | 19.8% ± 0.1 |
| Keeps a diary of 16 rounds | 35.9% ± 0.2 |
| 32 rounds | 41.1% ± 0.1 |
| 64 rounds | 45.3% ± 0.4 |
| 128 rounds | 47.6% ± 0.7 |
| 256 rounds | 49.6% ± 0.8 |
| 640 rounds | 50.4% ± 2.3 |
| Is told which switches are on | 49.9% ± 0.1 |
| Is told, but one word in twenty is wrong | 40.8% ± 0.1 |

The model gives back what is known: 19.8% is twice the published 9.9% for this way of repairing, and 50% is proved for a memory that is told. No repair that sees only one round can pass about 22%, twice the published 10.9%. From 32 rounds on, each doubling of the diary takes away about half of what is missing from 50%.

**Why it could matter for real machines [H].** A slip of 2 to 5 MHz goes round several times in a millionth of a second, so while Torino's switch is on, one of the qubit's two kinds of reading is almost random, as in the model. If a round of checks takes a few millionths of a second, the switch stays put for about a hundred rounds. That is as long as a useful diary.

**What the model leaves out.** Checks are never wrong, good parts never fail, only one kind of flip is followed, and the switches stay put while the diary runs. Real checks are sometimes wrong. How a diary copes with that is the open question.

## 6. What fell

| What we had thought | What we found |
| --- | --- |
| Qubits 122 and 124 share a switch | They share a small extra event, in at least 1 run in 770. Their own switches are on in 6% to 7% of runs. Qubit 122 also remembers a little of what 124 ended in, but not the other way round |
| The switches return to one exact quiet level | A smoothly wandering share does as well |
| The switch only changes between jobs | Inside a job every circuit samples the whole job, so a change there would not show |
| The failure does not come from the run before | We had tested that on Garnet only. On Torino it is a third to two thirds true |
| Pick out runs by their last answers | It can mislead. The past must be chosen |
| No run is the first, on any machine | It failed our own blind test. A faint memory shows on most qubits, and not on all |
| A switch set by the last answers is something machines have | None on 27 qubits of two other IBM machines. It is a fact about Torino |
| Wiping removes 50% on qubit 23 | An error in our script. It is 67%. A second method caught it |

## 7. What is old, and what may be ours

**Known.** The identity in section 1, and the signed sum that goes with it (`THE_ONE_LAW.md`, section 17, names its sources). Qubits that are not fully reset between runs. Defects that keep a memory. That a test of this kind needs two halves with no secret in common (Bowles, Quintino and Brunner, 2014). Comparing the counts of the same circuits in different surroundings, to see whether the surroundings act (Rudinger and others, 2019). Working out what a cause does from what a lot has chosen: the method of instrumental variables, which goes back to Wright (1928). The edges of 9.9%, 10.9% and 50%. Hearing hidden states in the history of checks, and repairs that learn from it. Exact conditions for what checks can tell about noise (Wagner and others, 2023, and Zheng and others, 2026).

**What may be ours.** We have not found these two stated. That on five qubits of IBM's Torino the last runs account for an estimated 30% to 67% of this failure, with the same slip from two roads. And that, for parts that flip half the time, an endless diary tells exactly which checks belong together. The second is a short step from textbook facts about graphs. Our search was limited.

**Not claimed.** That any of this shows the kernel is true of nature.

## 8. What to build

1. **Find Pittsburgh's steady cause.** The blind test is done (section 3), and this is what it leaves open. A short rest between the pulses tells a tail from a shift that lasts the whole run (`PATTERNS.md`, section 4).
2. **Choose the past.** Put three runs that must end in 0 before every test run, or three that must end in 1. The counts already say how much the failure should move: by a third to two thirds on a machine like Torino, and hardly at all on one like Pittsburgh.
3. **Change one number.** Double the wait between runs. If the memory fades with time, what the run before hands on must fall to what two runs before hand on now.
4. **A diary that can live with wrong checks.**
5. **The aim.** A machine that finds, places and works around its own hidden records, told by nobody, from the loops that do not close.

From inside, finding something out is one event: a loop that ought to close, and does not.

## 9. Check it yourself

From the folder `patterns/`. All need numpy and scipy.

| Section | Run | Time |
| --- | --- | --- |
| 2 | `python odds.py` | under a minute |
| 3 | `python past.py`, `python two_roads.py`, `python past_truth.py` | three minutes, one, two |
| 3, the blind test | `python blind_test.py`, `python after_blind.py` | a minute, three |
| 4 | `python finder.py` | one minute |
| 5 | `python memory.py quick`, or `python memory.py` in full | one minute, or twenty |

| In this paper | Theorem, in `OneLoop.lean`, `Past.lean` or `Diary.lean` |
| --- | --- |
| Outside is inside | `outside_is_inside`, `same_count`, `count_from_outside` |
| The edge | `edge_is_root`, `edge_from_outside` |
| What outside can know of inside | `least_record`, `same_table_same_record`, `same_steps_same_loops` |
| The rule has no rivals | `only_sign_rule`, `odds_of_the_rule` |
| Illusions and the floor | `illusion_exists`, `clean_share` |
| Two ways to carry the past | `secret_of_preparations`, `shared_secret_shows`, in `Patterns.lean` |
| The past, from counts alone | `no_memory_no_trace`, `trace_means_memory`, `seen_line`, `chosen_past_from_counts`, `sorting_misleads` |
| Told where | `known_places`, `unknown_places`, `unknown_places_fail` |
| The diary | `closed_iff`, `half_of_the_rounds`, `diary_misses`, `diary_is_regions`, `left_is_a_loop`, `kept_unless_it_goes_round` |

## Sources

**The failed test.** Rybotycki, Białecki, Batle, Tworzydło and Bednorz: [paper, arXiv 2404.06792](https://arxiv.org/abs/2404.06792), [Scientific Reports](https://www.nature.com/articles/s41598-025-27248-7), [counts used here, Zenodo 17223687, CC BY 4.0](https://zenodo.org/records/17223687), [newer version, used for the blind test, Zenodo 21775462, CC BY 4.0](https://zenodo.org/records/21775462). [IBM on the order of runs and imperfect reset](https://quantum.cloud.ibm.com/docs/en/guides/repetition-rate-execution). [IBM's public settings for Torino](https://github.com/Qiskit/qiskit-ibm-runtime/tree/main/qiskit_ibm_runtime/fake_provider/backends/torino). [Two halves with no secret in common, Bowles, Quintino and Brunner 2014](https://arxiv.org/abs/1311.1525). [Taking the last answer for the next start, Werninghaus, Egger and Filipp 2021](https://arxiv.org/abs/2010.06576).

**Counts that show what acts.** [The same circuits in different surroundings, Rudinger and others 2019](https://arxiv.org/abs/1810.05651). [Instrumental variables, after Wright 1928](https://en.wikipedia.org/wiki/Instrumental_variables_estimation).

**Defects.** [Defects charged by use that keep a memory, Gosling and others 2026](https://arxiv.org/abs/2603.11889). [Defects that last over a second, 2026](https://arxiv.org/abs/2610.21853). [Long memory in a bath of defects, 2026](https://arxiv.org/abs/2608.10087).

**Minds, found through PubMed.** [The last answer attracts, not the last picture, Sadil and others 2024](https://doi.org/10.3758/s13423-023-02320-3). [The past changes how evidence is taken in, not where it starts, Urai and others 2019](https://doi.org/10.7554/eLife.46331).

**Memories.** [The 9.9% edge, Delfosse and Nickerson 2021](https://arxiv.org/abs/1709.06218). [What one round allows, about 10.9%, found by Honecker, Picco and Pujol 2001 and by Merz and Chalker 2002, as Wang, Harrington and Preskill 2003 explain](https://arxiv.org/abs/quant-ph/0207088). [The 50% edge, Stace, Barrett and Doherty 2009](https://arxiv.org/abs/0904.3556). [Hearing hidden states in the checks, Varbanov and others 2020](https://arxiv.org/abs/2002.07119). What checks can tell about noise: [Wagner and others 2023](https://arxiv.org/abs/2209.09267) and [Zheng and others 2026](https://arxiv.org/abs/2601.22286). Repairs that follow drift: [Bhardwaj and others 2025](https://arxiv.org/abs/2511.09491) and [Miao and others 2026](https://arxiv.org/abs/2607.28422). Drift as a sign of which runs to throw away: [Hoyt and others 2026](https://arxiv.org/abs/2609.29018).

**Atoms.** [Ytterbium, 2022](https://arxiv.org/abs/2201.03578) and [2025](https://arxiv.org/abs/2403.07792).

Prepared with assistance from Claude and other AI systems. The author is responsible for final review.
