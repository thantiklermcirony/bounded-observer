import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Path433

open Finset

theorem liveMass {ι : Type*} (s : Finset ι) (k : ι → ℝ) (b : ℝ)
    (hb : 0 < b) (budget : (∑ i ∈ s, |k i|) ≤ b) :
    (∑ i ∈ s, |k i| / b) ≤ 1 := by
  simp only [div_eq_mul_inv, ← Finset.sum_mul]
  rw [← div_eq_mul_inv]
  exact (div_le_one hb).mpr budget

theorem oneStep (k b sign : ℝ) (hb : b ≠ 0) (hs : sign * |k| = k) :
    |k| / b * sign * (2 * b) = 2 * k := by
  calc
    _ = 2 * (sign * |k|) := by field_simp
    _ = _ := by rw [hs]

def scale (J : ℝ) (d : ℕ) : ℝ :=
  ∏ j ∈ range d, (2 * J * ((j : ℝ) + 1))

theorem scaleIdentity (J : ℝ) (d : ℕ) :
    scale J d = (2 * J)^d * (d.factorial : ℝ) := by
  unfold scale
  induction d with
  | zero => simp
  | succ d ih =>
    rw [prod_range_succ, ih, pow_succ, Nat.factorial_succ, Nat.cast_mul,
      Nat.cast_add, Nat.cast_one]
    ring

theorem taylorCancel (J t : ℝ) (d : ℕ) :
    t^d / (d.factorial : ℝ) * scale J d = (2 * J * t)^d := by
  have hf : (d.factorial : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.factorial_ne_zero d)
  rw [scaleIdentity, mul_pow]
  field_simp
  ring

theorem depthCancel (J h t q : ℝ) (d : ℕ) (hh : 0 < h)
    (hq : q < 1) (eq : q = 2 * J * h) :
    ((1-q) * q^d) * ((t/h)^d / (1-q)) =
      t^d / (d.factorial : ℝ) * scale J d := by
  have hn : 1-q ≠ 0 := ne_of_gt (sub_pos.mpr hq)
  rw [taylorCancel, div_pow]
  calc
    _ = q^d * t^d / h^d := by field_simp
    _ = _ := by rw [eq, mul_pow, mul_pow (2 * J) t]; field_simp

theorem pathContribution (J h t q : ℝ) (d : ℕ) (hh : 0 < h)
    (hq : q < 1) (eq : q = 2 * J * h) (p c : ℕ → ℝ)
    (step : ∀ j ∈ range d, p j * (2 * J * ((j : ℝ) + 1)) = c j) :
    ((1-q)*q^d) * ((t/h)^d / (1-q)) * (∏ j ∈ range d, p j) =
      t^d / (d.factorial : ℝ) * (∏ j ∈ range d, c j) := by
  rw [depthCancel J h t q d hh hq eq, mul_assoc]
  congr 1
  unfold scale
  rw [mul_comm, ← Finset.prod_mul_distrib]
  exact Finset.prod_congr rfl step

theorem scoreBound (h t q y : ℝ) (d : ℕ) (hh : 0 < h)
    (ht : 0 ≤ t) (th : t ≤ h) (hq : q < 1) (hy : |y| ≤ 1) :
    |y * ((t/h)^d / (1-q))| ≤ 1 / (1-q) := by
  have hr : 0 ≤ t / h := div_nonneg ht hh.le
  have hb := pow_le_one₀ hr ((div_le_one hh).mpr th) (n := d)
  rw [abs_mul, abs_of_nonneg (div_nonneg (pow_nonneg hr d) (sub_nonneg.mpr hq.le))]
  calc
    _ ≤ 1 * (1 / (1-q)) :=
      mul_le_mul hy (div_le_div_of_nonneg_right hb (sub_nonneg.mpr hq.le))
        (div_nonneg (pow_nonneg hr d) (sub_nonneg.mpr hq.le)) zero_le_one
    _ = _ := one_mul _

theorem depthMass (q : ℝ) (h0 : 0 ≤ q) (h1 : q < 1) :
    HasSum (fun d : ℕ => (1-q)*q^d) 1 := by
  have h := (hasSum_geometric_of_lt_one h0 h1).mul_left (1-q)
  rwa [mul_inv_cancel₀ (ne_of_gt (sub_pos.mpr h1))] at h

theorem occupiedEnvelope (q : ℝ) (h0 : 0 ≤ q) (h1 : q < 1) :
    HasSum (fun d : ℕ => (1-q)*q^d*((d : ℝ)+1)) (1 / (1-q)) := by
  have hn : ‖q‖ < 1 := by rwa [Real.norm_eq_abs, abs_of_nonneg h0]
  have h := ((hasSum_coe_mul_geometric_of_norm_lt_one hn).add
    (hasSum_geometric_of_lt_one h0 h1)).mul_left (1-q)
  have he : 1-q ≠ 0 := ne_of_gt (sub_pos.mpr h1)
  convert h using 1
  · funext d
    ring
  · field_simp
    ring

end Path433

#print axioms Path433.liveMass
#print axioms Path433.oneStep
#print axioms Path433.scaleIdentity
#print axioms Path433.taylorCancel
#print axioms Path433.depthCancel
#print axioms Path433.pathContribution
#print axioms Path433.scoreBound
#print axioms Path433.depthMass
#print axioms Path433.occupiedEnvelope
