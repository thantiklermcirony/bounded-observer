"""Read-only checks of the clock-control follow-up. Use --full for the 12-mode run."""
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys

here = Path(__file__).resolve().parent
if not __debug__ or sys.argv[1:] not in ([], ["--full"], ["--portable"]):
    raise SystemExit("Use python -B verify.py [--full | --portable] with assertions enabled.")
inventory = {}
for row in (here/"MANIFEST.sha256").read_text(encoding="utf8").splitlines():
    digest, name = row.split("  ")
    assert name==Path(name).name and name not in inventory
    assert hashlib.sha256((here/name).read_bytes()).hexdigest() == digest
    inventory[name]=digest
report = (here/"Proof-audit.txt").read_text(encoding="utf8")
dep=here.parent/"from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean"
digest=hashlib.sha256(dep.read_bytes().replace(b"\r\n",b"\n")).hexdigest()
assert "FromInside/FromTheLaw.lean LF SHA256 "+digest in report
for module, count in [("GapControl",9),("Balance",14),("Locality",3),("Pressure",3),("Fronts",8),("Resolution",16),("Registers",5),("Rooms",8),("Signature",16),("Pulse",10),("Relay",11),("BitRecord",5),("Walk",6),("Passive",14),("QuietSpace",12),("TwoMeters",14),("Duration",12),("Motion",14),("LightCone",26),("ReturnTest",15),("LocalSignal",22),("MetricBody",24),("TwoDelays",8),("ClosedRead",17),("Diamond",25),("RouteLaw",18),("LawPaths",24),("Balances",16),("FieldLaw",15),("SkyRecord",15),("AreaCorrection",20),("TripleFlight",12),("WaveSources",7),("RoomRead",17),("Question",9),("SelfMap",14),("Copies",21),("SlowClock",36)]:
    src = module+".lean"
    text = (here/src).read_text(encoding="utf8")
    names = re.findall(r"^theorem (\w+)",text,re.M)
    assert src+"   SHA256 "+inventory[src]+"\n"+str(count)+" named theorems, compiler exit 0" in report
    assert len(set(names))==len(names)==count
    for name in names:
        prefix = "'"+module+"."+name+"' "
        out, = [line[len(prefix):] for line in report.splitlines() if line.startswith(prefix)]
        if out=="does not depend on any axioms":
            continue
        vals = re.fullmatch(r"depends on axioms: \[(.+)\]",out)
        assert vals and set(vals[1].split(", ")) <= {"propext","Quot.sound","Classical.choice"}
assert "Total named theorems checked = 541" in report
for doc in ["README.md","BALANCE.md","FRONTS.md","Box.md","Reach.md","Streams.md","STABILITY.md","MEMORY.md","RESOLUTION.md","Grouping.md","Coarse.md","Match.md","FACES.md","FaceMap.md","FaceGeometry.md","FaceStream.md","ROOMS.md","Scope.md","Quantum.md","Movers.md","WAVES.md","CutsAudit.md","Conserve.md","ORDER.md","DISPERSION.md","Quanta.md","Strip.md","Shift.md","Reader.md","ORIENTATION.md","Pulse.md","FreeCircuit.md","Meter.md","Relay.md","Ray.md","Array.md","Quiet.md","LocalTensor.md","Range.md","Sector.md","Passive.md","Sampled.md","Witness.md","Tides.md","Tolerance.md","QuietSpace.md","Curl.md","Actuator.md","Radiate.md","Soft.md","Pair.md","Observed.md","Stores.md","EchoClock.md","Window.md","Reserve.md","Drive.md","ParityRead.md","ClockCost.md","Mass.md","BalanceSheet.md","Recoil.md","CausalMeter.md","Polarize.md","Charge.md","LightTest.md","TensorChoice.md","Sweep.md","ReturnTest.md","LiveTest.md","FiniteNull.md","Fixture.md","Outside.md","SharedClock.md","FreeCenter.md","RadialMatter.md","PressurePort.md","LocalSignal.md","LineTest.md","ClockInterval.md","Onboard.md","Mobile.md","Background.md","MetricBody.md","TwoShell.md","Operational.md","Sealed.md","ShellMotion.md","Reference.md","TensorBody.md","RadialEnergy.md","MixedSignal.md","Diamond.md","MoversAgree.md","Reciprocal.md","Collision.md","Radar.md","CrossRead.md","Shear.md","FourWays.md","ChargeRoutes.md","Inertial.md","OpenTest.md","LawPaths.md","Reversal.md","Realize.md","HiddenMass.md","InsideRig.md","Measured.md","OnShell.md","Drift.md","JointLaw.md","MatterInput.md","MatterLight.md","FieldError.md","ConeLight.md","MixedWave.md","BoundStars.md","TwoSkies.md","SkyPause.md","SkyWaves.md","SixRates.md","SirenData.md","TideHistory.md","HiddenMode.md","TransferAccess.md","WorkAccess.md","AreaNotice.md","AreaRuns.md","AreaReview.md","AreaDepth.md","EnergyTransport.md","ElectronFlight.md","FiniteShift.md","RecoilBox.md","SourceBox.md","WaveSources.md","CoupledPatch.md","ClosedRoom.md","MaterialRead.md","OneSign.md","Question.md","SelfMap.md","ChargeMemory.md","Copies.md","SlowClock.md","TravellingSource.md"]:
    md=(here/doc).read_text(encoding="utf8")
    for line in md.splitlines():
        if line.startswith("[") and " · " in line and "](" in line:
            assert line.count("[")==line.count("]"), (doc,line)
    for s in re.findall(r"\]\(([^ )]+)\)",md):
        if not s.startswith(("https://","http://")):
            assert (here/s.split("#",1)[0]).is_file(), s
out = subprocess.check_output([sys.executable,"-B","ticks.py"],cwd=here)
assert out.replace(b"\r\n",b"\n") == (here/"ticks.txt").read_bytes()
print("Clock controls, local links, exact ticks and 541 saved theorem reports passed.",flush=True)
# The Pages build uses standard Python. It checks all saved bytes above
# and reruns the standard-library examples. The ordinary and --full
# commands additionally execute the numerical studies.
portable = "--portable" in sys.argv
numeric = {"Dispersion", "Orientation", "Reader", "EchoClock", "BoundStars",
           "EnergyTransport", "WaveSources", "MaterialRead", "OneSign",
           "Question", "Copies", "SlowClock", "FiniteClock", "TravelClock"}
if portable:
    print("Pages replay uses standard Python. For AreaCheck and these numerical runs use --full:", sorted(numeric), flush=True)
for stem in ["reach","growth","stability","resolution","grouping","memory","coarse","Match","FaceStream","FaceGeometry","corners","rooms","Movers","Quantum","waves","CutsAudit","Conserve","Order","Quanta","Dispersion","Orientation","Strip","Shift","Reader","Pulse","Plane","FreeCircuit","Meter","Relay","Ray","Array","Quiet","LocalTensor","Range","Sector","Passive","Sampled","Witness","Tides","Tolerance","QuietSpace","Curl","Actuator","Radiate","Soft","Pair","Observed","Stores","EchoClock","Window","Reserve","Drive","ParityRead","ClockCost","Mass","BalanceSheet","Recoil","CausalMeter","Polarize","Charge","LightTest","TensorChoice","Sweep","ReturnTest","LiveTest","FiniteNull","Fixture","Outside","SharedClock","FreeCenter","RadialMatter","PressurePort","LocalSignal","LineTest","ClockInterval","Onboard","Mobile","Background","MetricBody","TwoShell","DelayCircuit","Operational","Sealed","ShellMotion","Reference","TensorBody","RadialEnergy","MixedSignal","HistoryCircuit","Diamond","MoversAgree","Reciprocal","Collision","Radar","Shear","FourWays","ChargeRoutes","Inertial","OpenTest","Reversal","Realize","InsideRig","Measured","OnShell","Drift","JointLaw","MatterInput","MatterLight","ConeLight","MixedWave","BoundStars","TwoSkies","SkyPause","SkyWaves","SixRates","SirenData","TideHistory","HiddenMode","TransferAccess","WorkAccess","AreaRuns","AreaDepth","EnergyTransport","FiniteShift","RecoilBox","SourceBox","WaveSources","CoupledPatch","ClosedRoom","MaterialRead","OneSign","Question","SelfMap","Copies","SlowClock","FiniteClock","TravelClock"]:
    if portable and stem in numeric:
        continue
    out = subprocess.check_output([sys.executable,"-B",stem+".py"],cwd=here)
    assert out.replace(b"\r\n",b"\n")== (here/(stem+".txt")).read_bytes(),stem
# Numerical entropy displays depend on the linear algebra library.
# Require every named test and its assertions even if the final digits differ.
if not portable:
    area = subprocess.check_output([sys.executable,"-B","AreaCheck.py"],cwd=here).decode("utf8")
    def labels(report):
        return [line.split(":",1)[0] for line in report.splitlines() if line.startswith("PASS  ")]
    saved=(here/"AreaCheck.txt").read_text(encoding="utf8")
    assert len(labels(saved))==34 and labels(area)==labels(saved)
    assert area.splitlines()[-1]==saved.splitlines()[-1] and 'FAIL  ' not in area
# The deposited bytes above must match the SHA-256 inventory exactly.
# The platform math library can change the last printed digits of asin.
# On regenerated copies, tolerate only those last bits in angle arguments.
from math import isfinite, ulp
rotation = re.compile(rb'(?m)^(?:p|rx|ry)\((-?\d+(?:\.\d+)?(?:e[+-]?\d+)?)\) q\[\d+\];$')
def compare_circuit(actual, saved, name):
    # Mask only the numeric span to keep gate, qubit and ordering checks exact.
    def shape(raw):
        return rotation.sub(lambda m: m[0].replace(b'('+m[1]+b')', b'(@)'), raw)
    assert shape(actual) == shape(saved), (name, 'instructions differ')
    for i, (a,b) in enumerate(zip(rotation.findall(actual), rotation.findall(saved), strict=True)):
        x,y = float(a), float(b)
        assert isfinite(x) and isfinite(y) and abs(x-y) <= 8*ulp(y), (name, i, a, b)

from tempfile import TemporaryDirectory
with TemporaryDirectory() as temp:
    export = Path(temp)/"circuits"
    subprocess.check_output([sys.executable,"-B","DelayCircuit.py","--write",str(export)],cwd=here)
    circuits = list(export.glob("*.qasm"))
    assert len(circuits)==12
    for src in circuits:
        assert src.name in inventory
        compare_circuit(src.read_bytes(), (here/src.name).read_bytes(), src.name)
print("Twelve delay circuits checked against the archived gate sequence and angles.",flush=True)
with TemporaryDirectory() as temp:
    export = Path(temp)/"history"
    subprocess.check_output([sys.executable,"-B","HistoryCircuit.py","--write",str(export)],cwd=here)
    circuits = list(export.glob("op_*.qasm"))
    assert len(circuits)==11
    for src in circuits:
        assert src.name in inventory
        compare_circuit(src.read_bytes(), (here/src.name).read_bytes(), src.name)
print("Eleven adjacent comparison circuits checked against the archived gate sequence and angles.",flush=True)
from memory import settings, ideal, read
counts=read(here/"synthetic-memory.csv")
for key in settings():
    y,n=counts[key]
    assert n==32768 and y==n*ideal(key)
score_run=subprocess.check_output([sys.executable,"-B","memory.py","synthetic-memory.csv"],cwd=here)
assert b"upper score=0.032458" in score_run and b"Below 0.08" in score_run
print("Geometry, stability, resolution, gas counterexample, face tests, controller, clock orders, waves, reciprocity, pulses, circuit and detector checks, quantum checks, dispersion and synthetic trial controls passed.",flush=True)
if "--full" in sys.argv:
    for stem in ["streams","fronts","twins","box","joint","timing"]:
        out = subprocess.check_output([sys.executable,"-B",stem+".py"],cwd=here)
        assert out.replace(b"\r\n",b"\n")== (here/(stem+".txt")).read_bytes(),stem
        print(stem, "matched the recorded run.", flush=True)
    subprocess.run([sys.executable,"-B","test_gap.py"],cwd=here,check=True,
                   env=dict(os.environ,PYTHONUTF8="1"))
