import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Orientation413

theorem realProduct (a b : ℂ) :
    a.re * b.re - (a*b).re = a.im * b.im := by
  rw [Complex.mul_re]
  ring

variable {ι : Type*}

/-- Two real lists with the same products agree up to global sign. -/
theorem upToSign (u v : ι → ℝ) (matchAll : ∀ i j, u i * u j = v i * v j) :
    (∀ i, u i = v i) ∨ (∀ i, u i = -v i) := by
  by_cases h : ∀ i, u i = v i
  · exact Or.inl h
  obtain ⟨a, ha⟩ := not_forall.mp h
  have eq : u a = -v a := by
    have z : (u a - v a)*(u a + v a) = 0 := by nlinarith [matchAll a a]
    exact eq_neg_of_add_eq_zero_left ((mul_eq_zero.mp z).resolve_left (sub_ne_zero.mpr ha))
  have hn : u a ≠ 0 := by
    intro hz
    exact ha (by linarith)
  right
  intro i
  apply mul_left_cancel₀ hn
  rw [matchAll, eq, neg_mul_neg]

/-- A two-by-two minor bound for noisy real products. -/
theorem minor (u v : ι → ℝ) (d : ℝ)
    (err : ∀ i j, |u i * u j - v i * v j| ≤ d) (i j : ι) :
    let t := |u i - v i| * |u j + v j|
    t^2 ≤ 2*d*t + d^2 := by
  let p := (u i - v i)*(u j + v j)
  have identity : p^2 = 2*(u i*u j - v i*v j)*p -
      (u i*u i - v i*v i)*(u j*u j - v j*v j) := by unfold p; ring
  have b := mul_le_mul (err i i) (err j j) (abs_nonneg _) ((abs_nonneg _).trans (err i i))
  have c := mul_le_mul_of_nonneg_right (err i j) (abs_nonneg p)
  have e := le_abs_self ((u i*u j - v i*v j)*p)
  rw [abs_mul] at e
  have f := neg_le_abs ((u i*u i - v i*v i)*(u j*u j - v j*v j))
  rw [abs_mul] at f
  dsimp only
  rw [← abs_mul, sq_abs]
  change p^2 ≤ 2*d*|p| + d^2
  linarith

theorem stableSign (u v : ι → ℝ) (d L : ℝ) (hL : 0 ≤ L)
    (cut : 2*d*L^2 + d^2 ≤ (L^2)^2)
    (big : d ≤ L^2)
    (err : ∀ i j, |u i * u j - v i * v j| ≤ d) :
    (∀ i, |u i - v i| ≤ L) ∨ (∀ j, |u j + v j| ≤ L) := by
  by_cases h : ∀ i, |u i - v i| ≤ L
  · exact Or.inl h
  obtain ⟨i, hi⟩ := not_forall.mp h
  right
  intro j
  by_contra hj
  let t := |u i - v i| * |u j + v j|
  have ht : L^2 < t := by
    rw [sq]
    exact mul_lt_mul_of_le_of_lt_of_nonneg_of_pos (le_of_lt (lt_of_not_ge hi))
      (lt_of_not_ge hj) hL (lt_of_le_of_lt hL (lt_of_not_ge hi))
  have ht' : t^2 ≤ 2*d*t+d^2 := minor u v d err i j
  have pos := mul_pos (sub_pos.mpr ht) (show 0 < t+L^2-2*d by linarith)
  nlinarith

theorem uniformOrientation (u v : ι → ℝ) (d : ℝ) (hd : 0 ≤ d)
    (err : ∀ i j, |u i * u j - v i * v j| ≤ d) :
    let L := Real.sqrt ((1 + Real.sqrt 2)*d)
    (∀ i, |u i - v i| ≤ L) ∨ (∀ j, |u j + v j| ≤ L) := by
  have rt := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)
  have ab := mul_nonneg (Real.sqrt_nonneg 2) hd
  have eq := Real.sq_sqrt (show 0 ≤ (1 + Real.sqrt 2)*d by linarith)
  refine stableSign u v d _ (Real.sqrt_nonneg _) ?_ ?_ err
  · rw [eq]
    exact le_of_eq (by linear_combination -d^2 * rt)
  · rw [eq]
    linarith

end Orientation413

#print axioms Orientation413.realProduct
#print axioms Orientation413.upToSign
#print axioms Orientation413.minor
#print axioms Orientation413.stableSign
#print axioms Orientation413.uniformOrientation
