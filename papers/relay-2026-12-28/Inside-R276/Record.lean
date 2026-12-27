import Mathlib
open Matrix
namespace Record276
noncomputable section
set_option maxHeartbeats 1800000

/-! Cancelling every untouched later output before computing a local signal. -/
section
variable {p q r i j : Type} [Fintype p] [Fintype q] [Fintype r]
  [DecidableEq q] [Fintype i] [Fintype j]

omit [Fintype p] in
theorem local_isometry (B : Matrix r q ℂ) (hB : Bᴴ * B = 1)
    (X Y : Matrix p q ℂ) :
    (X * Bᴴ) * (Y * Bᴴ)ᴴ = X * Yᴴ := by
  rw [conjTranspose_mul, conjTranspose_conjTranspose, ← Matrix.mul_assoc (X * Bᴴ),
    Matrix.mul_assoc X Bᴴ, hB, Matrix.mul_one]

theorem later_cancels (B : Matrix r q ℂ) (hB : Bᴴ * B = 1)
    (X Y : Matrix p q ℂ) (O : Matrix p p ℂ) :
    trace (O * ((X * Bᴴ) * (Y * Bᴴ)ᴴ)) = trace (O * (X * Yᴴ)) := by
  rw [local_isometry B hB]

omit [Fintype q] in
theorem discard_circuit [DecidableEq r] (B : Matrix r q ℂ) (C : Matrix i r ℂ)
    (hB : Bᴴ * B = 1) (hC : Cᴴ * C = 1) :
    (C*B)ᴴ*(C*B) = 1 := by
  rw [conjTranspose_mul, ← Matrix.mul_assoc, Matrix.mul_assoc Bᴴ, hC, Matrix.mul_one,hB]

end

theorem global_twirl (D S T : ℝ) (hD : 1 < D) :
    D / (20*(D^2-1)) * (S - T / D) =
    (D*S-T)/(20*(D^2-1)) := by
  have hp : D ≠ 0 := by linarith
  have hn : D^2-1 ≠ 0 := by nlinarith
  field_simp

theorem swap_system {D a b : ℝ} (hd : 1 < D)
    (h : D*a + b = D/4) (g : a+D*b=4) :
    a=(D^2-16)/(4*(D^2-1)) ∧ b=15*D/(4*(D^2-1)) := by
  have hn : 4*(D^2-1) ≠ 0 := by nlinarith
  constructor
  · rw [eq_div_iff hn]; linear_combination 4*D*h - 4*g
  · rw [eq_div_iff hn]; linear_combination 4*D*g - 4*h

theorem pair_weights (x y z : ℝ) :
    (3*x+3*y+9*z)/15 = x/5+y/5+3*z/5 := by ring

theorem additive_bound {s d u v w : ℝ} (hd : 0 ≤ d)
    (hu : s^2 ≤ u) (hv : 0 ≤ v) (hw : 0 ≤ w)
    (h : s^2*u+v+2*s^2*w ≤ 4*d^2) :
    s^2 ≤ 2*d := by
  have hh := mul_nonneg (sq_nonneg s) hw
  have ht := mul_le_mul_of_nonneg_left hu (sq_nonneg s)
  nlinarith [sq_nonneg s]

theorem floor_bound {s d f u : ℝ}
    (hf : d < f^2) (hs : s^2 ≤ 2*d)
    (hu : 4*f^2 ≤ u+s^2) (h : s^2*u ≤ 4*d^2) :
    s^2 ≤ 2*(f^2-Real.sqrt (f^4-d^2)) := by
  have ht := mul_le_mul_of_nonneg_left hu (sq_nonneg s)
  have ha : Real.sqrt (f^4-d^2) ≤ f^2 - s^2/2 := by
    apply Real.sqrt_le_iff.mpr
    constructor <;> nlinarith
  linarith

theorem active_bound {b c z d : ℝ} (hc : |b| ≤ c) (h : z=b*c) (hd : |z| ≤ d) :
    b^2 ≤ d := by
  have hn := (abs_nonneg b).trans hc
  rw [h,abs_mul,abs_of_nonneg hn] at hd
  nlinarith [mul_le_mul_of_nonneg_left hc (abs_nonneg b),sq_abs b]

theorem relative_bound {e r : ℝ}
    (he : 0 ≤ e) (h₁ : Real.sqrt (1-e) ≤ r) (h₂ : r ≤ Real.sqrt (1+e))
    (h₃ : e ≤ 1) : |r-1| ≤ 1-Real.sqrt (1-e) := by
  have a : 0 ≤ 1-e := by linarith
  have b : 0 ≤ 1+e := by linarith
  have c := Real.sq_sqrt a
  have d := Real.sq_sqrt b
  have m : Real.sqrt (1-e) + Real.sqrt (1+e) ≤ 2 := by
    nlinarith [sq_nonneg (Real.sqrt (1-e) - Real.sqrt (1+e))]
  rw [abs_le]
  constructor <;> linarith

theorem signal_persists {x p y z : ℝ} (hp : 0 < p) (hx : 0 < x)
    (hy : 0 ≤ y) (h : z=p*x+y) : 0 < z := by
  rw [h]
  positivity

theorem untouched_rate {b : ℝ} (hb : 2 < b) :
    -2/(b-2) ≤ Real.log (1-2/b) ∧ Real.log (1-2/b) ≤ -2/b := by
  have h : 0 < 1-2/b := by
    have p : 0 < b := by linarith
    have u : 2/b < 1 := (div_lt_iff₀ p).mpr (by linarith)
    linarith
  constructor
  · have r := Real.log_le_sub_one_of_pos (inv_pos.mpr h)
    rw [Real.log_inv] at r
    have w : (1-2/b)⁻¹ - 1 = 2/(b-2) := by
      have bp : b ≠ 0 := by linarith
      have b2 : b - 2 ≠ 0 := by linarith
      field_simp
      ring
    rw [w] at r
    rw [neg_div]
    linarith
  · have u := Real.log_le_sub_one_of_pos h
    rw [neg_div]
    linarith

theorem gates_needed {b c : ℝ} (hb : 2 < b) (g : ℕ)
    (h : (1-2/b)^g ≤ Real.exp (-c*b)) :
    c*b*(b-2) ≤ 2*g := by
  have h₁ : 0 < b := by linarith
  have h₂ : 0 < 1-2/b := sub_pos.mpr ((div_lt_iff₀ h₁).mpr (by linarith))
  have h₃ := Real.log_le_log (pow_pos h₂ g) h
  rw [Real.log_pow,Real.log_exp] at h₃
  have h₄ := (mul_le_mul_of_nonneg_left (untouched_rate hb).1
    (Nat.cast_nonneg (α:=ℝ) g)).trans h₃
  rw [← mul_div_assoc] at h₄
  have r := (div_le_iff₀ (show 0 < b-2 by linarith)).mp h₄
  nlinarith

theorem blind_floor {b p x : ℝ} (hb : 2 < b) (hp : 0 < p) (g : ℕ)
    (hx : p * (1-2/b)^g ≤ x)
    {c : ℝ} (upper : x ≤ p * Real.exp (-c*b)) :
    c*b*(b-2) ≤ 2*g :=
  gates_needed hb g (le_of_mul_le_mul_left (hx.trans upper) hp)

end

#print axioms local_isometry
#print axioms later_cancels
#print axioms discard_circuit
#print axioms global_twirl
#print axioms swap_system
#print axioms pair_weights
#print axioms additive_bound
#print axioms floor_bound
#print axioms active_bound
#print axioms relative_bound
#print axioms signal_persists
#print axioms untouched_rate
#print axioms gates_needed
#print axioms blind_floor
end Record276
