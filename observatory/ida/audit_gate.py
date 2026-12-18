"""Read-only synthetic tests for IDA Live 0.10.0. Requires Python 3.10+ and NumPy.

    python -B audit_gate.py /path/to/apps/ida-live
    python -B audit_gate.py --app /path/to/apps/ida-live

Use a trusted IDA checkout. This imports its Python code. No user data, devices,
saved sessions, settings files or network services are used. All inputs are
synthetic. A reproduced discrepancy describes the software under test.
"""
import argparse
import math
from pathlib import Path
import sys
from unittest.mock import patch

sys.dont_write_bytecode = True


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def load_app(folder):
    sys.path.insert(0, str(folder))
    # IDA's config module normally ensures a preferences directory exists
    # during import. Suppress that filesystem side effect for this audit.
    with patch.object(Path, 'mkdir', return_value=None):
        from ida_live import config, geometry, state
        from ida_live.analysis import common, gate
    for mod in (config, geometry, state, common, gate):
        check(Path(mod.__file__).resolve().is_relative_to(folder),
              f"Wrong module origin: {mod.__file__}")
    return config, geometry, state, common, gate


def synthetic_table(common, **columns):
    t = object.__new__(common.Table)
    t.cols = columns
    t.n = len(columns["t"])
    return t


def map_comparison(np, geometry, common, gate):
    # Four sessions. Twenty disjoint five-second windows per session.
    # Labels repeat 0,1,1,0. In class 1, alternate +1 and -1 on the beta axis.
    # These are inputs to the map after smoothing. The other axes are zero.
    labels = [0, 1, 1, 0] * 5
    tau = np.arange(20*len(labels),dtype=float)/4
    angles = [math.pi/2, 0, math.pi, 3*math.pi/2]
    point = {}
    for r in (-1,0,1):
        args = [0,r,0,0]
        a = geometry.compose(args, angles, "mobius_chain")
        b = geometry.compose(args, angles, "euclidean_tangent")
        check(abs(a-b) < 1e-14, "The maps must coincide on this axis.")
        point[r] = a,b
    pts = [point[y*(-1)**k] for y in labels for k in range(20)]
    a,b = (np.array(v) for v in zip(*pts))
    d = np.array([geometry.rapidity(z) for z in a])
    flat_d = np.array([geometry.rapidity(z) for z in b])
    zeros = np.zeros(len(tau))
    original,matched = [],[]
    for s in range(4):
        session = object.__new__(common.Session)
        session.name,session.t_start = f"toy{s}",0
        session.events = [dict(kind="answer",question="probe",
                               answer="drifting" if y else "aware",t_prompt=5*(i+1))
                          for i,y in enumerate(labels)]
        session.state = synthetic_table(common,t=tau,clean=zeros+1,x=a.real,y=a.imag,
                                        d=d,euc_x=b.real,euc_y=b.imag)
        session.features = synthetic_table(common,t=tau,blink=zeros,motion=zeros,alpha_theta=zeros)
        rows,dropped = gate.probe_rows(session,5)
        check(dropped==0 and len(rows)==20, "Unexpected probe exclusion.")
        for i,row in enumerate(rows):
            original.append(row)
            # Recompute M3 on the same ticks, averaging per-tick radii like M2.
            mask = session.state.window(5*i,5*(i+1)) & (session.state["clean"]==1)
            matched.append({**row,"euc_d":float(flat_d[mask].mean())})
    raw = gate.evaluate(original)
    fair = gate.evaluate(matched)
    print("One-axis check, 80 synthetic probes across four sessions")
    print("  AUC as implemented",raw)
    print("  AUC with matched temporal aggregation",fair)
    check(raw["M2 map"]==1 and raw["M3 flat"]==0.5 and
          fair["M2 map"]==fair["M3 flat"]==1,
          "Expected the aggregation discrepancy of version 0.10.0.")


def common_mask(gate):
    # The two scores agree wherever both exist. The incomplete score is
    # missing on the difficult half of each session. Labels remain balanced.
    cases = []
    for s in range(4):
        for i,y in enumerate([0,1,1,0]*10):
            val = float(y if i<20 else 1-y)
            cases.append(dict(session=f"toy{s}",y=y,d=val,
                              alpha_theta=val if i<20 else float("nan")))
    models = {"complete":["d"], "partial":["alpha_theta"]}
    shared = [r for r in cases if math.isfinite(r["alpha_theta"])]
    raw = gate.evaluate(cases,models)
    fair = gate.evaluate(shared,models)
    print("Missingness check, scores identical on all 80 shared rows")
    print("  AUC using separate masks (160 and 80 rows)",raw)
    print("  AUC using the same 80 rows",fair)
    check(raw=={"complete":0.5,"partial":1.0} and fair=={"complete":1.0,"partial":1.0},
          "Expected the separate-mask discrepancy of version 0.10.0.")


def memory(config, state):
    # The declared numbers mirror maps/default.json. They are included here so
    # the audit need not read app settings, saved maps or session files.
    smap = state.StateMap(name="default", kappa=.5, composition="mobius_chain",
          axes=[state.Axis(name,angle) for name,angle in
                (("alpha_tp",90),("beta",0),("theta_af",180),("aperiodic",270))])
    reference = state.FrozenReference(dict.fromkeys(smap.features,0.0),
                                      dict.fromkeys(smap.features,1.0),100,"synthetic")
    tracks = []
    for start in (0.0,2.0):
        engine = state.StateEngine(smap, reference, config.DEFAULTS)
        track = []
        for step in range(7):
            z = (0,start,start,0) if step==0 else (2.2,0,0,0)
            row = engine.update(step/4,dict(zip(smap.features,z)),{"quality":["good"]*4})
            check(row["clean"] and row["calibrated"],"Synthetic input was rejected.")
            track.append(row)
        tracks.append(track)
    left,right = tracks
    print("History check, default axes, six identical subsequent updates")
    for name,track in zip(("A","B"),tracks):
        print(f"  {name} initial d={track[0]['d']:.12g}  final d={track[-1]['d']:.12g}"
              f"  final residue={track[-1]['residue']:.12g}")
    check(all(t[0]["d"]<1e-12 and t[0]["residue"]==0 for t in tracks),
          "The initial points should agree within roundoff.")
    check(left[0]["z"]!=right[0]["z"],"Expected distinct retained state.")
    check(math.isclose(left[-1]["d"],.5803967919848838,abs_tol=1e-12,rel_tol=0)
          and math.isclose(right[-1]["d"],.6442715334455005,abs_tol=1e-12,rel_tol=0)
          and left[-1]["residue"]==0<right[-1]["residue"],
          "Expected trajectories on opposite sides of the 0.6 dead band.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("path",nargs="?",type=Path)
    p.add_argument("--app",type=Path,help="Path to the trusted apps/ida-live folder")
    args = p.parse_args()
    if (args.path is None)==(args.app is None):
        p.error("Supply a single app folder as a positional path or with --app.")
    folder = (args.path or args.app).resolve()
    if not (folder/"ida_live"/"analysis"/"gate.py").is_file():
        p.error("The supplied folder must contain ida_live/analysis/gate.py.")
    import numpy as np
    config,geometry,state,common,gate = load_app(folder)
    map_comparison(np,geometry,common,gate)
    common_mask(gate)
    memory(config,state)
    print("Reproduced three software checks. No human measurements or trial outcomes.")


if __name__=="__main__":
    main()
