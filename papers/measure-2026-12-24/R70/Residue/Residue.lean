import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Basic.Complex.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace PhaseRelay
open Complex Finset
variable {ι : Type*} [Fintype ι]

theorem trianglePoint (a b : ℂ) (u v : ℝ) :
    u*v*normSq (a+b) ≤ (u+v)*(v*normSq a + u*normSq b) := by
  simp only [normSq_apply, add_re, add_im]
  nlinarith only [sq_nonneg (v*a.re-u*b.re),sq_nonneg (v*a.im-u*b.im)]

theorem triangleFinite (x y : ι → ℂ) (u v : ℝ)
    (hu : 0≤u) (hv : 0≤v)
    (hx : ∑ i, normSq (x i) ≤ u^2) (hy : ∑ i, normSq (y i) ≤ v^2) :
    ∑ i, normSq (x i+y i) ≤ (u+v)^2 := by
  rcases hu.eq_or_lt with h|h
  · subst u
    have z : ∑ i, normSq (x i) = 0 :=
      le_antisymm (by simpa using hx) (sum_nonneg fun _ _ => normSq_nonneg _)
    have z' : ∀ i, x i = 0 := fun i =>
      normSq_eq_zero.mp ((sum_eq_zero_iff_of_nonneg (fun _ _ => normSq_nonneg _)).mp z i (mem_univ _))
    simpa [z'] using hy
  rcases hv.eq_or_lt with g|g
  · subst v
    have z : ∑ i, normSq (y i) = 0 :=
      le_antisymm (by simpa using hy) (sum_nonneg fun _ _ => normSq_nonneg _)
    have z' : ∀ i, y i = 0 := fun i =>
      normSq_eq_zero.mp ((sum_eq_zero_iff_of_nonneg (fun _ _ => normSq_nonneg _)).mp z i (mem_univ _))
    simpa [z'] using hx
  apply (mul_le_mul_iff_right₀ (mul_pos h g)).mp
  calc
    _ ≤ (u+v)*(v*(∑ i, normSq (x i))+u*(∑ i, normSq (y i))) := by
      simp only [mul_sum, ← sum_add_distrib]
      exact sum_le_sum fun i _ => trianglePoint _ _ _ _
    _ ≤ (u+v)*(v*u^2+u*v^2) := by
      exact mul_le_mul_of_nonneg_left
        (add_le_add (mul_le_mul_of_nonneg_left hx hv) (mul_le_mul_of_nonneg_left hy hu))
        (add_nonneg hu hv)
    _ = _ := by ring

theorem quadrature (a b c : ℂ) :
   normSq (a+b+c)+normSq (a-b-c)+normSq (a+I*b-I*c)+normSq (a-I*b+I*c) =
   4*(normSq a+normSq b+normSq c) := by
  simp [normSq_apply]
  ring

theorem simultaneous (x y z : ι → ℂ) (u v : ℝ) (hu : 0≤u) (hv : 0≤v)
    (hx : ∑ i, normSq (x i) ≤ 1)
    (hy : ∑ i, normSq (y i) ≤ u^2) (hz : ∑ i, normSq (z i) ≤ v^2) :
    (∑ i, normSq (x i+(y i+z i)))/8 ≤ (1+u+v)^2/8 := by
  have h := triangleFinite x (fun i => y i+z i) 1 (u+v) zero_le_one (add_nonneg hu hv)
    (by simpa using hx) (triangleFinite y z u v hu hv hy hz)
  rw [add_assoc]
  exact div_le_div_of_nonneg_right h (by norm_num)

theorem bestOneWay (u v r : ℝ) (hu : 0≤u) (hv : 0≤v) (hr : 0≤r)
    (hs : u^2+v^2=1) (h : r^2=2) : (1+u+v)^2/8 ≤ (1+r)^2/8 := by
  have h1 : u+v ≤ r := by nlinarith [sq_nonneg (u-v)]
  nlinarith

theorem contrastLimit (u v c d : ℝ) (hu : 0≤u) (hv : 0≤v) (hc : 0≤c) (hd : 0≤d)
    (hs : u^2+v^2=1) (hk : c^2+d^2=1) (hl : c≤u) (hit : d≤c) :
    (1+u+v)^2/8 ≤ (1+c+d)^2/8 := by
  have h0 : v≤d := by nlinarith
  have h1 : u+v≤c+d := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr h0),
      mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hit)]
  nlinarith

theorem contrastSplit (t c e : ℝ) (h : c^2=t*e) : 1-c^2=(1-t)+t*(1-e) := by
  rw [h]
  ring

theorem cleanRequiresAll (t f : ℝ) (ht : 0≤t) (hu : t≤1) (hf : f≤1) (h : t*f=1) :
    t=1 ∧ f=1 := by
  have h0 : t=1 := by nlinarith
  constructor
  · exact h0
  · simpa [h0] using h

theorem complementaryRoots (t c : ℝ) :
    ((1-t)^2+4*(t-c^2))=(1+t)^2-4*c^2 := by ring

theorem returnTransfer (a b r : ℝ) (h : a^2+b^2=1) :
    (a+r*b)^2/2 ≤ (1+r^2)/2 := by
  nlinarith [sq_nonneg (b-a*r),congrArg (fun z : ℝ => z*r^2) h]

theorem oneWayFidelity (x y z : ι → ℂ) (u v r : ℝ) (hu : 0≤u) (hv : 0≤v) (hr : 0≤r)
    (h : u^2+v^2=1) (hr2 : r^2=2)
    (hx : ∑ i, normSq (x i) ≤ 1)
    (hy : ∑ i, normSq (y i) ≤ u^2) (hz : ∑ i, normSq (z i) ≤ v^2) :
    (∑ i, normSq (x i+(y i+z i)))/8 ≤ (3+2*r)/8 := by
  have cap := (simultaneous x y z u v hu hv hx hy hz).trans (bestOneWay u v r hu hv hr h hr2)
  linarith

theorem returnAttained (a b r : ℝ) (h : a^2+b^2=1) (h0 : b=a*r) :
    (a+r*b)^2/2 = (1+r^2)/2 := by
  subst b
  linear_combination ((1+r^2)/2)*h

theorem cannotBlend (x y : ℝ) (z : ℂ) (hd : x ≠ y)
    (h : (x:ℂ)*z = (y:ℂ)*z) : z=0 := by
  have h' : ((x:ℂ)-(y:ℂ))*z=0 := by rw [sub_mul,h,sub_self]
  exact (mul_eq_zero.mp h').resolve_left (sub_ne_zero.mpr (by exact_mod_cast hd))

inductive Site | atA | atB | moving
open Site

def exchange : Site → Site
  | atA => moving
  | moving => atA
  | atB => atB

def readHere : Site × Bool → Site × Bool
  | (atA,p) => (atA,p)
  | (atB,p) => (if p then moving else atB,false)
  | (moving,p) => (if p then moving else atB,true)

def clock (q : Bool) : Site := if q then atA else atB

theorem causalSwap :
    (fun q p => let r := readHere (exchange (clock q),p)
                (exchange r.1,r.2))=(fun q p => (clock p,q)) := by
  funext q p
  cases q <;> cases p <;> rfl

theorem spent :
    (fun q => readHere (exchange (clock q),false))=(fun q => (atB,q)) := by
  funext q
  cases q <;> rfl

theorem decodeReversible : (fun s => readHere (readHere s))=id := by
  funext s
  rcases s with ⟨l,p⟩
  cases l <;> cases p <;> rfl

end PhaseRelay

#print axioms PhaseRelay.trianglePoint
#print axioms PhaseRelay.triangleFinite
#print axioms PhaseRelay.quadrature
#print axioms PhaseRelay.simultaneous
#print axioms PhaseRelay.bestOneWay
#print axioms PhaseRelay.contrastLimit
#print axioms PhaseRelay.contrastSplit
#print axioms PhaseRelay.cleanRequiresAll
#print axioms PhaseRelay.complementaryRoots
#print axioms PhaseRelay.returnTransfer
#print axioms PhaseRelay.oneWayFidelity
#print axioms PhaseRelay.returnAttained
#print axioms PhaseRelay.cannotBlend
#print axioms PhaseRelay.causalSwap
#print axioms PhaseRelay.spent
#print axioms PhaseRelay.decodeReversible
