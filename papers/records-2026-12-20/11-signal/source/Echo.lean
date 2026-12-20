import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

namespace Echo

/-- a,b are the two closing speeds for the protected record
    and c,d the two closing speeds for the fastest pulse. -/
theorem outward (a c d : ℝ) (ha : 0<a) (hc : 0<c) (hd : 0<d) :
    1-(1/c+1/d)/(1/a+1/d)=(c-a)/(a+d)*(d/c) := by
  field_simp
  ring

theorem ratio (a b c d : ℝ) (ha : 0<a) (hb : 0<b) (hc : 0<c) (hd : 0<d) :
    (1/a+1/d)/(1/c+1/b) =
      (1-((d-b)/(c+b))*(c/d))/(1-((c-a)/(a+d))*(d/c)) := by
  rw [add_comm c b,←outward a c d ha hc hd, ←outward b d c hb hd hc]
  rw [sub_sub_cancel,sub_sub_cancel,add_comm (1/d) (1/c),
      add_comm (1/b) (1/c)]
  field_simp

theorem factor (D x y r s : ℝ) (hr : r*(1-x)=1-D*y)
    (hs : s*(1-D*x)=1-y) :
    s*(1-D*x)*(1-D*y)=r*(1-x)*(1-y) := by rw [hs,hr]; ring

theorem unit (x D : ℝ) (hx : 0≤x) (hD : 1<D) (hp : D*x<1) :
    1 ≤ (1-x)/(1-D*x) ∧ ((1-x)/(1-D*x)=1 ↔ x=0) := by
  have d := sub_pos.mpr hp
  constructor
  · apply (le_div_iff₀ d).mpr
    nlinarith
  · rw [div_eq_iff d.ne']
    constructor
    · intro h
      by_contra hn
      have gt := lt_of_le_of_ne hx (Ne.symm hn)
      nlinarith
    · intro h
      rw [h]
      ring

theorem equal_race (x y D : ℝ) (hx : 0≤x) (hy : 0≤y)
    (hD : 1<D) (hp : D*x<1) (hq : D*y<1)
    (h : (1-x)/(1-D*x)*((1-y)/(1-D*y))=1) : x=0 ∧ y=0 := by
  obtain ⟨a,ha⟩ := unit x D hx hD hp
  obtain ⟨b,hb⟩ := unit y D hy hD hq
  exact ⟨ha.mp (by nlinarith),hb.mp (by nlinarith)⟩

theorem certificate (x D S : ℝ) (hD : 1<D) (hs : 1≤S) (hp : D*x<1)
    (h : (1-x)/(1-D*x)≤S) : x≤(S-1)/(D*S-1) := by
  have a := (div_le_iff₀ (sub_pos.mpr hp)).mp h
  apply (le_div_iff₀ (show 0<D*S-1 by nlinarith)).mpr
  nlinarith

theorem recover (D x y r s : ℝ) (hr : r*(1-x)=1-D*y)
    (hs : s*(1-D*x)=1-y) :
    (D^2*s-r)*x=D*(s-1)-(r-1) := by
  linarith [congrArg (fun z : ℝ => D*z) hs]

theorem pure_check (a b c d : ℝ) :
    (a+d)+(c+b)=(c+d)+(a+b) := by ring

theorem trial :
    ((1/(4/5-3/10)+1/(1+3/10))/(1/(1-3/10)+1/(4/5+3/10)) : ℝ)=77/65 := by
  norm_num

#print axioms outward
#print axioms ratio
#print axioms factor
#print axioms unit
#print axioms equal_race
#print axioms certificate
#print axioms recover
#print axioms pure_check
#print axioms trial
end Echo
