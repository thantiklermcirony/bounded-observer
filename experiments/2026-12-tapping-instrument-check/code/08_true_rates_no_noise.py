# Cell 127 of the session notebook, as run on 15 December 2026. Cells share one Python session and run in this order.
import numpy as np, pandas as pd, os, subprocess, shutil, time, pathlib
t0 = time.time()
assert A_ == 1.5
if "ratio_tab" not in globals():
    T_ = pd.read_csv("noise_clock_ratio_table.csv", index_col=0); ratio_tab = T_.values
    m_grid = np.array([0.5, 1.0, 2.0, 4.0, 9.0, 25.0, 100.0]); eta_grid = np.array([0.01, 0.1, 0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 4.5, 6.0])

# ---- the hot loop in C: one simulated trial per row (delta, Q, b_before, b_push, x0, push duration) ----
scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache" / "tapcheck"; scratch.mkdir(parents=True, exist_ok=True)
csrc = r'''
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static inline uint64_t splitmix(uint64_t *x){ uint64_t z=(*x+=0x9E3779B97F4A7C15ULL); z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31);}
typedef struct { uint64_t s[4]; int has; double spare; } rng_t;
static inline uint64_t rotl(const uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(rng_t*r){ const uint64_t res=rotl(r->s[1]*5,7)*9; const uint64_t t=r->s[1]<<17; r->s[2]^=r->s[0]; r->s[3]^=r->s[1]; r->s[1]^=r->s[2]; r->s[0]^=r->s[3]; r->s[2]^=t; r->s[3]=rotl(r->s[3],45); return res;}
static inline double uni(rng_t*r){ return ((double)(nxt(r)>>11)+0.5)*(1.0/9007199254740992.0);}
static inline double gauss(rng_t*r){ if(r->has){r->has=0; return r->spare;} double u1=uni(r),u2=uni(r); double rad=sqrt(-2.0*log(u1)); double s,c; sincos(6.283185307179586*u2,&s,&c); r->spare=rad*s; r->has=1; return rad*c;}
int main(int argc,char**argv){
  if(argc<8) return 2;
  double A=atof(argv[3]),dt=atof(argv[4]),prep=atof(argv[5]),post=atof(argv[6]); uint64_t seed=strtoull(argv[7],0,10);
  FILE*f=fopen(argv[1],"rb"); if(!f) return 3; fseek(f,0,SEEK_END); long sz=ftell(f); fseek(f,0,SEEK_SET); long N=sz/(6*sizeof(double));
  double*p=malloc(sz); if(fread(p,1,sz,f)!=(size_t)sz) return 4; fclose(f);
  unsigned char*out=malloc(2*N); long n1=(long)(prep/dt+0.5), n3=(long)(post/dt+0.5);
  #pragma omp parallel for schedule(dynamic,512)
  for(long i=0;i<N;i++){
    double delta=p[6*i],Q=p[6*i+1],bi=p[6*i+2],be=p[6*i+3],x=p[6*i+4],te=p[6*i+5];
    rng_t r; uint64_t sm=seed+0x632BE59BD9B4E019ULL*(uint64_t)(i+1); for(int j=0;j<4;j++) r.s[j]=splitmix(&sm); r.has=0; r.spare=0;
    double sq=sqrt(Q*dt); int valid=1;
    for(long k=0;k<n1;k++){ double s,c; sincos(x,&s,&c); x+=(delta+A*s-4.0*bi*s*c)*dt+sq*gauss(&r); if(fabs(x)>=2.2) valid=0; }
    long ke=(long)(te/dt+0.5);
    for(long k=0;k<ke+n3;k++){ double b=(k<ke)?be:bi; double s,c; sincos(x,&s,&c); x+=(delta+A*s-4.0*b*s*c)*dt+sq*gauss(&r); }
    out[2*i]=(fabs(x)>1.9); out[2*i+1]=valid;
  }
  f=fopen(argv[2],"wb"); fwrite(out,1,2*N,f); fclose(f); return 0; }
'''
(scratch/"trials.c").write_text(csrc)
have_c = shutil.which("gcc") is not None
if have_c:
    r = subprocess.run(["gcc", "-O3", "-march=native", "-fopenmp", "-o", str(scratch/"trials"), str(scratch/"trials.c"), "-lm"], capture_output=True, text=True)
    have_c = r.returncode == 0
    if not have_c: print("gcc failed:", r.stderr[:300])
print("C loop available:", have_c)

def c_trials(delta, Q, b_i, b_e, x0, te, seed, prep=3.0, post=5.0, dt=0.004):
    arr = np.c_[delta, Q, b_i, b_e, x0, te].astype(np.float64); arr.tofile(scratch/"in.bin")
    r = subprocess.run([str(scratch/"trials"), str(scratch/"in.bin"), str(scratch/"out.bin"), repr(A_), repr(dt), repr(prep), repr(post), str(seed)], env={**os.environ, "OMP_NUM_THREADS": "2"})
    assert r.returncode == 0, r.returncode
    o = np.fromfile(scratch/"out.bin", dtype=np.uint8).reshape(-1, 2); return o[:, 0].astype(bool), o[:, 1].astype(bool)

# ---- the same simulated people at every noise level ----
rng = np.random.default_rng(2026121507); n = 30
base = make_people(n, 0, 1.0); Qrel = base["Q"].copy()
omc = np.array([true_fold_tempo(base["delta"][i], base["kap"][i], base["om0"][i], 0) for i in range(n)])
bfun = lambda om, i: float(b_of(np.array(om), 0, base["kap"][i], base["om0"][i]))
prep_off = 0.75; depths = [0.1, 0.3, 0.5]
rows = []
for i in range(n):
    bi = bfun(omc[i]-prep_off, i); s_i, u_i = fixed_points(base["delta"][i], bi); lam_i = true_rate(base["delta"][i], bi)
    for D in depths:
        bm = bfun(omc[i]-D, i); s_m, u_m = fixed_points(base["delta"][i], bm); lam_m = true_rate(base["delta"][i], bm)
        Tdet = (2/lam_m)*2*np.arctan(lam_i/lam_m)
        rows.append(dict(person=i, depth=D, delta=base["delta"][i], b_i=bi, b_e=bfun(omc[i]+D, i), x0=s_i, lam_i=lam_i, lam_m=lam_m, gap_m=u_m-s_m, T_det=Tdet, m=(lam_i/lam_m)**2))
O = pd.DataFrame(rows)

# ---- layer 1: no noise.  Exact critical duration by bisection against the three-rate forecast fed the true rates ----
def switched_det(te, dt=0.002, post=10.0):
    x = O.x0.values.copy(); d = O.delta.values; nmax = int(np.ceil(te.max()/dt)); ke = np.round(te/dt).astype(int)
    for k in range(nmax + int(post/dt)):
        b = np.where(k < ke, O.b_e.values, O.b_i.values); act = k < ke + int(post/dt)
        x = np.where(act, x + drift(x, d, b)*dt, x)
    return np.abs(x) > 1.9
lo = np.zeros(len(O)); hi = 12*O.T_det.values
assert switched_det(hi).all() and not switched_det(lo + 1e-3).any()
for _ in range(22):
    mid = 0.5*(lo+hi); sw = switched_det(mid); hi = np.where(sw, mid, hi); lo = np.where(sw, lo, mid)
O["t_crit_no_noise"] = 0.5*(lo+hi); O["crit_over_det"] = O.t_crit_no_noise/O.T_det
print("layer 1, no noise: exact critical duration / forecast from true rates, by depth past the fold (Hz)")
print(O.groupby("depth").crit_over_det.describe()[["count","25%","50%","75%","min","max"]].round(3).to_string())
print("forecast T_det, median s:", O.groupby("depth").T_det.median().round(2).to_dict(), " seconds so far", round(time.time()-t0, 1))
