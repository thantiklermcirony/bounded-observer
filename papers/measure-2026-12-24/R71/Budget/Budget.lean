import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace LocalBudget

theorem branchEnergy (a b u v : ℝ) :
    ((a+u)^2+(b+v)^2+((a-u)^2+(b-v)^2))/2 =
      a^2+b^2+u^2+v^2 := by ring

theorem branchMomentum (a b u v : ℝ) :
    ((a+u)*(b+v)+(a-u)*(b-v))/2=a*b+u*v := by ring

theorem fieldWork (t u v ut ux vx s : ℝ) (h : t*ut+u-t*vx=s) :
    (u^2+v^2)/2+t*(u*ut+v*ux)-t*(ux*v+u*vx)=(v^2-u^2)/2+s*u := by
  linear_combination u*h

theorem fieldForce (t u v ut ux vx s : ℝ) (h : t*ut+u-t*vx=s) :
    u*v+t*(ut*v+u*ux)-t*(u*ux+v*vx)=s*v := by
  linear_combination v*h

theorem noFreeRepair (s v a b : ℝ) (hs : s ≠ 0) (hv : v ≠ 0)
    (h : a-b=s*v) : a≠b := by
  intro he
  exact (mul_ne_zero hs hv) (by linarith)

theorem nullWard (U V X Y k s u v : ℝ)
    (hp : (U+V)-(X+Y)= -k*s*(u+v))
    (hm : (U-V)+(X-Y)= -k*s*(u-v)) :
    U-Y= -k*s*u ∧ V-X= -k*s*v := by
  constructor <;> linarith

theorem totalLocal (Ut Vt Ux Vx Et Pt Ex Px p k s u v : ℝ)
    (a : Ut-Vx= -k*s*u) (b : Vt-Ux= -k*s*v)
    (c : Et-Px= -p+s*u) (d : Pt-Ex=s*v) :
    Ut+k*Et-(Vx+k*Px)= -k*p ∧ Vt+k*Pt=Ux+k*Ex := by
  constructor
  · linear_combination a + k*c
  · linear_combination b + k*d

theorem nullPositive (U V : ℝ) (plus : 0≤U+V) (minus : 0≤U-V) :
    |V|≤U := by rw [abs_le]; constructor <;> linarith

theorem componentSquares (u v H : ℝ) (a : |u+v|≤H) (b : |u-v|≤H) :
    u^2+v^2≤H^2 := by
  rw [abs_le] at a b
  nlinarith [mul_nonneg (sub_nonneg.mpr a.2) (show 0≤H+(u+v) by linarith),
    mul_nonneg (sub_nonneg.mpr b.2) (show 0≤H+(u-v) by linarith)]

theorem streamBuffer (B L C : ℝ) (h : |C|≤L) (hL : L≤B) :
    0≤B-C ∧ B-C≤2*B := by
  rw [abs_le] at h
  constructor <;> linarith

theorem commonMode (A B L : ℝ) : (A+L)-(B+L)=A-B := by ring

theorem staticCost (k a I r : ℝ) (hi : 0<I) (ha : 0<a) (h : I=a*k) :
    k*(r/I)^2=r^2/(a^2*k) := by
  have hk : k ≠ 0 := by
    intro he
    rw [he, mul_zero] at h
    linarith
  rw [h]
  field_simp

theorem precharge (B E W X : ℝ) (h : E=B-W-X) (pos : 0≤E) (hW : |W|≤1) :
    X≤B+1 := by
  rw [abs_le] at hW
  linarith

theorem excess (B E W X C : ℝ) (h : E=B-W-X) (hW : |W|≤C) (hX : B+C<X) :
    E<0 := by
  rw [abs_le] at hW
  linarith

theorem tailRatio (Q B D C s z : ℝ)
    (hs : 0<s) (hz : 0≤z) (h : Q=B-D) (hD : |D|≤C) (hB : B+C≤z*s) :
    Q≤z*s ∧ 0≤z*s := by
  rw [abs_le] at hD
  exact ⟨by linarith,mul_nonneg hz hs.le⟩

theorem variationWitness (bad ideal epsilon : ℝ) (h : bad=0)
    (e : |ideal-bad|≤epsilon) : ideal≤epsilon := by
  rw [abs_le] at e
  linarith

end LocalBudget

#print axioms LocalBudget.branchEnergy
#print axioms LocalBudget.branchMomentum
#print axioms LocalBudget.fieldWork
#print axioms LocalBudget.fieldForce
#print axioms LocalBudget.noFreeRepair
#print axioms LocalBudget.nullWard
#print axioms LocalBudget.totalLocal
#print axioms LocalBudget.nullPositive
#print axioms LocalBudget.componentSquares
#print axioms LocalBudget.streamBuffer
#print axioms LocalBudget.commonMode
#print axioms LocalBudget.staticCost
#print axioms LocalBudget.precharge
#print axioms LocalBudget.excess
#print axioms LocalBudget.tailRatio
#print axioms LocalBudget.variationWitness
