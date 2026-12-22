import Mathlib
namespace TimingControl
def change {V : Type*} [DecidableEq V] (x y : V) : ℝ :=
  if x = y then 0 else 1

theorem triangle {V : Type*} [DecidableEq V] (x y z : V) :
    change x z ≤ change x y + change y z := by
  unfold change
  split_ifs with a b c <;> grind

/-- The two short intervals have the same change probability. No
independence, jumps or exponential law for the process are assumed. -/
theorem stationary {V I : Type*} [DecidableEq V] [Fintype I]
    (x y z : I → V) (w : I → ℝ) (hn : ∀ i, 0 ≤ w i)
    (same : ∑ i, w i * change (x i) (y i) = ∑ i, w i * change (y i) (z i)) :
    ∑ i, w i * change (x i) (z i) ≤ 2 * ∑ i, w i * change (x i) (y i) := by
  calc
    _ ≤ ∑ i, w i * (change (x i) (y i) + change (y i) (z i)) :=
       Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (triangle _ _ _) (hn i)
    _ = _ := by simp_rw [mul_add]; rw [Finset.sum_add_distrib,same]; ring

noncomputable def fraction (p q : ℝ) := p / (p+2*q)

theorem ceiling {p q : ℝ} (pos : 0 < p+2*q) :
    fraction p q ≤ 1/2 ↔ p ≤ 2*q := by
  unfold fraction
  rw [div_le_iff₀ pos]
  constructor <;> intro h <;> linarith

theorem model : fraction (1/15) (1/51) = 17/27 ∧
    (1/15 + (2:ℝ)/51)/3 = 3/85 := by norm_num [fraction]

theorem noise (e : ℝ) :
    2*(e+(1-2*e)/51) < e+(1-2*e)/15 ↔ e < 7/269 := by
  constructor <;> intro h <;> linarith

theorem robustNull {p q x y : ℝ} (pos : 0 < x+2*y) (base : p ≤ 2*q)
    (upper : x ≤ 1.02*p) (lower : 0.98*q ≤ y) :
    fraction x y ≤ 0.51 := by
  unfold fraction
  rw [div_le_iff₀ pos]
  linarith

theorem robustModel {x y : ℝ} (pos : 0 < x+2*y)
    (lower : 0.98/15 ≤ x) (upper : y ≤ 1.02/51) :
    833/1343 ≤ fraction x y := by
  unfold fraction
  rw [le_div_iff₀ pos]
  linarith

end TimingControl

#print axioms TimingControl.triangle
#print axioms TimingControl.stationary
#print axioms TimingControl.ceiling
#print axioms TimingControl.model
#print axioms TimingControl.noise
#print axioms TimingControl.robustNull
#print axioms TimingControl.robustModel
