import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Ledger316
noncomputable section

/- E is the quadratic energy coefficient divided by the flat energy.
R here also uses flat energy units. -/

theorem cancel (δ D H E R : ℝ)
    (hc : δ = H+D) (hv : E = H/6-R) :
    δ-6*E = D+6*R := by linarith

theorem symmetric_floor (δ D H E R s : ℝ)
    (hc : δ = H+D) (hv : E = H/6-R) (hd : 2*s ≤ D) (hr : 0 ≤ R) :
    2*s ≤ δ-6*E := by
  rw [cancel δ D H E R hc hv]
  linarith

theorem cyclic (ex ey ez bx by_ bz : ℝ) :
    (ey+bz)+(ez+bx)+(ex+by_) = ex+ey+ez+bx+by_+bz ∧
    (ez+by_)+(ex+bz)+(ey+bx) = ex+ey+ez+bx+by_+bz := by
  constructor <;> ring

theorem uncertainty (a b c E M U g : ℝ)
    (ha : |a| ≤ M) (hb : |b| ≤ M) (hc : |c| ≤ M) (he : |E| ≤ U)
    (hg : g ≤ a+b+c-6*E) : g ≤ 3*M+6*U := by
  linarith [(abs_le.mp ha).2, (abs_le.mp hb).2, (abs_le.mp hc).2, (abs_le.mp he).1]

theorem two_speeds (a b E M U s : ℝ)
    (ha : |a| ≤ M) (hb : |b| ≤ M) (he : |E| ≤ U)
    (hg : 2*s ≤ a+b-6*E) : s ≤ M+3*U := by
  linarith [(abs_le.mp ha).2, (abs_le.mp hb).2, (abs_le.mp he).1]

theorem balanced (s : ℝ) :
    let a : ℝ := 0
    let b := -3*s/4
    (a+2*b)/6 = -s/4 ∧ s+b = s/4 ∧ s+a+b = s/4 := by
  dsimp
  constructor
  · ring
  constructor <;> ring

theorem offset {ι : Type*} [Fintype ι] (w d : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hs : ∑ i, w i = 1) (hd : ∀ i, 1/2 ≤ |d i|) :
    1/4 ≤ ∑ i, w i * (d i)^2 := by
  calc
    (1:ℝ)/4 = (∑ i, w i) * (1/4) := by rw [hs]; ring
    _ = ∑ i, w i * (1/4) := Finset.sum_mul _ _ _
    _ ≤ _ := by
      refine Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left ?_ (hw i)
      nlinarith [sq_abs (d i), hd i, sq_nonneg (|d i|-1/2)]

theorem independent_offsets (m n s t v w : ℝ) (hs : s = v + m^2)
    (ht : t = w+n^2) (h : 1/4 ≤ s+t-2*m*n) :
    1/4 ≤ v+w+(m-n)^2 := by nlinarith

def cross (a b u v h r : ℝ) : ℝ :=
  (a-v-r)^2+(a-v+r)^2+(u+h-b)^2+(u-h-b)^2+(u+h-v+r)^2+(u-h-v-r)^2

def within (a b u v h r : ℝ) : ℝ :=
  (a-u-h)^2+(a-u+h)^2+(2*h)^2+(b-v-r)^2+(b-v+r)^2+(2*r)^2

def q (t a b u v h r : ℝ) : ℝ :=
  (cross a b u v h r - 3*t*within a b u v h r)/8

def transverse (u v h r : ℝ) : ℝ :=
  (u+h-v+r)^2+(u-h-v-r)^2

theorem squares (t a b u v h r : ℝ) :
    8*(1-3*t)*q t a b u v h r - (1-9*t)*transverse u v h r =
    2*((1-3*t)*a-v+3*t*u)^2 + 2*((1-3*t)*b-u+3*t*v)^2 +
      (1+27*t^2)*(h+r)^2 + (1-3*t)*(1-9*t)*(h-r)^2 := by
  unfold q cross within transverse
  ring

theorem tilt_floor (t a b u v h r : ℝ) (ht : t < 1/9) :
    (1-9*t)*transverse u v h r ≤ 8*(1-3*t)*q t a b u v h r := by
  apply sub_nonneg.mp
  rw [squares]
  have h₁ : 0 < 1-3*t := by linarith
  have h₂ : 0 < 1-9*t := by linarith
  positivity

theorem stagger (t a b u v h r V : ℝ) (ht : t < 1/9)
    (hv : 0 ≤ V) (hc : 1/2 ≤ transverse u v h r + V) :
    (1-9*t)/(16*(1-3*t)) ≤ q t a b u v h r + V := by
  rw [div_le_iff₀ (show 0 < 16*(1-3*t) by linarith)]
  have hu : 1-9*t ≤ 8*(1-3*t) := by linarith
  nlinarith [tilt_floor t a b u v h r ht, mul_le_mul_of_nonneg_right hu hv,
    mul_le_mul_of_nonneg_left hc (show 0 ≤ 1-9*t by linarith)]

theorem attained (t : ℝ) (ht : t < 1/9) :
    q t (1/(2*(1-3*t))) (-3*t/(2*(1-3*t))) 0 (1/2) 0 0 =
      (1-9*t)/(16*(1-3*t)) := by
  have h : 0 < 1-3*t := by linarith
  unfold q cross within
  field_simp
  ring

theorem strict_floor (t : ℝ) (ht : t < 1/9) :
    0 < (1-9*t)/(16*(1-3*t)) := by
  have h₁ : 0 < 1-3*t := by linarith
  have h₂ : 0 < 1-9*t := by linarith
  positivity

theorem angular_spread (x y z : ℝ) (h : x+y+z = 1) :
    (x-y)^2+(y-z)^2+(z-x)^2 = 2-6*(x*y+y*z+z*x) := by
  nlinarith [congrArg (fun a : ℝ => a^2) h]

theorem signed_rule :
    (2:ℝ)*(9/16-1/16) = 1 ∧ (2:ℝ)*((9/16)*(1/2)^2-(1/16)*(3/2)^2) = 0 := by
  constructor <;> norm_num

/-- Unit time suffices for a normalized derivative only when its negative mass vanishes. -/
theorem time_cost (p n τ : ℝ) (hn : 0 ≤ n) (hc : p-n = 1) (ht : p+n ≤ τ) :
    1+2*n ≤ τ ∧ (τ ≤ 1 → n = 0) := by
  constructor
  · linarith
  intro h
  linarith

theorem radius_cost (m n τ R : ℝ) (hR : 1/4 ≤ R)
    (hm : (1+n)/4 - R*n ≤ m) (ht : 1+2*n ≤ τ) :
    1/4 - (R-1/4)*(τ-1)/2 ≤ m := by
  nlinarith [mul_nonneg (show 0 ≤ R-1/4 by linarith) (show 0 ≤ τ-1-2*n by linarith)]

theorem shortest_clock (m n τ : ℝ) (hm : (1+n)/4 - 9/4*n ≤ m)
    (ht : 1+2*n ≤ τ) (hz : m = 0) : 5/4 ≤ τ := by linarith

theorem four_channels (u v w z τ : ℝ)
    (hu : 1/4 - (τ-1) ≤ u) (hv : 1/4 - (τ-1) ≤ v)
    (hw : -(τ-1)/2 ≤ w) (hz : -(τ-1)/2 ≤ z) :
    1/2-3*(τ-1) ≤ u+v+w+z := by linarith

theorem combined_time (u v w z τ : ℝ)
    (hu : 1/4 - (τ-1) ≤ u) (hv : 1/4 - (τ-1) ≤ v)
    (hw : -(τ-1)/2 ≤ w) (hz : -(τ-1)/2 ≤ z)
    (h : u+v+w+z ≤ 0) : 7/6 ≤ τ := by
  linarith [four_channels _ _ _ _ _ hu hv hw hz]

end
#print axioms cancel
#print axioms symmetric_floor
#print axioms cyclic
#print axioms uncertainty
#print axioms two_speeds
#print axioms balanced
#print axioms offset
#print axioms independent_offsets
#print axioms squares
#print axioms tilt_floor
#print axioms stagger
#print axioms attained
#print axioms strict_floor
#print axioms angular_spread
#print axioms signed_rule
#print axioms time_cost
#print axioms radius_cost
#print axioms shortest_clock
#print axioms four_channels
#print axioms combined_time
end Ledger316
