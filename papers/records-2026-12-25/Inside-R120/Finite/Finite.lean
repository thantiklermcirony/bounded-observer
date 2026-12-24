import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/- Finite phase grids, one obstruction to discrete averaging, and resource algebra.
   The reduction to a response function and matrix estimates are written proofs. -/
namespace FinitePulse
open Real Finset

theorem midpoint_identity (P : ℕ) (x : ℝ) :
    2*sin x * (∑ j ∈ range P, sin ((2*(j:ℝ)+1)*x)) =
    1-cos (2*(P:ℝ)*x) := by
  induction P with
  | zero => simp
  | succ P h =>
    rw [sum_range_succ, mul_add, h, Nat.cast_succ]
    have h₁ : 2*(P:ℝ)*x = (2*(P:ℝ)+1)*x-x := by ring
    have h₂ : 2*((P:ℝ)+1)*x = (2*(P:ℝ)+1)*x+x := by ring
    rw [h₁,h₂,Real.cos_sub,Real.cos_add]
    ring

theorem midpoint_positive (P : ℕ) (x : ℝ) (hx : 0 < x) (ht : x < π) :
    0 ≤ ∑ j ∈ range P, sin ((2*(j:ℝ)+1)*x) := by
  apply le_of_mul_le_mul_left _ (mul_pos (by norm_num : (0:ℝ)<2) (sin_pos_of_pos_of_lt_pi hx ht))
  rw [mul_zero,midpoint_identity]
  exact sub_nonneg.mpr (cos_le_one _)

theorem harmonic_menu (P : ℕ) {ι : Type} [Fintype ι] (x w : ι → ℝ)
    (hx : ∀ i, 0 < x i) (ht : ∀ i, x i < π) (hw : ∀ i, 0 ≤ w i) :
    0 ≤ ∑ j ∈ range P, ∑ i, w i * sin ((2*(j:ℝ)+1)*x i) := by
  rw [sum_comm]
  apply sum_nonneg
  intro i _
  rw [← Finset.mul_sum]
  exact mul_nonneg (hw i) (midpoint_positive P (x i) (hx i) (ht i))

theorem phase_two (a x : ℝ) (ha : 0 ≤ a) (hx : a ≤ x) (hy : x ≤ π-a) :
    sin a ≤ sin x := by
  rcases le_total x (π/2) with h|h
  · exact sin_le_sin_of_le_of_le_pi_div_two (by linarith [pi_pos]) h hx
  · rw [← sin_pi_sub x]
    exact sin_le_sin_of_le_of_le_pi_div_two (by linarith [pi_pos]) (by linarith) (by linarith)

theorem mixed_cut (C z : ℝ) (hz : 1 < z)
    (cut : ∀ d : ℝ, 0 < d → z/(1+d)-Real.log (1+1/d) ≤ C) :
    z-1-Real.log z ≤ C := by
  have hp : 0 < z-1 := by linarith
  have h := cut (1/(z-1)) (one_div_pos.mpr hp)
  have e : 1+1/(1/(z-1)) = z := by rw [one_div_one_div]; ring
  have e' : z/(1+1/(z-1)) = z-1 := by
    apply (div_eq_iff (ne_of_gt (add_pos zero_lt_one (one_div_pos.mpr hp)))).mpr
    field_simp
    ring
  rw [e,e'] at h
  exact h

theorem return_upper (a b c : ℝ) (h : a^2+b^2=1) :
    (a+c*b)^2/2 ≤ (1+c^2)/2 := by
  have h' : c^2*(a^2+b^2)=c^2 := by rw [h,mul_one]
  nlinarith only [h,h',sq_nonneg (b-c*a)]

theorem return_optimal (a b c : ℝ) (h : a^2+b^2=1) (hp : b=c*a) :
    (a+c*b)^2/2 = (1+c^2)/2 := by
  have h' : c^2*(a^2+b^2)=c^2 := by rw [h,mul_one]
  have e : (b-c*a)^2=0 := by rw [hp,sub_self]; ring
  nlinarith only [h,h',e]

end FinitePulse

#print axioms FinitePulse.midpoint_identity
#print axioms FinitePulse.midpoint_positive
#print axioms FinitePulse.harmonic_menu
#print axioms FinitePulse.phase_two
#print axioms FinitePulse.mixed_cut
#print axioms FinitePulse.return_upper
#print axioms FinitePulse.return_optimal
