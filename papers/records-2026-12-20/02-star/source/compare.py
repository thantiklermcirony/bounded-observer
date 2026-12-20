"""Independent continuum cross-check and finite-resolution diagnostics."""
from elastic_star import elastic
from web_star import network
from tov import CENTERS,tov
from math import pi
import csv


def save(filename,rows):
    with open(filename,'w',newline='',encoding='utf8') as f:
        wr=csv.DictWriter(f,list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)


def compare():
    reference={nc:tov(nc) for nc in CENTERS}
    runs=[]
    for h in (0.0004,0.0002,0.0001):
        err=[]
        for nc,ref in reference.items():
            trial=elastic(nc,h)
            ctrl=elastic(nc,h,pressure=0)
            bad=ctrl['adjoint_mass']/ctrl['M']-1
            for key in ref:
                rel=trial[key]/ref[key]-1
                runs.append(dict(step=h,nc=nc,quantity=key,elastic=trial[key],TOV=ref[key],
                                 relative_error=rel,control_mass_mismatch=bad))
                err.append(abs(rel))
            if h==.0002:
                print(f"nc={nc:.2f} negative-control adjoint mass mismatch={bad:.7%}")
        print(f"Elastic step {h:.4g}, TOV .0002, largest relative difference of 30: {max(err):.6g}")
        assert max(err)<5e-8
    save("comparison.csv",runs)
    finite=[]
    for nc,ref in reference.items():
        for steps in (32,64,128,256,512,1024):
            sim=network(nc,steps,perturb=True,details=True)
            cells=sim.pop("cells")
            if nc==.2 and steps==512: save("example-shells.csv",cells)
            errs={f"rel_{k}":sim[k]/ref[k]-1 for k in ref}
            finite.append(dict(nc=nc,steps=steps,**sim,**errs))
    save("finite.csv",finite)
    for n in (32,64,128,256,512,1024):
        rows=[r for r in finite if r['steps']==n]
        print("steps",n,"max abs relative errors",*(f"{k}={max(abs(x['rel_'+k]) for x in rows):.4g}" for k in reference[.2]))
        if n==1024:
            assert max(abs(x['rel_'+k]) for x in rows for k in reference[.2])<.01
    print("max derivative error across 30 networks",max(abs(x["marginal_fd"]-x["marginal_pred"]) for x in finite))
    print("max flux discrepancy",max(x["flux_error"] for x in finite))
    # Independently perturb the central density along the family. The exterior
    # surface value is the injection price when the bare particle cost is 1.
    for nc in CENTERS:
        s=nc*1.e-4
        a,b=elastic(nc+s),elastic(nc-s)
        slope=(a["M"]-b["M"])/(a["baryons"]-b["baryons"])
        assert abs(slope-reference[nc]["Ns"])<2.e-6
        print(f"family check n={nc} dM/dB={slope:.9f} Ns={reference[nc]['Ns']:.9f}")
    print("PASS")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Use assertions")
    compare()
