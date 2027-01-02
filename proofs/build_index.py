#!/usr/bin/env python3
"""Build the Lean source directory and its ledger crosswalk. Python 3.10+, stdlib.

    python proofs/build_index.py                 # refresh generated files
    python proofs/build_index.py --check         # read only
    python proofs/build_index.py --check --verify-echo
    python proofs/build_index.py --check --verify-ida
    python proofs/build_index.py --find 'clock'
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import html
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BLOB = "https://github.com/thantiklermcirony/bounded-observer/blob/main/"
STANDALONE = {
    "echo": ("proofs/echo/LinkEcho.lean",),
    "ida": ("proofs/ida/FollowUp.lean", "proofs/ida/IDAGain.lean", "proofs/ida/ReturnModel.lean"),
}
PIN = "leanprover/lean4:v4.37.0-rc2"
RECORDS = "papers/records-2026-12-20"
BOUNDARY = "papers/inside-2026-12-20/18-boundary"
CURRENT = "papers/records-2026-12-22/collection"
MEASURE = "papers/measure-2026-12-24"
RETURNS = "papers/return-2026-12-24"
OBSERVATION = "papers/observation-2026-12-24"
HOLDING = "papers/records-2026-12-25"
SIGNAL = "papers/signal-2026-12-25"
RELAY = "papers/relay-2026-12-25"
RELAY_STUDIES = range(141, 192)
RELAY_TITLE = f"R{RELAY_STUDIES[0]}–R{RELAY_STUDIES[-1]} · Clocks, records and signal geometry"
DETECTOR = "papers/relay-2026-12-26"
DETECTOR_STUDIES = range(192, 237)
DETECTOR_TITLE = f"R{DETECTOR_STUDIES[0]}–R{DETECTOR_STUDIES[-1]} · From shared geometry to a detector that gravitates"
RESPONSE = "papers/relay-2026-12-27"
RESPONSE_STUDIES = range(237, 252)
RESPONSE_TITLE = f"R{RESPONSE_STUDIES[0]}–R{RESPONSE_STUDIES[-1]} · What a finite detector can distinguish"
ACCESS = "papers/relay-2026-12-28"
ACCESS_STUDIES = range(252, 309)
ACCESS_TITLE = f"R{ACCESS_STUDIES[0]}–R{ACCESS_STUDIES[-1]} · Which records can a finite observer recover?"
IDENTIFY = "papers/relay-2026-12-28b"
IDENTIFY_STUDIES = range(309, 327)
IDENTIFY_TITLE = f"R{IDENTIFY_STUDIES[0]}–R{IDENTIFY_STUDIES[-1]} · What can the apparatus itself reveal?"
COMPARE = "papers/relay-2026-12-28c"
COMPARE_STUDIES = range(327, 334)
COMPARE_TITLE = f"R{COMPARE_STUDIES[0]}–R{COMPARE_STUDIES[-1]} · What can two records reveal together?"
QUESTIONS = "papers/relay-2026-12-29"
QUESTIONS_TITLE = "R334–R362 · What can observers verify from inside?"
QUESTIONS_COPIES = {
    f"{QUESTIONS}/Inside-R335/Local.lean": f"{QUESTIONS}/Six-comparisons-R334/Local.lean",
}
QUESTIONS_LAW = {f"{QUESTIONS}/Inside-R{n}/{name}.lean" for n, name in (
    (341, "Reach"), (345, "Return"), (347, "Replay"), (348, "Return"),
    (352, "Ports"), (353, "Echo"), (354, "Back"), (356, "Interfere"))}
OBSERVERS = "papers/relay-2026-12-30b"
FEEDBACK = "papers/relay-2026-12-31"
FEEDBACK_TITLE = "R452–R500 · Records, references and feedback"
STUDY_INDEX = "registry/studies-R412-R500.json"
HISTORIES = "papers/relay-2027-01-01"
HISTORIES_TITLE = "R501–R545 · What can a record tell us about the next trial?"
HISTORIES_INDEX = "registry/studies-R501-R545.json"
FLAGS = "papers/relay-2027-01-01b"
FLAGS_TITLE = "R546–R553 · What must two observers be able to compare?"
FLAGS_INDEX = "registry/studies-R546-R553.json"
CAPACITY = "papers/relay-2027-01-02"
CAPACITY_TITLE = "R554–R570 · How much can one sample remember?"
CAPACITY_INDEX = "registry/studies-R554-R570.json"
CAPACITY_COPIES = {
    f"{CAPACITY}/Draft-R{copy}.lean": f"{edition}/Draft-R{original}.lean"
    for copy, edition, original in (
        ("555/Base", FLAGS, "546/Archive"), ("555/Relative", FLAGS, "547/Archive"),
        ("555/Archive", FLAGS, "553/Archive"), ("555/Markers", CAPACITY, "554/Markers"),
        ("558/Latch", CAPACITY, "557/Latch"))}
# These two public helpers were compiled in their own files, but their
# #print axioms commands belong to the separate replay in CHECKS.md.
CAPACITY_HELPERS = {
    CAPACITY+"/Draft-R562/ThreeLetters.lean": "ThreeLetters.df",
    CAPACITY+"/Draft-R565/Stride.lean": "BulkSign.plus_two",
}
CAPACITY_REPORT = CAPACITY+"/Helpers.txt"
MARKS = "papers/marks-2027-01-02"
MARKS_TITLE = "R571 · The missing record"
MARKS_INDEX = "registry/studies-R571.json"
SCALES = "papers/scales-2027-01-02"
SCALES_TITLE = "R572 · One scale per vertex"
SCALES_INDEX = "registry/studies-R572.json"
SCALES_GUIDE = {
    "edge_cancellation": "Cancel a nonzero factor in the relation at the two ends of an edge.",
    "triangle_centres": "Add the three contributions of one triangle.",
    "area_row": "Check the factor four in the area row.",
    "zero_sum_local": "A finite sum of nonnegative terms vanishes only if each term vanishes.",
    "psd_cross": "Nonnegativity in every real direction forces the linear term at a zero to vanish.",
    "primitive_kernel": "Given the local quadratic signs and global cancellation, every cross term vanishes.",
    "cofactor_sum": "Reduce an affine cofactor sum to twice the common weighted value.",
    "flip_negative": "Check the sign of the added square under the stated cofactor signs.",
    "new_coordinate": "Invert the replacement of one coordinate by an affine expression.",
    "two_covers": "Recover the periodic and nontrivial counts from two cover identities.",
    "saturation": "If the total reaches the sum of lower bounds, each individual bound is attained.",
    "polynomial_bound": "Bound the reference polynomial using the two assumed square bounds.",
    "polynomial_pos": "Deduce strict positivity when the first parameter is positive.",
    "signed_support": "Combine two signed heights with a common weight.",
    "eliminate_vertex": "Complete the square to eliminate one intermediate vertex.",
    "weighted_null": "A zero energy with strictly positive weights forces each difference to vanish.",
    "long_wave": "A balanced weighted field minimizes energy against the stated correction.",
}
PORT_RECORDS = "papers/returns-2027-01-02"
PORT_TITLE = "R573–R574 · What returns reveal"
PORT_INDEX = "registry/studies-R574.json"
READER_RECORDS = "papers/reader-2027-01-03"
READER_TITLE = "R575–R601 · What the reader changes"
READER_INDEX = "registry/studies-R601.json"
# Modules without a same-stem paper use these descriptions. The source
# inventory comes from the dated files, including independent supplements.
READER_TOPICS = {
    "Three": "Polynomial constraint on a three-state return model",
    "CutPort": "Two cuts of a paired equilibrium experiment",
    "RestStep": "Commuting records and recurrence at every tick",
    "FilterPath": "Stability of a three-step path",
    "Mass": "Anticommutation, dispersion and a fourth pulse",
    "EdgeBudget": "Finite bounds on repeated energy shifts",
    "PairCounts": "Sharp bounds on disagreements from two marginal counts",
    "Ceilings": "Minimum edge cost and Gram inequalities",
    "Orbit": "Testing a permanent subspace condition with finitely many iterates",
    "Port": "Interpolation on a finite grid and two-state matrix identities",
    "Return": "Memory paths, cycles and order bounds",
    "Witness": "Mixtures and repeated trials",
    "Balance": "Comparing the clock and the record weight",
    "Fold": "Two-step detector bounds and a relative phase",
    "Bandwidth": "Gaps, bandwidth and passivity",
    "Activation": "Energy ordering across sectors",
    "Cycle": "Sign of the work in one cycle",
    "Reload": "Tail bounds and the cost of missing mass",
    "Embedding": "Weighted comparisons and cancellations",
    "Record": "Separation and overlap of six-symbol records",
    "Visits": "Parity and timing margins",
    "RecordLaw": "Projection and the first surviving echo coefficient",
    "Steps": "Finite masks, leakage and separation",
    "Common": "Graph distances, phases and counts",
    "Signal": "Interrupted propagation and two delays",
    "Perfect": "Two-spin prediction and threshold inequalities",
    "Radius": "Counting shells and bounding the range",
    "Reversal": "Propagation of an identity from a spanning set",
    "Angles": "Angular defect and first variation",
    "Compare": "Expansion, extrapolation and recovery of curvature",
    "Freedom": "Dimension bounds under competing tensor ranks",
    "Relative": "Recovering a sign with a shared unknown origin",
    "Patch": "Pressure, tilt and a finite comparison",
    "Angular": "Taylor coefficients and angular resolution",
    "Bands": "Decoding with prescribed integer intervals",
    "Records": "Stress inversion, constraints and resolution",
    "Kernel": "Cancellation, transverse polynomials and derivative isolation",
    "Marks": "Arrival windows, calibration and transport",
    "Species": "Mass scaling and regrouping at fixed velocity",
    "Matter": "Material energy, pressure, sound speed and conversion",
    "Spectral": "Cosine separation and frequency brackets",
    "Intervals": "Phase intervals, dephasing and variance",
    "Side": "Conditional phases and coarse measurements",
    "Volume": "Constraint, clock and finite comparison",
    "FilterFive": "Five-site filtering and minimum span",
    "Optics": "Optical recovery of energy and pressure",
    "Period": "Periodicity and the net signal",
    "WaveBounds": "Attenuation and the cost of protecting a signal",
    "Charge": "Reference loss and pair spread",
    "Dicke": "Transport between charge sectors",
    "Limit": "Minimum weights and alias bounds",
    "ReaderStrain": "Strain, placement and compression bounds",
    "Prefix": "Partial sums and periodic carrier modes",
    "Transport": "Finite-angle correction and amplification",
    "Transfer": "Reusing an energy standard in three settings",
    "Rows": "Sampling identities for a noiseless reader",
    "Signs": "Sign comparisons, decision depth and errors",
}
PORT_GUIDE = {
    "Odds.p_range": "The specified binary response lies strictly between zero and one.",
    "Odds.odds": "Its odds equal the square of the exponential of the input.",
    "Odds.score_bound": "The absolute score of the binary reading is at most one.",
    "Odds.w_deriv": "The derivative of the scale weight is the weight times its score.",
    "Odds.angle_deriv": "The angle coordinate has the scale weight as its derivative.",
    "Odds.w_continuous": "The scale weight varies continuously with the input.",
    "Odds.w_int": "The scale weight is integrable over the real line.",
    "Odds.normalization": "The total scale weight on the real line is π.",
    "Odds.window_deriv": "For a continuous response, shifting a window gives a derivative fixed by its endpoints.",
    "Odds.window_norm": "A response bounded by one gives an integral no larger in magnitude than the window width.",
    "Odds.response_int": "Weighting a bounded continuous response gives an integrable reading.",
    "Odds.matched_record": "Integrating the scored window gives the difference between two weighted readings times the slope.",
    "Odds.score_integrates_to_zero": "The weighted score integrates to zero.",
    "Odds.normalized_identity": "Normalize the matched reading by the total weight and a positive window width.",
    "Odds.scale_dimension": "Solve the assumed scaling relation for a positive dimension and show the slope is less than two.",
    "Odds.four_condition": "The specified equality of the two powers holds exactly at dimension four.",
    "Odds.fisher_length": "For this binary law, the Fisher information equals the square of the scale weight.",
    "Odds.p_deriv": "Differentiate the binary probability in the given log coordinate.",
    "Odds.two_bit_calibration": "Solve the calibration equation when the measured factor is positive.",
    "Odds.split_test": "A normalized difference of minus one third fixes the second positive input at twice the first.",
    "Odds.echo_gap": "The gap between two ways of averaging squared readings is a weighted square.",
    "Odds.different_shapes": "Distinct readings with both mixture weights positive make the gap strictly positive.",
    "Odds.ratio_test": "Bound a nonnegative slope from two error intervals when the denominator stays positive.",
    "Sweep.integral_exists": "The difference of two translated response curves is integrable.",
    "Sweep.primitive_deriv": "Differentiate the translated antiderivative of the response.",
    "Sweep.reverse_primitive": "Rewrite the antiderivative using the negative of its input.",
    "Sweep.primitive_top": "The translated antiderivative tends to zero at positive infinity.",
    "Sweep.translate": "The integrated difference of two response curves gives the difference of their shifts.",
    "Sweep.paired": "A common offset cancels when paired readings are integrated over all shifts.",
    "Sweep.finite_population": "The paired scaling identity survives a weighted sum over a finite population.",
    "Sweep.with_drift": "Different offsets in a pair add their difference to the integrated comparison.",
    "Sweep.design": "Each pair can have its own common offset in the weighted comparison.",
    "Race.conditioned_balance": "The comparison gap vanishes exactly when the second odds squared equal the first odds.",
    "Race.factor": "Factor the directed comparison into an odds difference and an imbalance of squared odds.",
    "Race.exponent_sign": "Isolate the factor that changes sign when the second parameter crosses the squared scale ratio.",
    "Race.dimension_balance": "For unequal sizes and the two specified scaling powers, squared balance selects dimension four.",
    "Race.same_pair": "Subtracting crossed products from matched products gives a square.",
    "Race.no_cancellation": "A positively weighted sum of squares vanishes exactly when every term vanishes.",
    "Race.remove_floor": "Convert a relation between successive differences into a relation between normalized comparisons.",
    "Race.floor_statistic": "Factor the comparison after imposing the ratio between the two differences.",
    "Gate.directed": "Factor the directed score when one hit amplitude is a multiple of the other.",
    "Gate.separate_hits": "Separate the common squared amplitude from the two factors that set the sign.",
    "Gate.equal_signs": "Under the stated hit balance the two weighted sign totals agree.",
    "ReturnLaw.vandermonde": "On a finite set, vanishing moments from degree zero through one less than its size force all weights to vanish.",
    "ReturnLaw.common_support": "Two weight lists on the same finite support agree if sufficiently many moments match.",
    "ReturnLaw.from_union": "For two supports of size at most n, matching the first 2n moments gives equal sums against every test function.",
    "ReturnLaw.signal_eq": "Matching return probabilities through tick 2N gives matching transformed readings through degree 2N minus one.",
    "ReturnLaw.exact_mass": "Under the moment representation and support bound, equal early returns fix the scaled inverse moment.",
    "ReturnLaw.alternating": "An alternating binomial sum recovers a power from powers of the complement.",
    "ReturnLaw.observe_moment": "For normalized weights and positive entry probability, transform the stated observations into moments.",
    "ReturnLaw.observation_theorem": "With at most N atoms and a common positive entry probability, exact agreement through tick 2N fixes all later returns and the scaled inverse moment.",
    "ReturnLaw.squared_balance": "Even when entry factors differ, matching transformed moments implies the stated balance with squared entry factors.",
    "ReturnLaw.residual": "For positive atoms, the error in a trial inverse formula is a weighted sum of squared residuals divided by the atoms.",
    "ReturnLaw.lower": "Nonnegative weights make the trial inverse formula a lower bound on the inverse moment.",
    "ReturnLaw.three_tick": "Factor the difference between the matched and crossed three-tick products.",
    "ReturnLaw.dilation": "Under the specified dilation, isolate the factor comparing squared conductance scaling with mass scaling.",
    "ReturnLaw.two_tick": "Three linear constraints on four coefficients force two to vanish and the other two to cancel.",
    "Monitor.long_reversible": "The five-reading score is nonnegative for any finite moment list with nonnegative weights.",
    "Monitor.short_reversible": "The three-reading score is nonnegative for the same class of moment lists.",
    "Monitor.first": "Compute the three-reading score as a polynomial of retained coherence.",
    "Monitor.second": "Compute the five-reading score as a polynomial of retained coherence.",
    "Monitor.determinant": "Factor the three-by-three Hankel determinant of the first five survival readings.",
    "Monitor.separated": "For positive retained coherence, at least one normalized score is at most minus 5/128 times that coherence.",
    "Monitor.detected": "At least one of the two scores is negative whenever retained coherence is positive.",
    "Monitor.cannot_match": "No finite real moment list with nonnegative weights matches all five readings at positive coherence.",
}
FLAGS_COPIES = {
    f"{FLAGS}/Draft-R{copy}.lean": f"{FLAGS}/Draft-R{original}.lean"
    for copy, original in (
        ("547/Base", "546/Archive"), ("552/Base", "546/Archive"),
        ("552/Relative", "547/Archive"), ("553/Base", "546/Archive"),
        ("553/Relative", "547/Archive"))}
# Independent replay folders retain their prerequisites. Count each once
# only after comparing both the source and the saved compiler output.
HISTORIES_COPIES = {
    f"{HISTORIES}/Draft-R{copy}.lean": f"{HISTORIES}/Draft-R{original}.lean"
    for copy, original in (
        ("512/Base510", "510/Inside"), ("514/Base510", "510/Inside"),
        ("517/Base510", "510/Inside"), ("517/Inside", "514/Inside"),
        ("518/Base510", "510/Inside"), ("518/Faces512", "512/Inside"),
        ("518/Inside", "514/Inside"), ("518/Trine", "517/Trine"),
        ("525/Returns", "524/Returns"), ("527/Finite", "526/Finite"),
        ("527/Plane", "526/Plane"))}

FINITE = "papers/relay-2026-12-30"
FINITE_STUDIES = range(363, 412)
FINITE_TITLE = f"R{FINITE_STUDIES[0]}–R{FINITE_STUDIES[-1]} · What can a finite observer establish?"
FINITE_LAW = {f"{FINITE}/Draft-R{n}/{name}.lean" for n, name in (
    (364, "Exchange"), (373, "LawPair"), (380, "Frame"), (409, "Lag"),
    (410, "Routes"), (411, "Pair"))}
RELAY_LIBRARIES = {"relay141", "relay192", "relay237", "relay252", "relay309", "relay327", "relay334", "relay363", "relay412", "relay452", "relay501", "relay546", "relay554", "relay571", "relay572", "relay574", "relay601"}
REPORT_LIBRARIES = RELAY_LIBRARIES | {"ranking", "return", "observation", "holding", "signal", "idalab"}
# The R332 archive keeps the earlier study for independent replay. Verify
# the source and its compiler report against the canonical pair in R331.
COMPARE_COPIES = {
    f"{COMPARE}/Inside-R332/R331/Angle.lean": f"{COMPARE}/Inside-R331/Angle.lean",
}
# The standalone repeats use numbered filenames. Keep both copies of R266
# as independent checks, crediting its declarations only at the original.
ACCESS_COPIES = {
    f"{ACCESS}/Inside-R{later}/Record{earlier}.lean": f"{ACCESS}/Inside-R{earlier}/Record.lean"
    for later, earlier in [(267, 266), (268, 266), (268, 267)]
}
# The later packages carry these sources and their reports for independent replay.
DETECTOR_COPIES = {
    f"{DETECTOR}/Inside-R{later}/{name}.lean": f"{DETECTOR}/Inside-R{earlier}/{name}.lean"
    for later, earlier, modules in [
        (194, 193, ("Energy",)),
        (196, 195, ("TwoRadii",)),
        (198, 197, ("Common", "Continuation", "Profiles")),
        (202, 201, ("Average",)),
        (203, 202, ("Loop", "Ports")),
    ]
    for name in modules
}
# The IDA lab already publishes these three Lean files and their reports.
# Match full paths: the R128 Offer study also has a file called Choice.lean.
SIGNAL_COPIES = {
    SIGNAL+"/Inside-R132/Reach/Reach.lean": "apps/ida-lab/coverage/Reach.lean",
    SIGNAL+"/Inside-R134/Choice/Choice.lean": "apps/ida-lab/Choice/Choice.lean",
    SIGNAL+"/Inside-R136/Timing/Timing.lean": "apps/ida-lab/Match/Timing.lean",
}
# These two studies ask Lean for more than just the local theorems and lemmas.
# Check the additional reports without turning them into new theorem entries.
REPORTED_DEFS = {
    RETURNS+"/R87/Location/Location.lean": ("Location.pack", "Location.unpack", "Location.drop", "Location.publish"),
    RETURNS+"/R87/Questions/Questions.lean": ("Questions.exactModel",),
}
ORIGIN = RETURNS+"/R96/Origin/Origin.lean"
IMPORTED_LAW = "InsideKernel.Reconstruction.one_law_iff_quantum"
RETURN_COPIES = {
    "R79/Memory/Edge.lean": "After-R78/Edge.lean",
    "R79/Memory/Guess.lean": "After-R78/Guess.lean",
    "R95/Escape/Escape.lean": "R93/Escape/Escape.lean",
    "R95/Pair/Pair.lean": "R93/Pair/Pair.lean",
}
LIBS = [
    ("formal", "Composition and rescue windows", "formal", "lean",
     "The BoundedObserver library and RescueWindow share a build. The workflow audits axioms and replays both modules."),
    ("one-law", "The One Law", "papers/one-law-2026-12-17/formal", "one-law",
     "InsideKernel. The workflow checks its public declaration list, audits axioms and replays the library."),
    ("from-inside", "From inside", "papers/from-inside-2026-12-17/formal", "from-inside",
     "FromInside imports InsideKernel. Its workflow checks the public list, audits axioms and replays the library."),
    ("living-map", "Living map extractor", "papers/from-inside-2026-12-17/living-map", "",
     "An analysis command reads the compiled environment. It is outside the theorem audits."),
    ("echo", "Proposed link echo extension", "proofs/echo", "echo-proof",
     "A separate Lean Std model. The workflow checks the file and audits all its named results. Physical use remains open."),
    ("ranking", "Computing · Pooled ranking", "branches/computing/pooled-ranking-2027-01-01", "",
     "19 Lean results on the exact memory required to update ROC AUC and the tolerance below which histograms remain identifiable. Compiler report checked locally. Average precision and the distributed algorithm are separate written results."),
    ("ida", "IDA decision and return models", "proofs/ida", "echo-proof",
     "Three independent Lean Std files cover two choices, a proposed return model and finite follow-up. The results depend on the stated assumptions. Benefit to people remains an empirical question."),
    ("records", "Records, motion and gravity", RECORDS, "",
     "Thirteen separate models with selected local axiom reports. Search includes five public helpers outside those reports. The shared Ladder file and imported InsideKernel sources are indexed once. The site check verifies the records without compiling these models."),
    ("labprotocol", "How long can a laboratory predict itself?", "papers/memory-2026-12-23/Inside-Protocol", "",
     "R16. Nine local checks of the intervention and duration estimates under the stated bounds. The physical reduction is written separately."),
    ("pace", "Can time reveal an invisible swap?", "papers/memory-2026-12-23/Inside-Pace", "",
     "R17. Thirty-four local checks including the repeated-word criterion and the three-copy example. The operator and asymptotic arguments are written."),
    ("store", "Can a memory measure the law that moves it?", "papers/memory-2026-12-23/Inside-Store", "",
     "R18. Thirty-two local checks including the conservation obstruction, timing mixtures and reversal identities. Preparation and readout remain assumptions."),
    ("timers", "Can a random clock calibrate itself against a memory?", "papers/memory-2026-12-23/Memory-Timers", "",
     "R19. Ten local checks of the calibration and the timer comparison. The waiting and preparation assumptions are specified in the note."),
    ("contact", "One reading, three futures", "papers/memory-2026-12-23/Inside-Delay", "",
     "R20. Fifty-one local checks on finite groups, product states and recovery of the generator. The physical assumptions and statistical arguments are given separately."),
    ("phase", "Every population agrees. The futures still diverge.", "papers/memory-2026-12-23/Inside-Phase", "",
     "R21. Seven local proofs about sign cancellation and phase reversal. The physical reduction to the configuration graph is a written argument."),
    ("internalclock", "A record without an outside clock", "papers/memory-2026-12-23/Inside-Absorption", "",
     "R22. Forty-one new local proofs of conditional statements on clocks, memory and finite prediction. Identical R20 dependencies retain their original entries. Physical realization and spectral reconstruction are written arguments."),
    ("motion", "Can two local clocks share one law?", "papers/motion-2026-12-23", "",
     "R37–R40. Local proofs about readers, privacy and shared motion. Exact R33 source copies retain their original entries. Physical and channel reductions are written arguments."),
    ("renewal", "What must a reader give back?", "papers/renewal-2026-12-23", "",
     "R23–R36. Locally checked statements on repeated contact, the supply of memory, clocks and constrained readout. Reused files appear at their first occurrence. The full quantum reductions and proposed trials are separate."),
    ("window", "Can a memory tell what wrote it?", "papers/window-2026-12-22", "",
     "R15. A short-wait test under the thermal assumptions, two exact returns and a sharp transition bound. The 72 statements were replayed locally with the earlier dependencies compiled separately. The physical test remains open."),
    ("witness", "Can an observer tell which law is running?", "papers/witness-2026-12-22", "",
     "Follow-up to R13. Thirty-two results on testing a candidate generator with accessible returns, including error bounds. The parity example has a written proof and a numerical check. Local Lean replay with the R13 prerequisites compiled separately."),
    ("reader", "Records, interactions and observers", CURRENT, "",
     "22 December collection. Per-study checks and independent build environments. Seventeen identical InsideKernel prerequisites use their original entries. One declaration named Delayed.drift shares its spelling with a different earlier module. The new display label names its source. See the supplement for which claims were checked locally."),
    ("control", "Clock and boundary tests", "papers/clock-control-2026-12-20", "",
     "Follow-ups to paper 18. GapControl has nine results on the two-site operation. Balance has fourteen on a finite path, entropy comparisons and derivatives. The covariance sign, the identification of the minimum entropy and the physical interpretation rely on written arguments. Pressure and Locality give six results on the independent pressure and the response law that would recover agreement. Fronts adds five results on conserved measurements in uniform regions and three on timing with a matched reference. The finite gas, geometric reconstruction and error bounds have separate written and computational checks. Resolution adds sixteen statements about grouped streams and selected inequalities in the single-copy memory test. The general sampling theorem, channel arguments and scale-consistency proofs are written mathematics. Registers checks five statements on the algebra after the spatial face tests, including the conditional implication for the two rulers. The construction of the probes and their physical interpretation are separate. Rooms adds eight results on positive mixtures, shared readings, the scalar map and interval inversion. The spatial, quantum, clock and wave arguments have separate notes and exact checks. Signature adds sixteen results on the mode invariant, growth, signs, angular bounds, three-order stability and identifiability. Pulse adds ten results on finite duration and the plane response. Relay checks eleven results for the propagation and route comparisons. BitRecord adds five for exact terminal scores and random outcomes. Walk adds six on the finite register dynamics. Passive adds fourteen on spectral bounds, trace response and variance. QuietSpace adds twelve on local coordinates and compressed commutators. TwoMeters adds fourteen on phase, correlation and external records. Duration adds twelve on energy moments, time and the onset of entanglement. Motion adds fourteen on finite records, recoil and numerical margins. LightCone adds twenty-six on null stress contractions, the solar comparison, recoil and polynomial bounds. ReturnTest adds fifteen on spectral support, midpoint occupation and finite probability thresholds. LocalSignal adds twenty-two on reading delays, pressure, signal speed and receiver margins. MetricBody adds twenty-four on material pressure, stability and a shell reading. TwoDelays adds eight on the sharp later response. ClosedRead adds seventeen on null fronts, sealed receivers and energy references. Diamond adds twenty-five on path generation, curvature, exchange and the radial comparison. RouteLaw adds eighteen on forward exchange, charge and the split. LawPaths adds twenty-four on the original law, phase read and matched comparison. Balances adds sixteen on conservation, the shell argument and the product rule. FieldLaw adds fifteen on reciprocity, the source rank, the wave test and the Hessian argument. SkyRecord adds fifteen on the pause, secants and wave samples. AreaCorrection adds twenty on phases and matrix ranks. TripleFlight adds twelve on the rest test, its finite obstruction and its precision. WaveSources adds seven algebraic checks of the wave construction. RoomRead adds seventeen checks on the material calibration, energy, receiver errors, conditional sign and kernel bounds. Question adds nine results on continuous scores, phase response and order gaps. SelfMap adds fourteen statements on an orientation ambiguity, scheduling, role comparisons and sending a mark. Copies adds twenty-one algebraic checks for a shared phase reference, a field record and quantum clock transmission. SlowClock adds thirty-six checks for the crossing cost, reading and finite trace law. The full limiting arguments are on paper. All thirty-eight files are separate from the 951-entry supplement index."),
    ("boundary", "The Cost of a Boundary", BOUNDARY, "",
     "The two unpacked Lean files for paper 18 are searchable here. Their 31 declarations also occur in the separate 951-entry supplement. The other 920 entries are inside the downloads. The site verifies saved reports and source digests. Fresh compilation is separate."),
    ("measure", "What can a clock measure from inside?", MEASURE, "",
     "R41–R77. Local Lean statements on information, clocks, geometry and measuring a hidden interaction. Repeated source files retain their earlier entries. The index matches each new declaration to its saved compiler report. The studies distinguish formal implications, written arguments, calculations and proposed experiments."),
    ("return", "Can a record select a law of motion?", RETURNS, "",
     "From R78 onward. These Lean statements cover individual steps in the arguments about memory, information recovery, dynamics and measurement. The study guides give the assumptions and distinguish written results, numerical tests and physical proposals."),
    ("observation", "Which laws can an observer distinguish?", OBSERVATION, "",
     "R102–R116. The formal results concern specific implications in studies of clocks, gravity and directional probes. Each declaration is matched to its saved axiom report. The field equations, numerical enclosures and physical interpretation require their own checks."),
    ("holding", "When does a measurement become a record?", HOLDING, "",
     "R117–R127. These statements concern physical readers, timing, information recovery and finite memory. The saved Lean reports cover named steps. Each study describes assumptions, written calculations and tests outside those steps."),
    ("signal", "What can a physical signal tell its reader?", SIGNAL, "",
     "R128–R140. The studies ask which observations distinguish models, when reaction rules constrain motion and how a finite source can supply a signal. The Lean statements check specific implications under their stated premises. The wave calculations, numerical examples and physical tests have separate evidence."),
    ("relay141", RELAY_TITLE, RELAY, "",
     "R141–R147 cover reader timing, records of a route, return costs and transmission with decay. R148–R151 compare energy splits, recoil, pulse order and reflections. R152–R155 test finite records, pulse preparation, reaction thresholds and conditions for a common signal cone. R156 asks which states one preparation can reach. R157 tests a candidate law with a fixed detector and compares energy gaps in motion. R158 asks when three tracked levels determine a mass scale. R159 studies the cost of a local reading and the conditions under which gaps imply a shared geometry. R160 reads return probabilities with equal weight on every state. R161 starts from one state and tests how far the result extends. "
     "R162 bounds the preparation needed for two moving copies. R163 separates models with identical energy spectra by switching settings. R164 reverses three pulses to test orientation and asks which interactions can remain hidden. R165–R168 study the physical register, equilibrium and the delivery of a record. R169–R172 test common speeds, finite exchanges and time to a record. R173–R175 compare rods, signal weights and material clocks. R176 compares expansion and waves with a material clock. R177 asks which fields can remain quiet. R178 and R179 compare controlled pulses with a clock that exchanges energy. R180 studies infinitely many modes and a layered medium. R181 asks which dynamics a history of clock readings can identify. R182–R184 place timing and records inside the apparatus. R185–R187 compare clock prescriptions, partial readout and causal access. R188–R191 test imitations, energy limits and spectral calibration, then return to the original law to derive a finite restart threshold. Lean checks individual implications under stated assumptions. The apparatus, numerical tests and physical interpretation have separate arguments."),
    ("relay192", DETECTOR_TITLE, DETECTOR, "",
     "R192–R203 ask when records constrain geometry and the energy of a moving clock. R204–R212 test what a laboratory can infer from collisions and calibrated preparations. R213–R225 examine waves, motion and the cost of a physical record. R226–R236 ask how gravitating matter, clocks and detectors can distinguish proposed laws. Lean checks selected mathematical steps. The physical models, hypotheses and analytical arguments are given in the studies."),
    ("relay237", RESPONSE_TITLE, RESPONSE, "",
     "R237–R244 ask how a detector can gather an answer and how much memory it needs. R245–R246 test proposed causal geometry with finite measurements. R247–R250 follow energy and information through a moving detector, a receiver and hidden modes. R251 asks what equilibrium charge measurements reveal about motion. Each study separates formal steps from the physical assumptions and calculations."),
    ("relay252", ACCESS_TITLE, ACCESS, "",
     "R252–R270 ask how spectra, moving clocks and measurements of first contact constrain an observer’s reconstruction. "
     "R271–R287 examine delayed records, finite memory and the physical operations needed to read a signal. "
     "R288–R300 study interventions, precision, internal clocks and questions asked after the interaction. "
     "R301–R308 compare recovery strategies when collecting a signal changes what arrives later. "
     "Lean checks selected steps. The studies give the remaining arguments, calculations and limits of the models."),
    ("relay309", IDENTIFY_TITLE, IDENTIFY, "",
     "R309–R316 ask what an observer can infer from an exchange and what a physical clock must do to control another system. "
     "R317–R323 compare laws that agree on restricted measurements and ask when a change of apparatus separates them. "
     "R324–R325 study what counts of hidden states tell us about dynamics and the return of a recording device. "
     "R326 checks algebraic identities used to audit estimates from shared observations. "
     "Lean covers selected mathematical steps. Each study describes its model, additional arguments and tests."),
    ("relay327", COMPARE_TITLE, COMPARE, "",
     "R327 and R328 ask how much a memory must contain at launch and whether its source influenced it. "
     "R329 and R330 explore motion between ticks and the physical cost of recording a difference. "
     "R331–R333 ask when two observers share a geometry and what becomes visible by comparing neighbouring readings. "
     "Lean checks selected implications. The physical dynamics, calibration and experimental interpretation require separate arguments."),
    ("relay334", QUESTIONS_TITLE, QUESTIONS, "",
     "R334–R346 ask which questions an observer can answer with a fixed memory, access to copies or a change of timing. "
     "R347–R358 examine finite learning, joint access, clocks and shared reference frames. "
     "R359–R360 compare the cost of agreement before and after the questions become available. "
     "Review drafts R361 and R362 include the question generators themselves. "
     "Lean verifies selected implications. The equipment, allowed preparations and experimental interpretation need separate justification."),
    ("relay363", FINITE_TITLE, FINITE, "",
     "R363–R380 ask when measurements can identify separate systems, clocks and hidden memories. "
     "R381–R402 examine the physical cost of obtaining a record and transmitting a new message. "
     "R403–R411 compare the power of repeated visits, changes of input, random waits and joint returns. "
     "Lean checks selected steps. The study guides distinguish the written arguments, simulations and experimental assumptions."),
    ("relay412", "R412–R451 · The instrument and the observer", OBSERVERS, "",
     "Study guides separate the formal statements, the mathematical arguments, simulations and proposed tests. "
     "The log and the clock use the same lists. R418 recovers a local spectrum. R419 tests whether several observers can share one generator. R420 builds a pointer and R421 asks how long its answer is available. R422 and R423 bound how fast a readable bit can arrive. R424 to R426 vary the resources. R427 asks how an observer can recover the diagram of joint controls. R428 to R431 test proposed interactions against hidden alternatives. R432 to R435 bound the preparation needed to detect a wrong prediction. R436 and R437 ask when the same hidden state can keep that error invisible. R438 and R439 price the memory of the apparatus and the examiner. R440 transfers calibration errors. R441 and R442 study warnings. R443 and R444 put both parties inside the laboratory and price the initial state. R445–R448 examine partial records, fresh flips and controlled comparisons. R449–R451 price the detector and establish when the record can be passed on."),

    ("relay452", FEEDBACK_TITLE, FEEDBACK, "",
     "R452–R469 study the cost of a record and what can escape a finite test. "
     "R470–R489 ask what survives missing clock readings and hidden interactions. "
     "R490–R498 examine conservation and the cost of returning a reference. "
     "R499 and R500 ask how much a report received after a decision can help on later trials. "
     "The Lean declarations cover specific implications under their own hypotheses."),
    ("relay601", READER_TITLE, READER_RECORDS, "",
     "The studies ask which properties an observer can infer from a record and how the reader changes the system being measured. "
     "Lean checks particular implications under the hypotheses in each source. The studies give separate arguments for the "
     "physical models, error budgets and numerical experiments."),
    ("relay574", PORT_TITLE, PORT_RECORDS, "",
     "R573 tests a relation between two pairs of odds. R574 asks when a finite list of exact return probabilities "
     "fixes all later ones and when five readings exclude a nonnegative moment representation. Lean checks 43 statements "
     "in R573 and 22 in R574. The physical interpretation requires separate assumptions about the instruments."),
    ("relay572", SCALES_TITLE, SCALES, "",
     "R572 counts the positive, negative and zero directions of the Regge action near a flat periodic geometry. "
     "Lean checks 17 algebraic implications. The geometric proof, the passage between triangulations and the "
     "reference matrix calculations have separate written or computational arguments."),
    ("relay571", MARKS_TITLE, MARKS, "",
     "R571 asks when pairing two readings taken under the same conditions reveals a sign or a phase. "
     "Lean checks selected matrix identities, finite averages and phase calculations under explicit premises. "
     "The full orientation, interaction and clock arguments are in the study papers."),
    ("relay554", CAPACITY_TITLE, CAPACITY, "",
     "R554–R559 ask how readers compare records and what a moving reader can recover. "
     "R560–R565 study the cost and lifetime of distinguishable records. "
     "R566–R570 ask what an observer can read, prepare and transmit with restricted access. "
     "The Lean files prove selected steps. The study guides identify the longer written arguments."),
    ("relay546", FLAGS_TITLE, FLAGS, "",
     "R546 and R547 ask when records of journeys have a finite complex trace model. "
     "R548–R551 test which hidden settings, reference operations and choices a reader can distinguish. "
     "R552 uses ordinary lists and a destructive comparison. R553 asks what follows if a flag accepts "
     "identical inputs and the accepted reading ignores the division into tags."),
    ("relay501", HISTORIES_TITLE, HISTORIES, "",
     "The studies ask how much a reader can establish from comparisons of finite records. "
     "R542–R544 examine shared information, physical storage and the identification of parts. "
     "R545 asks when earlier comparisons determine a later one. Each Lean statement has its own premises."),
    ("idalab", "IDA · Value of an additional observation", "apps/ida-lab", "",
     "Conditional bounds on a binary choice. Choice uses cue laws and losses. Reach uses group counts. Choice.Choice bounds the effect of changing offer probabilities and the possible advantage over the better constant action. Match.Timing compares a timing rule with a random schedule that matches the probability of an early offer within each group. ReturnChoice checks the ceiling on selective prompting and inequalities used with published correlations. ReturnCode counts the answers recoverable from a fixed note and a finite state. SideRecord checks exact reconstruction when either coordinate may return. The timing replay uses synthetic events. Pairings bounds what separate outcome counts can tell us about the same people. Wear includes the cost of wearing a device. Asking allows the question itself to change who returns. Pause bounds what follows when a possible report can differ from the experience in quiet. Invitation compares rules chosen before missing outcomes are known. Frozen treats the uncertainty in a sample. Silence asks what a person can infer from the absence of an offer. Benefit to people remains an empirical question."),
]
LIBRARIES = [dict(id=i,title=t,root=d,workflow=f".github/workflows/{w}.yml" if w else "",scope=s)
             for i,t,d,w,s in LIBS]
SKIP = {".git", ".lake", ".venv", "node_modules", "__pycache__", ".tox"}
DECL = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)*(?P<mods>(?:(?:private|protected|noncomputable|scoped|local)\s+)*)"
                  r"(?P<kind>theorem|lemma)\s+(?P<name>[^\s:({\[]+)")
NAMESPACE = re.compile(r"^\s*(?:noncomputable\s+)?namespace\s+(\S+)")
END = re.compile(r"^\s*end\s+(\S+)")
IMPORT = re.compile(r"^\s*(?:(?:public|meta)\s+)*import\s+(\S+)")
PRINT = re.compile(r"^\s*#print\s+axioms\s+(\S+)")
TOKEN = re.compile(r'/-|-/|--|"(?:[^"\\]|\\.)*"')
BANNED = re.compile(r"\b(?:sorry|admit|native_decide|axiom)\b")
SPECIAL = {"MapAll": "Extract statements and dependency data from the compiled environment",
           "Draft-R573.Odds": "R573 · Four bits and a ruler",
           "Draft-R574.Returns": "R574 · Return probabilities and the five-tick test",
           "Draft-R572.Index": SCALES_TITLE,
           "LinkEcho": "Endpoint overlaps and the number of active crossings",
           "Audit": "Axiom report for the public declarations"}
# Several studies have more than one module. Give the reader a way to
# choose the relevant proof without repeating the same study title.
SPECIAL.update({
    "Inside-R310.Instrument": "Projection bounds, equality and stability along a path",
    "Inside-R310.Origin": "Distinguishing input sectors and resolving the origin of a shift",
    "Inside-R312.Grouping": "Weight ratios under regrouping",
    "Inside-R312.Record": "Recovering a missing clock weight from a joined reading",
    "Inside-R312.Residual": "Exact costs and attainable bounds for the residual",
    "Inside-R313.Precision": "Precision limits for one response and pairs of weights",
    "Inside-R313.Query": "Rank needed to answer every later query",
    "Inside-R314.Locality": "Local balance, feasible responses and directional errors",
    "Inside-R314.Rods": "Moment differences and bounds on the average response",
    "Inside-R315.Gate": "Clock spacing and the 146-point lower bound",
    "Inside-R315.Trine": "Trace bounds and error probabilities for the three-direction test",
    "Inside-R318.Amplitude": "Amplitude, density and the quartic cost",
    "Inside-R318.Deadline": "Static response, frequency bands and finite waiting time",
    "Inside-R323.Record": "Memory levels, forced residues and interference",
    "Inside-R323.Switch": "Commutators, energy conservation and conditional uniqueness",
    "Inside-R325.Actuate": "Switch detuning, copying and return bounds",
    "Inside-R325.Cycle": "Three moments and the possible values of a positive transfer",
    "Inside-R325.Seam": "Recovering ranks from power sums and interchanging space and time",
    "Inside-R327.Delay": "Entropy, purity and capacity bounds for a delayed disagreement",
    "Inside-R327.Grow": "Growth of the span of successive images under a fixed linear map",
    "Inside-R328.Energy": "Readout sectors and a bound on the cost of a reliable record",
    "Inside-R328.Hold": "Independence of clock images before a delayed readout",
    "Inside-R328.Ledger": "Periods of a readable sequence and the room needed to realise it",
    "Inside-R328.Return": "From the exchange law to bounds on returns and distinguishable histories",
    "Inside-R329.Stable": "Bounds on deviations from minimal variance and half-tick probabilities",
    "Inside-R329.Weights": "Reconstructing a state between samples from spectral weights",
    "Inside-R330.Arc": "Limits on transfer during a switch over a quarter arc",
    "Inside-R330.Pair": "Four readings, additive costs and a bound on transfer",
    "Inside-R331.Angle": "Triangle defects, aggregation and the algebra of a speed ratio",
    "Inside-R332.Bound": "Lower bounds on memory for reversible recording",
    "Inside-R332.Build": "A permutation attaining the minimum memory for a finite update",
    "Inside-R332.Choice": "Algebraic restrictions on sharing a reading after adding a site",
    "Inside-R332.Sector": "Minimum memory for each readout label",
    "Inside-R332.Share": "Three-site response identities under specified derivative conditions",
    "Inside-R333.Kernel": "Freely prepared displays and limits on one repeated operation",
    "Inside-R333.Median": "Symmetric rank weights, replacement totals and the middle reading",
    "Inside-R333.Rigid": "From reciprocal responses to a quadratic squared length",
    "Draft-R361.Path": "Two path audits and the score available to a shared plan",
    "Draft-R361.Trial": "Risk bounds for a sequence of trials with conditional mean constraints",
    "Draft-R362.Access": "Equivalent operations on protected histories",
    "Draft-R362.Envelope": "Score and visibility bounds for four vectors with specified symmetries",
    "Draft-R362.Four": "Inequalities for the average and contrast under four question settings",
    "Draft-R362.Plan": "Conditional risk bounds for the proposed primary experiment",
    "Draft-R409.Lag": "Finite contact and averaging inequalities for visits at uncertain times",
    "Draft-R410.Routes": "A fourth-moment bound on a finite table of returns from the exchange law",
    "Draft-R411.Pair": "A two-traveller inequality, a dimension estimate and arithmetic for the cutoff",
    "Inside-R333.Sharp": "Sharp calibration inequalities for finite mixtures of modes",
})
EXPLANATIONS = {
    "scale": "A constant factor passes through a finite sum.",
    "dot_symm": "The coordinate dot product is symmetric.",
    "factor": "Factor a two-record overlap into its two coordinate sums.",
    "one_link": "Only an active link between different labels contributes the squared overlap.",
    "product_law": "The return is the squared overlap raised to the number of active crossings.",
    "ensemble": "Average the return over finitely many switch configurations with arbitrary weights.",
    "diff_power": "Extract the linear factor from the difference of a power and its value at one.",
    "geometric_one": "A geometric sum at one equals the number of terms.",
    "difference_at_one": "Factor the ensemble difference exactly at one.",
    "mean_at_one": "The coefficient at one is the weighted active crossing count.",
    "independent_law": "Solve the recurrence for independently activated crossings.",
    "six_four_difference": "Compare the returns from six and four possible crossings under common loading.",
    "splitMass": "Relate the signed and absolute totals to the two nonnegative masses.",
    "gain_eq_min": "The best extra information is worth the smaller of the two opposing masses.",
    "gain_nonneg": "A free distinction can always be ignored.",
    "gain_absolute": "Twice the gain equals total absolute advantage less the absolute net advantage.",
    "exists_in_cons": "Separate a witness in a list into its first entry or the rest.",
    "gain_pos_iff": "Some strict preference for each option is necessary and sufficient for positive gain.",
    "gain_after_cost": "Both opposing masses must exceed the observation cost for a net gain.",
    "grouped_gain_pos_iff": "Opposing preferences must occur within at least one baseline group.",
    "best_fixed": "Taking the greater aggregate score finds the better constant rule.",
    "oracle_score": "A rule using the true sign achieves the best subgroup score.",
    "regret": "The lost score equals the sum of absolute advantages at wrong choices.",
    "policy_improves_iff": "A fitted rule wins when the gain covers mistakes and observation cost with room to spare.",
    "disagreement_le_error": "For a sign rule, the total absolute estimation error bounds regret.",
    "clear_previous": "Clear the denominators in the previous reading for positive rates.",
    "inversion_cleared": "Relate each component to the two readings without dividing by the rate gap.",
    "inversion": "Known positive ordered rates let two exact readings determine both components.",
    "forecast": "Compute the next quiet value from the current and previous readings.",
    "admissible": "Nonnegative components constrain the present to an interval set by the previous reading.",
    "elimination_cleared": "Remove the slow component from the effect equation without dividing by the rate gap.",
    "elimination": "For ordered rates the current value and quiet forecast fix the modelled effect.",
    "history_contrast": "At a matched present, the prior readings constrain the effect difference.",
    "unknown_rates": "With unknown rates, two positive decompositions predict different quiet futures.",
    "equal_rates": "At equal rates, identical readings and forecasts can hide opposite effects.",
    "two_rows": "Reproduce both invented numerical examples in exact rational arithmetic.",
}


def need(ok, message):
    if not ok:
        raise ValueError(message)


def files():
    for root, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for name in names:
            if name.endswith(".lean"):
                path = (Path(root)/name).relative_to(ROOT).as_posix()
                if path.startswith(OBSERVATION+"/") and "/Source/" in path:
                    # Some standalone kits embed an earlier study for independent reproduction.
                    # Count it once only after comparing both the Lean file and its report.
                    prior = OBSERVATION+"/"+path.rsplit("/Source/",1)[1]
                    need((ROOT/path).read_text("utf8") == (ROOT/prior).read_text("utf8"),
                         "Reused source changed: "+path)
                    need((ROOT/measure_log(path)).read_text("utf8") == (ROOT/measure_log(prior)).read_text("utf8"),
                         "Reused compiler report changed: "+path)
                    continue
                # Two kits reuse the same Ladder.lean and one carries the original library.
                # Allow only exact copies to share the existing index entry.
                if path.startswith((RETURNS+"/R96/Origin/InsideKernel/", RETURNS+"/R100/Chance/InsideKernel/")):
                    original = ROOT/"papers/one-law-2026-12-17/formal/InsideKernel"/name
                    need(original.read_text(encoding="utf-8") == (ROOT/path).read_text(encoding="utf-8"),
                         "Reused source changed: "+path)
                    continue
                if path.startswith((RECORDS+"/05-return/source/InsideKernel/",CURRENT+"/One-Proof/InsideKernel/")):
                    original = ROOT/"papers/one-law-2026-12-17/formal/InsideKernel"/name
                elif path.startswith("papers/memory-2026-12-23/Inside-Absorption/r20/"):
                    original = ROOT/"papers/memory-2026-12-23/Inside-Delay"/name
                elif path == RECORDS+"/12-repeatability/source/Ladder.lean":
                    original = ROOT/RECORDS/"11-signal/source/Ladder.lean"
                else:
                    yield path
                    continue
                need(original.read_bytes() == (ROOT/path).read_bytes(), "Reused source changed: "+path)


def clean(s):
    """Plain, short navigation text. Formal meaning stays in the linked source."""
    s = re.sub(r"\s+", " ", s.strip().strip("#").strip()).replace("**", "").replace("`", "")
    return s if len(s)<=230 else s[:227].rsplit(" ",1)[0]+"…"


def masked(text):
    """Preserve line numbers, remove strings and nested comments, retain doc text."""
    parts, docs, headings = [], {}, []
    depth = pos = 0
    while True:
        hit = TOKEN.search(text,pos) if not depth else re.compile(r"/-|-/" ).search(text,pos)
        if hit is None:
            need(depth==0, "Unterminated Lean comment")
            parts.append(text[pos:])
            break
        start, stop = hit.span()
        token = hit[0]
        if not depth:
            parts.append(text[pos:start])
        if token == "/-":
            if depth == 0:
                origin = start
            depth += 1
        elif depth:
            depth -= 1
            if depth == 0:
                start = origin
                body = text[start+3:stop-2].strip()
                if text.startswith("/--",start):
                    docs[text.count("\n",0,stop)+1] = clean(body)
                elif text.startswith("/-!",start) and body.startswith("#"):
                    headings.append(clean(body.splitlines()[0]))
        elif token == "--":
            stop = text.find("\n",stop)
            if stop < 0:
                stop = len(text)
        if not depth:
            parts.append(re.sub(r"[^\n]", " ", text[start:stop]))
        pos = stop
    return "".join(parts), docs, headings


def scan(path, lib):
    module = path[len(lib["root"])+1:-5].replace("/",".")
    ident = lib["id"]
    raw = (ROOT/path).read_text(encoding="utf-8")
    text, docs, heads = masked(raw)
    stack, imports, results, reports = [], [], [], []
    opened, definitions = set(), set()
    title = SPECIAL.get(module,heads[0] if heads else module)
    if module.endswith(".Audit"):
        title = SPECIAL["Audit"]
    role = ("audit" if module.endswith("Audit") else "extractor" if module=="MapAll"
            else "entry" if module in {"BoundedObserver","FromInside","InsideKernel"}
            else "tactic" if module.endswith(".Tactics") else "proof")
    if ident == "relay601":
        # R584 Audit proves inequalities for the price of an audit.
        role = "proof"
        paper = (ROOT/path).with_suffix(".md")
        title = (clean(paper.read_text(encoding="utf-8-sig").splitlines()[0])
                 if paper.is_file() else READER_TOPICS.get(paper.stem, module))
    pending = ""
    source_lines = text.splitlines()
    for n,line in enumerate(source_lines,1):
        if n in docs:
            pending = docs[n]
        if not line.strip():
            continue
        if m:=IMPORT.match(line):
            imports.append(m[1])
        if m:=NAMESPACE.match(line):
            stack.append(m[1])
        elif (m:=END.match(line)) and stack and stack[-1]==m[1]:
            stack.pop()
        elif ident=="return" and not stack and (m:=re.fullmatch(r"open ([\w.]+)",line.strip())):
            # R91 and R92 reopen a namespace to print its local names.
            opened.add(m[1])
        elif path in REPORTED_DEFS and (m:=re.match(r"^\s*def\s+(\w+)",line)):
            definitions.add(".".join(stack+[m[1]]))
        elif m:=PRINT.match(line):
            name = m[1]
            if opened and not stack and "." not in name:
                matches = [r["name"] for r in results if r["short"]==name and r["name"].rpartition(".")[0] in opened]
                need(len(matches)==1, f"Unresolved or ambiguous print name {name} in {path}")
                name = matches[0]
            # A dotted name can still be relative to the current namespace,
            # as in Pencil374's query for Visible.same. Resolve only local declarations.
            local = ".".join(stack+[name])
            if "." not in name or (ident=="relay363" and stack and any(r["name"]==local for r in results)):
                name = local
            reports.append(name)
        elif m:=DECL.match(line):
            name = ".".join(stack+[m["name"]])
            short = name.rsplit(".",1)[-1]
            summary = EXPLANATIONS.get(short,pending) if ident in STANDALONE else pending
            if ident == "relay572":
                need(short in SCALES_GUIDE, "Missing R572 explanation for "+name)
                summary = SCALES_GUIDE[short]
            if ident == "relay574":
                need(name in PORT_GUIDE, "Missing return study explanation for "+name)
                summary = PORT_GUIDE[name]
            if ident == "relay601":
                # Show the opening of the actual statement. Preserve local
                # let-bindings and never promote proof text to a hypothesis.
                tail = " ".join(" ".join(source_lines[n-1:])[m.end():].split())
                header, sep, _ = tail.partition(":=")
                if "let " in header:
                    header, sep, _ = tail.partition(":= by")
                need(sep and "theorem " not in header and "lemma " not in header,
                     "Check declaration preview for "+name)
                summary = clean(header)
            results.append(dict(name=name,short=short,kind=m["kind"],private="private" in m["mods"],
                                library=ident,module=module,path=path,line=n,
                                url=BLOB+quote(path)+"#L"+str(n),summary=summary,claims=[]))
        if not line.lstrip().startswith(("@[","include ","omit ","set_option ","open ")):
            pending = ""
    if ident in STANDALONE:
        need(imports==["Std"],f"{path} must import only Std.")
        need(not BANNED.search(text),f"{path} contains a disallowed proof command.")
    if ident in REPORT_LIBRARIES:
        need(not BANNED.search(text),f"{path} contains a disallowed proof command.")
        need(set(REPORTED_DEFS.get(path,())) <= definitions, "Missing reported definition: "+path)
        if path in FINITE_LAW or path in QUESTIONS_LAW or path in {ORIGIN, FLAGS+"/Draft-R546/Archive.lean",
                    FLAGS+"/Draft-R553/Mix.lean", IDENTIFY+"/Inside-R324/Cut.lean",
                    COMPARE+"/Inside-R328/Return.lean", COMPARE+"/Inside-R333/Kernel.lean"}:
            need("InsideKernel.Law" in imports, "Expected imported law: "+path)
    source = dict(path=path,library=ident,module=module,role=role,title=title,imports=imports,
                  sha256=hashlib.sha256(raw.encode()).hexdigest(),lines=len(raw.splitlines()),
                  theorems=len(results),url=BLOB+quote(path))
    return source,results,reports


def measure_log(path):
    """Prefer a file-specific report when a chapter has several Lean sources."""
    src = Path(path)
    for log in (src.with_name(src.stem+"-log.txt"), src.with_name(src.stem+"-lean.txt"),
                src.with_suffix(".log"), src.with_name("Lean-log.txt")):
        if (ROOT/log).is_file():
            return log.as_posix()
    raise ValueError("Missing local compiler report for "+path)


def check_measure(path, rows, printed):
    # Some chapters, including R333 Kernel, request reports in a different order from the proofs.
    # The names must agree one-to-one, with the log in #print order.
    names = [row["name"] for row in rows]
    names.extend(REPORTED_DEFS.get(path,()))
    if path==ORIGIN:
        names.append(IMPORTED_LAW)
    if path in CAPACITY_HELPERS:
        # Require precisely the listed omission and its independently saved line.
        target = CAPACITY_HELPERS[path]
        named = [r for r in rows if r["name"]==target and not r["private"]]
        need(len(named)==1 and target not in printed, "Helper report scope differs: "+path)
        names.remove(target)
        lines = (ROOT/CAPACITY_REPORT).read_text(encoding="utf-8-sig").splitlines()
        need(lines == ["'ThreeLetters.df' depends on axioms: [propext, Classical.choice, Quot.sound]",
                       "'BulkSign.plus_two' depends on axioms: [propext]"],
             "Supplementary compiler reports differ: "+CAPACITY_REPORT)
    helper = path == HISTORIES+"/Draft-R518/Settings.lean"
    need((not names if helper else bool(names)) and len(set(names))==len(names) and sorted(printed)==sorted(names),
         "Axiom print list differs: "+path)
    log = measure_log(path)
    lines = (ROOT/log).read_text(encoding="utf-8-sig").strip().splitlines()
    if lines and lines[0].startswith("Lean (version "):
        need(lines[0].startswith("Lean (version "+PIN.split(":v")[1]+",") and
             len(lines)>1 and lines[1] in ("lean -DwarningAsError=true "+Path(path).name,
                                            "lean -j4 -DwarningAsError=true "+Path(path).name),
             "Unexpected compiler header: "+log)
        lines = lines[2:]
    need(len(lines)==len(printed), "Axiom report count differs: "+log)
    for name,line in zip(printed,lines):
        if line=="'"+name+"' does not depend on any axioms":
            continue
        report = re.fullmatch(r"'([^']+)' depends on axioms: \[([^\]]+)\]",line)
        need(report and report[1]==name and
             set(report[2].split(", ")) <= {"propext","Classical.choice","Quot.sound"},
             "Unexpected axiom report for "+name+" in "+log)


def relay_guides(files, root=RELAY, studies=RELAY_STUDIES):
    """Group every source by study, including modules in nested directories."""
    totals = Counter()
    for source in files:
        totals[source["module"].split(".")[0]] += source["theorems"]
    need(set(totals)=={f"Inside-R{n}" for n in studies},
         "Relay studies and proof sources differ.")
    lines = ["## Guides and checks", "",
             "| Guide | Study | Replay | Named results |", "| --- | --- | --- | ---: |"]
    for n in studies:
        folder = f"Inside-R{n}"
        guide = f"{root}/R{n}.md"
        study = f"{root}/{folder}/README.md"
        checks = study if n == 194 else f"{root}/{folder}/Checks.md"
        for path in (guide,study,checks):
            need((ROOT/path).is_file(), "Missing relay document: "+path)
        if n == 194:
            need("## Verify the work" in (ROOT/study).read_text(encoding="utf-8"), "Missing R194 replay section")
            checks += "#verify-the-work"
        title = clean((ROOT/study).read_text(encoding="utf-8-sig").splitlines()[0])
        lines.append(f"| [R{n}](../{guide}) | [{esc(title)}](../{study}) | "
                     f"[Checks](../{checks}) | {totals[folder]} |")
    return "\n".join(lines)


def question_guides(files):
    """Keep companion studies separate and index the original R334 proof only once."""
    totals = Counter()
    for source in files:
        totals[source["module"].split(".")[0]] += source["theorems"]
    main = [f for f in files if f["module"].startswith("Inside-")]
    lines = [relay_guides(main, QUESTIONS, range(334, 361)), ""]
    lines.extend(["### Companion studies and review drafts", "",
                  "| Study | Read | Replay or saved reports | Named results |",
                  "| --- | --- | --- | ---: |"])
    extras = [
        ("Six-comparisons-R334", "README.md", "README.md"),
        ("Three-observers-R334", "README.md", "README.md"),
        ("Shared-records-R335", "Shared.md", "Order-log.txt"),
        ("Input-R344", "README.md", "Ratio-log.txt"),
        ("Tally-R349", "README.md", "Checks.md"),
        ("Load-R351", "README.md", "Checks.md"),
        ("Source-R352", "README.md", "Checks.md"),
        ("Draft-R361", "README.md", "README.md#formal-boundary-and-reproduction"),
        ("Draft-R362", "README.md", "README.md#reproduce-locally"),
    ]
    need(set(totals)=={f"Inside-R{n}" for n in range(334,361)} | {f[0] for f in extras},
         "R334–R362 folders and proof sources differ.")
    for folder, study, check in extras:
        directory = "docs/relay334" if folder.startswith("Draft-") else QUESTIONS
        path = f"{directory}/{folder}"
        need((ROOT/path/check.split("#")[0]).is_file(), "Missing report in "+path)
        title = clean((ROOT/QUESTIONS/folder/study).read_text(encoding="utf-8").splitlines()[0])
        lines.append(f"| {folder} | [{esc(title)}](../{path}/{study}) | "
                     f"[Check](../{path}/{check}) | {totals[folder]} |")
    return "\n".join(lines)


def finite_guides(files):
    """Include the written studies even when a study has no formal declarations."""
    totals = Counter()
    for source in files:
        totals[source["module"].split(".")[0]] += source["theorems"]
    need(set(totals)=={f"Draft-R{n}" for n in FINITE_STUDIES if n not in (366,369)},
         "R363–R411 studies and proof sources differ.")
    lines = ["## Guides and checks", "",
             "| Guide | Study | Replay | Named results |", "| --- | --- | --- | ---: |"]
    for n in FINITE_STUDIES:
        folder = f"Draft-R{n}"
        guide = f"{FINITE}/Where-we-stand-R{n}.md"
        study = f"{FINITE}/{folder}/README.md"
        replay = f"{FINITE}/R{n}-replay.txt"
        for path in (guide, study, replay):
            need((ROOT/path).is_file(), "Missing relay document: "+path)
        title = clean((ROOT/study).read_text(encoding="utf-8-sig").splitlines()[0])
        title = title.removeprefix(f"R{n} · ")
        lines.append(f"| [R{n}](../{guide}) | [{esc(title)}](../{study}) | "
                     f"[Replay](../{replay}) | {totals[folder]} |")
    return "\n".join(lines)


def return_order(folder):
    """Place each follow-up immediately after its numbered study."""
    match = re.fullmatch(r"(After-)?R(\d+)",folder)
    need(match, "Unknown study in return edition: "+folder)
    return int(match[2]), bool(match[1])


def indexed_studies(prefix, index_path, start, end, first):
    """Cross-check the release inventory, proof files and saved axiom reports."""
    index = json.loads((ROOT/index_path).read_text(encoding="utf8"))
    need(index["schema"] == 1 and index["coverage"] == [f"R{start}", f"R{end}"],
         "Unexpected study index edition")
    by_id = {row["id"]:row for row in index["studies"]}
    need(len(by_id) == len(index["studies"]) and
         set(by_id) == {f"R{n}" for n in range(start,end+1)}, "Study list differs")
    def digest(path):
        return hashlib.sha256((ROOT/path).read_text(encoding="utf8").encode()).hexdigest()

    for n in range(first,end+1):
        row = by_id[f"R{n}"]
        folder = f"{prefix}/Draft-R{n}"
        receipt = f"{prefix}/R{n}-replay.txt"
        overview = f"{prefix}/Where-we-stand-R{n}.md"
        guide = folder+"/README.md"
        if n == 508:
            guide = overview = folder+"/Comparison.md"
            receipt = folder+"/comparison.txt"
        if n == 549:
            receipt = folder+"/reference.txt"
        need(row["working_directory"] == folder and row["guide"] == guide
             and (ROOT/row["guide"]).is_file() and row["overview"] == overview
             and (ROOT/overview).is_file(), f"Study paths differ for R{n}")
        manifest = folder+"/SHA256SUMS.txt"
        need(row["receipt"] == receipt and digest(receipt) == row["receipt_sha256"]
             and digest(manifest) == row["manifest_sha256"], f"Study digest differs for R{n}")
        hashes = {line[66:]:line[:64] for line in (ROOT/manifest).read_text(encoding="utf8").splitlines()}
        # Use paths relative to the manifest, including tally/ and limits/.
        sources = {src.relative_to(ROOT/folder).as_posix() for src in (ROOT/folder).rglob("*.lean")}
        need((not sources if n in (508,549) else bool(sources)) and len(sources) == len(row["formal"]) and
             sources == {a["source"] for a in row["formal"]}, f"Formal sources differ for R{n}")
        for item in row["formal"]:
            source = folder+"/"+item["source"]
            report = measure_log(source)
            need(report == folder+"/"+item["axiom_report"], "Unexpected report "+report)
            for file in (source, report):
                need(hashes.get(file.removeprefix(folder+"/")) == digest(file), "Study manifest differs for "+file)
            names = [line.split("'")[1] for line in (ROOT/report).read_text(encoding="utf8").splitlines()
                     if line.startswith("'")]
            need(item["targets"] == names, "Study index disagrees with compiler report "+report)
            if prefix == CAPACITY:
                extra = CAPACITY_HELPERS.get(source)
                need(item.get("supplementary_targets",[]) == ([extra] if extra else []) and
                     item.get("supplementary_report") == (CAPACITY_REPORT if extra else None),
                     "Supplementary report differs for "+source)
        if prefix == CAPACITY:
            supplements = [x["supplementary_report"] for x in row["formal"] if "supplementary_report" in x]
            need(row["additional_receipts"] == supplements, "Additional receipts differ for "+folder)
        yield row


def reader_inventory(discovered):
    """Cross-check the reader release independently of the study registry."""
    folder = ROOT/READER_RECORDS
    sources = {p for p in discovered if p.startswith(READER_RECORDS+"/")}
    declared = set()
    for manifest in sorted(folder.glob("*/SHA256SUMS.txt")):
        entries = [s for s in manifest.read_text(encoding="utf-8-sig").splitlines()
                   if s.endswith((".lean","-log.txt"))]
        if not entries:
            continue
        files = {}
        for line in entries:
            match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
            need(match and match[2] not in files, "Malformed or duplicate entry in "+str(manifest))
            path = manifest.parent/match[2]
            # Several original reports use CRLF. Manifests cover the
            # archived bytes, unlike the normalized proof directory hashes.
            need(path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest()==match[1],
                 "Reader manifest differs for "+str(path))
            files[match[2]] = path.relative_to(ROOT).as_posix()
        lean = {p for p in files.values() if p.endswith(".lean")}
        need(set(files.values()) == lean | {measure_log(p) for p in lean},
             "Unpaired reader source or report in "+str(manifest))
        declared.update(lean)
    need(sources==declared, "Unlisted or missing reader source "+str(sorted(sources ^ declared)))
    need({p.split("/")[2] for p in sources if p.startswith(READER_RECORDS+"/Draft-")}
         == {f"Draft-R{n}" for n in range(575,602)}, "Reader study coverage changed")


def build():
    sources, results, reports = [], [], defaultdict(list)
    discovered = sorted(files())
    reader_inventory(discovered)
    # Match the LF-normalized hashes stored in the directory. Preserve the
    # pre-existing public links first and then the earliest study in reading order.
    renewal = "papers/renewal-2026-12-23/"
    editions = (renewal, "papers/motion-2026-12-23/", MEASURE+"/", RETURNS+"/")
    def normalized(p):
        return (ROOT/p).read_text(encoding="utf-8").encode("utf-8")
    copies = SIGNAL_COPIES | DETECTOR_COPIES | ACCESS_COPIES | COMPARE_COPIES | QUESTIONS_COPIES | HISTORIES_COPIES | FLAGS_COPIES | CAPACITY_COPIES
    for copy,original in copies.items():
        need(copy in discovered and original in discovered, "Missing source or copy: "+copy)
        need(normalized(copy)==normalized(original), "Reused source changed: "+copy)
        need(normalized(measure_log(copy))==normalized(measure_log(original)),
             "Reused compiler report changed: "+copy)
    # Two prerequisite imports from the preceding edition have no duplicate log.
    imports = {OBSERVERS+"/earlier/"+rel:QUESTIONS+"/"+rel for rel in
               ("Inside-R347/Stop.lean","Inside-R348/Return.lean")}
    for copy, original in imports.items():
        need(copy in discovered and original in discovered and normalized(copy)==normalized(original),
             "Prerequisite must match the published Lean source: "+copy)
    paths = [p for p in discovered if not p.startswith(editions) and p not in copies and p not in imports]
    prior = {hashlib.sha256(normalized(p)).digest():p for p in paths}
    for prefix in editions:
        edition = [p for p in discovered if p.startswith(prefix)]
        if prefix==RETURNS+"/":
            edition.sort(key=lambda p:return_order(p[len(prefix):].split("/")[0]))
            for copy,original in RETURN_COPIES.items():
                need(normalized(prefix+copy)==normalized(prefix+original), "Reused source changed: "+prefix+copy)
        else:
            order = {r["folder"]:i for i,r in enumerate(json.loads((ROOT/prefix/"order.json").read_text(encoding="utf8")))}
            edition.sort(key=lambda p:order[p[len(prefix):].split("/")[0]])
        for p in edition:
            digest = hashlib.sha256(normalized(p)).digest()
            if digest in prior:
                need(normalized(p) == normalized(prior[digest]), "Reused source differs: "+p)
                if prefix==RETURNS+"/" or (prefix==MEASURE+"/" and not prior[digest].startswith("formal/")):
                    # R56, R57, R79 and R95 include copies with their own transcripts.
                    # The original BoundedObserver sources are audited in formal/.
                    lib = next(l for l in LIBRARIES if l["root"]+"/"==prefix)
                    _,rows,printed = scan(p,lib)
                    check_measure(p,rows,printed)
            else:
                paths.append(p)
                prior[digest] = p
    for path in paths:
        options = [l for l in LIBRARIES if path.startswith(l["root"]+"/")]
        need(len(options)==1, "Assign the new source to exactly one library in LIBS: "+path)
    for lib in LIBRARIES:
        ident = lib["id"]
        if lib["workflow"]:
            need((ROOT/lib["workflow"]).is_file(), "Missing workflow "+lib["workflow"])
        for path in paths:
            if path.startswith(lib["root"]+"/"):
                f,rows,printed = scan(path,lib)
                if ident == "measure" or ident in REPORT_LIBRARIES:
                    check_measure(path,rows,printed)
                    study = Path(path).parent/"README.md"
                    if ident=="return" and not (ROOT/study).is_file():
                        study = Path(RETURNS)/f["module"].split(".")[0]/"README.md"
                    if (ROOT/study).is_file() and f["title"]==f["module"]:
                        f["title"] = clean((ROOT/study).read_text(encoding="utf-8-sig").splitlines()[0])
                if ident in {"witness", "window", "labprotocol", "pace", "store", "timers", "contact", "phase", "internalclock"}:
                    log=(ROOT/path).with_name(Path(path).stem+"-log.txt")
                    names=[r["name"] for r in rows if r["kind"]=="theorem"]
                    need(printed==names and len(names)>0 and log.read_text(encoding="ascii").splitlines()==
                         ["'"+name+"'"+(" does not depend on any axioms" if ident=="window" and name=="ExchangeCut.reverse" else " depends on axioms: [propext]" if ident=="contact" and name in {"ThreeBits.attained","ThreeBits.transverse"} else " depends on axioms: [propext, Classical.choice, Quot.sound]") for name in names],
                         "Interaction test log differs: "+path)
                if ident in {"renewal", "motion"}:
                    names=[r["name"] for r in rows if r["kind"]=="theorem"]
                    log=(ROOT/path).with_name(Path(path).stem+"-log.txt").read_text(encoding="ascii").splitlines()
                    need(printed==names and len(names)==len(log)>0, "Axiom reports missing: "+path)
                    for name,line in zip(names,log):
                        options = ["'"+name+"' does not depend on any axioms"]
                        options += ["'"+name+"' depends on axioms: ["+deps+"]" for deps in (
                            "propext", "propext, Classical.choice", "propext, Quot.sound", "propext, Classical.choice, Quot.sound")]
                        need(line in options, "Check axiom report: "+path+" "+line)
                if ident == "reader":
                    if path == CURRENT+"/Rescue-Window/Commands/Delayed.lean":
                        for row in rows:
                            if row["name"]=="Delayed.drift":
                                row["lean_name"]=row["name"]
                                row["name"]+=" (Rescue-Window)"
                    if path.startswith(CURRENT+"/Inside-Relay/"):
                        log=(ROOT/path).with_name(Path(path).stem+"-log.txt")
                        audited=re.findall(r"^'([^']+)' ",log.read_text(encoding="utf-8"),re.M)
                        need(printed==audited==[r["name"] for r in rows if r["kind"]=="theorem"],"Writer log differs: "+path)
                if ident == "records":
                    report = (ROOT/path).with_name(Path(path).stem+"-audit.txt")
                    audited = re.findall(r"^'([^']+)' ", report.read_text(encoding="utf-8"), re.M)
                    need(printed == audited and set(audited) <= {r["name"] for r in rows},
                         "Supplement axiom list differs: "+path)
                if ident in ("boundary","control"):
                    report = (ROOT/path).with_name("Proof-audit.txt").read_text(encoding="utf-8")
                    audited = re.findall(r"^'([^']+)' ", report, re.M)
                    module = Path(path).stem + "."
                    need([r["name"] for r in rows] == [n for n in audited if n.startswith(module)]
                         and f["sha256"] in report, "Boundary report differs: "+path)
                sources.append(f)
                results.extend(rows)
                reports[ident].extend(printed)
    # Separate workspaces may reuse a Lean namespace. Preserve old ledger names,
    # and qualify only genuine collisions, after source deduplication and audits.
    # Qualify only the new spelling before computing the historical counters.
    # Each old declaration keeps its published locator.
    names = Counter(r["name"] for r in results)
    hashes = Counter(f["sha256"] for f in sources)
    for f in sources:
        if f["library"]=="relay601":
            need(hashes[f["sha256"]]==1, "Repeated reader source requires review: "+f["path"])
    for row in results:
        if row["library"]=="relay601" and names[row["name"]]>1:
            row["lean_name"] = row["name"]
            row["name"] += " ("+row["module"]+")"
    def new_relay(row):
        return row["library"] == "relay141" and int(row["module"].split(".")[0].split("-R")[-1]) >= 165
    all_names = Counter(r["name"] for r in results)
    through_observers = Counter(r["name"] for r in results if r["library"] != "relay452")
    prior_results = [r for r in results if r["library"] not in {"relay363","relay412","relay452"}]
    through_questions = Counter(r["name"] for r in prior_results)
    through_compare = Counter(r["name"] for r in prior_results if r["library"] != "relay334")
    through_identify = Counter(r["name"] for r in prior_results if r["library"] not in {"relay327","relay334"})
    through_access = Counter(r["name"] for r in prior_results if r["library"] not in {"relay309","relay327","relay334"})
    through_response = Counter(r["name"] for r in prior_results if r["library"] not in {"relay252","relay309","relay327","relay334"})
    through_detector = Counter(r["name"] for r in prior_results if r["library"] not in {"relay237","relay252","relay309","relay327","relay334"})
    earlier = [r for r in prior_results if r["library"] not in {"relay192","relay237","relay252","relay309","relay327","relay334"}]
    through_relay = Counter(r["name"] for r in earlier)
    spellings = Counter(r["name"] for r in earlier if not new_relay(r))
    before_signal = Counter(r["name"] for r in earlier if r["library"]!="signal" and not new_relay(r))
    through_return = Counter(r["name"] for r in earlier if r["library"] not in {"holding","signal","relay141","idalab"})
    previous = Counter(r["name"] for r in earlier if r["library"] not in {"return","holding","signal","relay141","idalab"})
    for row in results:
        if ((row["library"]=="measure" and previous[row["name"]]>1) or
            (row["library"]=="return" and through_return[row["name"]]>1) or
            (row["library"] in {"holding","idalab"} and before_signal[row["name"]]>1) or
            (row["library"]=="signal" and spellings[row["name"]]>1) or
            (new_relay(row) and through_relay[row["name"]]>1) or
            (row["library"]=="relay192" and through_detector[row["name"]]>1) or
            (row["library"]=="relay237" and through_response[row["name"]]>1) or
            (row["library"]=="relay252" and through_access[row["name"]]>1) or
            (row["library"]=="relay309" and through_identify[row["name"]]>1) or
            (row["library"]=="relay327" and through_compare[row["name"]]>1) or
            (row["library"]=="relay334" and through_questions[row["name"]]>1) or
            (row["library"] in {"relay363","relay412"} and through_observers[row["name"]]>1) or
            (row["library"]=="relay452" and all_names[row["name"]]>1)):
            row["lean_name"] = row["name"]
            row["name"] += " ("+row["module"]+")"
    lookup = {r["name"]:r for r in results}
    need(lookup.get(IMPORTED_LAW,{}).get("module")=="InsideKernel.Law", "Missing original R96 import")
    need(len(lookup)==len(results),"Duplicate declaration names require source disambiguation.")
    for ident, expected in STANDALONE.items():
        actual = tuple(f["path"] for f in sources if f["library"]==ident)
        need(actual==expected,f"Expected standalone files {expected}, found {actual}")
    for ident in ("formal","one-law","from-inside","ida"):
        actual = {r["name"] for r in results if r["library"]==ident and not r["private"]}
        target = set(reports[ident])
        need(actual==target and len(target)==len(reports[ident]),
             f"{ident} axiom list differs. Missing {sorted(actual-target)[:6]}, extra {sorted(target-actual)[:6]}")
    ledger = json.loads((ROOT/"registry/claims.json").read_text(encoding="utf-8"))
    claims = []
    for item in ledger["claims"]:
        if not item.get("lean"):
            continue
        claims.append({k:item[k] for k in ("id","title","mark","proof","lean","gap") if k in item})
        for name in item["lean"]:
            need(name in lookup and not lookup[name]["private"], "Unresolved ledger name: "+name)
            lookup[name]["claims"].append(item["id"])
    return dict(schema=1, libraries=LIBRARIES,files=sources,theorems=results,claims=claims,
                ledger_total=len(ledger["claims"]),
                digest="SHA-256 of UTF-8 source with CRLF and CR normalized to LF",
                scope="Named theorem and lemma declarations. Private helpers use their source spelling.")


def esc(s):
    return re.sub(r"([\\|_\[\]*~])",lambda m: chr(92)+m[0],html.escape(s,quote=False))


def anchor(s):
    return re.sub("[^a-z0-9-]","",s.lower())


def loc(t,short=False):
    label = t["short" if short else "name"]
    return f"[`{label}`](../{t['path']}#L{t['line']})"


def nav(l):
    return l["id"]+".md"


def return_guide():
    return f"../{RETURNS}/" + ("README.md" if (ROOT/RETURNS/"README.md").is_file() else "")


def return_checks():
    if (ROOT/RETURNS/"CHECKS.md").is_file():
        return f"[Reports and reproduction](../{RETURNS}/CHECKS.md)"
    return "[Study checks](return.md#studies)"


def return_table(files):
    by_study = defaultdict(list)
    for f in files:
        by_study[f["module"].split(".")[0]].append(f)
    lines = ["## Studies", "", "Select a study to read its assumptions or a source count to jump to its first module.", "",
             "| Study | Question | New sources | New statements | Checks |", "| --- | --- | ---: | ---: | --- |"]
    for folder, group in by_study.items():
        base = Path(RETURNS)/folder
        title = clean((ROOT/base/"README.md").read_text(encoding="utf-8-sig").splitlines()[0])
        title = title.removeprefix(folder+" · ")
        check = "Checks.md" if (ROOT/base/"Checks.md").is_file() else "verify.py"
        need((ROOT/base/check).is_file(), "Missing verification guide: "+folder)
        lines.append(f"| [{folder}](../{base.as_posix()}/README.md) | {esc(title)} | "
                     f"[{len(group)}](#{anchor(group[0]['module'])}) | {sum(f['theorems'] for f in group)} | "
                     f"[{check}](../{base.as_posix()}/{check}) |")
    lines.extend(["", "### Sources counted once", "",
                  "| Repeated source | First entry | Additional report |", "| --- | --- | --- |"])
    for copy,original in RETURN_COPIES.items():
        path = RETURNS+"/"+copy
        module = original.removesuffix(".lean").replace("/",".")
        lines.append(f"| [{copy}](../{path}) | [{module}](#{anchor(module)}) | [Report](../{measure_log(path)}) |")
    return lines+["","## Modules",""]


def landing(d):
    rows, names = d["theorems"], {t["name"]:t for t in d["theorems"]}
    reader = sum(t["library"]=="relay601" and not t["private"] for t in rows)
    private = sum(t["private"] for t in rows)
    covered = sum(bool(t["claims"]) for t in rows)
    measure = sum(t["library"]=="measure" for t in rows)
    holding = [t for t in rows if t["library"]=="holding"]
    signal = [t for t in rows if t["library"]=="signal"]
    finite = sum(t["library"]=="relay363" for t in rows)
    questions = sum(t["library"]=="relay334" for t in rows)
    compare = sum(t["library"]=="relay327" for t in rows)
    identify = sum(t["library"]=="relay309" for t in rows)
    access = sum(t["library"]=="relay252" for t in rows)
    response = sum(t["library"]=="relay237" for t in rows)
    detector = sum(t["library"]=="relay192" for t in rows)
    observations = [t for t in rows if t["library"]=="observation"]
    last = max(int(t["module"].split(".")[0][8:]) for t in observations if t["module"].startswith("Inside-R"))
    recent = [t for t in rows if t["library"]=="return"]
    latest = max(return_order(t["module"].split(".")[0])[0] for t in recent)
    lines = ["# Lean proof directory","",
        f"**{len(d['files'])} source files · {len(rows)-private:,} public theorems and lemmas · {private} private helpers**","",
        "Find a precise statement, see which programme claims cite it, and identify its workflow or local checks. "
        "Every declaration link opens its first line. Read the premises in the source before using the result.","",
        f"[{READER_TITLE}](relay601.md) · [{reader} supporting declarations](relay601.md#guides-and-checks) · "
        f"[Study index](../{READER_INDEX}) · [Finite-wave decision](../{READER_RECORDS}/Draft-R601/Decision.md)","",
        f"[{PORT_TITLE}](relay574.md) · [43 results on odds](relay574.md#draft-r573odds) · "
        f"[22 results on returns](relay574.md#draft-r574returns) · [Study index](../{PORT_INDEX})","",
        f"[{SCALES_TITLE}](relay572.md) · [17 supporting declarations](relay572.md#guides-and-checks) · "
        f"[Written index theorem](../{SCALES}/Draft-R572/Global.md) · [Study index](../{SCALES_INDEX})","",
        f"[{MARKS_TITLE}](relay571.md) · [15 declarations](relay571.md#guides-and-checks) · "
        f"[Research edition](../{MARKS}/README.md) · [Study index](../{MARKS_INDEX})","",
        f"[{CAPACITY_TITLE}](relay554.md) · [17 guides and checks](relay554.md#guides-and-checks) · "
        f"[R570 capacity argument](../{CAPACITY}/Draft-R570/Scale.md) · [Study index](../{CAPACITY_INDEX})","",
        f"[{FLAGS_TITLE}](relay546.md) · [Eight guides and checks](relay546.md#guides-and-checks) · "
        f"[R553 flag rule](../{FLAGS}/Draft-R553/Flags.md) · [Study index](../{FLAGS_INDEX})","",
        f"[{HISTORIES_TITLE}](relay501.md) · [45 guides and checks](relay501.md#guides-and-checks) · "
        f"[R545 history comparisons](../{HISTORIES}/Draft-R545/Paths.md) · [Study index](../{HISTORIES_INDEX})","",
        f"[{FEEDBACK_TITLE}](relay452.md) · [49 studies and reports](relay452.md#guides-and-checks) · "
        f"[R500 written theorem](../{FEEDBACK}/Draft-R500/Feedback.md) · [Formal scope](../{FEEDBACK}/Draft-R500/Kernels.md) · "
        f"[R412–R500 file index](../{STUDY_INDEX})","",
        "[R412–R451 · Research supplement](relay412.md) · [Forty studies and checks](../papers/relay-2026-12-30b/README.md). The 537 named results are included in the totals above.","",

        f"[{FINITE_TITLE}](relay363.md) · [{finite:,} named results](relay363.md#lean-sources) · "
        f"[Study guides and checks](relay363.md#guides-and-checks) · [R411 traveller cutoff](../{FINITE}/Draft-R411/README.md)","",
        f"[{QUESTIONS_TITLE}](relay334.md) · [{questions:,} named results](relay334.md#lean-sources) · "
        "[Study guides and checks](relay334.md#guides-and-checks) · [R362 review draft](../docs/relay334/Draft-R362/README.md)","",
        f"[{COMPARE_TITLE}](relay327.md) · [{compare:,} named results](relay327.md#lean-sources) · "
        f"[Study guides and checks](relay327.md#guides-and-checks) · [R333 the middle reading](../{COMPARE}/Inside-R333/README.md)","",
        f"[{IDENTIFY_TITLE}](relay309.md) · [{identify:,} named results](relay309.md#lean-sources) · "
        f"[Study guides and checks](relay309.md#guides-and-checks) · [R323 the moving switch](../{IDENTIFY}/Inside-R323/README.md)","",
        f"[{ACCESS_TITLE}](relay252.md) · [{access:,} named results](relay252.md#lean-sources) · "
        f"[Study guides and checks](relay252.md#guides-and-checks) · [R308 when to look](../{ACCESS}/Inside-R308/Timing.md)","",
        f"[{RESPONSE_TITLE}](relay237.md) · [{response:,} named results](relay237.md#lean-sources) · "
        f"[Study guides and checks](relay237.md#guides-and-checks) · [R251 three readings](../{RESPONSE}/Inside-R251/Static.md)","",
        f"[{DETECTOR_TITLE}](relay192.md) · [{detector:,} named results](relay192.md#lean-sources) · "
        f"[Study guides and checks](relay192.md#guides-and-checks) · [R236 detector cost](../{DETECTOR}/Inside-R236/Cost.md)","",
        f"[{RELAY_TITLE}](relay141.md) · [IDA · What silence reveals](idalab.md#what-silence-reveals) · [When to offer a reminder](idalab.md#choosing-before-the-answers-are-known) · [Four tests of the measurement](idalab.md#four-tests-of-the-measurement)","",
        "[IDA · Return cues](../apps/ida-lab/ReturnEvidence/README.md) · [Which digit returns?](../apps/ida-lab/Coordination/README.md) · [Synthetic timing replay](../apps/ida-lab/TimingReplay/README.md) · "
        f"[R128–R140 · From readings to signals](../docs/signal/README.md) · [{len(signal):,} new statements](signal.md) · "
        f"[R117–R127 · Measurement and memory](../{HOLDING}/README.md) · [{len(holding):,} new statements](holding.md) · "
        f"[R102–R{last} · Which laws can an observer distinguish?](../{OBSERVATION}/README.md) · [{len(observations):,} new statements](observation.md) · "
        f"[R78–R{latest} · Recovering a record]({return_guide()}) · [{len(recent):,} new statements](return.md) · "
        f"[R41–R77 · Measurement from inside](../{MEASURE}/README.md) · [{measure:,} new statements](measure.md) · "
        "[R37–R40 · Shared motion](../papers/motion-2026-12-23/README.md) · [89 statements](motion.md) · [R23–R36 · What must a reader give back?](../papers/renewal-2026-12-23/README.md) · [Proof directory](renewal.md) · "
        "[R16–R22 · Memory, clocks and contact](../papers/memory-2026-12-23/README.md) · [22 December supplement · Lean sources](../papers/records-2026-12-22/PROOFS.md) · [Search the supplement](https://thantiklermcirony.github.io/bounded-observer/records.html#find) · "
        "[Verification receipts](receipts.md) · [Claims and their theorems](claims.md) · [Machine-readable directory](index.json) · "
        "[Separate guide to 951 boundary and memory declarations](../papers/inside-2026-12-20/PROOFS.md) · [Supplementary model statements](../papers/records-2026-12-20/PROOFS.md) · [Link echo model](echo/README.md) · [IDA models](ida/README.md) · [Recoverability Lab](idalab.md) · [Corrections](../papers/from-inside-2026-12-17/CORRECTIONS.md)","",
        "## Choose a question","",
        "| Question | Open the declaration |","| --- | --- |"]
    for q,name in [
        ("When does a composition law have an additive coordinate?", "BoundedObserver.Conditions.lawful"),
        ("What assumptions fix passage time in the rescue model?", "RescueWindow.normal_form_passage_time"),
        ("How does the One Law constrain a web of records?", "InsideKernel.Reconstruction.one_law_everywhere"),
        ("Which two-sector assumptions force three directions and two complex modes per sector?", "Direction.two_records"),
        ("Which ratio cancels a shared gain and opposite phases?", "RoomRatio.translation"),
        ("How do three wave numbers cancel the first two corrections?", "FiniteRoom.three"),
        ("Which adaptive comparison tree distinguishes six ordered cases?", "ReaderSigns.tree"),
        ("Which scaling assumptions make the squared odds balance select four dimensions?", "Race.dimension_balance"),
        ("When do early return probabilities determine all later ones?", "ReturnLaw.observation_theorem"),
        ("Which moment models fail to match the first five survival readings?", "Monitor.cannot_match"),
        ("How do two cover counts determine the periodic count?", "ReggeIndex.two_covers"),
        ("When does zero weighted energy force every difference to vanish?", "ReggeIndex.weighted_null"),
        ("When can paired readings recover a common phase?", "Mark.matched"),
        ("Why can changing an intermediate frame leave a journey unchanged?", "Capacity.anchored"),
        ("When do different rules agree on every reachable step?", "Capacity.same_dark"),
        ("When does forgetting a tag give a finite complex trace model?", "Inside553.flag_reconstruction"),
        ("Can ordinary lists recover subtraction?", "Inside552.unsigned_reconstruction"),
        ("When do real comparisons suffice?", "Inside547.count_and_reverse"),
        ("When do agreeing unitary orbits stay equal?", "Inside545.equal_forever"),
        ("Why does shifting a path preserve the approximation error?", "Inside545.shifted_error"),
        ("How does merging two feedback messages affect the squared posterior mean?", "Quality500.coarse"),
        ("How does the weight bound survive a determinant permutation?", "Degree496.telescope"),
        ("When does disturbance give the distance between notes?", "InsideKernel.AnyShape.how_far_you_are"),
        ("What does a single transition matrix reveal about time reversal?", "InsideKernel.Arrow.the_arrow_shows_in_one_question"),
        ("When does a messenger count paths between two places?", "InsideKernel.FromAfar.the_pull_counts_the_ways"),
        ("What is equivalent to the gravity equation here?", "InsideKernel.FromTheLaw.gravity_in_a_lawful_web"),
        ("Can the gravity agreement also fail within the law?", "InsideKernel.FromTheLaw.the_law_does_not_decide"),
        ("Which extra premise lets us count links?", "InsideKernel.FromTheLaw.counting_links"),
        ("When does a detected signal fix the gain in the boundary model?", "Boundary.uniqueGain"),
        ("When do the two controls distinguish probe strength from gain?", "ScalePort.identified"),
        ("Which calibration assumptions put the recovery error above 0.002?", "Guess.safeError"),
        ("When does a device answering a yes-or-no question need at least 2ⁿ memory states?", "Questions.sharpLower"),
        ("Which energy and momentum relation follows from the calibrated reaction chain?", "Law.fromReactions"),
        ("When do calibrated wave balances fix the dispersion polynomial in the three-field model?", "Resonance.fromRows"),
        ("When does a nonzero count difference make the relative sign unique?", "PairCost.uniqueRead"),
        ("How does a bound on binary relative entropy limit an early reading?", "ReturnBudget.price"),
        ("How do tests on axes and pair sums extend to arbitrary directions?", "Stability.allRays"),
        ("How does pointwise loss bound an average survival probability?", "Escape.aperture"),
        ("When do two charge sectors have the same minimum energy?", "Escape.shared"),
        ("Which pulse orders rule out the proposed affine return laws?", "Common.strictLaunch"),
        ("When do reciprocal tables force five of six states to fit a bilinear relation?", "Channels.fiveOfSix"),
        ("Which threshold comparisons imply the parallelogram law?", "Pair.cone"),
        ("When do directed pair comparisons force the slopes to agree?", "Triples.network"),
        ("Which readings certify a constant vector quadratic?", "Turn.certify"),
        ("How do swaps and repeated letters reduce the final word layer?", "Words.leading"),
        ("When does a vanishing alarm at every power certify the rule on the reachable space?", "Port.portLaw"),
        ("Why does the ratio of two gaps grow when all three squared energies rise equally?", "Port.ratioGrowth"),
        ("How can curvature distinguish two fits at a third moving setting?", "Ray.thirdReading"),
        ("Which two short waves recover every lag in the stated range?", "Patch.recover"),
        ("What error cost is unavoidable on the same two blocks?", "Patch.optimal"),
        ("Why does reversing a paired comparison remove the energy origins?", "Patch.gaps"),
        ("When does equality at double the time force the aligned variance to vanish?", "ReturnBand.exact"),
        ("Which mixture removes the unwanted off-diagonal term from a return reading?", "ReturnBand.untagged"),
        ("When do ordered preparations give a space invariant under every earlier control?", "Reach.ordered"),
        ("How do three cycle counts recover the constant term of an even quartic?", "Reach.threeCycles"),
        ("How much can the three-count calculation amplify errors?", "Reach.cost"),
        ("How does the ordering of squared expansion rates fix a sign in matched regions?", "ClockSlice.finiteSign"),
        ("When do tests on a set of directions determine a linear response everywhere?", "QuietSector.spanning"),
        ("When does equality at the middle of three settings force the two normalized profiles to agree?", "PulseLaw.threeSettings"),
        ("How can two assignments agree on every sum over coupling times frequency?", "ReturnLaw.matchedProducts"),
        ("Which weighted sum still separates those assignments?", "ReturnLaw.differentJointMoment"),
        ("Which variance can be lost when hidden coordinates are averaged out?", "LayerLaw.missedVariance"),
        ("When do matching coefficients determine every joint in the layered model?", "LayerLaw.fullDepth"),
        ("Why does a stable span of histories contain every later word?", "ClockWeb.plateau"),
        ("When does a linear map that matches short histories match every word?", "ClockWeb.predicts"),
        ("What can a whole-number change in the origin cost?", "LoadLaw.originThreshold"),
        ("Which counts stay integral after a restart?", "LoadLaw.integerOrigin"),
        ("What can two observers recover together?", "TwoViews.twoObservers"),
        ("What does the target energy budget overlook?", "TwoViews.chargeHigh"),
        ("Which inequality holds under the cap?", "LoadClock.belowBudget"),
        ("What can the two probes resolve?", "ProbeClock.robustScore"),
        ("How does late orthogonality constrain the occupied dimension?", "InnerTick.lateRank"),
        ("What fixes the weights on a finite phase grid?", "RelativeTick.gridWeights"),
        ("How can seven carrier positions implement arrival?", "InsideClock.arrival"),
        ("Which terms cancel when local phases are removed?", "ScaleClock.localPhase"),
        ("Can a nonnegative rate match all moments through 23?", "DensityClock.noMeasureMatch23"),
        ("What happens to a pair phase in the three-register comparison?", "CausalClock.pairPhase"),
        ("When do current measurements determine one symmetric form?", "CurrentLaw.currentsSelectForm"),
        ("How does a gap between approximable probes bound the readout distance?", "Bridge.separation"),
        ("When do two directional wave speeds agree?", "Alignment213.two_way_iff"),
        ("Which five-point conditions fix the quartic coefficients?", "Rulers226.quartic_rigidity"),
        ("When is robust finite coding on every compact set possible?", "Record234.communication"),
        ("When can finitely many probes control the error on a compact family?", "Record235.finite_probes"),
        ("Given the gap bound, what budget does 75% success require?", "Record236.resource"),
        ("How do the two decision curves compare for a partly distinguishable signal?", "Record237.reference_gap"),
        ("How many distinct values do the required shifts force?", "Record243.excursion_count"),
        ("How large must a neighbouring response be for a fixed number of modes?", "Record245.ray_leak"),
        ("What lower bound on hidden dimension follows from monitored survival?", "Record250.capacity_bound"),
        ("When does a vanishing spread force one scale on every visible line?", "Record251.exact_speed"),
        ("How much weight can lie far from the reference response?", "Record252.tail_fraction"),
        ("Which finite response matrix distinguishes all fifteen input coordinates?", "Record269.injective_response"),
        ("Why does a perfect copy give a return probability of 41/81 in the clock example?", "Record293.perfect_copy"),
        ("What does equality require in the bound for a question asked later?", "Record300.late_bound"),
        ("Which three component bounds limit the Bell score?", "Record308.pauli_bound"),
        ("Which spacing assumptions force at least 146 clock settings?", "Gate315.minimum_points"),
        ("Why do identical tick maps agree under the same controls at every step?", "Hidden322.same_protocol"),
        ("Which matrices satisfy the counting law in a finite room?", "Cut324.integer_room"),
        ("When do three moments force a strictly positive list to be constant?", "Cycle325.full_returns"),
        ("What term remains when pairs from the same batch are excluded?", "Reference326.batch_term"),
        ("What rules out separate additive costs for two settings?", "Pair330.separable"),
        ("How much memory can a reversible update need over a fixed duration?", "Build332.buildOptimal"),
        ("When do finite comparison tests determine every later return of the same duration?", "Return348.finite_observer"),
        ("How do score and visibility constrain one another for the specified isometries?", "Envelope362.quantum"),
        ("Which average and contrast saturate both quantum inequalities in the four-setting model?", "Four362.target"),
        ("Which displays can be prepared by choosing a different operation for each setting?", "Kernel333.arbitrary_displays"),
        ("What limits a single repeated operation tracking a rising target?", "Kernel333.reading_ceiling"),
        ("Which squared lengths survive reciprocal responses under the differentiated triangle law?", "Rigid333.fromResponses"),
        ("Can one sum recover two digits when either one is supplied later?", "SideRecord.sumWorks"),
        ("In the three-meter game, what advantage does delaying the measurement guarantee?", "BO100.Delay.advantage"),
        ("In the proposed model, how do record swaps change the overlap?", "LinkEcho.product_law"),
        ("When can an extra observation improve a decision?", "IDAGain.grouped_gain_pos_iff"),
        ("How much can a sensor add if it rarely changes the offer?", "Choice.ceiling"),
        ("How much could perfect information add over the better fixed action?", "Choice.oracle"),
        ("How much can matching the timing help at a fixed early-offer rate?", "Timing.ceiling"),
        ("How much weight does a missing binary outcome carry in the timing score?", "Timing.missing"),
        ("Which joint outcomes can produce the same two binary rates?", "IDAChoice.binaryAttainable"),
        ("How much room for improvement remains after the cost of wearing a device?", "Wear.headroom"),
        ("If asking can change who returns, which joint rates remain possible?", "Asking.identified"),
        ("What if a report and the experience in quiet can disagree?", "Quiet.sharp"),
        ("What remains identifiable without a limit on that disagreement?", "Quiet.unrestricted"),
        ("Which completions give the worst gain of a fixed invitation rule?", "Invitation.attained"),
        ("How much uncertainty can a balanced choice absorb in one group?", "Invitation.price"),
        ("Why does a lower bound for the minimum need only one fixed comparator?", "Frozen.onlyOne"),
        ("When does independence force equal offer rates in two categories?", "Silence.twoBuckets"),
        ("What bounds the possible gain when the offer rate gap is limited?", "Silence.certificate"),
        ("How large a cost during silence erases the example gain?", "Silence.reversal"),
        ("What does the two-rate model predict about the effect of an action?", "ReturnModel.elimination"),
        ("How far apart can two groups be after incomplete follow-up?", "IDAFollowUp.sharp_difference_bounds"),
        ("Can finite follow-up establish that an advantage lasts indefinitely?", "IDAFollowUp.finite_follow_up_cannot_decide")]:
        lines.append(f"| {q} | {loc(names[name],True)} |")
    lines += ["","## Source libraries","","| Directory | Files | Public | Private | Check |",
              "| --- | ---: | ---: | ---: | --- |"]
    for lib in LIBRARIES:
        ident = lib["id"]
        subset = [r for r in rows if r["library"]==ident]
        nf = sum(f["library"]==ident for f in d["files"])
        priv = sum(r["private"] for r in subset)
        job = f"[Workflow](../{lib['workflow']})" if lib["workflow"] else "Analysis only"
        if ident == "ranking":
            job = "[Local replay](../branches/computing/pooled-ranking-2027-01-01/AUC.md)"
        if ident == "records":
            job = "[Local audits](../papers/records-2026-12-20/PROOFS.md)"
        if ident == "labprotocol":
            job = "[Local replay](../papers/memory-2026-12-23/Inside-Protocol/Checks.md)"
        if ident == "pace":
            job = "[Local replay](../papers/memory-2026-12-23/Inside-Pace/Checks.md)"
        if ident == "timers":
            job = "[Local replay](../papers/memory-2026-12-23/Memory-Timers/README.md)"
        if ident == "phase":
            job = "[Local replay](../papers/memory-2026-12-23/Inside-Phase/README.md)"
        if ident == "motion":
            job = "[Local replay](../papers/motion-2026-12-23/README.md#what-has-been-checked)"
        if ident == "measure":
            job = f"[Reports and reproduction](../{MEASURE}/CHECKS.md)"
        if ident == "return":
            job = return_checks()
        if ident in RELAY_LIBRARIES:
            job = f"[Guides and checks]({ident}.md#guides-and-checks)"
        if ident == "idalab":
            job = "[Assumptions and replay](../apps/ida-lab/README.md)"
        if ident == "holding":
            job = f"[Reports and reproduction](../{HOLDING}/CHECKS.md)"
        if ident == "signal":
            job = f"[Reports and reproduction](../{SIGNAL}/CHECKS.md)"
        if ident == "observation":
            job = f"[Reports and reproduction](../{OBSERVATION}/CHECKS.md)"
        if ident == "renewal":
            job = "[Local replay](../papers/renewal-2026-12-23/README.md#what-has-been-checked)"
        if ident == "internalclock":
            job = "[Local replay](../papers/memory-2026-12-23/Inside-Absorption/Checks.md)"
        if ident == "contact":
            job = "[Local replay](../papers/memory-2026-12-23/Inside-Delay/Checks.md)"
        if ident == "store":
            job = "[Local replay](../papers/memory-2026-12-23/Inside-Store/Checks.md)"
        if ident == "window":
            job = "[Local replay](../papers/window-2026-12-22/Checks.md)"
        if ident == "witness":
            job = "[Local replay](../papers/witness-2026-12-22/Checks.md)"
        if ident == "reader":
            job = "[Local reports and limits](../papers/records-2026-12-22/CHECKS.md)"
        if ident == "control":
            job = "[Local audit](../papers/clock-control-2026-12-20/Proof-audit.txt)"
        if ident == "boundary":
            job = "[Local audit](../papers/inside-2026-12-20/18-boundary/Proof-audit.txt)"
        lines.append(f"| [{lib['title']}]({nav(lib)}) | {nf} | {len(subset)-priv} | {priv} | {job} |")
    ledger = json.loads((ROOT/"registry/claims.json").read_text(encoding="utf-8"))["claims"]
    coverage = Counter(c["proof"] for c in ledger if c["mark"]=="P")
    need(len(ledger)==d["ledger_total"] and coverage["machine"]+coverage["machine-part"]==len(d["claims"]),
         "Ledger and Lean coverage differ")
    lines += ["",f"The [programme ledger](../docs/claims.md) has {d['ledger_total']} claims. "
              f"It lists {coverage['machine']} with full formal coverage, {coverage['machine-part']} with partial formal coverage "
              f"and {coverage['paper']} with proofs on paper. "
              f"The [crosswalk](claims.md) links {len(d['claims'])} claims to {covered} distinct declarations. "
              "Uncited lemmas can still support a cited result. Link echo and IDA have separate checks outside the ledger.",
              "","## Find a name or topic","","Search by a name fragment, module, claim identifier or words from a source comment. "
              "These commands run from the repository root with Python 3.10 or later and no extra packages.","",
              "```sh","python proofs/build_index.py --find gravity",
              "python proofs/build_index.py --find ReggeIndex",
              "python proofs/build_index.py --find Inside553",
              "python proofs/build_index.py --find Quality500",
              "python proofs/build_index.py --find Record308.pauli_bound",
              "python proofs/build_index.py --find Cycle325.three_lengths",
              "python proofs/build_index.py --find inside-far",
              "python proofs/build_index.py --find IDAFollowUp",
              "python proofs/build_index.py --check","```","",
              "Use `python proofs/build_index.py` to regenerate this directory after a source change. "
              "The read-only check compares the generated Markdown and JSON, resolves ledger references and checks public names against "
              "the existing print lists. To also compile the standalone [link echo](echo/README.md) and [IDA](ida/README.md) "
              "models using the pinned Lean toolchain, run `python proofs/build_index.py --check --verify-echo --verify-ida`.","",
              "## Reading the index","",
              "Each entry in `theorems` links by `path` and `library` to `files` and `libraries`. "
              "Join `theorems[].claims` to `claims[].id`. File hashes use UTF-8 with line endings normalized to LF. "
              "The URLs follow the main branch. For exact historical work use the source path, line and hash with the checkout under review.","",
              "This is a source inventory of explicit named `theorem` and `lemma` declarations. It includes Lean entry modules, "
              "audit scripts and the map extractor, even when they declare no theorems. It excludes build caches and vendored dependencies. "
              "The scanner follows the source conventions in this checkout. Compiler-generated declarations and individual proof steps are outside its scope. "
              "The [living map](../papers/from-inside-2026-12-17/living-map/README.md) is a separate, earlier dependency snapshot.","",
              "Descriptions help locate results. A linked statement gives the exact hypotheses, and its workflow records the checks to run. "
              "A successful Lean check establishes a formal implication. A physical application still needs its own evidence.",""]
    return "\n".join(lines)


def reader_guides(files, items):
    groups = defaultdict(list)
    for f in files:
        key = f["module"].split(".",1)[0]
        match = re.fullmatch(r"(?:Draft-)?R(\d+)(?:-.+)?",key)
        need(match and 575<=int(match[1])<=601, "Unexpected study folder "+key)
        groups[int(match[1])].append(f)
    count = sum(not t["private"] for f in files for t in items[f["path"]])
    lines = [
        "## Guides and checks", "",
        f"[Research edition](../{READER_RECORDS}/README.md) · [Study index](../{READER_INDEX}) · "
        "[Earlier studies](relay574.md)", "",
        f"**{len(groups)} studies · {len(files)} Lean files · {count} public theorems and lemmas**", "",
        "Each study links to its assumptions and replay. Select a module for the statement previews, "
        "then a declaration for its full hypotheses. The two supplements count under their own study. "
        "A module name in parentheses distinguishes a reused name in a separate Lean environment.", "",
        "| Study | Question | Replay | Modules and supplements | Public results |",
        "| --- | --- | --- | --- | ---: |"]
    for n, modules in sorted(groups.items()):
        guide = f"{READER_RECORDS}/Draft-R{n}/README.md"
        receipt = f"{READER_RECORDS}/R{n}-replay.txt"
        need((ROOT/guide).is_file() and (ROOT/receipt).is_file(), f"Missing guide or replay for R{n}")
        title = clean((ROOT/guide).read_text(encoding="utf-8-sig").splitlines()[0]).removeprefix(f"R{n} · ")
        links = []
        for module in modules:
            folder, _, label = module["module"].partition(".")
            if not folder.startswith("Draft-"):
                label += " (supplement)"
            links.append(f"[{label}](#{anchor(module['module'])})")
        public = sum(not t["private"] for f in modules for t in items[f["path"]])
        replay = f"[R{n}](../{receipt})"
        if n==578:
            replay += f" · [Exchange](../{READER_RECORDS}/R578-exchange-replay.txt)"
        lines.append(f"| R{n} | [{esc(title)}](../{guide}) | {replay} | {' · '.join(links)} | {public} |")
    lines.extend(["",
        "**Read the scope of each result.** "
        f"The [direction count](../{READER_RECORDS}/Draft-R576/Direction.md) requires the stated sector hypotheses. "
        f"The [pressure test](../{READER_RECORDS}/Draft-R592/Pressure.md) uses specified changes in a gravitational model. "
        f"The [finite-wave decision](../{READER_RECORDS}/Draft-R601/Decision.md) depends on calibrated responses or "
        "explicit bounds on the unknown terms. The formal statements support parts of those arguments. "
        "The physical assumptions and experimental errors need independent checks.", "",
        "The directory builder checks the source files and saved reports against each study manifest. "
        "It compares theorem and lemma names with the axiom requests and checks each report in order. "
        "Replaying Lean itself is a separate step. Select the replay for the saved results.", ""])
    return lines


def page(d,lib):
    files = [f for f in d["files"] if f["library"]==lib["id"]]
    items = defaultdict(list)
    for r in d["theorems"]:
        items[r["path"]].append(r)
    src = lib["root"]
    top = ["# "+lib["title"],"", "[Proof directory](README.md) · [Claim crosswalk](claims.md) · "
           f"[Source folder](../{src}/)" + (f" · [Workflow](../{lib['workflow']})" if lib["workflow"] else ""),
           "",lib["scope"],""]
    if lib["id"]=="formal":
        top.extend(["[BoundedObserver guide](../formal/BoundedObserver/README.md) · [RescueWindow scope](../formal/README.md)",""])
    if lib["id"]=="one-law":
        top.extend(["[Paper](../papers/one-law-2026-12-17/THE_ONE_LAW.md) · [Subsequent corrections](../papers/from-inside-2026-12-17/CORRECTIONS.md)",""])
    if lib["id"]=="records":
        top.extend(["[All papers](../papers/records-2026-12-20/README.md) · [Entries with reports](../papers/records-2026-12-20/PROOFS.md) · [Reproduction](../papers/records-2026-12-20/CHECKS.md)",""])
    if lib["id"]=="labprotocol":
        top.extend(["[Study](../papers/memory-2026-12-23/Inside-Protocol/README.md) · [Local checks](../papers/memory-2026-12-23/Inside-Protocol/Checks.md) · [Reading order](../papers/memory-2026-12-23/README.md)",""])
    if lib["id"]=="pace":
        top.extend(["[Study](../papers/memory-2026-12-23/Inside-Pace/README.md) · [Local checks](../papers/memory-2026-12-23/Inside-Pace/Checks.md) · [Reading order](../papers/memory-2026-12-23/README.md)",""])
    if lib["id"]=="timers":
        top.extend(["[Study and replay](../papers/memory-2026-12-23/Memory-Timers/README.md) · [Calculations](../papers/memory-2026-12-23/Memory-Timers/population.txt)",""])
    if lib["id"]=="phase":
        top.extend(["[Derivation and replay](../papers/memory-2026-12-23/Inside-Phase/README.md) · [Results](../papers/memory-2026-12-23/Inside-Phase/phase.txt)",""])
    if lib["id"]=="motion":
        top.extend(["[Four studies and reproduction](../papers/motion-2026-12-23/README.md) · [What Lean checks](../papers/motion-2026-12-23/Inside-SharedMotion/Checks.md) · [Interactive comparisons](https://thantiklermcirony.github.io/bounded-observer/records.html#motion)",""])
    if lib["id"]=="measure":
        top.extend([f"[Reading order](../{MEASURE}/README.md) · [Checks and limits](../{MEASURE}/CHECKS.md) · [R77 overview](../{MEASURE}/R77/README.md)", "",
                    f"**{len(files)} new sources · {sum(f['theorems'] for f in files):,} declarations**", "",
                    "The R numbers identify studies in reading order. R44 and R45 have no Lean files. "
                    "Module headings include the source folder to distinguish independent builds. "
                    "Each report records the axioms used when the study was compiled. Rebuilding this directory checks the reports against the source print lists without rerunning Lean.", ""])
    if lib["id"]=="relay601":
        top.extend(reader_guides(files,items))
    if lib["id"]=="relay574":
        studies = list(indexed_studies(PORT_RECORDS, PORT_INDEX, 573, 574, 573))
        need((ROOT/src/"README.md").is_file() and len(files)==2, "R573–R574 guides or sources differ")
        top.extend([
            "## Guides and checks", "",
            f"[Research edition](../{src}/README.md) · [Study index](../{PORT_INDEX}) · [Earlier study](relay572.md)", "",
            "| Study | Guide | Overview | Replay | Named results |",
            "| --- | --- | --- | --- | ---: |"])
        for study, stem, count, namespaces in zip(studies, ("Odds","Returns"), (43,22),
                (("Odds.","Sweep.","Race.","Gate."), ("ReturnLaw.","Monitor."))):
            folder = study["working_directory"]
            source = f"{folder}/{stem}.lean"
            expected = {name for name in PORT_GUIDE if name.startswith(namespaces)}
            need(any(f["path"]==source for f in files)
                 and measure_log(source)==f"{folder}/{stem}-log.txt"
                 and len(items[source])==len(expected)==count
                 and {r["name"] for r in items[source] if not r["private"]}==expected,
                 "Guide, source or public declaration list differs for "+study["id"])
            top.append(f"| {study['id']} | [Guide](../{study['guide']}) | [Overview](../{study['overview']}) "
                       f"| [Replay](../{study['receipt']}) | {count} |")
        top.extend(["",
            f"**R573.** The [four-comparison argument](../{src}/Draft-R573/Four.md) uses two specified scaling "
            "laws. The dimension result below checks their balance for unequal sizes. "
            f"The [geometric reconstruction](../{src}/Draft-R573/Metric.md) has a separate written proof.", "",
            f"**R574.** The [return theorem](../{src}/Draft-R574/Returns.md) assumes a bound on the number of "
            f"observable modes. The [five-reading test](../{src}/Draft-R574/Monitor.md) excludes the moment "
            "representation of a passive reversible walk when the monitor retains positive coherence. "
            f"The [four-tick comparison](../{src}/Draft-R574/Sharp.md) and [classical memory bounds](../{src}/Draft-R574/Memory.md) "
            "use separate written arguments and exact calculations. Lean counts the first miss as reading zero. "
            "The memory paper counts it as reading one.", "",
            "The directory compares declaration names with saved axiom reports. Running Lean is a separate check.", "",
            "## Lean sources", ""])
    if lib["id"]=="relay572":
        study, = indexed_studies(SCALES, SCALES_INDEX, 572, 572, 572)
        folder = study["working_directory"]
        source = folder+"/Index.lean"
        need((ROOT/src/"README.md").is_file() and len(files)==1 and files[0]["path"]==source
             and measure_log(source)==folder+"/Index-log.txt"
             and len(items[source])==len(SCALES_GUIDE)==17
             and {r["name"] for r in items[source] if not r["private"]} ==
                 {"ReggeIndex."+name for name in SCALES_GUIDE},
             "R572 guide, source or public declaration list differs")
        top.extend([
            "## Guides and checks", "",
            f"[Research edition](../{src}/README.md) · [Study guide](../{study['guide']}) · "
            f"[Overview](../{study['overview']}) · [Replay](../{study['receipt']}) · "
            f"[Study index](../{SCALES_INDEX}) · [Earlier study](relay571.md)", "",
            f"Start with the [written theorem](../{folder}/Global.md). The [four-dimensional proof](../{folder}/Four.md) "
            "supplies the geometric sign and cancellation premises used in the algebra below. "
            f"The [reference grid](../{folder}/Grid.md) has a separate exact calculation. "
            f"The [scale response](../{folder}/Contour.md) assumes an integration rule. "
            "The directory compares source names with saved axiom reports. Compiling Lean is a separate step.", "",
            "## Lean sources", ""])
    if lib["id"]=="relay571":
        study, = indexed_studies(MARKS, MARKS_INDEX, 571, 571, 571)
        source = src+"/Draft-R571/Mark.lean"
        need((ROOT/src/"README.md").is_file() and len(files)==1 and files[0]["path"]==source
             and measure_log(source)==src+"/Draft-R571/Mark-log.txt"
             and len(items[source])==15 and not any(r["private"] for r in items[source]),
             "R571 guide, source or public declaration count differs")
        top.extend([
            "## Guides and checks", "",
            f"[Research edition](../{src}/README.md) · [Study guide](../{study['guide']}) · "
            f"[Overview](../{study['overview']}) · [Replay](../{study['receipt']}) · "
            f"[Study index](../{MARKS_INDEX}) · [Earlier studies](relay554.md)", "",
            "The 15 declarations include identities for the site count, cancellation under relabelling "
            f"and matched products of two readings. The [orientation test](../{src}/Draft-R571/Handed.md) "
            f"assumes access to the same doors. The [phase comparison](../{src}/Draft-R571/Dressing.md) "
            "requires calibrated operations. The directory checks the source names against saved axiom "
            "reports without rerunning Lean.", "",
            "## Lean sources", ""])
    if lib["id"]=="relay554":
        studies = list(indexed_studies(CAPACITY, CAPACITY_INDEX, 554, 570, 554))
        total = Counter()
        for f in files:
            total[f["module"].split(".")[0]] += f["theorems"]
        reports = sum(len(item["targets"]) for s in studies for item in s["formal"])
        count = sum(total.values())
        duplicates = sum(len(item["targets"]) for s in studies for item in s["formal"]
                         if s["working_directory"]+"/"+item["source"] in CAPACITY_COPIES)
        need(len(files)==28 and count==254 and reports==398 and duplicates==146
             and count==reports-duplicates+len(CAPACITY_HELPERS),
             "R554–R570 source or report totals differ")
        top.extend([
            f"[Reading guide](../{src}/R554-R570.md) · [Reproduction](../{src}/CHECKS.md) · "
            f"[File index](../{CAPACITY_INDEX}) · [Earlier studies](relay546.md)", "",
            "## Guides and checks", "",
            f"**{count} new public declarations in {len(files)} Lean files.** "
            f"The 33 source files supplied for independent replay have {reports} original named reports. "
            "R555 includes copies from R546, R547, R553 and R554. R558 repeats R557. "
            f"Comparing those five source and report pairs leaves {reports-duplicates} distinct new reports. "
            f"[Two further reports](../{CAPACITY_REPORT}) cover the public helpers "
            "`ThreeLetters.df` and `BulkSign.plus_two`, whose original files did not print them. "
            "The table includes these two reports in their studies.", "",
            f"Start with the [R570 capacity comparison](../{src}/Draft-R570/Scale.md). "
            f"Its [11 formal statements](../{src}/Draft-R570/Capacity.lean) include a sum identity "
            "from the occupation calculation and a bound on total success given per-block estimates. "
            "The derivations of the fluctuation and orbit bounds are written arguments. "
            f"[R569](../{src}/Draft-R569/Blank.md) explains why resetting a reference requires storage "
            "for its previous state. The directory checks names and saved reports without recompiling Lean.", "",
            "| Study | Overview | Named reports | First indexed here | Checks |",
            "|---|---|---:|---:|---|"])
        for study in studies:
            code = study["id"]
            label = esc(study["title"].removeprefix(code+" · "))
            n = sum(len(item["targets"])+len(item.get("supplementary_targets",[])) for item in study["formal"])
            top.append(f"| [{code}](../{study['guide']}) | [{label}](../{study['overview']}) | {n} | "
                       f"{total['Draft-'+code]} | [Replay](../{study['receipt']}) |")
        top.extend(["", "## Lean sources", ""])
    if lib["id"]=="relay546":
        studies = list(indexed_studies(FLAGS, FLAGS_INDEX, 546, 553, 546))
        total = Counter()
        for f in files:
            total[Path(f["path"]).parent.name] += f["theorems"]
        count = sum(total.values())
        reports = sum(len(item["targets"]) for s in studies for item in s["formal"])
        need(len(files)==8 and count==204 and reports==412, "R546–R553 sources or reports differ")
        top.extend([
            f"[Reading guide](../{src}/R546-R553.md) · [Reproduction](../{src}/CHECKS.md) · "
            f"[File index](../{FLAGS_INDEX}) · [Earlier studies](relay501.md)", "",
            "## Guides and checks", "",
            f"**{count} distinct declarations in {len(files)} Lean files.** The eight study folders contain {reports} "
            "named reports. Five copies of R546 and R547 account for 208 repeated reports. "
            "The index compares each reused source and report with the original before counting it once. "
            "R549 supplies a written argument and a separate arithmetic check.", "",
            f"Read the [R553 flag rule](../{src}/Draft-R553/Flags.md) beside the "
            f"[20 formal targets](../{src}/Draft-R553/Archive.lean). "
            f"The [six additional lemmas](../{src}/Draft-R553/Mix.lean) support a separate "
            f"[written argument](../{src}/Draft-R553/Joint.md). "
            "The index checks names and saved compiler reports. Recompiling Lean and testing whether "
            "a device actually obeys the rule are separate tasks.", "",
            "| Study | Overview | Reports in folder | First indexed here | Checks |",
            "|---|---|---:|---:|---|"])
        for study in studies:
            code = study["id"]
            label = esc(study["title"].removeprefix(code+" · "))
            n = sum(len(item["targets"]) for item in study["formal"])
            result = "Arithmetic" if code=="R549" else "Replay"
            top.append(f"| [{code}](../{study['guide']}) | [{label}](../{study['overview']}) | {n} | "
                       f"{total['Draft-'+code]} | [{result}](../{study['receipt']}) |")
        top.extend(["", "## Lean sources", ""])
    if lib["id"]=="relay501":
        studies = list(indexed_studies(HISTORIES, HISTORIES_INDEX, 501, 545, 501))
        total = Counter()
        for f in files:
            total[Path(f["path"]).parent.name] += f["theorems"]
        count = sum(total.values())
        reports = sum(len(item["targets"]) for s in studies for item in s["formal"])
        need(len(files)==155 and count==1279 and reports==1525 and total[Path(src).name]==4,
             "R501–R545 sources or reports differ")
        top.extend([
            f"[Reading guide](../{src}/README.md) · [Reproduction](../{src}/CHECKS.md) · "
            f"[File index](../{HISTORIES_INDEX}) · [Earlier studies](relay452.md)", "",
            "## Guides and checks", "",
            f"**{count:,} distinct declarations in {len(files)} Lean files.** The 45 study folders contain "
            f"{reports:,} named reports. Eleven repeated files account for 250 of those reports. "
            "The index checks their sources and reports against the earlier versions and counts each original once. "
            f"The [separate R517 supplement](../{src}/Radius.lean) contributes four additional "
            f"[reports](../{src}/Radius-log.txt). R508 is an arithmetic example. R518 Settings is a helper with no named result.", "",
            f"Read the [R545 argument](../{src}/Draft-R545/Paths.md) alongside the "
            f"[formal statements](../{src}/Draft-R545/Archive.lean). The index checks names, source files and "
            "saved axiom reports. It does not rerun Lean or establish the surrounding physical assumptions.", "",
            "| Study | Overview | Reports in folder | First indexed here | Checks |",
            "|---|---|---:|---:|---|"])
        for study in studies:
            code = study["id"]
            label = esc(study["title"].removeprefix(code+" · "))
            n = sum(len(item["targets"]) for item in study["formal"])
            checks = f"[Replay](../{study['receipt']})"
            scope = study["working_directory"]+"/Kernels.md"
            if (ROOT/scope).is_file():
                checks += f" · [Scope](../{scope})"
            top.append(f"| [{code}](../{study['guide']}) | [{label}](../{study['overview']}) | {n} | "
                       f"{total['Draft-'+code]} | {checks} |")
        top.extend([f"| [R517 supplement](../{src}/Radius.lean) | Radius | — | 4 | "
                    f"[Reports](../{src}/Radius-log.txt) |", "", "## Lean sources", ""])
    if lib["id"]=="relay452":
        studies = list(indexed_studies(FEEDBACK, STUDY_INDEX, 412, 500, 452))
        count = sum(f["theorems"] for f in files)
        need(len(files)==116 and count==1201, "R452–R500 source count differs")
        top.extend([
            f"[Reading guide](../{src}/README.md) · [Reproduction](../{src}/CHECKS.md) · "
            f"[File index](../{STUDY_INDEX}) · [Earlier studies](relay412.md)", "",
            "## Guides and checks", "",
            f"These 49 studies contribute **{count:,} named declarations in {len(files)} Lean files**. "
            "The index compares source declarations, print lists and saved axiom reports against the study inventory. "
            "Rebuilding this directory does not compile Lean. Follow the reproduction guide to run the compiler.", "",
            f"For R500, start with the [feedback theorem](../{src}/Draft-R500/Feedback.md) and its "
            f"[formal scope](../{src}/Draft-R500/Kernels.md). The control argument and physical construction "
            "remain written proofs. The two Lean files check ten component statements.", "",
            "| Study | Overview | Lean results | Checks |", "|---|---|---:|---|"])
        for study in studies:
            code = study["id"]
            label = esc(study["title"].removeprefix(code+" · "))
            n = sum(len(item["targets"]) for item in study["formal"])
            checks = f"[Replay](../{study['receipt']})"
            scope = study["working_directory"]+"/Kernels.md"
            if (ROOT/scope).is_file():
                checks += f" · [Scope](../{scope})"
            top.append(f"| [{code}](../{study['guide']}) | [{label}](../{study['overview']}) | {n} | {checks} |")
        top.extend(["", "## Lean sources", ""])

    if lib["id"]=="relay412":
        total = Counter(f["module"].split(".")[0] for f in files)
        need(set(total)=={f"Draft-R{n}" for n in range(412,452)} and len(files)==77,
             "Observer supplement sources differ")
        top.extend([f"[Whole argument](../{src}/Where-we-stand-R451.md) · [Reproduce](../{src}/README.md) · [Earlier studies](relay363.md)", "",
                    "## Guides and checks", "",
                    "The two prerequisite copies from R347 and R348 are checked against their originals and counted there. "
                    "Every new source is checked against its compiler report. The analytic uniqueness and optimality arguments are on paper.", "",
                    "| Study | Question | Lean results | Check |", "|---|---|---:|---|"])
        for n,label,count in zip(range(412,452),["Sufficient history","Future comparisons","Relative direction","Building the instrument","Timing and calibration","A decisive intervention","Static interactions","One shared generator","Comparing without a time record","Which answers last?","What a local signal costs","One marked particle and a readable bit","A supply with errors","Waiting in an ordered line","An active mark and several origins","Reconstructing parts and testing motion","Recovering signs","Testing interaction order","Forests with hidden systems","Networks and measurement directions","Finite tests","Random paths","A finite detector","Initial order and a reliable test","One system and many visits","The limits of repeated detection","A lasting record","The memory of the examiner","Calibration and records","A permanent warning","When to test","A finite laboratory","How much randomness must already be inside?","Partly distinguishable records","Two laws of phase noise","The cost of intervening","Control and memory","Can memory replace speed?","The cost of a flip","The next observer"],[8,11,5,15,6,20,7,21,19,25,9,27,14,12,9,11,8,6,5,7,14,9,24,22,22,45,14,34,10,13,7,11,22,6,6,6,7,6,7,7]):
            actual=sum(f["theorems"] for f in files if f["path"].startswith(f"{src}/Draft-R{n}/"))
            need(actual==count, f"Unexpected R{n} count")
            top.append(f"| [R{n}](../{src}/Draft-R{n}/README.md) | [{label}](../{src}/Where-we-stand-R{n}.md) | {actual} | [Replay](../{src}/R{n}-replay.txt) |")
        top.extend(["", "## Lean sources", ""])

    if lib["id"]=="relay363":
        names = {t["name"]:t for t in d["theorems"] if t["library"]=="relay363"}
        top.extend([
            f"[Reading guide](../{src}/README.md) · [Find a study](#guides-and-checks) · "
            "[Browse declarations](#lean-sources) · [Earlier studies](relay334.md)", "",
            "## What does the proof establish?", "",
            f"**Can random visits catch an event?** {loc(names['Lag409.phaseAverage'])} sums a "
            "factor-of-three inequality with nonnegative weights. The "
            f"[R409 argument](../{src}/Draft-R409/Random.md) establishes that factor for a joint "
            "return and explains what the observer must be able to measure.", "",
            f"**What can four routes reveal?** {loc(names['Routes410.oneLawReturnTest'])} starts from "
            "the full exchange law and bounds the fourth power of the trace of a finite return table "
            f"using its fourth moment. The [R410 study](../{src}/Draft-R410/README.md) also considers "
            "what can be learned by pairing independently sampled parts of journeys.", "",
            f"**How many travellers suffice?** {loc(names['Pair411.diagonal'])} derives a scalar "
            f"inequality from the two-traveller rule. {loc(names['Pair411.halfCount'])} verifies the "
            "integer rounding step. The classification and the sharp cutoff of 51 travellers at a known "
            f"total of 100 are [written arguments](../{src}/Draft-R411/README.md). "
            "The cutoff still requires tests of arbitrary finite mixtures.", "",
            "## Checking the directory", "",
            "The index checks declarations against axiom queries and saved compiler reports. "
            f"The [reproduction notes](../{src}/CHECKS.md) explain how to rerun the checks. "
            "R366 and R369 have no Lean sources. A zero in the table counts formal declarations only.", "",
            finite_guides(files), "", "## Lean sources", "",
            f"**{len(files)} sources · {len(names):,} theorems and lemmas**", ""])
    if lib["id"]=="relay334":
        names = {t["name"]:t for t in d["theorems"] if t["library"]=="relay334"}
        top.extend([
            "[Reading guide](../docs/relay334/README.md) · [Find a study](#guides-and-checks) · "
            "[Browse declarations](#lean-sources) · [Earlier studies](relay327.md)", "",
            "## What does the proof establish?", "",
            f"**What can finite tests settle?** {loc(names['Return348.finite_observer'])} uses the starting law, "
            "a reversible tick and exact returns to give a finite test of equal-duration comparisons at one table. "
            f"The [R348 study](../{src}/Inside-R348/README.md) explains what the observer must be able to do.", "",
            f"**What if the apparatus helps choose the questions?** {loc(names['Envelope362.quantum'])} bounds "
            "a weighted combination of score and visibility for four vectors and specified isometries. "
            "The [review draft](../docs/relay334/Draft-R362/Ceiling.md) gives the physical representation and "
            "the separate argument for attaining the bound.", "",
            f"**Can a small switch reveal the difference?** {loc(names['Four362.circle'])} and "
            f"{loc(names['Four362.strip'])} check inequalities for a pair of coordinates. "
            f"{loc(names['Four362.target'])} verifies that the proposed target saturates both. "
            "The [four-setting comparison](../docs/relay334/Draft-R362/Four.md) and its statistical test "
            "are separate from the [primary trial](../docs/relay334/Draft-R362/Trial.md), whose conditional "
            f"error bounds include {loc(names['Plan362.sound'])} and {loc(names['Plan362.power'])}. "
            "Neither is a report of laboratory data.", "",
            "## Checking the directory", "",
            "This index compares declarations, axiom queries and saved Lean reports. It does not run Lean. "
            f"The [R335 copy](../{src}/Inside-R335/Local.lean) and its report match the "
            f"[R334 source](../{src}/Six-comparisons-R334/Local.lean) and report. The six declarations "
            "are counted once under the earlier companion. R361 and R362 are review drafts. "
            "Follow the individual instructions to reproduce a build with its imports.", "",
            question_guides(files), "", "## Lean sources", "",
            f"**{len(files)} sources · {len(names):,} theorems and lemmas**", ""])
    if lib["id"]=="relay327":
        names = {t["name"]:t for t in d["theorems"] if t["library"]=="relay327"}
        top.extend([
            f"[Read the collection](../{src}/README.md) · [Find a study](#guides-and-checks) · "
            "[Browse declarations](#lean-sources) · [Earlier studies](relay309.md)", "",
            "## What does the proof establish?", "",
            f"**What did the reader already know?** {loc(names['Return328.packing'])} bounds the total "
            "weight of orthogonal alternatives under the stated overlap conditions. "
            f"[R328](../{src}/Inside-R328/Source.md) gives the separate argument comparing a prepared "
            "copy with a reader that can consult the source.", "",
            f"**Which measurements can show an interaction?** {loc(names['Pair330.separable'])} "
            "characterises when four values are sums of two independent contributions. "
            f"[R330](../{src}/Inside-R330/Four.md) specifies the chain, the switch and the time needed "
            "to distinguish the two arrangements.", "",
            f"**How large must the memory be?** {loc(names['Build332.lower'])} and "
            f"{loc(names['Build332.buildOptimal'])} give a lower bound and a matching permutation "
            "for a deterministic update read out through a fixed number of steps. The minimum is the "
            "initial state count plus the duration times the number of states with no predecessor.", "",
            f"**What can the observer prepare?** {loc(names['Kernel333.arbitrary_displays'])} allows "
            "any distribution on finitely many pointers if the operation can be chosen separately for each setting. "
            f"{loc(names['Kernel333.reading_ceiling'])} bounds the rise of a monotone target tracked at every "
            "tick by a fixed finite unitary and trace readout. The rise cannot exceed twice the uniform error.", "",
            f"**Where does geometry enter?** {loc(names['Rigid333.fromResponses'])} derives a quadratic "
            "squared length from specified derivative identities, homogeneity and reciprocity. "
            f"[R333](../{src}/Inside-R333/Rigid.md) explains where the cosine law enters. "
            f"The [comparison of neighbouring rankings](../{src}/Inside-R333/Orders.md) is a separate "
            "mathematical construction and exact calculation.", "",
            "## Checking the directory", "",
            "The builder matches each source declaration to an axiom query and checks the saved report "
            "in query order. A fresh Lean run requires the study instructions. R328 and R333 use "
            "the original InsideKernel.Law module. The R331 source and report in the R332 replay kit "
            "are checked against their originals and counted only once.", "",
            relay_guides(files, src, COMPARE_STUDIES), "",
            "## Lean sources", "",
            f"**{len(files)} sources · {len(names):,} theorems and lemmas**", ""])
    if lib["id"]=="relay309":
        names = {t["name"]:t for t in d["theorems"] if t["library"]=="relay309"}
        counted = next(t for t in d["theorems"] if t["library"]=="one-law" and
                       t["name"]=="InsideKernel.Reconstruction.only_a_whole_can_be_counted")
        top.extend([
            f"[Read the collection](../{src}/README.md) · [Find a study](#guides-and-checks) · "
            "[Browse declarations](#lean-sources) · [Earlier studies](relay252.md)", "",
            "## What does the proof establish?", "",
            f"**An extreme reading.** {loc(names['Corner309.equality_iff'])} shows that two vectors of equal length "
            "reach the lower bound on their projected inner product exactly when both are fully visible and opposite. "
            f"[R309](../{src}/Inside-R309/README.md) asks how far this constrains the motion that produced the reading.", "",
            f"**A clock controlling another system.** {loc(names['Gate315.minimum_points'])} requires at least "
            "146 points to span an interval under the stated endpoint and gap bounds. "
            f"[R315](../{src}/Inside-R315/Gate.md) explains which clock model gives those bounds.", "",
            f"**A switch that moves during the experiment.** {loc(names['Switch323.measured_uniqueness'])} "
            "derives uniqueness for a linear measurement map with zero kernel. "
            f"[R323](../{src}/Inside-R323/Two.md) gives the separate reconstruction argument. "
            f"The [two-candidate example](../{src}/Inside-R323/Simple.md) has its own preparation and readout conditions.", "",
            f"**Counting copies and recovering a record.** {loc(names['Cut324.integer_room'])} applies "
            f"{loc(counted)} from the original One Law library. It characterises the counted matrices as "
            "nonnegative integer multiples of the identity. The imported theorem is indexed once in its original library. "
            f"In [R325](../{src}/Inside-R325/README.md), {loc(names['Cycle325.three_lengths'])} restricts a "
            "nonnegative list with first three moments 1, a and a² to the values 0 and a. "
            f"{loc(names['Actuate325.marked_return'])} bounds a sum of squares for nonnegative weights with equal row sums. "
            "The study explains how this inequality enters a return probability.", "",
            f"**Do two estimates share their observations?** {loc(names['Reference326.repeated_term'])} and "
            f"{loc(names['Reference326.batch_term'])} isolate the contributions of self-pairs and pairs within "
            f"the same batch, respectively. In [R326](../{src}/Inside-R326/Evidence.md) the initial prediction "
            "failed in all 400 comparisons. The exploratory analysis that followed cannot determine how the "
            "original data were processed.", "",
            "## Checking the directory", "",
            "The builder matches declaration names, axiom queries and saved compiler reports. "
            "Follow the study checks for a fresh Lean replay. "
            f"[R324](../{src}/Inside-R324/Checks.md#lean) first requires `lake build InsideKernel.Law` "
            "in the pinned One Law project.", "",
            relay_guides(files, src, IDENTIFY_STUDIES), "",
            "## Lean sources", "",
            f"**{len(files)} sources · {len(names):,} theorems and lemmas**", ""])
    if lib["id"]=="relay252":
        names = {t["name"]:t for t in d["theorems"] if t["library"]=="relay252"}
        counts = {f["path"]:f["theorems"] for f in files}
        repeated = sum(counts[p] for p in ACCESS_COPIES.values())
        reused = sum(counts[p] for p in set(ACCESS_COPIES.values()))
        top.extend([
            f"[Read the collection](../{src}/README.md) · [Replay the checks](../{src}/CHECKS.md) · "
            "[Find a study](#guides-and-checks) · [Browse declarations](#lean-sources) · [Earlier studies](relay237.md)", "",
            "## Which conclusions follow in Lean?", "",
            f"**A missing response.** {loc(names['Record252.tail_fraction'])} bounds the total weight of responses "
            "whose squared deviation reaches or exceeds a positive threshold. The bound is the weighted sum of squared deviations "
            f"divided by that threshold. The [one-setting experiment](../{src}/Inside-R252/One.md) explains how "
            "three outcome frequencies reveal this sum for the visible energies.", "",
            f"**A measurement that forgets where and when.** {loc(names['Record269.injective_response'])} proves "
            "that a particular matrix separates all fifteen real input coordinates. "
            f"The [two-tick protocol](../{src}/Inside-R269/Tomography.md) derives the matrix from eight settings "
            "with three outcomes each. Its inputs are outcome probabilities estimated over repeated preparations.", "",
            f"**A clock that keeps a copy.** {loc(names['Record293.perfect_copy'])} forces the return probability "
            f"to equal 41/81 under the perfect-copy constraint. The [clock calculation](../{src}/Inside-R293/Clock.md) "
            "derives this constraint for one inverse operation and explains why a phase change can mimic the same "
            "probability. The clock position itself returns with certainty.", "",
            f"**A question chosen later.** {loc(names['Record300.late_bound'])} bounds a weighted sum of advantages "
            "for orthogonal question columns under norm constraints. Equality fixes the vector assigned to every input word. "
            f"The [memory argument](../{src}/Inside-R300/Aim.md) connects those vectors to a finite quantum apparatus.", "",
            f"**A detector that changes the signal.** {loc(names['Record308.pauli_bound'])} gives the Bell score ceiling "
            "from three component inequalities. "
            f"{loc(names['Record308.matched_equal'])} checks the value when all three bounds are attained. "
            f"The [receiver proof](../{src}/Inside-R308/Receiver.md) supplies the physical assumptions and construction. "
            f"The [timing comparison](../{src}/Inside-R308/Timing.md) separately tests which visits improve recovery.", "",
            "## How the count works", "",
            "The index matches each declaration to its source line, axiom query and saved compiler report. "
            "Use the individual study checks for fresh Lean builds. The count measures named results in the sources. "
            "It does not measure the number of physical claims established.", "",
            "R267 includes [R266](#inside-r266record) for replay. R268 includes both R266 and "
            f"[R267](#inside-r267record). The [builder](build_index.py) compares all {len(ACCESS_COPIES)} copied sources "
            f"and their reports with the originals. The {repeated} repeated declaration occurrences cover {reused} distinct "
            "results already listed at their first appearance. The table credits each result there once.", "",
            relay_guides(files, src, ACCESS_STUDIES), "",
            "## Lean sources", "",
            f"**{len(files)} sources · {sum(counts.values()):,} theorems and lemmas**", ""])
    if lib["id"]=="relay237":
        names = {t["name"]:t for t in d["theorems"] if t["library"]=="relay237"}
        top.extend([
            f"[Read the collection](../{src}/README.md) · [Replay the checks](../{src}/CHECKS.md) · "
            "[Find a study](#guides-and-checks) · [Browse declarations](#lean-sources)", "",
            "## What the formal steps establish", "",
            f"**Decision time.** {loc(names['Record237.reference_gap'])} shows that knowing the sign gives a strictly higher success probability "
            "on the two curves between the limits of no information and perfect discrimination. "
            f"The [receiver argument](../{src}/Inside-R237/Deadline.md) explains how the two curves arise "
            "and which operations are needed to reach them.", "",
            f"**Memory.** {loc(names['Record243.excursion_count'])} counts the extra distinct values "
            "that shifts in both directions force in a finite set. "
            f"{loc(names['Record243.all_trips'])} extends a prescribed phase rule to every journey staying in range. "
            f"The [dimension formula](../{src}/Inside-R243/Journeys.md) also requires the visibility bound and "
            "a construction attaining it.", "",
            f"**Finite detector.** {loc(names['Record245.rank_leak'])} bounds an off-diagonal entry in a matrix "
            "of deficient rank. "
            f"{loc(names['Record245.ray_leak'])} applies it to a sum of d exponential modes. At some nonzero "
            "offset within d steps of the centre, the response reaches at least 1/d of its central magnitude. "
            f"The [geometric test](../{src}/Inside-R245/README.md) needs an accessible line with calibrated increments.", "",
            f"**Monitored returns.** {loc(names['Record250.capacity_bound'])} bounds the dimension of the hidden "
            "space from below given the matrix identities and the probability accounting. "
            f"{loc(names['Record250.return_floor'])} bounds the return probability given the spectral prefix inequalities. "
            f"The [spectral argument](../{src}/Inside-R250/Return.md) and "
            f"[attainment for one array](../{src}/Inside-R250/Sharp.md) require additional mathematics.", "",
            f"**Charge response.** {loc(names['Record251.balance_window'])} bounds a filtered sum when the complete "
            f"sum vanishes and omitted terms have known bounds. {loc(names['Record251.exact_speed'])} forces "
            "every line with positive weight to share the same scaled frequency when the moment expression vanishes. "
            f"The [three measurements](../{src}/Inside-R251/Static.md) concern the lines reached by a particular probe. "
            f"The [counterexample](../{src}/Inside-R251/Clocks.md) shows why the ground state and mean kick costs alone "
            "can miss different dynamics.", "",
            "The directory checks each source against its saved list of axiom dependencies. "
            "Use the study checks below to recompile the statements.", "",
            relay_guides(files, src, RESPONSE_STUDIES), "",
            "## Lean sources", "",
            f"**{len(files)} sources · {sum(f['theorems'] for f in files):,} theorems and lemmas**", ""])
    if lib["id"]=="relay192":
        names = {t["name"]:t for t in d["theorems"] if t["library"]=="relay192"}
        reused = sum(f["theorems"] for f in files if f["path"] in DETECTOR_COPIES.values())
        top.extend([
            f"[Read the collection](../{src}/README.md) · [Find a study](#guides-and-checks) · [Browse declarations](#lean-sources)", "",
            "## What the formal steps establish", "",
            f"**Geometry.** In [R192](../{src}/Inside-R192/Current.md), {loc(names['CurrentLaw.currentsSelectForm'])} "
            "gives a unique symmetric form under the current, midpoint and spanning assumptions. "
            f"In [R213](../{src}/Inside-R213/Alignment.md), {loc(names['Alignment213.two_way_iff'])} "
            "equates two inequalities with equality of the directional roots. The physical argument for "
            f"testing those inequalities is in the [wave study](../{src}/Inside-R213/README.md).", "",
            f"**Collisions.** {loc(names['Bridge.separation'])} converts a separation of approximable probes into a lower bound "
            f"on the readout distance. [R207](../{src}/Inside-R207/OneBit.md) explains which preparations and repeated "
            "measurements would supply the probes.", "",
            f"**Matter and clocks.** In [R226](../{src}/Inside-R226/Checks.md), {loc(names['Rulers226.quartic_rigidity'])} "
            "fixes polynomial coefficients given two identities at five or more distinct points. "
            f"The [metric comparison](../{src}/Inside-R226/Carrier.md) has separate physical assumptions.", "",
            f"**Finite records.** {loc(names['Record234.communication'])} characterizes continuous maps between metric spaces "
            "by the existence of robust finite approximations on every compact set. "
            f"{loc(names['Record235.finite_probes'])} gives a finite menu and a positive tolerance for each required precision "
            f"when continuous probes determine a continuous target on a compact set. The [clock reconstruction](../{src}/Inside-R235/Clocks.md) "
            "must justify the separation property in its own setting.", "",
            f"**Detector cost.** {loc(names['Record236.resource'])} takes a bound on the squared gap and a bound relating success "
            "to that gap as premises. At 75% success it gives a budget lower bound proportional to the square of the frequency "
            f"index when coupling and energy are fixed. Read [the cost argument](../{src}/Inside-R236/Cost.md) for those premises "
            f"and [the detector construction](../{src}/Inside-R236/Record.md) for the reduced model.", "",
            f"Counts credit each source once. The [index builder](build_index.py) compares the {len(DETECTOR_COPIES)} reused sources and their reports "
            f"with the earlier copies before omitting {reused} repeated declarations from these totals. "
            "The index checks saved dependency reports. Each study’s Checks link explains how to rerun Lean.", "",
            relay_guides(files, src, DETECTOR_STUDIES), "",
            "## Lean sources", "",
            f"**{len(files)} sources · {sum(f['theorems'] for f in files):,} theorems and lemmas**", ""])
    if lib["id"]=="relay141":
        names = {t["name"]:t for t in d["theorems"] if t["library"]=="relay141"}
        top.extend([relay_guides(files), "", "## From one preparation to one detector", "",
                    f"R156 uses {loc(names['Turn.certify'])} for the finite quadratic test and {loc(names['Words.leading'])} "
                    f"for the last layer of spatial words. The [paper](../{RELAY}/Inside-R156/README.md) explains how the preparation and energy moments give these inputs.", "",
                    f"R157 uses {loc(names['Port.portLaw'])} to relate vanishing alarm amplitudes at every power to identities on the reachable space. "
                    f"The [study](../{RELAY}/Inside-R157/README.md) supplies the detector construction, recursion and coverage arguments. "
                    f"{loc(names['Port.ratioGrowth'])} checks a separate [three-level motion test](../{RELAY}/Inside-R157/Motion.md) under equal positive increments of squared energy.", "",
                    "## What an observer can read locally", "",
                    f"In [R158](../{RELAY}/Inside-R158/README.md), two mass assignments can agree at rest and two moving settings. "
                    f"{loc(names['Ray.thirdReading'])} checks the contradiction at an interior setting given continuity and a curvature bound. "
                    "The paper derives those conditions for the inverse curves.", "",
                    f"In [R159](../{RELAY}/Inside-R159/README.md), {loc(names['Patch.recover'])} and {loc(names['Patch.optimal'])} check the two-block formula and its error cost. "
                    f"{loc(names['Patch.gaps'])} removes the separate energy origins. The [proof using widths](../{RELAY}/Inside-R159/Width.md) "
                    f"requires additional spectral and limit arguments. The [published scan](../{RELAY}/Inside-R159/Evidence.md) leaves even the direction of change of the ratios unresolved.", "",
                    "## How far one return detector can see", "",
                    f"[R160](../{RELAY}/Inside-R160/README.md) compares the return at two early times with a later average. "
                    f"{loc(names['ReturnBand.exact'])} checks the equality condition for the aligned variance. "
                    f"{loc(names['ReturnBand.untagged'])} checks the cancellation used in the [alternative preparation](../{RELAY}/Inside-R160/NoTag.md). "
                    "The full reconstruction and the optimal contrast argument are written proofs.", "",
                    f"[R161](../{RELAY}/Inside-R161/README.md) replaces equal sampling of states with a repeatable preparation from a seed. "
                    f"{loc(names['Reach.ordered'])} establishes invariance from local operator identities. "
                    f"{loc(names['Reach.allReached'])} uses minimality to identify the reachable space. "
                    f"The [three-interval version in three dimensions](../{RELAY}/Inside-R161/Short.md) needs derivatives through order six. "
                    f"{loc(names['Reach.threeCycles'])} and {loc(names['Reach.cost'])} check the [interpolation formula](../{RELAY}/Inside-R161/Echo.md) and its error factor. "
                    f"Inferring operator identities from return data and the [comparison of two moving copies](../{RELAY}/Inside-R161/Frame.md) remain written arguments.", "",
                    "## What changes when the order changes", "",
                    f"[R162](../{RELAY}/Inside-R162/README.md) compares two moving copies after a common preparation. "
                    f"{loc(names['Moves.commuteThrough'])} moves a reflected generator through a power of the first generator. "
                    f"{loc(names['Moves.ordered'])} proves invariance as each axis is added under the stated local identities. "
                    f"The paper derives the preparation bound and explains how the [fixed switches](../{RELAY}/Inside-R162/Fixed.md) supply the required inputs.", "",
                    f"In [R163](../{RELAY}/Inside-R163/README.md), {loc(names['FourPaths.law'])} proves that the mean of three squared overlaps is at least one ninth under the inverse and commutation hypotheses. "
                    f"{loc(names['FourPaths.decision'])} converts that bound into a limit on the mean probability of an antisymmetric outcome. "
                    f"{loc(names['Plane.addDouble'])} checks how the [double commutator](../{RELAY}/Inside-R163/Plane.md) adds across commuting systems. "
                    "The equal-spectrum example and the statistical design have separate arguments.", "",
                    f"In [R164](../{RELAY}/Inside-R164/README.md), {loc(names['Turn.measurement'])} relates the difference in return probabilities for opposite pulse orders to the real part of a trace. "
                    f"{loc(names['Turn.cancellation'])} shows that the orientation operator has zero trace if it anticommutes with an invertible operator. "
                    f"The dimension test, [exchange classification](../{RELAY}/Inside-R164/Exchange.md) and [recovery of interactions from two control profiles](../{RELAY}/Inside-R164/Profiles.md) are written proofs.", "",
                    f"[R165–R175](../{RELAY}/R165-R175.md) follow a record from preparation to a running clock. "
                    f"{loc(names['Interval.spacetime'])} uses two distinct return comparisons to recover an interval. "
                    f"{loc(names['Spectrum.shell'])} proves a quadratic invariant on a calibrated path. "
                    f"{loc(names['Transverse.rigid'])} fixes the form of a six by six symmetric matrix under the prescribed tests. "
                    f"The passage to a [material clock](../{RELAY}/Inside-R175/One.md) and the [analytic argument](../{RELAY}/Inside-R175/Freedom.md) are written derivations.", "",
                    "## What clocks can reconstruct", "",
                    f"[R176–R181 in order](../{RELAY}/R176-R181.md) · [Replay the final study](../{RELAY}/Inside-R181/Checks.md)", "",
                    f"In [R176](../{RELAY}/Inside-R176/Matched.md), {loc(names['ClockSlice.chord'])} eliminates a shared term from two matched equations. "
                    f"{loc(names['ClockSlice.finiteSign'])} reads the sign from the ordering of two squared expansion rates. "
                    f"The [choice of clock and preparation](../{RELAY}/Inside-R176/README.md) matters to this comparison.", "",
                    f"[R177](../{RELAY}/Inside-R177/README.md) constructs an extra classical field that can stay quiet. "
                    f"{loc(names['QuietSector.invisible'])} checks why a change in one direction leaves orthogonal tests unchanged. "
                    f"{loc(names['QuietSector.spanning'])} proves that two linear maps agreeing on a spanning set agree everywhere.", "",
                    f"[R178](../{RELAY}/Inside-R178/Blind.md) asks whether one speed can imitate several when the mode list is unknown. "
                    f"{loc(names['PulseLaw.threeSettings'])} checks the inequality and equality condition for three settings. "
                    f"The [finite pulse construction](../{RELAY}/Inside-R178/Short.md) supplies the link to the measurements.", "",
                    f"[R179](../{RELAY}/Inside-R179/Pairing.md) compares two ways of assigning couplings to frequencies. "
                    f"{loc(names['ReturnLaw.matchedProducts'])} verifies equal sums over the products. "
                    f"{loc(names['ReturnLaw.differentJointMoment'])} separates the assignments by weighting frequencies with squared couplings. "
                    f"The [dynamics of a resonant comparison](../{RELAY}/Inside-R179/Resonance.md) require a separate proof.", "",
                    f"In [R180](../{RELAY}/Inside-R180/Readout.md), {loc(names['LayerLaw.missedVariance'])} checks a finite variance identity. "
                    f"The [continuum limit](../{RELAY}/Inside-R180/Limit.md) and [reconstruction at one contact](../{RELAY}/Inside-R180/Contact.md) are written arguments. "
                    f"{loc(names['LayerLaw.fullDepth'])} recovers a list of joints and its terminal parameter under the coefficient rules. "
                    f"[The layer model](../{RELAY}/Inside-R180/Layer.md) explains why those rules apply and how the lengths are recovered.", "",
                    f"[R181](../{RELAY}/Inside-R181/Records.md) asks when short histories predict every longer history. "
                    f"{loc(names['ClockWeb.plateau'])} and {loc(names['ClockWeb.predicts'])} establish the linear span and prediction steps. "
                    f"{loc(names['ClockWeb.echoMargin'])} checks an error margin in the [three-clock comparison](../{RELAY}/Inside-R181/Echo.md). "
                    f"The [wave operator reconstruction](../{RELAY}/Inside-R181/Clocks.md) and the [tree and cyclic graph with identical readings](../{RELAY}/Inside-R181/Paths.md) are written proofs.", "",
                    "## Which clocks obey the same law?", "",
                    f"[R188–R191 in order](../{RELAY}/R188-R191.md) · [Reproduce R191](../{RELAY}/Inside-R191/Checks.md)", "",
                    f"{loc(names['LoadLaw.integerOrigin'])} derives integer level counts using two instances of the original exchange law. "
                    f"{loc(names['LoadLaw.originThreshold'])} proves the sharp small-defect implication for every cut. "
                    f"The [continuous clock argument](../{RELAY}/Inside-R191/Clock.md) and [randomized comparison](../{RELAY}/Inside-R191/Compare.md) are separate proofs on paper.", "",
                    f"{loc(names['ProbeClock.robustScore'])} checks a probe inequality. {loc(names['LoadClock.belowBudget'])} uses a specified cap. "
                    f"Read the [energy correction](../{RELAY}/Inside-R190/Work.md) with {loc(names['TwoViews.chargeHigh'])}. "
                    f"{loc(names['TwoViews.twoObservers'])} verifies the two-port polynomial step under the crossing conditions.", "",
                    "## When the clock belongs to the experiment", "",
                    f"[R182–R187 in order](../{RELAY}/R182-R187.md) · [Reproduce R187](../{RELAY}/Inside-R187/Checks.md)", "",
                    f"{loc(names['InnerTick.lateRank'])} checks the rank step for [a late reversal](../{RELAY}/Inside-R182/Late.md). "
                    f"{loc(names['RelativeTick.gridWeights'])} fixes the finite weights used in the [two-clock comparison](../{RELAY}/Inside-R183/Relative.md). "
                    f"{loc(names['InsideClock.arrival'])} verifies arrival in the [seven-position example](../{RELAY}/Inside-R184/Seven.md).", "",
                    f"{loc(names['ScaleClock.localPhase'])} checks local phase cancellation in [R185](../{RELAY}/Inside-R185/Return.md). "
                    f"{loc(names['DensityClock.noMeasureMatch23'])} rules out the proposed rate measure at reference strength four in [R186](../{RELAY}/Inside-R186/Sampling.md). "
                    f"{loc(names['CausalClock.pairPhase'])} and {loc(names['CausalClock.driftBound'])} check steps in [R187](../{RELAY}/Inside-R187/Three.md). "
                    "The field dynamics, limiting distributions, proposed laboratory procedures and physical interpretations require separate arguments.", "",
                    "## Lean sources", "",
                    f"**{len(files)} sources · {sum(f['theorems'] for f in files):,} theorems and lemmas**", ""])
    if lib["id"]=="idalab":
        names = {t["name"]:t for t in d["theorems"] if t["library"]=="idalab"}
        top.extend(["[Lab and protocol](../apps/ida-lab/README.md) · [Earlier IDA models](ida/README.md) · [Try the lab](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html)", "",
                    "## Choosing before the answers are known", "",
                    "In [Invitation](../apps/ida-lab/Invitation/README.md) the person first agrees that either an optional offer or quiet is acceptable. "
                    f"{loc(names['Invitation.attained'])} gives the worst gain of a fixed rule across all allowed completions of missing outcomes. "
                    f"{loc(names['Invitation.best'])} bounds the guarantee when one group is uncertain. "
                    "The [paper](../apps/ida-lab/Invitation/Choice.md) derives the allocation across groups. [Checks](../apps/ida-lab/Invitation/Checks.md) use invented values.", "",
                    f"In [Frozen](../apps/ida-lab/Frozen/README.md), {loc(names['Frozen.weighted'])} bounds one contribution when a response is missing. "
                    f"{loc(names['Frozen.onlyOne'])} relates failure of a lower bound to failure against a fixed population comparator. "
                    "The sampling argument assumes independent people and a rule chosen in advance.", "",
                    "## What silence reveals", "",
                    f"[Silence](../apps/ida-lab/Silence/README.md) considers one known deadline. "
                    f"{loc(names['Silence.quiet'])} checks the change in joint probability when no offer arrives. "
                    f"{loc(names['Silence.twoBuckets'])} rules out differential targeting in the specified two-category case. "
                    f"{loc(names['Silence.certificate'])} bounds gain under a constraint on offer rates. "
                    f"{loc(names['Silence.reversal'])} gives the threshold in an [invented example](../apps/ida-lab/Silence/silence.txt). "
                    "Whether people experience silence differently under two rules needs a comparison of the full procedures.", "",
                    "## Four tests of the measurement", "",
                    "| Study | Question | Lean result | Replay |", "| --- | --- | --- | --- |",
                    "| [Pairings](../apps/ida-lab/Pairings/README.md) | What can two separate outcome rates tell us about their overlap? | [Attainable bounds](#pairingschoice) | [Checks](../apps/ida-lab/Pairings/Checks.md) |",
                    "| [Wear](../apps/ida-lab/Wear/README.md) | Can a change of decision offset the cost of wearing a device? | [Gain bounds](#wearwear) | [Checks](../apps/ida-lab/Wear/Checks.md) |",
                    "| [Asking](../apps/ida-lab/Asking/README.md) | What if the question itself changes the chance of a return? | [Exact interval](#askingasking) | [Checks](../apps/ida-lab/Asking/Checks.md) |",
                    "| [Pause](../apps/ida-lab/Pause/README.md) | How does a possible mismatch between a report and quiet experience widen the interval? | [Sharp bounds](#pausequiet) | [Checks](../apps/ida-lab/Pause/Checks.md) |", "",
                    "Pause starts from a supplied interval for the share who would answer yes if asked and return in quiet. "
                    "The [group calculation](../apps/ida-lab/Pause/Strata.md) derives that input in writing. "
                    "The four Lean results check the effect of an assumed mismatch, including the unrestricted case and the threshold in an invented example.", "",
                    "## Earlier lab studies", "",
                    "[Which digit will return?](../apps/ida-lab/Coordination/README.md) · [Replay disclosure timing with synthetic events](../apps/ida-lab/TimingReplay/README.md)", "",
                    "[Which digits need to survive?](../apps/ida-lab/ReturnCode/README.md) · [Try the puzzle](https://thantiklermcirony.github.io/bounded-observer/ida-code.html)", "",
                    "[Two limits on the value of a sensor](../apps/ida-lab/Choice/Ceiling.md) · [Compare two rules](../apps/ida-lab/Choice/README.md)", "",
                    "[Timing at a matched offer rate](../apps/ida-lab/Match/README.md) · [Synthetic checks](../apps/ida-lab/Match/check.py) · [Exact interval checks](../apps/ida-lab/Match/exact.py)", "",
                    "The seven Timing results cover the score, the comparison at a fixed offer rate, the sharp gain bound and the weight of unresolved outcomes. The Python checks separately test random assignments and interval calculations on finite examples.", "",
                    "## Lean sources", "",
                    f"**{len(files)} sources · {sum(f['theorems'] for f in files):,} theorems and lemmas**", "",
                    "These proofs have a separate mathlib environment. Rebuilding this index checks the saved dependency reports against the source print lists. The older models have their own replay.", ""])
    if lib["id"]=="holding":
        top.extend([f"[Reading order](../{HOLDING}/README.md) · [Reproduction](../{HOLDING}/CHECKS.md) · [Previous studies](observation.md)", "",
                    f"**{len(files)} sources · {sum(f['theorems'] for f in files):,} theorems and lemmas**", ""])
    if lib["id"]=="signal":
        top.extend([f"[Reading order](../docs/signal/README.md) · [Reproduction](../{SIGNAL}/CHECKS.md) · "
                    f"[Source note](../{SIGNAL}/EDITORIAL.md) · [Previous studies](holding.md)", "",
                    f"**{len(files)} new sources · {sum(f['theorems'] for f in files):,} new theorems and lemmas**", "",
                    "The index matches each declaration to the saved compiler report. Rebuilding it does not recompile Lean. "
                    "The combined edition distinguishes R133 Echo.quadraticDifference133 from R125 Echo.quadratic.", "",
                    "Three studies include copies of IDA proofs. The index compares both the sources and the reports, "
                    "then keeps the existing entries for [R132 Reach](idalab.md#coveragereach), "
                    "[R134 Choice](idalab.md#choicechoice) and [R136 Timing](idalab.md#matchtiming).", ""])
    if lib["id"]=="observation":
        top.extend([f"[Reading order](../{OBSERVATION}/README.md) · [Reproduction](../{OBSERVATION}/CHECKS.md) · [Previous studies](return.md)", "",
                    "Next-observation follows R110. Copies of earlier studies in a kit’s Source folder share the entries for the originals.", ""])
    if lib["id"]=="return":
        top.extend([f"[Reading order]({return_guide()}) · {return_checks()} · [Previous studies](measure.md)", "",
                    f"**{len(files)} new sources · {sum(f['theorems'] for f in files):,} new theorems and lemmas**", "",
                    "The counts include the follow-up to R78. The index counts the repeated sources in R79 and R95 once. "
                    "The copies of [InsideKernel](one-law.md) used in R96 and R100 retain their original entries.", "",
                    "The index checks the saved compiler reports against the source print lists, including reports for the repeated studies. "
                    "It also checks reports for five R87 definitions and one theorem imported by R96. Those six reports are outside the new theorem count. "
                    "Rebuilding this directory does not recompile the proofs. Open a study’s checks for the replay steps.", ""])
        names = {t["name"]:t for t in d["theorems"]}
        if "BO101.Link.choice_to_record" in names:
            linked = names["BO101.Link.choice_to_record"]
            top.extend(["## What R101 formalises", "",
                        f"{loc(linked)} combines the Port, Choice and Engine results with {loc(names['BO100.Delay.before'])}. "
                        "Under its stated recurrence, two vanishing minors and a completion bound, it forces all terms after the first to vanish "
                        "and gives a score margin of at least 9073/12500000 in the model.", "",
                        "The propagation argument and the circuit data analysis have separate evidence. "
                        f"See the [R101 study](../{RETURNS}/R101/README.md) for their assumptions and checks.", ""])
        top.extend(return_table(files))
    if lib["id"]=="renewal":
        top.extend(["[14 studies and reproduction](../papers/renewal-2026-12-23/README.md) · [Scope of the meter result](../papers/renewal-2026-12-23/Inside-Meter/Checks.md) · [Interactive comparisons](https://thantiklermcirony.github.io/bounded-observer/records.html#renewal)",""])
    if lib["id"]=="internalclock":
        top.extend(["[Paper](../papers/memory-2026-12-23/Inside-Absorption/Internal-record.pdf) · [Proof guide](../papers/memory-2026-12-23/Inside-Absorption/Checks.md) · [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Absorption/index.html)",""])
    if lib["id"]=="contact":
        top.extend(["[Study](../papers/memory-2026-12-23/Inside-Delay/README.md) · [Proof guide](../papers/memory-2026-12-23/Inside-Delay/Checks.md) · [Finite group](../papers/memory-2026-12-23/Inside-Delay/Room.md) · [Trial](../papers/memory-2026-12-23/Inside-Delay/Trial.md)",""])
    if lib["id"]=="store":
        top.extend(["[Study](../papers/memory-2026-12-23/Inside-Store/README.md) · [Local checks](../papers/memory-2026-12-23/Inside-Store/Checks.md) · [Reading order](../papers/memory-2026-12-23/README.md)",""])
    if lib["id"]=="window":
        top.extend(["[Paper](../papers/window-2026-12-22/Which-law.pdf) · [Proof guide](../papers/window-2026-12-22/Checks.md) · [Combined theorem](../papers/window-2026-12-22/WindowLaw.lean#L75) · [Proposed experiment](../papers/window-2026-12-22/Trial.md)",""])
    if lib["id"]=="witness":
        top.extend(["[Paper](../papers/witness-2026-12-22/README.md) · [Replay](../papers/witness-2026-12-22/Checks.md) · [Combined theorem](../papers/witness-2026-12-22/WitnessLaw.lean#L56)",""])
    if lib["id"]=="reader":
        top.extend(["[Ordered studies](../papers/records-2026-12-22/ORDER.md) · [Reproduction](../papers/records-2026-12-22/CHECKS.md)",""])
    if lib["id"]=="control":
        top.extend(["[Two-site control](../papers/clock-control-2026-12-20/README.md) · [Scalar calculation](../papers/clock-control-2026-12-20/result.txt) · [Three-tick test](../papers/clock-control-2026-12-20/BALANCE.md) · [Path calculation](../papers/clock-control-2026-12-20/ticks.txt) · [Moving boundaries](../papers/clock-control-2026-12-20/FRONTS.md) · [Grouped streams](../papers/clock-control-2026-12-20/RESOLUTION.md) · [Quantum memory](../papers/clock-control-2026-12-20/MEMORY.md) · [Face tests](../papers/clock-control-2026-12-20/FACES.md) · [Neighbouring rooms](../papers/clock-control-2026-12-20/ROOMS.md) · [Waves](../papers/clock-control-2026-12-20/WAVES.md) · [Staggered order proof](../papers/clock-control-2026-12-20/ORDER.md) · [Sky comparison](../papers/clock-control-2026-12-20/DISPERSION.md) · [Reader](../papers/clock-control-2026-12-20/Reader.md) · [Three orders](../papers/clock-control-2026-12-20/Strip.md) · [Directions](../papers/clock-control-2026-12-20/ORIENTATION.md) · [Pulse](../papers/clock-control-2026-12-20/Pulse.md) · [Circuit](../papers/clock-control-2026-12-20/FreeCircuit.md) · [Four readings](../papers/clock-control-2026-12-20/Meter.md) · [Closed routes](../papers/clock-control-2026-12-20/Relay.md) · [Filtered rays](../papers/clock-control-2026-12-20/Ray.md) · [Moving array](../papers/clock-control-2026-12-20/Array.md) · [Quiet detectors](../papers/clock-control-2026-12-20/Quiet.md) · [Passive models](../papers/clock-control-2026-12-20/Passive.md) · [Ten readings](../papers/clock-control-2026-12-20/Witness.md) · [Quiet subspace](../papers/clock-control-2026-12-20/QuietSpace.md) · [Time filters](../papers/clock-control-2026-12-20/Curl.md) · [Two meters](../papers/clock-control-2026-12-20/Pair.md) · [Bounded probes](../papers/clock-control-2026-12-20/Soft.md) · [Clock](../papers/clock-control-2026-12-20/EchoClock.md) · [Pulse duration](../papers/clock-control-2026-12-20/Window.md) · [Silicon data](../papers/clock-control-2026-12-20/Observed.md) · [Record limit](../papers/clock-control-2026-12-20/ParityRead.md) · [Recoil](../papers/clock-control-2026-12-20/Recoil.md) · [Orientation](../papers/clock-control-2026-12-20/Polarize.md) · [Light](../papers/clock-control-2026-12-20/LightTest.md) · [Swept pulse](../papers/clock-control-2026-12-20/Sweep.md) · [Clock return](../papers/clock-control-2026-12-20/ReturnTest.md) · [Counting rule](../papers/clock-control-2026-12-20/LiveTest.md) · [Shared clock](../papers/clock-control-2026-12-20/SharedClock.md) · [Local signal](../papers/clock-control-2026-12-20/LocalSignal.md) · [Two delays](../papers/clock-control-2026-12-20/ClockInterval.md) · [Pressure and motion](../papers/clock-control-2026-12-20/MetricBody.md) · [Sealed receiver](../papers/clock-control-2026-12-20/Sealed.md) · [Readout](../papers/clock-control-2026-12-20/Reference.md) · [Conserved paths](../papers/clock-control-2026-12-20/Diamond.md) · [Exchange](../papers/clock-control-2026-12-20/MoversAgree.md) · [Four directions](../papers/clock-control-2026-12-20/FourWays.md) · [Lawful openings](../papers/clock-control-2026-12-20/LawPaths.md) · [Recoil](../papers/clock-control-2026-12-20/Reversal.md) · [Hidden mass](../papers/clock-control-2026-12-20/HiddenMass.md) · [Joint law](../papers/clock-control-2026-12-20/JointLaw.md) · [Source controls](../papers/clock-control-2026-12-20/MatterInput.md)",""])
        top.extend(["Filter proof searches by **Clock and boundary tests** to isolate this `Balance` module. The [spherical mass model](../papers/records-2026-12-20/03-clocks/source/Balance.lean) uses the same namespace for six different results.",""])
    if lib["id"]=="boundary":
        top.extend(["[All 18 papers](../papers/inside-2026-12-20/README.md) · [Supplement index](../papers/inside-2026-12-20/PROOFS.md) · [Scope and compilation](../papers/inside-2026-12-20/18-boundary/README.md)",""])
    if lib["id"]=="from-inside":
        top.extend(["[The forest](../papers/from-inside-2026-12-17/THE_FOREST.md) · [Open questions](../papers/from-inside-2026-12-17/WHAT_IS_LEFT.md)",""])
    if lib["id"] in STANDALONE:
        top.extend([f"[Model, assumptions and replay instructions]({lib['id']}/README.md)",""])
    top += ["| Module | Purpose | Named results |","| --- | --- | ---: |"]
    body = []
    for f in files:
        path,module = f["path"],f["module"]
        top.append(f"| [{module}](#{anchor(module)}) | {esc(f['title'])} | {f['theorems']} |")
        links = f"[Open `{path}`](../{path}) · {f['lines']:,} lines"
        if lib["id"]=="relay601":
            note = Path(path).with_suffix(".md")
            if (ROOT/note).is_file():
                links += f" · [Argument](../{note.as_posix()})"
        if lib["id"]=="signal":
            code = module.split(".")[0].removeprefix("Inside-")
            links += f" · [{code} guide](../docs/signal/{code}.md)"
        if lib["id"] == "measure" or lib["id"] in REPORT_LIBRARIES:
            chapter = Path(path).parent/"README.md"
            if not (ROOT/chapter).is_file():
                chapter = Path(src)/module.split(".")[0]/"README.md"
            if lib["id"]=="relay334":
                if chapter.parent.name=="Shared-records-R335":
                    chapter = chapter.with_name("Shared.md")
                if chapter.parent.name.startswith("Draft-"):
                    chapter = Path("docs/relay334")/chapter.parent.name/"README.md"
                need((ROOT/chapter).is_file(), "Missing source guide "+str(chapter))
            links += f" · [Study](../{chapter.as_posix()}) · [Compiler report](../{measure_log(path)})"
            if path in CAPACITY_HELPERS:
                line = list(CAPACITY_HELPERS).index(path)+1
                links += f" · [{CAPACITY_HELPERS[path]} report](../{CAPACITY_REPORT}#L{line})"
        body += ["","## "+module,"",links,""]
        if not items[path]:
            body.append("This source has no named theorem or lemma declarations.")
            continue
        heading = ("Statement preview" if lib["id"]=="relay601" else
                   "Guide" if lib["id"] in STANDALONE or lib["id"] in {"relay572","relay574"} else "Source comment excerpt")
        body += ["| Declaration | "+heading+" | Ledger |",
                 "| --- | --- | --- |"]
        for t in items[path]:
            cited = " · ".join(f"[{cid}](claims.md#{cid})" for cid in t["claims"])
            kind = "Private " if t["private"] else ""
            summary = esc(t["summary"]) or "—"
            if lib["id"]=="relay601":
                summary = "`"+t["summary"].replace("|", r"\|")+"`"
            body.append(f"| {kind}{loc(t)} | {summary} | {cited or '—'} |")
    return "\n".join(top+body+[""])


def crosswalk(d):
    lookup = {t["name"]:t for t in d["theorems"]}
    covered = d["claims"]
    whole = sum(c["proof"]=="machine" for c in covered)
    lines = ["# Claims and the declarations they cite","",
             "[Proof directory](README.md) · [Complete claims ledger](../docs/claims.md) · [Authoritative data](../registry/claims.json)","",
             f"Among the {len(covered)} claims with Lean references, {whole} have full formal coverage and "
             f"{len(covered)-whole} have partial coverage according to the ledger. "
             "The partial rows retain the stated limit. The ledger gives the complete claim and its loss condition.",""]
    for c in covered:
        full = c["proof"]=="machine"
        lines.extend(["## "+c["id"],"",f"**{esc(c['title'])}** · [{c['mark']}] · "+("Full" if full else "Partial"),""])
        if c.get("gap"):
            lines.extend([esc(c["gap"]),""])
        lines.extend("- "+loc(lookup[name]) for name in c["lean"])
        lines.append("")
    return "\n".join(lines)


def verify_standalone(d, libraries):
    """Replay each independent file with extra axiom reports in memory."""
    exe = os.environ.get("LEAN_BIN","lean")
    env = {**os.environ,"ELAN_TOOLCHAIN":PIN}
    def run(args,src=None):
        out = subprocess.run([exe]+args,cwd=ROOT,env=env,input=src,encoding="utf-8",
                             stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=300)
        need(out.returncode==0,out.stdout)
        return out.stdout
    version = run(["--version"])
    need("version "+PIN.split(":v")[1]+"," in version,"Unexpected Lean version: "+version)
    print(version.strip())
    for library in libraries:
        for path in STANDALONE[library]:
            expected = {r["name"]:r["private"] for r in d["theorems"] if r["path"]==path}
            src = (ROOT/path).read_text(encoding="utf-8")+"\n"
            src += "".join("#print axioms "+name+"\n" for name in sorted(expected))
            log = run(["-DwarningAsError=true","--stdin"],src)
            check_axioms(path, expected, log)


def check_axioms(path, expected, log):
    """Match private Lean names from stdin back to the same file's source names."""
    found = set()
    for name,listed in re.findall(r"'([^'\s]+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)",log):
        private = re.fullmatch(r"_private\._stdin\.\d+\.(.+)", name)
        if private:
            name = private[1]
        need(expected.get(name) == bool(private), f"{path} unexpected axiom report or visibility for {name}")
        unknown = {a.strip() for a in listed.split(",") if a.strip()} - {"propext","Classical.choice","Quot.sound"}
        need(not unknown,f"Unexpected axioms for {name}: {sorted(unknown)}")
        found.add(name)
    need(bool(expected) and found==set(expected),f"{path} axiom report mismatch: {sorted(found ^ set(expected))}")
    print(f"Verified {path} ({len(found)} declarations, {sum(expected.values())} private) with standard axioms.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true",help="Compare with disk and write nothing.")
    parser.add_argument("--find",metavar="TEXT",help="Search source names, topics and claim IDs without writing.")
    parser.add_argument("--verify-echo",action="store_true",help="Run the pinned Lean toolchain on the echo model.")
    parser.add_argument("--verify-ida",action="store_true",help="Run the pinned Lean toolchain on the three standalone IDA models.")
    args = parser.parse_args()
    verify = [key for key in STANDALONE if getattr(args,"verify_"+key)]
    if args.find is not None and (args.check or verify):
        parser.error("Run --find separately from validation.")
    d = build()
    if args.find is not None:
        key = args.find.casefold()
        files_by_path = {f["path"]:f for f in d["files"]}
        labels = {c["id"]:c["title"] for c in d["claims"]}
        hits = 0
        for r in d["theorems"]:
            text = " ".join([r["name"],r["path"],r["summary"],files_by_path[r["path"]]["title"],
                             *r["claims"],*(labels[c] for c in r["claims"])])
            if key in text.casefold():
                print(f"{r['name']}  {r['path']}#L{r['line']}  {' '.join(r['claims'])}")
                hits += 1
        print(f"{hits} matches")
        return 0
    out = {"index.json":json.dumps(d,ensure_ascii=False,indent=2)+"\n",
           "README.md":landing(d),"claims.md":crosswalk(d)}
    out.update({nav(l):page(d,l) for l in LIBRARIES})
    stale = []
    for filename,text in out.items():
        path = HERE/filename
        if path.is_file() and path.read_text(encoding="utf-8")==text:
            continue
        if args.check or verify:
            stale.append(filename)
        else:
            path.write_text(text,encoding="utf-8",newline="\n")
    need(not stale,"Stale directory: "+", ".join(stale)+". Run python proofs/build_index.py")
    print(f"{len(d['files'])} Lean files, {len(d['theorems'])} named declarations, {len(d['claims'])} linked claims.")
    if verify:
        verify_standalone(d,verify)
    return 0


if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,OSError,subprocess.TimeoutExpired) as exc:
        sys.exit(str(exc))
