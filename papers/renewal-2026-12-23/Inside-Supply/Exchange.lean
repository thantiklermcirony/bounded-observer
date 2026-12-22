import Clean
noncomputable section
open Routing Gates
namespace Exchange

def full (w : Word) (t : Bool) (f : Bool → ℝ) : V :=
  ∑ b, f b • ket (w,b,t)

def change (w : Word) (x : V) : V :=
  ∑ b, ∑ t, x (A b t) • ket (w,b,t)

theorem putBack (w : Word) (t : Bool) (f : Bool → ℝ) :
    change w (full (1,1,1) t f) = full w t f := by
  ext k
  cases t <;> simp [change,full,Finset.sum_apply,ket,A]

/-- The old word is parked in the source. Its neutral tag h is never erased. -/
def read (e : Addr) (n r : Bool) (w : Word) (h : Bool) (f : Bool → ℝ) :=
  (h,change w (Clean.reader e n r (full (1,1,1) false f)))

theorem one (e : Addr) (n r : Bool) (w : Word) (h : Bool) (f : Bool → ℝ) :
    read e n r w h f = (h,(sign n * sign r) • full w r f) := by
  have ok : Clean.reader e n r (full (1,1,1) false f) =
      (sign n * sign r) • full (1,1,1) r f := Clean.one e n r f
  unfold read
  rw [ok,← putBack w r f]
  simp [change,smul_smul]

/-- Each bit is answered with one shared cell. The carrier amplitudes
    are the same up to a common factor after every completed device. -/
structure Task where
  e : Addr
  n : Bool
  r : Bool
  w : Word
  old : Bool

/-- Coefficient bookkeeping on a proved product vector only. -/
def extract (x : V) (w : Word) : Bool → ℝ :=
  fun b => x (w,b,false) + x (w,b,true)

theorem extracts (w : Word) (t : Bool) (f : Bool → ℝ) :
    extract (full w t f) w = f := by
  funext b
  cases t <;> cases b <;> simp [extract,full,ket,Finset.sum_apply]

def phase (d : Task) := sign d.n * sign d.r
def chain : List Task → (Bool → ℝ) → (List Bool × (Bool → ℝ))
  | [], f => ([],f)
  | d::ds, f =>
    let y := read d.e d.n d.r d.w d.old f
    let z := chain ds (extract y.2 d.w)
    (y.1 :: z.1,z.2)

theorem many (ds : List Task) (f : Bool → ℝ) :
    chain ds f = (ds.map Task.old,(ds.map phase).prod • f) := by
  induction ds generalizing f with
  | nil => simp [chain]
  | cons d ds ih =>
    have step : extract (phase d • full d.w d.r f) d.w = phase d • f := by
      rw [← show phase d • extract (full d.w d.r f) d.w = extract (phase d • full d.w d.r f) d.w by
        ext b
        simp [extract,mul_add]]
      rw [extracts]
    simp only [chain,one,ih,List.map_cons,List.prod_cons,← show phase d =
        sign d.n * sign d.r from rfl,step,smul_smul]
    rw [mul_comm]

theorem phaseSq (ds : List Task) : (ds.map phase).prod ^ 2 = 1 := by
  induction ds with
  | nil => simp
  | cons d ds ih =>
    rw [List.map_cons,List.prod_cons,mul_pow,ih]
    simp [phase, mul_pow,signSq]

end Exchange

#print axioms Exchange.putBack
#print axioms Exchange.one
#print axioms Exchange.extracts
#print axioms Exchange.many
#print axioms Exchange.phaseSq
