import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- R116. Exact identification of two nonnegative modal speeds from finite settings. -/
namespace BO116.Time

/-- Two positive settings have no nonzero shared integer multiple. -/
def Incommensurate (a b : ℝ) : Prop :=
  0 < a ∧ 0 < b ∧ ∀ m n : ℤ, (m : ℝ) * a = (n : ℝ) * b → m = 0

theorem of_irrational_ratio {a b : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hirr : Irrational (a / b)) : Incommensurate a b := by
  refine ⟨ha, hb, ?_⟩
  intro m n h
  by_contra hm
  have hm' : (m : ℝ) ≠ 0 := Int.cast_ne_zero.mpr hm
  apply hirr.ne_rational n m
  rw [div_eq_div_iff hb.ne' hm', mul_comm a]
  exact h

theorem simultaneous_sine_zero {a b z : ℝ} (hab : Incommensurate a b)
    (ha : Real.sin (a * z) = 0) (hb : Real.sin (b * z) = 0) :
    z = 0 := by
  obtain ⟨m, hm⟩ := Real.sin_eq_zero_iff.mp ha
  obtain ⟨n, hn⟩ := Real.sin_eq_zero_iff.mp hb
  have heq : (n : ℝ) * a = (m : ℝ) * b := by
    apply mul_right_cancel₀ Real.pi_pos.ne'
    calc
      _ = (n : ℝ) * Real.pi * a := by ring
      _ = (m : ℝ) * Real.pi * b := by rw [hn, hm]; ring
      _ = _ := by ring
  have hn0 := hab.2.2 n m heq
  rw [hn0, Int.cast_zero, zero_mul] at hn
  exact (mul_eq_zero.mp hn.symm).resolve_left hab.2.1.ne'

/-- One port ambiguity is either a difference alias or a sum alias. -/
theorem cosine_square_split {a x y : ℝ}
    (h : Real.cos (a * x) ^ 2 = Real.cos (a * y) ^ 2) :
    Real.sin (a * (x + y)) = 0 ∨ Real.sin (a * (x - y)) = 0 := by
  apply mul_eq_zero.mp
  rw [mul_add, mul_sub, Real.sin_add, Real.sin_sub]
  linear_combination
    Real.cos (a * y) ^ 2 * Real.sin_sq_add_cos_sq (a * x)
      - Real.cos (a * x) ^ 2 * Real.sin_sq_add_cos_sq (a * y) - h

/-- At least two of three comparisons have the same alias type. -/
theorem three_port_settings {a b c x y : ℝ}
    (hab : Incommensurate a b) (hac : Incommensurate a c) (hbc : Incommensurate b c)
    (hx : 0 ≤ x) (hy : 0 ≤ y)
    (ha : Real.cos (a * x) ^ 2 = Real.cos (a * y) ^ 2)
    (hb : Real.cos (b * x) ^ 2 = Real.cos (b * y) ^ 2)
    (hc : Real.cos (c * x) ^ 2 = Real.cos (c * y) ^ 2) : x = y := by
  have hsum : x + y = 0 → x = y := by intro h; linarith
  rcases cosine_square_split ha with ap | am
  · rcases cosine_square_split hb with bp | bm
    · exact hsum (simultaneous_sine_zero hab ap bp)
    · rcases cosine_square_split hc with cp | cm
      · exact hsum (simultaneous_sine_zero hac ap cp)
      · exact sub_eq_zero.mp (simultaneous_sine_zero hbc bm cm)
  · rcases cosine_square_split hb with bp | bm
    · rcases cosine_square_split hc with cp | cm
      · exact hsum (simultaneous_sine_zero hbc bp cp)
      · exact sub_eq_zero.mp (simultaneous_sine_zero hac am cm)
    · exact sub_eq_zero.mp (simultaneous_sine_zero hab am bm)

/-- A literal swap has only difference aliases, even for signed inputs. -/
theorem two_swap_settings {a b x y : ℝ} (hab : Incommensurate a b)
    (ha : Real.sin (a * (x - y) / 2) ^ 2 = 0)
    (hb : Real.sin (b * (x - y) / 2) ^ 2 = 0) : x = y := by
  rw [mul_div_assoc, sq_eq_zero_iff] at ha hb
  have h := simultaneous_sine_zero hab ha hb
  linarith

#print axioms of_irrational_ratio
#print axioms simultaneous_sine_zero
#print axioms cosine_square_split
#print axioms three_port_settings
#print axioms two_swap_settings

end BO116.Time
