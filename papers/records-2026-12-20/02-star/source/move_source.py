"""Move a fixed integrated source while keeping the probe radius at one.
Off-equilibrium snapshots of the same radial model. No mass-radius fit.
"""
import csv
from math import pi,fsum
from web_star import field


def run(label,a,b,Q,m):
    # H is shell width. Fine readout needed to resolve differences of areas.
    H=1/Q
    J=64*Q*Q
    unit=H/J
    q=unit**2
    occ=[0]*(3*Q//2)
    lo,hi=round(a*Q),round(b*Q)
    # Exactly the same integer total for each profile (cumulative allocation).
    target=round(m/q)
    den=hi**3-lo**3
    for i in range(lo,hi):
        occ[i]=((target*((i+1)**3-lo**3))//den-(target*(i**3-lo**3))//den)
    assert sum(occ)==target
    masses=[k*q for k in occ]
    # Calculate this first and without using the field, clock or storage.
    prediction=-8*pi*fsum(x*.5*max(1-((i+.5)*H)**2,0.) for i,x in enumerate(masses))
    model=field(H,masses)
    ps=model["ps"]
    # Face at coordinate 1, with no source in the adjacent cells.
    face=ps[Q-1]+(ps[Q]-ps[Q-1])*.5*(Q+.5)/Q
    face_tick=round(J*face**2)
    open_bits=round(4*pi*(Q*face_tick)**2)-occ[Q-1]
    area=open_bits*unit**2
    volume=fsum((4*pi/3)*(3*i*i+3*i+1)*(unit*round(J*ps[i]**2))**3
                for i in range(Q))
    # Area minus the area of a flat ball of the same measured volume.
    deficit=area-4*pi*(3*volume/(4*pi))**(2/3)
    nominal=4*pi*face**4
    truevol=fsum((4*pi/3)*(3*i*i+3*i+1)*H**3*ps[i]**6 for i in range(Q))
    direct=nominal-4*pi*(3*truevol/(4*pi))**(2/3)
    return dict(profile=label,Q=Q,source=target*q,area=area,volume=volume,prediction=prediction,
                measured=deficit,unrounded=direct,error_per_mass=(deficit-prediction)/m,
                relative_error=deficit/prediction-1 if prediction else None)


def main():
    rows=[]
    for Q in (256,512,1024):
        for m in (.01,.001,.0001):
            for label,a,b in (("inner",.125,.375),("outer",.625,.875),("outside",1.125,1.375)):
                r=run(label,a,b,Q,m)
                rows.append(r)
                if Q==1024:
                    print(f"{label:7} source={m:.4g} predicted {r['prediction']:.9f} "
                          f"measured {r['measured']:.9f} unrounded {r['unrounded']:.9f}")
                if label=="outside": assert abs(r['unrounded'])<1.e-10 and abs(r["measured"])<1.e-10
                if m==.0001 and Q==1024 and label!="outside": assert abs(r["relative_error"])<.003
    with open("move.csv","w",newline="") as f:
        writer=csv.DictWriter(f,list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print("PASS  27 snapshots. Prediction uses bare counts before the nonlinear solve.")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Use assertions")
    main()
