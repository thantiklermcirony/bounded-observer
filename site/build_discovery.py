"""Make the site easy to find and easy to read for search engines, link previews, language models and reference managers.

    python site/build_discovery.py            writes what is out of date, and says what is wrong
    python site/build_discovery.py --check    writes nothing, and fails if something is out of date or wrong

It writes
  - the tags in the head of every page in site/ that is written by hand, between the two markers (see discovery.py),
  - site/sitemap.xml, site/robots.txt, site/llms.txt and site/llms-full.txt,
and it looks
  - whether every address of this repository and this site that stands in llms.txt, in the documents of llms-full.txt, in
    the heads of the pages and in the records for citation leads to something that is here, spelled in just that way,
  - whether CITATION.cff, codemeta.json and .zenodo.json can be read and agree.

It leaves alone, and only lists:
  - project.html, papers.html, labs.html and evidence.html. Their builders put the same tags in, so run those first,
  - site/read/, written by build_reading.py with tags of its own,
  - site/philosophy/, a dated edition whose bytes are hashed.
Standard library only. No clock: the same sources give the same files on any day.
"""
import functools
import json
import posixpath
import re
import sys
from urllib.parse import quote, unquote

sys.dont_write_bytecode = True  # no __pycache__ in the folder that goes online
import discovery as d
import observation as obs
import holding as new
import signals140 as signal
import relay192 as waves
import relay237 as records237
import relay252 as records252
import relay309 as records309
import relay327 as records327
import relay334 as records334
import relay363 as records363
from formulas import with_dollars

BUILT_BY = {p+".html":"build_programme.py" for p in ("index","project","labs","papers","history","claims","proofs","perspective","observer","echo","records")}
BUILT_BY["records500.html"]="build_records500.py"
BUILT_BY["records545.html"]="build_records545.py"
BUILT_BY["records570.html"]="build_records570.py"
BUILT_BY["records553.html"]="build_records553.py"
BUILT_BY["evidence.html"]="build_evidence.py"
BUILT_BY["ida-silence.html"]="build_observation.py"
MARKS571 = "papers/marks-2027-01-02/"
DRAFT571 = MARKS571 + "Draft-R571/"
# Read current limits before the original release. Keep model context concise.
WHOLE = [
    ("Current orientation", "README.md"),
    ("R575–R601 · A reader inside the physical system", d.READER + "README.md"),
    ("R575–R601 · Formal scope and replay", "proofs/relay601.md"),
    ("R601 · Finite wave numbers, harmonics and an independent calculation", d.SIGNS_DRAFT + "Parity.md"),
    ("R601 · Nonlinear launch constraints", d.SIGNS_DRAFT + "Launch.md"),
    ("R601 · Comparing waves under unknown gain", d.SIGNS_DRAFT + "Decision.md"),
    ("R600 · Conditional recovery of a quantum record", d.ROOM_DRAFT + "Room.md"),
    ("R600 · What a long wave writes", d.ROOM_DRAFT + "Transverse.md"),
    ("R600 · Separating gas histories", d.ROOM_DRAFT + "Ratio.md"),
    ("R595 · A material reader that gravitates", d.READER + "Draft-R595/Material.md"),
    *((f"R{n} · Study guide", d.READER + f"Draft-R{n}/README.md") for n in range(601,574,-1)),
    ("R573–R574 · Guide and limits", d.RETURNS + "README.md"),
    ("R573–R574 · In plain language", d.RETURNS + "Where-we-stand-R574.md"),
    ("R574 · Technical guide", d.RETURNS_DRAFT + "README.md"),
    ("R574 · Five ticks at a quantum detector", d.RETURNS_DRAFT + "Monitor.md"),
    ("R574 · Classical memory for long records", d.RETURNS_DRAFT + "Memory.md"),
    ("R574 · Shortest record and exact distance at weak coherence", d.RETURNS_DRAFT + "Sharp.md"),
    ("R574 · Proposed hardware test and scoring plan", d.RETURNS_DRAFT + "Run.md"),
    ("R574 · What one return point can identify", d.RETURNS_DRAFT + "Returns.md"),
    ("R574 · Finite observation budgets", d.RETURNS_DRAFT + "Stopping.md"),
    ("R574 · Occupation times and the pinned field", d.RETURNS_DRAFT + "LocalTime.md"),
    ("R574 · Geometric tests of a reversible walk", d.RETURNS_DRAFT + "Shape.md"),
    ("R574 · Held-out angular response in two simulations", d.RETURNS_DRAFT + "Mesh.md"),
    ("R574 · Quantum comparison under random time direction", d.RETURNS_DRAFT + "Quantum.md"),
    ("R573 · In plain language", d.RETURNS + "Where-we-stand-R573.md"),
    ("R573 · Four bits and a ruler", d.ODDS_DRAFT + "README.md"),
    ("R573 · Comparing two sizes without knowing their order", d.ODDS_DRAFT + "Four.md"),
    ("R573 · A test with bounded sources", d.ODDS_DRAFT + "Gate.md"),
    ("R573 · Recovering a period metric", d.ODDS_DRAFT + "Metric.md"),
    ("R573 · Uncertainty in the recovered metric", d.ODDS_DRAFT + "Stability.md"),
    ("R573 · Recovering missing translation labels", d.ODDS_DRAFT + "Topology.md"),
    ("R573–R574 · Lean coverage", "proofs/relay574.md"),
    ("R572 · One scale per vertex · Guide and limits", d.SCALES + "README.md"),
    ("R572 · In plain language", d.SCALES + "Where-we-stand-R572.md"),
    ("R572 · Technical guide", d.SCALES_DRAFT + "README.md"),
    ("R572 · The proposed count for flat periodic meshes", d.SCALES_DRAFT + "Global.md"),
    ("R572 · Relative scales and graph energy", d.SCALES_DRAFT + "Conformal.md"),
    ("R572 · The four-dimensional kernel and changes of neighbours", d.SCALES_DRAFT + "Four.md"),
    ("R572 · The three-dimensional argument", d.SCALES_DRAFT + "Three.md"),
    ("R572 · Exact reference calculations", d.SCALES_DRAFT + "Grid.md"),
    ("R572 · A conditional prediction for scale differences", d.SCALES_DRAFT + "Contour.md"),
    ("R572 · Lean coverage", "proofs/relay572.md"),
    ("R571 · The Missing Record · Guide and limits", MARKS571 + "README.md"),
    ("R571 · Orientation and a fixed site count", DRAFT571 + "Local.md"),
    ("R571 · Retaining the route", DRAFT571 + "Handed.md"),
    ("R571 · Recovering a phase from paired readings", DRAFT571 + "Dressing.md"),
    ("R554–R570 · Can a world supply its own measuring apparatus?", d.CAPACITY + "R554-R570.md"),
    ("R570 · Counting readable orientations and initialized memory", d.CAPACITY + "Draft-R570/Scale.md"),
    ("R570 · An internal clock and a counterexample", d.CAPACITY + "Draft-R570/Clock.md"),
    ("R554–R570 · Lean proof guide", "proofs/relay554.md"),
    ("R554–R570 · Checks", d.CAPACITY + "CHECKS.md"),
    ("Prior reconstruction work", "docs/reconstruction-prior-work.md"),
    ("Software contributions on 2 January", "branches/computing/2027-01-02.md"),
    ("R553 · The label rule and trace representation", d.FLAGS + "Draft-R553/Flags.md"),
    ("R553 · Joining lists", d.FLAGS + "Draft-R553/Joint.md"),
    ("R553 · The square-root threshold", d.FLAGS + "Draft-R553/Rate.md"),
    ("R552 · From ordinary counts to subtraction", d.FLAGS + "Draft-R552/Unsigned.md"),
    ("R546–R553 · What survives when a label is erased?", d.FLAGS + "R546-R553.md"),
    ("R546–R553 · Lean proof guide", "proofs/relay546.md"),
    ("R546–R553 · Reproduction and limits", d.FLAGS + "CHECKS.md"),
    ("Upstream software contributions and evidence", "branches/computing/Contributions.md"),
    ("R545 · When the future is fixed", d.PATHS + "Draft-R545/Paths.md"),
    ("R545 · The next comparison", d.PATHS + "Draft-R545/Interval.md"),
    ("R545 · Prospective validation", d.PATHS + "Draft-R545/Validation.md"),
    ("R545 · Finite memory", d.PATHS + "Draft-R545/Timer.md"),
    ("R544 · Finding physical parts", d.PATHS + "Draft-R544/README.md"),
    ("R533 · Retrospective tests", d.PATHS + "Draft-R533/README.md"),
    ("R501–R545 · Reproduction and limits", d.PATHS + "CHECKS.md"),
    ("R500 · Feedback after the guess", d.FEEDBACK + "Draft-R500/Feedback.md"),
    ("R500 · Verification scope", d.FEEDBACK + "Draft-R500/Kernels.md"),
    ("R495 · One bit after the guess", d.FEEDBACK + "Draft-R495/Labels.md"),
    ("R495 · Accuracy certificate", d.FEEDBACK + "Draft-R495/Certificate.md"),
    ("R494 · Hidden answers", d.FEEDBACK + "Draft-R494/Turns.md"),
    ("R496 · Uniform return bound", d.FEEDBACK + "Draft-R496/Uniform.md"),
    ("R496 · The finite observation window", d.FEEDBACK + "Draft-R496/Tolerance.md"),
    ("R486 · From paths to projections", d.FEEDBACK + "Draft-R486/Paths.md"),
    ("R451 · One detector leaves a record for another", "papers/relay-2026-12-30b/Draft-R451/Relay.md"),
    ("Finite rescue windows · Article accepted, prediction awaiting tests", "docs/finite-rescue-windows.md"),
    ('What would a theory of everything have to show?', 'docs/programme-overview.md'),
    ('Computing · Which parts of the past still matter?', 'branches/computing/README.md'),
    *records363.documents(),
    *records334.documents(),
    *records327.documents(),
    *records309.documents(),
    *records252.documents(),
    *records237.documents(),
    ("R236 · Normalization correction", waves.ROOT + "CORRECTIONS.md"),
    *waves.documents(),
    ("R188–R191 · Which clocks obey the same law?", "papers/relay-2026-12-25/R188-R191.md"),
    ("R191 · When can an observer restart a clock?", "papers/relay-2026-12-25/Inside-R191/README.md"),
    ("R191 · What separate scans can miss when two controls meet", "papers/relay-2026-12-25/Inside-R191/Calibration.md"),
    ("R191 · Reproducing R191", "papers/relay-2026-12-25/Inside-R191/Checks.md"),
    ("R191 · From an admissible origin to motion and a spectral instrument", "papers/relay-2026-12-25/Inside-R191/Clock.md"),
    ("R191 · One comparison can cover a whole clock window", "papers/relay-2026-12-25/Inside-R191/Compare.md"),
    ("R191 · Can a clock calibrate its own dial?", "papers/relay-2026-12-25/Inside-R191/Dial.md"),
    ("R191 · A three-reading test for the sign of a kinetic term", "papers/relay-2026-12-25/Inside-R191/Field.md"),
    ("R191 · When can an observer restart a clock?", "papers/relay-2026-12-25/Inside-R191/Main.md"),
    ("R190 · What can two observers learn from the same clock?", "papers/relay-2026-12-25/Inside-R190/README.md"),
    ("R190 · Reproducing R190", "papers/relay-2026-12-25/Inside-R190/Checks.md"),
    ("R190 · Four readings from an actual microwave resonator", "papers/relay-2026-12-25/Inside-R190/Data.md"),
    ("R190 · How closely a positive clock can copy the density experiment", "papers/relay-2026-12-25/Inside-R190/Density.md"),
    ("R190 · Recovering the two energies and predicting an unseen ordering", "papers/relay-2026-12-25/Inside-R190/Example.md"),
    ("R190 · Four returns can locate energy between the readings", "papers/relay-2026-12-25/Inside-R190/Four.md"),
    ("R190 · From return curves to the geometry of the inputs", "papers/relay-2026-12-25/Inside-R190/Geometry.md"),
    ("R190 · Why a longer programme of finite tests may still fail", "papers/relay-2026-12-25/Inside-R190/Limit.md"),
    ("R190 · When an energy offset gravitates", "papers/relay-2026-12-25/Inside-R190/Source.md"),
    ("R190 · What two observers can calibrate without knowing their detectors", "papers/relay-2026-12-25/Inside-R190/Two.md"),
    ("R190 · A strong clock reading must pay a second detector", "papers/relay-2026-12-25/Inside-R190/Work.md"),
    ("R189 · The energy cost of copying a clock", "papers/relay-2026-12-25/Inside-R189/README.md"),
    ("R189 · What is the least positive energy that can imitate the record?", "papers/relay-2026-12-25/Inside-R189/Budget.md"),
    ("R189 · Reproducing R189", "papers/relay-2026-12-25/Inside-R189/Checks.md"),
    ("R189 · When the density clock can run both ways", "papers/relay-2026-12-25/Inside-R189/Constraint.md"),
    ("R189 · The exact cost of hiding a record", "papers/relay-2026-12-25/Inside-R189/Curve.md"),
    ("R189 · What survives on the density half-line?", "papers/relay-2026-12-25/Inside-R189/Density.md"),
    ("R189 · Two closed energy transfers can communicate through curvature", "papers/relay-2026-12-25/Inside-R189/Local.md"),
    ("R189 · A positive clock can give exactly the same waves", "papers/relay-2026-12-25/Inside-R189/Positive.md"),
    ("R189 · A stationary detector for the internal bit", "papers/relay-2026-12-25/Inside-R189/Readout.md"),
    ("R189 · A finite test with one bare input and no choice of spectral branch", "papers/relay-2026-12-25/Inside-R189/Scan.md"),
    ("R189 · One internal bit can expose the difference", "papers/relay-2026-12-25/Inside-R189/Selector.md"),
    ("R189 · Which clock can see a nonlinear law?", "papers/relay-2026-12-25/Inside-R189/Static.md"),
    ("R189 · Matching three energies can cost interference", "papers/relay-2026-12-25/Inside-R189/Three.md"),
    ("R188 · What do two untouched probes remember?", "papers/relay-2026-12-25/Inside-R188/README.md"),
    ("R188 · Can the apparatus run itself?", "papers/relay-2026-12-25/Inside-R188/Autonomy.md"),
    ("R188 · Two local readings without the clock phase", "papers/relay-2026-12-25/Inside-R188/Blind.md"),
    ("R188 · A local wave network can reproduce the clock phase", "papers/relay-2026-12-25/Inside-R188/Carrier.md"),
    ("R188 · Reproducing R188", "papers/relay-2026-12-25/Inside-R188/Checks.md"),
    ("R188 · Change the load while holding the wave number fixed", "papers/relay-2026-12-25/Inside-R188/Contrast.md"),
    ("R188 · When the energy of the program gravitates", "papers/relay-2026-12-25/Inside-R188/Gravity.md"),
    ("R188 · How much interaction buys a clean clock signal?", "papers/relay-2026-12-25/Inside-R188/Rigidity.md"),
    ("R188 · Reading a clock phase from reflected power", "papers/relay-2026-12-25/Inside-R188/Spectrum.md"),
    ("R188 · Give the clock two probes it cannot drive", "papers/relay-2026-12-25/Inside-R188/Witness.md"),
    ("R182–R187 · When the clock belongs to the experiment", "papers/relay-2026-12-25/R182-R187.md"),
    ("R187 · When can a shared clock be read?", "papers/relay-2026-12-25/Inside-R187/README.md"),
    ("R187 · What changes the two signs?", "papers/relay-2026-12-25/Inside-R187/Budget.md"),
    ("R187 · A score that requires two paths", "papers/relay-2026-12-25/Inside-R187/Cone.md"),
    ("R187 · One circuit leaves a phase and no record in the field", "papers/relay-2026-12-25/Inside-R187/Field.md"),
    ("R187 · Can one observer receive the record?", "papers/relay-2026-12-25/Inside-R187/Horizon.md"),
    ("R187 · How much must travel for the phase to be real?", "papers/relay-2026-12-25/Inside-R187/Network.md"),
    ("R187 · Can four nearby records distinguish one scale from many?", "papers/relay-2026-12-25/Inside-R187/Patches.md"),
    ("R187 · Earlier model and exact scope of the comparisons", "papers/relay-2026-12-25/Inside-R187/Prior.md"),
    ("R187 · A three-register test of the energy law", "papers/relay-2026-12-25/Inside-R187/Three.md"),
    ("R186 · How much of a record can an observer lose?", "papers/relay-2026-12-25/Inside-R186/README.md"),
    ("R186 · How much of the world shares the clock?", "papers/relay-2026-12-25/Inside-R186/Cells.md"),
    ("R186 · Keeping a joint phase when the local references drift", "papers/relay-2026-12-25/Inside-R186/Echo.md"),
    ("R186 · A finite test with a clock, controls and pointers", "papers/relay-2026-12-25/Inside-R186/Errors.md"),
    ("R186 · What could a count tell us about the law of time?", "papers/relay-2026-12-25/Inside-R186/Inverse.md"),
    ("R186 · What a small sample cannot see", "papers/relay-2026-12-25/Inside-R186/Limit.md"),
    ("R186 · A clock made from the matter it times", "papers/relay-2026-12-25/Inside-R186/Main.md"),
    ("R186 · Can two local clocks reproduce one common phase?", "papers/relay-2026-12-25/Inside-R186/Paths.md"),
    ("R186 · Earlier assumptions used by the locality tests", "papers/relay-2026-12-25/Inside-R186/Prior.md"),
    ("R186 · Twenty-two moments can agree", "papers/relay-2026-12-25/Inside-R186/Sampling.md"),
    ("R185 · Equal at both ends", "papers/relay-2026-12-25/Inside-R185/README.md"),
    ("R185 · Does another clock remove the interaction?", "papers/relay-2026-12-25/Inside-R185/Clock.md"),
    ("R185 · Can an unused preparation label change the prediction?", "papers/relay-2026-12-25/Inside-R185/Forget.md"),
    ("R185 · When the clock is part of the energy constraint", "papers/relay-2026-12-25/Inside-R185/Main.md"),
    ("R185 · Does a second-order quantum constraint give the same records?", "papers/relay-2026-12-25/Inside-R185/Order.md"),
    ("R185 · Can pressure give the answer away?", "papers/relay-2026-12-25/Inside-R185/Plateau.md"),
    ("R185 · Through all four control pulses with a second-order equation", "papers/relay-2026-12-25/Inside-R185/Ports.md"),
    ("R185 · Inputs from R184", "papers/relay-2026-12-25/Inside-R185/Prior.md"),
    ("R185 · Who prepares the alternatives and reads the signs?", "papers/relay-2026-12-25/Inside-R185/Readout.md"),
    ("R185 · Two crossings and a correlation between them", "papers/relay-2026-12-25/Inside-R185/Return.md"),
    ("R185 · Does a low-energy transfer still arrive when the clock is the scale?", "papers/relay-2026-12-25/Inside-R185/Tail.md"),
    ("R184 · Can the device supply its own timing?", "papers/relay-2026-12-25/Inside-R184/README.md"),
    ("R184 · How wide a spectrum does the cheapest transfer need?", "papers/relay-2026-12-25/Inside-R184/Band.md"),
    ("R184 · Can an internal delay carry an unknown qubit?", "papers/relay-2026-12-25/Inside-R184/Challenge.md"),
    ("R184 · A record that can be read by arrival or by energy", "papers/relay-2026-12-25/Inside-R184/Main.md"),
    ("R184 · Does each step of a perfect transfer cost the same mean energy?", "papers/relay-2026-12-25/Inside-R184/Price.md"),
    ("R184 · The full tradeoff between bandwidth and fluctuations", "papers/relay-2026-12-25/Inside-R184/Rigidity.md"),
    ("R184 · Can an expanding world finish the comparison?", "papers/relay-2026-12-25/Inside-R184/Scale.md"),
    ("R184 · Seven positions, two readings of the same quantum question", "papers/relay-2026-12-25/Inside-R184/Seven.md"),
    ("R184 · What the cheapest clock hides in its fluctuations", "papers/relay-2026-12-25/Inside-R184/Spread.md"),
    ("R183 · Can the clock be read only in the comparison?", "papers/relay-2026-12-25/Inside-R183/README.md"),
    ("R183 · How much entanglement must the clock start with?", "papers/relay-2026-12-25/Inside-R183/Coherence.md"),
    ("R183 · The energy cost of starting with independent systems", "papers/relay-2026-12-25/Inside-R183/Product.md"),
    ("R183 · A clock with no changing local readings", "papers/relay-2026-12-25/Inside-R183/Relative.md"),
    ("R183 · A four-setting test for a clock carried by correlations", "papers/relay-2026-12-25/Inside-R183/Witness.md"),
    ("R182 · When does a wait become a clock?", "papers/relay-2026-12-25/Inside-R182/README.md"),
    ("R182 · From one delayed reversal to a minimum energy", "papers/relay-2026-12-25/Inside-R182/Energy.md"),
    ("R182 · A pulse with no blind shifts across the full interval", "papers/relay-2026-12-25/Inside-R182/Gap.md"),
    ("R182 · When delayed disagreement reveals a clock inside the apparatus", "papers/relay-2026-12-25/Inside-R182/Late.md"),
    ("R182 · One reader for a joint interaction", "papers/relay-2026-12-25/Inside-R182/One.md"),
    ("R182 · How accurately can a smaller clock imitate the delay?", "papers/relay-2026-12-25/Inside-R182/Sharp.md"),
    ("R176–R181 · What can observers reconstruct from inside their world?", "papers/relay-2026-12-25/R176-R181.md"),
    ("R181 · What every pair can miss", "papers/relay-2026-12-25/Inside-R181/README.md"),
    ("R181 · Inferring the wave operator from local clocks", "papers/relay-2026-12-25/Inside-R181/Clocks.md"),
    ("R181 · Every pair agrees. Three clocks settle it.", "papers/relay-2026-12-25/Inside-R181/Echo.md"),
    ("R181 · When clock data determine an unknown network", "papers/relay-2026-12-25/Inside-R181/Network.md"),
    ("R181 · Can clocks find routes through a space they cannot see?", "papers/relay-2026-12-25/Inside-R181/Paths.md"),
    ("R181 · Which dynamics are forced by a record of histories?", "papers/relay-2026-12-25/Inside-R181/Records.md"),
    ("R181 · How many contacts must one experiment connect?", "papers/relay-2026-12-25/Inside-R181/Signs.md"),
    ("R180 · How much of a world can one clock reconstruct?", "papers/relay-2026-12-25/Inside-R180/README.md"),
    ("R180 · What one point clock can reconstruct from its own motion", "papers/relay-2026-12-25/Inside-R180/Contact.md"),
    ("R180 · What does it cost to keep the clock moving?", "papers/relay-2026-12-25/Inside-R180/Cost.md"),
    ("R180 · Can one clock count the dimensions it touches?", "papers/relay-2026-12-25/Inside-R180/Layer.md"),
    ("R180 · Checking an exponentially small circumference signature", "papers/relay-2026-12-25/Inside-R180/Length.md"),
    ("R180 · How much of the world can a moving clock carry?", "papers/relay-2026-12-25/Inside-R180/Limit.md"),
    ("R180 · Can a local material clock keep moving in a continuum?", "papers/relay-2026-12-25/Inside-R180/Local.md"),
    ("R180 · What the clock weighs and what it can excite", "papers/relay-2026-12-25/Inside-R180/Readout.md"),
    ("R180 · How many coefficients reveal another direction?", "papers/relay-2026-12-25/Inside-R180/Series.md"),
    ("R180 · What changes when every species has every spatial mode?", "papers/relay-2026-12-25/Inside-R180/Shells.md"),
    ("R180 · Two clocks that weigh the same at rest", "papers/relay-2026-12-25/Inside-R180/Trial.md"),
    ("R179 · The missing pairing", "papers/relay-2026-12-25/Inside-R179/README.md"),
    ("R179 · Can two clocks distinguish what separate calibrations miss?", "papers/relay-2026-12-25/Inside-R179/Exchange.md"),
    ("R179 · Can two clock histories share one expanding geometry?", "papers/relay-2026-12-25/Inside-R179/Gravity.md"),
    ("R179 · From a finite clock Lagrangian to a controlled Hamiltonian", "papers/relay-2026-12-25/Inside-R179/Legendre.md"),
    ("R179 · The same three lists, paired differently", "papers/relay-2026-12-25/Inside-R179/Pairing.md"),
    ("R179 · Can a clock correction alone explain the result?", "papers/relay-2026-12-25/Inside-R179/Purity.md"),
    ("R179 · Trading one visible quantum for a hidden pair", "papers/relay-2026-12-25/Inside-R179/Resonance.md"),
    ("R179 · A return curve that resolves overlapping harmonics", "papers/relay-2026-12-25/Inside-R179/Spectrum.md"),
    ("R178 · What a clock can reveal about a hidden field", "papers/relay-2026-12-25/Inside-R178/README.md"),
    ("R178 · How many clock settings when the wavelengths are unknown?", "papers/relay-2026-12-25/Inside-R178/Blind.md"),
    ("R178 · A finite quantum drive can pay for an invisible pair", "papers/relay-2026-12-25/Inside-R178/Budget.md"),
    ("R178 · A finite drive for the two-path vacuum echo", "papers/relay-2026-12-25/Inside-R178/Drive.md"),
    ("R178 · Can expansion keep a hidden field in its vacuum?", "papers/relay-2026-12-25/Inside-R178/Expansion.md"),
    ("R178 · Can the finite controller pay for the three-setting test?", "papers/relay-2026-12-25/Inside-R178/Meter.md"),
    ("R178 · Three tests of one hidden spectrum", "papers/relay-2026-12-25/Inside-R178/OneScan.md"),
    ("R178 · Can one clock count invisible fields?", "papers/relay-2026-12-25/Inside-R178/Pulse.md"),
    ("R178 · A classically quiet sector in a quantum scattering experiment", "papers/relay-2026-12-25/Inside-R178/Scattering.md"),
    ("R178 · Three clock settings without a catalogue of wavelengths", "papers/relay-2026-12-25/Inside-R178/Short.md"),
    ("R177 · What can stay invisible for an entire history?", "papers/relay-2026-12-25/Inside-R177/README.md"),
    ("R176 · Three regions and a wave", "papers/relay-2026-12-25/Inside-R176/README.md"),
    ("R176 · What one running material clock can force with full spatial curvature", "papers/relay-2026-12-25/Inside-R176/Control.md"),
    ("R176 · Can one clock rule out hidden tensor curvature?", "papers/relay-2026-12-25/Inside-R176/Expansion.md"),
    ("R176 · Three regions, one clock and a tensor wave", "papers/relay-2026-12-25/Inside-R176/Matched.md"),
    ("R176 · A running scalar and the whole spatial Ricci tensor", "papers/relay-2026-12-25/Inside-R176/Surface.md"),
    ("R176 · What one expanding region can reveal about its clock", "papers/relay-2026-12-25/Inside-R176/Track.md"),
    ("R165–R175 · From a record to a running clock", "papers/relay-2026-12-25/R165-R175.md"),
    ("R175 · One running clock", "papers/relay-2026-12-25/Inside-R175/README.md"),
    ("R175 · What one running clock can force", "papers/relay-2026-12-25/Inside-R175/One.md"),
    ("R175 · May the clock look at more derivatives?", "papers/relay-2026-12-25/Inside-R175/Local.md"),
    ("R175 · A single running lapse on a neighborhood can fix the gravity law", "papers/relay-2026-12-25/Inside-R175/Freedom.md"),
    ("R175 · Exactly which clock feedback can hide a current?", "papers/relay-2026-12-25/Inside-R175/Feedback.md"),
    ("R175 · From pointwise derivatives to actual smooth initial data", "papers/relay-2026-12-25/Inside-R175/Data.md"),
    ("R175 · A single matter clock rules out a hidden circulating current", "papers/relay-2026-12-25/Inside-R175/Curl.md"),
    ("R175 · When a clock misses a current, can a box catch it?", "papers/relay-2026-12-25/Inside-R175/Balance.md"),
    ("R174 · Can an observer’s apparatus pick out a common geometry?", "papers/relay-2026-12-25/Inside-R174/README.md"),
    ("R174 · Can a balance at rest select the Dirac matrices?", "papers/relay-2026-12-25/Inside-R174/Spin.md"),
    ("R174 · Which conserved quantity balances the apparatus?", "papers/relay-2026-12-25/Inside-R174/Scalar.md"),
    ("R174 · Four clock settings made from the matter already present", "papers/relay-2026-12-25/Inside-R174/Readings.md"),
    ("R174 · When do local clock settings force matter and geometry to separate?", "papers/relay-2026-12-25/Inside-R174/Gravity.md"),
    ("R174 · Can a field that exchanges energy with matter have its own speed?", "papers/relay-2026-12-25/Inside-R174/Gauge.md"),
    ("R174 · Do charged matter and its gauge field have to share one wave cone?", "papers/relay-2026-12-25/Inside-R174/Charge.md"),
    ("R174 · What should balance when a laboratory comes back together?", "papers/relay-2026-12-25/Inside-R174/Assembly.md"),
    ("R173 · Can a clock and a rod agree for the wrong reason?", "papers/relay-2026-12-25/Inside-R173/README.md"),
    ("R173 · What a moving three-particle clock forces on the interaction", "papers/relay-2026-12-25/Inside-R173/Smooth.md"),
    ("R173 · How a turn exposes what straight motion hides", "papers/relay-2026-12-25/Inside-R173/Rotation.md"),
    ("R173 · A restored quantum device can move at zero total momentum", "papers/relay-2026-12-25/Inside-R173/Quantum.md"),
    ("R173 · When two signals measure one spacetime", "papers/relay-2026-12-25/Inside-R173/Phases.md"),
    ("R173 · What a clock can hide about the body carrying it", "papers/relay-2026-12-25/Inside-R173/Matter.md"),
    ("R173 · A closed round trip that moves its carrier", "papers/relay-2026-12-25/Inside-R173/Carriage.md"),
    ("R173 · Which conserved quantity balances the apparatus?", "papers/relay-2026-12-25/Inside-R173/Bulk.md"),
    ("R172 · How fast can a record appear?", "papers/relay-2026-12-25/Inside-R172/README.md"),
    ("R172 · What remains true at finite error?", "papers/relay-2026-12-25/Inside-R172/Tolerance.md"),
    ("R172 · An exchange powered by independent finite clocks", "papers/relay-2026-12-25/Inside-R172/Separate.md"),
    ("R172 · A nearly perfect transfer can miss the entire nonlinear energy", "papers/relay-2026-12-25/Inside-R172/Resolution.md"),
    ("R172 · How fast can a reliable record appear?", "papers/relay-2026-12-25/Inside-R172/Record.md"),
    ("R172 · What a local clock can exchange before it drifts", "papers/relay-2026-12-25/Inside-R172/Packet.md"),
    ("R172 · A finite local exchange while the signal is moving", "papers/relay-2026-12-25/Inside-R172/Loop.md"),
    ("R171 · Can a finite apparatus reveal the law of a wave?", "papers/relay-2026-12-25/Inside-R171/README.md"),
    ("R171 · When mixing the whole fields would forbid interactions", "papers/relay-2026-12-25/Inside-R171/Whole.md"),
    ("R171 · Can three piston strokes select the matter energy?", "papers/relay-2026-12-25/Inside-R171/Stress.md"),
    ("R171 · One exchange can serve both the thermal and wave arguments", "papers/relay-2026-12-25/Inside-R171/Standing.md"),
    ("R171 · What one equilibrium mixer can tell us about energy at rest", "papers/relay-2026-12-25/Inside-R171/Spectral.md"),
    ("R171 · A clock that runs the exchange and comes back", "papers/relay-2026-12-25/Inside-R171/Rotor.md"),
    ("R171 · Which resting fields must the laboratory be able to prepare?", "papers/relay-2026-12-25/Inside-R171/Rank.md"),
    ("R171 · Testing the exchange with no net momentum and no open ends", "papers/relay-2026-12-25/Inside-R171/Packets.md"),
    ("R171 · Reconstructing the surviving law from the device", "papers/relay-2026-12-25/Inside-R171/Form.md"),
    ("R171 · What can an energy-conserving quantum divider hide?", "papers/relay-2026-12-25/Inside-R171/Fock.md"),
    ("R171 · A finite apparatus and three copies", "papers/relay-2026-12-25/Inside-R171/Exchange.md"),
    ("R171 · Two photons give a numerical obstruction", "papers/relay-2026-12-25/Inside-R171/Cavity.md"),
    ("R170 · Can fields at rest tell us how waves move?", "papers/relay-2026-12-25/Inside-R170/README.md"),
    ("R170 · A clock made partly from the probe", "papers/relay-2026-12-25/Inside-R170/Tilted.md"),
    ("R170 · Can a laboratory at rest determine the energy of moving fields?", "papers/relay-2026-12-25/Inside-R170/RestTest.md"),
    ("R170 · What finite recoil can hide from a soft-gravity argument", "papers/relay-2026-12-25/Inside-R170/Recoil.md"),
    ("R170 · What two finite loads can rule out", "papers/relay-2026-12-25/Inside-R170/Reach.md"),
    ("R170 · When equal wave speeds conceal unequal costs", "papers/relay-2026-12-25/Inside-R170/Mixed.md"),
    ("R170 · The price of transferring momentum and the wave cone", "papers/relay-2026-12-25/Inside-R170/Flow.md"),
    ("R170 · From clocks and gravity to a list of allowed matter energies", "papers/relay-2026-12-25/Inside-R170/Fields.md"),
    ("R170 · What the observer has to pay", "papers/relay-2026-12-25/Inside-R170/Exchange.md"),
    ("R170 · Can one field realize all those variations?", "papers/relay-2026-12-25/Inside-R170/Compatible.md"),
    ("R170 · Can an accelerated observer detect a second wave speed?", "papers/relay-2026-12-25/Inside-R170/Acceleration.md"),
    ("R169 · When do different carriers measure the same spacetime?", "papers/relay-2026-12-25/Inside-R169/README.md"),
    ("R169 · One geometry from two kinds of experiment", "papers/relay-2026-12-25/Inside-R169/Joint.md"),
    ("R169 · A reversible converter between two speeds of one field", "papers/relay-2026-12-25/Inside-R169/Hybrid.md"),
    ("R169 · A test for the interactions that a common wave speed misses", "papers/relay-2026-12-25/Inside-R169/Hand.md"),
    ("R169 · Two measurements that put the question on a physical scale", "papers/relay-2026-12-25/Inside-R169/Evidence.md"),
    ("R169 · Can a return measurement identify the edge of a physical cone?", "papers/relay-2026-12-25/Inside-R169/Envelope.md"),
    ("R169 · Can an energy measurement determine a common spacetime geometry?", "papers/relay-2026-12-25/Inside-R169/Energy.md"),
    ("R169 · Does the energy needed to disturb a field determine its signal cone?", "papers/relay-2026-12-25/Inside-R169/Cost.md"),
    ("R169 · Can one clock serve every carrier?", "papers/relay-2026-12-25/Inside-R169/Clocks.md"),
    ("R168 · When can an observer know enough to predict?", "papers/relay-2026-12-25/Inside-R168/README.md"),
    ("R168 · A wire that remembers phase", "papers/relay-2026-12-25/Inside-R168/Wire.md"),
    ("R168 · What reaches a receiver at full strength?", "papers/relay-2026-12-25/Inside-R168/Wave.md"),
    ("R168 · A bit with a genuine blank", "papers/relay-2026-12-25/Inside-R168/Reader.md"),
    ("R168 · Can a short test detect a missing part of the law?", "papers/relay-2026-12-25/Inside-R168/Memory.md"),
    ("R168 · What a receiver can read by a deadline", "papers/relay-2026-12-25/Inside-R168/Front.md"),
    ("R168 · How soon is a later result forced?", "papers/relay-2026-12-25/Inside-R168/Forecast.md"),
    ("R168 · How much endpoint contrast can survive at any tick?", "papers/relay-2026-12-25/Inside-R168/Filter.md"),
    ("R168 · What if the receiver keeps intervening?", "papers/relay-2026-12-25/Inside-R168/Echo.md"),
    ("R168 · Two reversible lines that deliver the same qubit at different speeds", "papers/relay-2026-12-25/Inside-R168/Carrier.md"),
    ("R168 · A signal can arrive almost surely and still be almost unreadable", "papers/relay-2026-12-25/Inside-R168/Bath.md"),
    ("R167 · What equilibrium remembers, and what only a change can tell us", "papers/relay-2026-12-25/Inside-R167/README.md"),
    ("R167 · Recovering a law of motion with a comparison bit", "papers/relay-2026-12-25/Inside-R167/Twin.md"),
    ("R167 · Can a message reveal what the conserved readings leave out?", "papers/relay-2026-12-25/Inside-R167/Route.md"),
    ("R167 · Can an equilibrium apparatus keep a record?", "papers/relay-2026-12-25/Inside-R167/Records.md"),
    ("R167 · Why the rebuilt states stay away from zero", "papers/relay-2026-12-25/Inside-R167/Interior.md"),
    ("R167 · Can equilibrium population ratios pick out a light cone?", "papers/relay-2026-12-25/Inside-R167/Gravity.md"),
    ("R167 · Equilibrium by rebuilding the parts", "papers/relay-2026-12-25/Inside-R167/Equilibrium.md"),
    ("R167 · When a small change in direction selects three conserved readings", "papers/relay-2026-12-25/Inside-R167/Edge.md"),
    ("R167 · What a finite reversible cycle can equilibrate", "papers/relay-2026-12-25/Inside-R167/Cycle.md"),
    ("R167 · The same equilibrium, different motion", "papers/relay-2026-12-25/Inside-R167/Chain.md"),
    ("R167 · Can an observer count the additive conservation laws?", "papers/relay-2026-12-25/Inside-R167/Access.md"),
    ("R166 · How many parts can an observer discover from inside?", "papers/relay-2026-12-25/Inside-R166/README.md"),
    ("R166 · Which parts of an unknown quantum system are visible?", "papers/relay-2026-12-25/Inside-R166/Visible.md"),
    ("R166 · Counting what the observer can reach with an unknown source", "papers/relay-2026-12-25/Inside-R166/Source.md"),
    ("R166 · What one shared reference can tell us about every interaction", "papers/relay-2026-12-25/Inside-R166/Prior.md"),
    ("R166 · Does equilibrium select the interaction sign?", "papers/relay-2026-12-25/Inside-R166/Orientation.md"),
    ("R166 · Can the visible register interact with something hidden?", "papers/relay-2026-12-25/Inside-R166/Leakage.md"),
    ("R166 · Can an apparatus identify its interactions with the system?", "papers/relay-2026-12-25/Inside-R166/Exchange.md"),
    ("R166 · A finite depth test from an unknown source", "papers/relay-2026-12-25/Inside-R166/Depth.md"),
    ("R166 · When do uncalibrated switches reveal qubits?", "papers/relay-2026-12-25/Inside-R166/Calibration.md"),
    ("R166 · Counting binary factors without a uniform preparation", "papers/relay-2026-12-25/Inside-R166/Bright.md"),
    ("R166 · How much error can a dimension test tolerate?", "papers/relay-2026-12-25/Inside-R166/Accuracy.md"),
    ("R165 · What one shared reference can tell us about every interaction", "papers/relay-2026-12-25/Inside-R165/README.md"),
    ("R164 · Turn the same three controls around", "papers/relay-2026-12-25/Inside-R164/README.md"),
    ("R164 · Can two pooled readings recover a response law?", "papers/relay-2026-12-25/Inside-R164/Response.md"),
    ("R164 · How large can an oriented signal be with four or more directions?", "papers/relay-2026-12-25/Inside-R164/Residual.md"),
    ("R164 · Which interactions can a shared rotation hide?", "papers/relay-2026-12-25/Inside-R164/Exchange.md"),
    ("R164 · How many controls reveal a hidden interaction?", "papers/relay-2026-12-25/Inside-R164/Profiles.md"),
    ("R163 · Four clock ticks can separate identical energy spectra", "papers/relay-2026-12-25/Inside-R163/README.md"),
    ("R163 · Which part of the law survives composition?", "papers/relay-2026-12-25/Inside-R163/Plane.md"),
    ("R163 · An integer, an angle and a hyperbolic distance", "papers/relay-2026-12-25/Inside-R163/Geometry.md"),
    ("R163 · Can one changed hold be invisible twice and decisive the third time?", "papers/relay-2026-12-25/Inside-R163/Triple.md"),
    ("R163 · Five preset holds, or four with one adjustable label", "papers/relay-2026-12-25/Inside-R163/Shorter.md"),
    ("R163 · When can a finite record exclude the law?", "papers/relay-2026-12-25/Inside-R163/Errors.md"),
    ("R162 · Two moving copies, a fixed number of holds", "papers/relay-2026-12-25/Inside-R162/README.md"),
    ("R162 · The preparation needs only the original reference switches", "papers/relay-2026-12-25/Inside-R162/Fixed.md"),
    ("R161 · One preparation can test a law on everything it can reach", "papers/relay-2026-12-25/Inside-R161/README.md"),
    ("R161 · A state hidden at the last corner", "papers/relay-2026-12-25/Inside-R161/Tip.md"),
    ("R161 · Three preparations in three dimensions", "papers/relay-2026-12-25/Inside-R161/Short.md"),
    ("R161 · Can the observer test linearity itself?", "papers/relay-2026-12-25/Inside-R161/Echo.md"),
    ("R161 · What two moving copies can tell each other", "papers/relay-2026-12-25/Inside-R161/Frame.md"),
    ("R161 · Two copies with an unread clock", "papers/relay-2026-12-25/Inside-R161/Clock.md"),
    ("R161 · Preparing a useful state by random motion", "papers/relay-2026-12-25/Inside-R161/Mixing.md"),
    ("R161 · From exchanged loops to a calibrated return", "papers/relay-2026-12-25/Inside-R161/Loops.md"),
    ("R160 · One return detector can test a common geometry", "papers/relay-2026-12-25/Inside-R160/README.md"),
    ("R160 · Removing the idle reference", "papers/relay-2026-12-25/Inside-R160/NoTag.md"),
    ("IDA · When silence is also a message", "apps/ida-lab/Silence/README.md"),
    ("IDA · What evidence should an extra reading have to earn?", "apps/ida-lab/Frozen/README.md"),
    ("R159 · Can a finite patch read a law of motion?", "papers/relay-2026-12-25/Inside-R159/README.md"),
    ("R159 · Six readings in a room of thirty sites", "papers/relay-2026-12-25/Inside-R159/Trial.md"),
    ("R159 · The price of one momentum step", "papers/relay-2026-12-25/Inside-R159/Local.md"),
    ("R159 · Testing a short-range lattice", "papers/relay-2026-12-25/Inside-R159/Witness.md"),
    ("R159 · Which limit can reveal a common law?", "papers/relay-2026-12-25/Inside-R159/Scale.md"),
    ("R159 · Going faster by testing the hole as well", "papers/relay-2026-12-25/Inside-R159/Dual.md"),
    ("R159 · The test that needs no absolute energy", "papers/relay-2026-12-25/Inside-R159/Width.md"),
    ("R159 · What a published momentum scan can distinguish", "papers/relay-2026-12-25/Inside-R159/Evidence.md"),
    ("R158 · Three levels, three changes of momentum", "papers/relay-2026-12-25/Inside-R158/README.md"),
    ("R158 · Two bodies on seven sites", "papers/relay-2026-12-25/Inside-R158/Pair.md"),
    ("IDA · The smallest useful reading", "apps/ida-lab/Invitation/README.md"),
    ("IDA · When would one more reading earn its place?", "apps/ida-lab/Invitation/Choice.md"),
    ("R157 · One alarm for a candidate energy law", "papers/relay-2026-12-25/Inside-R157/README.md"),
    ("R157 · Comparing three levels without a shared clock", "papers/relay-2026-12-25/Inside-R157/Motion.md"),
    ("R157 · A finite clock", "papers/relay-2026-12-25/Inside-R157/Apparatus.md"),
    ("R157 · Eleven levels on the bench", "papers/relay-2026-12-25/Inside-R157/Bench.md"),
    ("R157 · The observation cost of a hidden branch", "papers/relay-2026-12-25/Inside-R157/Limit.md"),
    ("R156 · The third preparation step", "papers/relay-2026-12-25/Inside-R156/README.md"),
    ("IDA · How much can we know about a quiet pause?", "apps/ida-lab/Pause/README.md"),
    ("IDA · The group calculation", "apps/ida-lab/Pause/Strata.md"),
    ("R155 · Can the ability to shed a pair select a common geometry?", "papers/relay-2026-12-25/Inside-R155/README.md"),
    ("R154 · Can a threshold fix the geometry of waves and matter together?", "papers/relay-2026-12-25/Inside-R154/README.md"),
    ("R153 · Can a finite instrument prepare what it predicts?", "papers/relay-2026-12-25/Inside-R153/README.md"),
    ("R152 · When does a finite record force a relativistic energy law?", "papers/relay-2026-12-25/Inside-R152/README.md"),
    ("R151 · What can four reflections tell us about matter?", "papers/relay-2026-12-25/Inside-R151/README.md"),
    ("R150 · Can two moving laboratories share a third signal speed?", "papers/relay-2026-12-25/Inside-R150/README.md"),
    ("R149 · Which recoil can hide a disagreement between observers?", "papers/relay-2026-12-25/Inside-R149/README.md"),
    ("R148 · Can two observers agree on every wave but disagree on one split?", "papers/relay-2026-12-25/Inside-R148/README.md"),
    ("R155 · The finite certificate", "papers/relay-2026-12-25/Inside-R155/Finite.md"),
    ("R155 · Astronomical limits", "papers/relay-2026-12-25/Inside-R155/Sky.md"),
    ("R154 · Six beams", "papers/relay-2026-12-25/Inside-R154/Six.md"),
    ("IDA · Who could set it down and still come back?", "apps/ida-lab/Pairings/README.md"),
    ("IDA · Could equipment help enough to justify wearing it?", "apps/ida-lab/Wear/README.md"),
    ("IDA · Could asking change who returns?", "apps/ida-lab/Asking/README.md"),
    ("R147 · Can a wave carry a message even if it always decays?", "papers/relay-2026-12-25/Inside-R147/README.md"),
    ("R147 · How much room does the signal need?", "papers/relay-2026-12-25/Inside-R147/Aperture.md"),
    ("R147 · Which waves must share the lowest energy?", "papers/relay-2026-12-25/Inside-R147/Edge.md"),
    ("R146 · When does stability force a common signal cone?", "papers/relay-2026-12-25/Inside-R146/README.md"),
    ("R145 · One clock and two returns", "papers/relay-2026-12-25/Inside-R145/README.md"),
    ("R145 · The cost of an early answer", "papers/relay-2026-12-25/Inside-R145/Budget/README.md"),
    ("R145 · A failed propagation estimate", "papers/relay-2026-12-25/Inside-R145/Failure/Counterexample.md"),
    ("R145 · Two speeds on one chain", "papers/relay-2026-12-25/Inside-R145/Medium/README.md"),
    ("R145 · A clock inside the laboratory", "papers/relay-2026-12-25/Inside-R145/Clock/README.md"),
    ("IDA · When must the note say which digit will return?", "apps/ida-lab/Coordination/README.md"),
    ("IDA · A synthetic replay of disclosure timing", "apps/ida-lab/TimingReplay/README.md"),
    ("R144 · Which echo came back?", "papers/relay-2026-12-25/Inside-R144/README.md"),
    ("R144 · Spin transfer bound", "papers/relay-2026-12-25/Inside-R144/Echo/README.md"),
    ("IDA · Return codes", "apps/ida-lab/ReturnCode/README.md"),
    ("R143 · The earliest possible return", "papers/relay-2026-12-25/Inside-R143/README.md"),
    ("R143 · The speed proof", "papers/relay-2026-12-25/Inside-R143/Speed/README.md"),
    ("R142 · A comparison inside the apparatus", "papers/relay-2026-12-25/Inside-R142/README.md"),
    ("R142 · Two readings or three?", "papers/relay-2026-12-25/Inside-R142/Probe/Rays.md"),
    ("R142 · The return test", "papers/relay-2026-12-25/Inside-R142/Trace/README.md"),
    ("R141 · Two readings at different times", "papers/relay-2026-12-25/Inside-R141/README.md"),
    ("R141 · Exact availability", "papers/relay-2026-12-25/Inside-R141/Limits/README.md"),
    ("IDA · Replaying the next-action cue", "apps/ida-lab/ReturnEvidence/README.md"),
    ("IDA · A bound from workplace data", "apps/ida-lab/ReturnEvidence/Field.md"),
    (signal.SPAN+" · From a record to its energy cost", signal.ROOT+"README.md"),
    ("When the answer disappears", signal.ROOT+"R140.md"),
    ("One source and two paths", signal.ROOT+"Inside-R140/Pair/README.md"),
    ("When the ideal wave outspends the source", signal.ROOT+"Inside-R140/Cost/README.md"),
    ("An optical check and its limits", signal.ROOT+"Inside-R140/Evidence/README.md"),
    ("Resonance and a moving clock", signal.ROOT+"R138.md"),
    ("Recovering a reaction law", signal.ROOT+"R137.md"),
    ("IDA · Expecting a delayed reminder", "apps/ida-lab/NextStep/README.md"),
    (new.SPAN+" · Reading guide", new.ROOT+"README.md"),
    ("Which record survives the return?", new.ROOT+"R127.md"),
    ("The cost of retaining the first answer", new.ROOT+"Inside-R127/Visits/README.md"),
    ("Net crossings and the clock", new.ROOT+"R126.md"),
    ("When agreement among readers can mislead", new.ROOT+"R125.md"),
    ("IDA · What would count as helping a busy mind?", "apps/ida-lab/WhatChanges.md"),
    ("IDA · Recoverability Lab", "apps/ida-lab/README.md"),
    ("EEG baseline and limits", "apps/ida-lab/BASELINE.md"),
    ("What would count as recovery?", "apps/ida-lab/CENTRE.md"),
    (obs.SPAN+" · Reading guide", obs.ROOT+"README.md"),
    ("What can an observer rule out from inside?", obs.ROOT+"Inside-R111/README.md"),
    ("A transverse pulse in a linearized model", obs.ROOT+"Inside-R111/Across/README.md"),
    ("Which wave laws preserve a shared record?", obs.ROOT+"R116.md"),
    ("Why the fifth derivative has no freedom", obs.ROOT+"Inside-R116/Material/Kernel.md"),
    ("Six directions and a shared cone", obs.ROOT+"Inside-R116/Six/README.md"),
    ("Can a different world give the same answers?", obs.ROOT+"R115.md"),
    ("Separating a law from its measuring material", obs.ROOT+"Inside-R115/README.md"),
    ("How many clocks does it take to identify a law?", obs.ROOT+"R114.md"),
    ("The number of early readings", obs.ROOT+"Inside-R114/Finite/README.md"),
    ("The pressure of keeping time", obs.ROOT+"R113.md"),
    ("A three-register estimate of the law and the instrument", obs.ROOT+"Inside-R113/Decode/README.md"),
    ("A wave that changes the geometry", obs.ROOT+"R112.md"),
    ("The nonlinear experiment and its limits", obs.ROOT+"Inside-R112/README.md"),
    ("R78–R101 · Reading guide", "papers/return-2026-12-24/README.md"),
    ("Can one retained bit select the propagation law?", "papers/return-2026-12-24/R101/Cone/README.md"),
    ("A reader that pays for its own clock", "papers/return-2026-12-24/R101/Engine/README.md"),
    ("Recovering the order of a circuit from shuffled records", "papers/return-2026-12-24/R101/Map/README.md"),
    ("Every population agrees. The futures still diverge.", "papers/memory-2026-12-23/Inside-Phase/README.md"),
    ("A record without an outside clock", "papers/memory-2026-12-23/Inside-Absorption/README.md"),
    ("Checking the internal record", "papers/memory-2026-12-23/Inside-Absorption/Checks.md"),
    ("One reading, three futures", "papers/memory-2026-12-23/Inside-Delay/README.md"),
    ("The information that survives mixing", "papers/memory-2026-12-23/Inside-Delay/Room.md"),
    ("Can a random clock calibrate itself against a memory?", "papers/memory-2026-12-23/Memory-Timers/README.md"),
    ("The memory is part of the experiment", "papers/memory-2026-12-23/README.md"),
    ("The memory reversal test and its assumptions", "papers/memory-2026-12-23/Inside-Store/README.md"),
    ("Records, interactions and the scope of the new work", "papers/records-2026-12-22/README.md"),
    ("Clock and record theorem under its assumptions", "papers/records-2026-12-22/collection/Inside-Relay/Proof.md"),
    ("What has been checked", "papers/records-2026-12-22/CHECKS.md"),
    ("Research map for records and boundaries", "papers/inside-2026-12-20/RESEARCH.md"),
    ("The clock control", "papers/clock-control-2026-12-20/README.md"),
    ("Energy histories and boundary entropy", "papers/clock-control-2026-12-20/BALANCE.md"),
    ("When grouping needs memory", "papers/clock-control-2026-12-20/RESOLUTION.md"),
    ("What crosses a boundary", "papers/clock-control-2026-12-20/FACES.md"),
    ("Two neighbours, one face", "papers/clock-control-2026-12-20/ROOMS.md"),
    ("Signature, wave failure and staggered alternative", "papers/clock-control-2026-12-20/WAVES.md"),
    ("Staggered orders and wave stability", "papers/clock-control-2026-12-20/ORDER.md"),
    ("Quantization and two locality failures", "papers/clock-control-2026-12-20/Quanta.md"),
    ("Gravitational wave dispersion and 83 events", "papers/clock-control-2026-12-20/DISPERSION.md"),
    ("Reversible readers and forgetting", "papers/clock-control-2026-12-20/Reader.md"),
    ("What three clocks allow", "papers/clock-control-2026-12-20/Shift.md"),
    ("Three-order classification", "papers/clock-control-2026-12-20/Strip.md"),
    ("Joint gravitational-wave directions", "papers/clock-control-2026-12-20/ORIENTATION.md"),
    ("Finite response to one local pulse", "papers/clock-control-2026-12-20/Pulse.md"),
    ("Local wave circuits", "papers/clock-control-2026-12-20/FreeCircuit.md"),
    ("Four detector readings", "papers/clock-control-2026-12-20/Meter.md"),
    ("The return route and the driven tensor solution", "papers/clock-control-2026-12-20/Relay.md"),
    ("Finite filters and bounded records", "papers/clock-control-2026-12-20/Ray.md"),
    ("Three wave patterns", "papers/clock-control-2026-12-20/Array.md"),
    ("Matching the wave response with finite quantum registers", "papers/clock-control-2026-12-20/Quiet.md"),
    ("A silent trace can still fluctuate", "papers/clock-control-2026-12-20/LocalTensor.md"),
    ("Minimum range of a preparation or encoding", "papers/clock-control-2026-12-20/Range.md"),
    ("Local operators on stabilizer spaces", "papers/clock-control-2026-12-20/Sector.md"),
    ("A measured energy cost for passive models", "papers/clock-control-2026-12-20/Passive.md"),
    ("What finite sampling can certify", "papers/clock-control-2026-12-20/Sampled.md"),
    ("A ten-number entanglement test", "papers/clock-control-2026-12-20/Witness.md"),
    ("Reading the tidal components", "papers/clock-control-2026-12-20/Tides.md"),
    ("Noisy tests for shallow preparations", "papers/clock-control-2026-12-20/Tolerance.md"),
    ("A small gap in the checks for silence", "papers/clock-control-2026-12-20/QuietSpace.md"),
    ("Which records admit an exact response copy?", "papers/clock-control-2026-12-20/Curl.md"),
    ("A returning material source", "papers/clock-control-2026-12-20/Actuator.md"),
    ("What escapes when the source returns?", "papers/clock-control-2026-12-20/Radiate.md"),
    ("Bounded local probes and minimum noise", "papers/clock-control-2026-12-20/Soft.md"),
    ("Two meters that can each leave a record", "papers/clock-control-2026-12-20/Pair.md"),
    ("Two spins in silicon", "papers/clock-control-2026-12-20/Observed.md"),
    ("A reversible source", "papers/clock-control-2026-12-20/Stores.md"),
    ("A clock that returns while two memories change", "papers/clock-control-2026-12-20/EchoClock.md"),
    ("How long must the meters interact?", "papers/clock-control-2026-12-20/Window.md"),
    ("Which source paid for the outgoing wave?", "papers/clock-control-2026-12-20/Reserve.md"),
    ("Two local clocks that pay for the field", "papers/clock-control-2026-12-20/Drive.md"),
    ("How much of the input can a meter keep?", "papers/clock-control-2026-12-20/ParityRead.md"),
    ("An autonomous clock with a smaller energy budget", "papers/clock-control-2026-12-20/ClockCost.md"),
    ("How much positive matter does a tidal source need?", "papers/clock-control-2026-12-20/Mass.md"),
    ("When one clock gains energy from the other", "papers/clock-control-2026-12-20/BalanceSheet.md"),
    ("The recoil of a clock that pays for the field", "papers/clock-control-2026-12-20/Recoil.md"),
    ("A finite meter that has to wait for the signal", "papers/clock-control-2026-12-20/CausalMeter.md"),
    ("Turn one of the two meters", "papers/clock-control-2026-12-20/Polarize.md"),
    ("A clock that moves mass without changing the exterior gravity", "papers/clock-control-2026-12-20/Charge.md"),
    ("What a radio signal tells us about two tiny meters", "papers/clock-control-2026-12-20/LightTest.md"),
    ("Which tensor does a quiet meter select?", "papers/clock-control-2026-12-20/TensorChoice.md"),
    ("How much energy can a weakening pulse send out?", "papers/clock-control-2026-12-20/Sweep.md"),
    ("What does the return of a two-state clock prove?", "papers/clock-control-2026-12-20/ReturnTest.md"),
    ("Did the switch run while the field was quiet?", "papers/clock-control-2026-12-20/LiveTest.md"),
    ("How quiet is a finite band?", "papers/clock-control-2026-12-20/FiniteNull.md"),
    ("Can matter actually make the quiet control?", "papers/clock-control-2026-12-20/Fixture.md"),
    ("What can a second meter see outside a quiet source?", "papers/clock-control-2026-12-20/Outside.md"),
    ("How far apart can two readers share one quantum clock?", "papers/clock-control-2026-12-20/SharedClock.md"),
    ("A live switch on a freely recoiling body", "papers/clock-control-2026-12-20/FreeCenter.md"),
    ("Can a breathing quantum system run the spherical switch?", "papers/clock-control-2026-12-20/RadialMatter.md"),
    ("A source and receiver built from balanced pressure", "papers/clock-control-2026-12-20/PressurePort.md"),
    ("A signal from inside a clock medium", "papers/clock-control-2026-12-20/LocalSignal.md"),
    ("What a spherical quantum transition could tell us", "papers/clock-control-2026-12-20/LineTest.md"),
    ('Two stationary readers and the price of a sharp signal time', "papers/clock-control-2026-12-20/ClockInterval.md"),
    ('Reading a delayed response without an outside trigger', "papers/clock-control-2026-12-20/Onboard.md"),
    ('Can the clock medium move and still send the signal?', "papers/clock-control-2026-12-20/Mobile.md"),
    ("Does the clock's own mass hide its signal?", "papers/clock-control-2026-12-20/Background.md"),
    ('A clock inside a body that makes its own metric', "papers/clock-control-2026-12-20/MetricBody.md"),
    ('What two clocks outside the moving surface can read', "papers/clock-control-2026-12-20/TwoShell.md"),
    ('A shared phase inferred from finite records', "papers/clock-control-2026-12-20/Operational.md"),
    ('What a sealed clock can see', "papers/clock-control-2026-12-20/Sealed.md"),
    ('What if both receiving shells recoil?', "papers/clock-control-2026-12-20/ShellMotion.md"),
    ('A reference that carries energy', "papers/clock-control-2026-12-20/Reference.md"),
    ('A free surface with both Einstein and scalar gravity', "papers/clock-control-2026-12-20/TensorBody.md"),
    ('Radial energy of a clock with Einstein and scalar gravity', "papers/clock-control-2026-12-20/RadialEnergy.md"),
    ('From a moving body to an exterior clock in a mixed theory', "papers/clock-control-2026-12-20/MixedSignal.md"),
    ('A closed light path measures an average of curvature', "papers/clock-control-2026-12-20/Diamond.md"),
    ('When different movers recover the same curvature', "papers/clock-control-2026-12-20/MoversAgree.md"),
    ('What a receiver gives back to the field', "papers/clock-control-2026-12-20/Reciprocal.md"),
    ('The price of a collision that reads a phase', "papers/clock-control-2026-12-20/Collision.md"),
    ('When the clock moves toward its echo', "papers/clock-control-2026-12-20/Radar.md"),
    ('Two ways of reading the same spherical disturbance', "papers/clock-control-2026-12-20/CrossRead.md"),
    ('One change of the split tests the full family of three-step paths', "papers/clock-control-2026-12-20/Shear.md"),
    ('Four forward directions and the origin of a quadratic response', "papers/clock-control-2026-12-20/FourWays.md"),
    ('What changes if a carrier can hand over a charge?', "papers/clock-control-2026-12-20/ChargeRoutes.md"),
    ('What free fall and a local split can tell us', "papers/clock-control-2026-12-20/Inertial.md"),
    ('Comparing paths of different widths without assuming constant curvature', "papers/clock-control-2026-12-20/OpenTest.md"),
    ('Can every moving observer reverse a recoil?', "papers/clock-control-2026-12-20/Reversal.md"),
    ('Which differences can a finite apparatus expose?', "papers/clock-control-2026-12-20/Realize.md"),
    ('Can a charge move without changing the weight of the apparatus?', "papers/clock-control-2026-12-20/OnShell.md"),
    ('The exact clocks that finite collisions can miss', "papers/clock-control-2026-12-20/HiddenMass.md"),
    ('Can a closed apparatus still see a local disagreement?', "papers/clock-control-2026-12-20/InsideRig.md"),
    ('What a satellite can tell us about two routes', "papers/clock-control-2026-12-20/Measured.md"),
    ('A changing mass ratio has to pass a whole-particle test', "papers/clock-control-2026-12-20/Drift.md"),
    ('When does the geometry of a clock also respond to matter?', "papers/clock-control-2026-12-20/JointLaw.md"),
    ('What makes the force balance hold?', "papers/clock-control-2026-12-20/MatterInput.md"),
    ('Does light have to keep up with matter?', "papers/clock-control-2026-12-20/MatterLight.md"),
    ('What survives a measurement error?', "papers/clock-control-2026-12-20/FieldError.md"),
    ('Can every moving laboratory send two light waves against a field?', "papers/clock-control-2026-12-20/ConeLight.md"),
    ('Which way should light cross a tide?', "papers/clock-control-2026-12-20/MixedWave.md"),
    ('Does the energy that holds a star together fall with the star?', "papers/clock-control-2026-12-20/BoundStars.md"),
    ('Two skies with the same curvature and different amounts of matter', "papers/clock-control-2026-12-20/TwoSkies.md"),
    ('When a pause in curvature fixes a gravity law', "papers/clock-control-2026-12-20/SkyPause.md"),
    ('What wave amplitudes add to an expansion history', "papers/clock-control-2026-12-20/SkyWaves.md"),
    ('Can six published expansion rates establish a pause?', "papers/clock-control-2026-12-20/SixRates.md"),
    ('Could GW170817 distinguish the two expansion histories?', "papers/clock-control-2026-12-20/SirenData.md"),
    ('What two crossing waves can reveal that a whole expansion history misses', "papers/clock-control-2026-12-20/TideHistory.md"),
    ('How much geometry must be remembered to recover a source?', "papers/clock-control-2026-12-20/HiddenMode.md"),
    ('Dense momenta can miss a whole recoil', "papers/clock-control-2026-12-20/TransferAccess.md"),
    ('Can a closed reader certify the work law?', "papers/clock-control-2026-12-20/WorkAccess.md"),
    ('The area correction and the claims that depend on it', "papers/clock-control-2026-12-20/AreaNotice.md"),
    ('What counts when a loop crosses a cut?', "papers/clock-control-2026-12-20/AreaRuns.md"),
    ('Area with echoes, the parallel review', "papers/clock-control-2026-12-20/AreaReview.md"),
    ('How long does it take to hide one more bit at an edge?', "papers/clock-control-2026-12-20/AreaDepth.md"),
    ('A lawful observer can distinguish two openings', "papers/clock-control-2026-12-20/LawPaths.md"),
    ("Single-copy memory experiment", "papers/clock-control-2026-12-20/MEMORY.md"),
    ("What a moving boundary can measure", "papers/clock-control-2026-12-20/FRONTS.md"),
    ("Records, motion and gravity", "papers/records-2026-12-20/FINDINGS.md"),
    ("Reading order and results", "docs/reading-order.md"),
    ("Checking the observer", "papers/clock-control-2026-12-20/SelfMap.md"),
    ("Clock crossing", "papers/clock-control-2026-12-20/SlowClock.md"),
    ("Travelling source", "papers/clock-control-2026-12-20/TravellingSource.md"),
    ("Premises and limits", "docs/assumptions.md"),
    ("What was corrected", "papers/from-inside-2026-12-17/CORRECTIONS.md"),
    ("Open problems", "papers/from-inside-2026-12-17/WHAT_IS_LEFT.md"),
    ("Proof locations", "proofs/README.md"),
    ("Observatory", "observatory/README.md"),
    ("Boundary experiment", "observatory/echo/README.md"),
    ("IDA research programme", "branches/ida/README.md"),
    ("IDA everyday decisions", "branches/ida/headband.md"),
    ("IDA transfer model", "branches/ida/transfer.md"),
    ("IDA clinical hypotheses", "branches/ida/clinical.md"),
    ("IDA follow-up bounds", "branches/ida/horizon.md"),
    ("IDA mathematical questions", "branches/ida/replicate.md"),
    ("Registered claims", "docs/claims.md"),
]
STUB = 400  # characters
# What llms.txt names and what may still be missing. Nothing may.
MAY_BE_ABSENT = set()
RECORDS = ["CITATION.cff", "codemeta.json", ".zenodo.json"]


def read(path):
    """A text of the repository, with plain line ends."""
    return (d.ROOT / path).read_text(encoding="utf-8-sig")


# ---------------------------------------------------------------- links

@functools.lru_cache(None)
def names(folder):
    return {p.name for p in folder.iterdir()} if folder.is_dir() else set()


def there(path):
    """Whether the repository has this file or folder, spelled in just this way. Windows forgives a wrong capital letter,
    GitHub does not."""
    here = d.ROOT
    for part in path.split("/"):
        if part in ("", "."):
            continue
        if part not in names(here):
            return False
        here = here / part
    return True


def full(link, folder="", page=""):
    """A link inside the repository as a full address that a machine can fetch. Anything else stays as it is."""
    path, mark, part = link.partition("#")
    if re.match(r"[a-z][a-z0-9+.-]*:|//", link, re.I) or not (path or part):
        return link
    if not path:
        return d.PAGE_OF + page + mark + part
    path = posixpath.normpath(posixpath.join(folder, path))
    if path.startswith("../") or not (there(path) or path in MAY_BE_ABSENT or path in MAKES):
        return link  # not a link of this repository, for example brackets in a formula
    if path == "site" or path.startswith("site/") and path.endswith(".html"):
        return d.address(path[len("site/"):]) + mark + part
    if (d.ROOT / path).is_dir():
        return (d.REPO if path == "." else d.FOLDER_OF + path) + mark + part
    return (d.PAGE_OF if part else d.RAW) + path + mark + part


def links(text):
    """The targets of all Markdown links in a text."""
    return re.findall(r"\]\(([^()\s]+)\)", text)


def with_full_links(text, folder="", page=""):
    """The same Markdown with full addresses. What stands in code stays as it is."""
    pieces = re.split(r"(^```.*?^```[^\n]*$|`[^`\n]+`)", text, flags=re.S | re.M)
    for i in range(0, len(pieces), 2):
        pieces[i] = re.sub(r"\]\(([^()\s]+)((?:\s+\"[^\"]*\")?)\)",
                           lambda m: f"]({full(m.group(1), folder, page)}{m.group(2)})", pieces[i])
    return "".join(pieces)


def place(address):
    """The path in this repository that an address stands for, or None if it leads out of it."""
    address = unquote(re.split("[?#]", address)[0])
    for start in (d.RAW, d.PAGE_OF, d.FOLDER_OF):
        if address.startswith(start):
            return address[len(start):]
    if address.startswith(d.BASE):
        page = address[len(d.BASE):]
        return "site/" + page + ("index.html" if page.endswith("/") or not page else "")
    return None if re.match(r"[a-z][a-z0-9+.-]*:|//", address, re.I) else address


def absent(texts):
    """What the texts, given by name, lead to in this repository although it is not here: each path, and who names it."""
    missing = {}
    for name, text in texts.items():
        named = [a.rstrip(".,;:") for a in re.findall(r"https://[^\s\"'<>()\\`*|\]]+", text)]
        if name == "llms.txt":
            named += links(text)  # its short links too
        for path in sorted({place(a) for a in named} - {None}):
            if path not in MAKES and not there(path):
                missing.setdefault(path, []).append(name)
    return missing


# ---------------------------------------------------------------- the files

def llms():
    """llms.txt of the repository, with full addresses."""
    return with_full_links(re.sub(r"^Links without a host .*\n\n?", "", read("llms.txt"), flags=re.M))


def documents():
    """Title, path and text of each document of llms-full.txt that is here, with full addresses."""
    found = []
    for title, path in WHOLE:
        path = path.format(law=d.LAW.relative_to(d.ROOT).as_posix())
        if there(path) and len(text := with_dollars(read(path)).strip()) >= STUB:
            # The plain-text edition does not require Markdown hard-break spaces.
            text = re.sub(r"[ \t]+$", "", text, flags=re.M)
            found.append((title, path, with_full_links(text, posixpath.dirname(path), path)))
    return found


def llms_full():
    """The key documents in full, one after the other."""
    found = documents()
    out = [f"# {d.NAME}: the key documents in one file", "",
           "> This file holds the key documents of The Bounded Observer in full, one after the other, as plain Markdown. It is for "
           "language models, and for anyone who wants to search all of it at once. "
           f"This edition includes selected research through R601 on {d.in_words(d.READER_DAY)}. Dated studies retain their release dates. Independent review remains open.", "",
           f"[R601 · Three sign comparisons]({d.BASE}signs601.html) · [Numerical protocol]({d.PAGE_OF}{d.SIGNS_DRAFT}README.md) · [Finite-wave data]({d.RAW}{d.SIGNS_DRAFT}finite.txt) · [Independent calculation]({d.PAGE_OF}{d.SIGNS_DRAFT}Parity.md) · [Nonlinear initial data]({d.PAGE_OF}{d.SIGNS_DRAFT}Launch.md)", "",
           f"[R600 · A Room for a Record]({d.BASE}room600.html) · [Paper (PDF)]({d.PAGE_OF}{d.ROOM_PDF}) · [Conditional recovery theorem]({d.PAGE_OF}{d.ROOM_DRAFT}Room.md) · [Gravitating material]({d.PAGE_OF}{d.READER}Draft-R595/Material.md)", "",
           f"[R575–R601 collection]({d.PAGE_OF}{d.READER}README.md) · [Proof guide]({d.PAGE_OF}proofs/relay601.md) · [Study files and checks]({d.RAW}{d.READER_STUDIES})", "",
           "The six-way sign test is a numerical prediction for linear response in a chosen model. Its three adaptive comparisons require a reference and calibrated phases. Exact nonlinear initial data leave the final response error to be bounded. The inverse-volume recovery result assumes projected dynamics and joint recovery.", "",
           f"[R574 · Five ticks]({d.PAGE_OF}{d.RETURNS_DRAFT}Monitor.md) · [Paper (PDF)]({d.PAGE_OF}{d.RETURNS_PDF}) · [Proposed test]({d.PAGE_OF}{d.RETURNS_DRAFT}Run.md) · [Circuits]({d.FOLDER_OF}{d.RETURNS_DRAFT}circuits)", "",
           f"[R573 · Four bits and a ruler]({d.PAGE_OF}{d.ODDS_DRAFT}README.md) · [Paper (PDF)]({d.PAGE_OF}{d.ODDS_PDF}) · [R573 review files (ZIP)]({d.RAW}{d.ODDS_REVIEW})", "",
           f"[R573–R574 guide]({d.PAGE_OF}{d.RETURNS}README.md) · [Proof guide]({d.PAGE_OF}proofs/relay574.md) · [Files and checks]({d.RAW}{d.RETURNS_STUDIES}) · [Review files (ZIP)]({d.RAW}{d.RETURNS_REVIEW})", "",
           f"[R572 · One scale per vertex]({d.PAGE_OF}{d.SCALES}README.md) · [Paper (PDF)]({d.PAGE_OF}{d.SCALES_PDF}) · [Proof guide]({d.PAGE_OF}proofs/relay572.md) · [Files and checks]({d.RAW}{d.SCALES_STUDIES}) · [Review files (ZIP)]({d.RAW}{d.SCALES_REVIEW})", "",
           f"[R571 · The Missing Record]({d.PAGE_OF}{MARKS571}README.md) · [Paper (PDF)]({d.PAGE_OF}{DRAFT571}paper/The-Missing-Record.pdf) · [Review files (ZIP)]({d.RAW}papers/Bounded-Observer-R571-review.zip)", "",
           f"[Browse R554–R570]({d.BASE}records570.html) · [R554–R570 study files and checks]({d.RAW}{d.CAPACITY_STUDIES}) · [Proof guide]({d.PAGE_OF}proofs/relay554.md)", "",
           f"[Browse R546–R553]({d.BASE}records553.html) · [R546–R553 study files and checks]({d.RAW}{d.FLAG_STUDIES}) · [Proof guide]({d.PAGE_OF}proofs/relay546.md)", "",
           f"[Follow Daniel on GitHub]({d.PROFILE}) · [Upstream software casebook]({d.PAGE_OF}branches/computing/Contributions.md)", "",
           f"[Browse R501–R545]({d.BASE}records545.html) · [R501–R545 study files and checks]({d.RAW}{d.PATH_STUDIES})", "",
           f"[Browse R452–R500]({d.BASE}records500.html) · [R412–R500 study files and checks]({d.RAW}{d.STUDIES})", "",
           f"Author: {d.AUTHOR}, ORCID {d.ORCID.rsplit('/', 1)[1]}, Independent Researcher, Melbourne, Australia. "
           f"Repository: {d.REPO}. Site: {d.BASE}. A short guide with links: {d.BASE}llms.txt. Text: CC BY 4.0.", "",
           d.MADE, "",
           "Marks: [P] proved, by machine or on paper. [Lean] proved, and checked by machine. [D] worked out, awaiting a check. [H] a "
           "bet, with a test and a way to lose. [F] failed, and kept visible.", "",
           "In this file:", ""]
    out += [f"{n}. {title} ({path})" for n, (title, path, _) in enumerate(found, 1)]
    for n, (title, path, text) in enumerate(found, 1):
        out += ["", "=" * 100, "", f"# Document {n} of {len(found)}: {title}", "",
                f"Source: {d.PAGE_OF}{path}", f"As plain text: {d.RAW}{path}", "", "=" * 100, "", text]
    return "\n".join(out) + "\n"


def sitemap():
    """Every page of the site, and the papers as PDF in site/read/."""
    front, pages, reading, philosophy = [], [], [], []
    found = [*d.SITE.rglob("*.html"), *d.SITE.rglob("*.pdf")]
    # Sorted as plain text, because paths sort in another way on Windows than on Linux.
    for page in sorted((file.relative_to(d.SITE).as_posix() for file in found), key=lambda p: (p.endswith(".pdf"), p)):
        file = d.SITE / page
        address = d.BASE + quote(d.address(page)[len(d.BASE):])
        head = ""
        if file.suffix == ".html":
            head = re.split(r"</head\s*>", file.read_text(encoding="utf-8"), maxsplit=1, flags=re.I)[0]
            own = d.Own(head)
            if "noindex" in own.meta.get("robots", "") or not (own.canonical or address).startswith(d.BASE):
                continue
        if page.startswith("pictures/") or page in ("library.html","evidence.html","nobody-outside.html"):
            continue
        if page.startswith("philosophy/"):
            day, group = d.newest_day(*(p.name for p in (d.ROOT / "philosophy/editions").iterdir())), philosophy
        elif page.startswith("read/"):
            day, group = d.newest_day(page, re.sub(r"(20\d\d)/(\d\d)/(\d\d)", r"\1-\2-\3", head)) or d.NEWEST, reading
        else:
            day, group = d.changed(page), front if page == "index.html" else pages
        group.append(f"  <url>\n    <loc>{address}</loc>\n" + (f"    <lastmod>{day}</lastmod>\n" if day else "") + "  </url>\n")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(front + pages + reading + philosophy) + "</urlset>\n")


def robots():
    return f"""# The Bounded Observer. Everything here may be read, indexed, quoted and used to answer questions.
#
# This is the site of a project, and it lives in a folder of its host. Crawlers ask for robots.txt only at the
# root of a host, and only there does it count. This copy tells whoever looks that nothing is closed, and where
# the map of the site is.
#
# A guide for language models: {d.BASE}llms.txt
# The key documents in one file: {d.BASE}llms-full.txt

User-agent: *
Allow: /

Sitemap: {d.BASE}sitemap.xml
"""


MAKES = {"site/robots.txt": robots, "site/llms.txt": llms, "site/llms-full.txt": llms_full, "site/sitemap.xml": sitemap}


# ---------------------------------------------------------------- the records for reference managers

def slips(text):
    """The numbers of the lines of a CFF file that leave the simple YAML which ours keeps to: keys, lists, plain or quoted
    values, and folded text. Python brings no YAML reader, and a file that cannot be read loses its button on GitHub."""
    wrong, folded = [], None
    for n, line in enumerate(text.splitlines(), 1):
        depth = len(line) - len(line.lstrip(" "))
        if folded is not None and (depth > folded or not line.strip()):
            continue  # folded text may hold anything
        form = re.fullmatch(r' *(?:- )?(?:[a-z][a-z-]*:(?: |$))?("(?:[^"\\]|\\.)*"|>-|[A-Za-z0-9](?:(?!:(?: |$)| #).)*)?', line)
        folded = depth if form and form.group(1) == ">-" else None
        if not form or depth % 2:
            wrong.append(n)
    return wrong


def disagreements():
    """Whether CITATION.cff, codemeta.json and .zenodo.json can be read, have what they need, and say the same."""
    wrong, orcid = [], d.ORCID.rsplit("/", 1)[1]
    title, day = d.PAPERS["one-law.html"]["paper"], d.LAW.name[-10:]
    cff = read("CITATION.cff")
    wrong += [f"CITATION.cff, line {n}, may not be readable: look at its quotes, colons, tabs and indentation" for n in slips(cff)]
    cited = re.search(r"^preferred-citation:\n((?: .*\n|\n)+)", cff + "\n", re.M)
    cited = cited.group(1) if cited else ""
    if not re.search(r"^cff-version: 1\.2\.0$", cff, re.M):
        wrong.append("CITATION.cff is not in version 1.2.0 of its format")
    wrong += [f"CITATION.cff lacks {key}" for key in ("message", "title", "authors") if not re.search(f"^{key}:", cff, re.M)]
    wrong += [f"CITATION.cff lacks {key} under preferred-citation" for key in ("type", "title", "authors")
              if not re.search(f"^  {key}:", cited, re.M)]
    if not re.search(f'^date-released: "{d.NEWEST}"$', cff, re.M):
        wrong.append(f"CITATION.cff does not carry the day of the newest release, {d.NEWEST}")
    if not re.search(f'^  date-released: "{day}"$', cited, re.M):
        wrong.append(f"CITATION.cff does not date the main paper {day}")
    texts = {"CITATION.cff": cff}
    for name, keys in (("codemeta.json", ("@context", "@type", "name", "description", "author", "license", "codeRepository")),
                       (".zenodo.json", ("title", "description", "creators", "keywords", "license", "upload_type",
                                         "related_identifiers"))):
        texts[name] = read(name)
        try:
            data = json.loads(texts[name])
        except ValueError as error:
            wrong.append(f"{name} cannot be read: {error}")
            continue
        wrong += [f"{name} lacks {key}" for key in keys if not data.get(key)]
        if data.get("dateModified", d.NEWEST) != d.NEWEST:
            wrong.append(f"{name} does not carry the day of the newest release, {d.NEWEST}")
    for name, text in texts.items():
        wrong += [f"{name} does not name {what}" for what in (orcid, title) if what not in text]
    return wrong


# ---------------------------------------------------------------- run

def main(check):
    old, wrong = [], []

    def settle(path, new):
        file = d.ROOT / path
        now = file.read_bytes().decode("utf-8") if file.exists() else None
        if now is not None and now.replace("\r\n", "\n") == new.replace("\r\n", "\n"):
            return
        old.append(path)
        if not check:
            file.write_bytes(new.encode("utf-8"))

    texts = {name: read(name) for name in ["llms.txt", *RECORDS]} | {path: text for _, path, text in documents()}
    for file in sorted(d.SITE.glob("*.html")):
        text = file.read_bytes().decode("utf-8")
        new = d.put(text, file.name)
        texts[f"site/{file.name}"] = re.split(r"</head\s*>", new, maxsplit=1, flags=re.I)[0]
        if file.name not in BUILT_BY:
            settle(f"site/{file.name}", new)
        elif new != text:
            wrong.append(f"site/{file.name} does not carry its present tags. Run site/{BUILT_BY[file.name]} first.")
        if 'name="description"' not in new:
            print(f"Note: site/{file.name} has no description. Give it one in its head.")
    for path, namers in absent(texts).items():
        if path in MAY_BE_ABSENT:
            print(f"Note: {path} is not here yet, though it is named in {', '.join(namers)}.")
        else:
            wrong.append(f"{path} is not here, though it is named in {', '.join(namers)}.")
    wrong += disagreements()
    for path, make in MAKES.items():
        settle(path, make())

    if old:
        print(("Out of date: {}. Run site/build_discovery.py." if check else "Written: {}.").format(", ".join(old)))
    for line in wrong:
        print(line)
    if not old and not wrong:
        print("Nothing to change.")
    # A slip fails the tests (--check). It does not keep the site from going online.
    return 1 if check and (old or wrong) else 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv[1:]))
