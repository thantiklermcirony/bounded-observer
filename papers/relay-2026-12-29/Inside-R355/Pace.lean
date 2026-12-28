import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.NormNum
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R355. The scalar coordinates of a tracial clock comparison
    after projection onto exact matter supports. -/
namespace Pace355
open Finset
noncomputable section
variable {I : Type*}

def meanAt (S : Finset I) (q : I → ℝ) : ℝ :=
  (∑ i ∈ S, q i) / S.card
def loss (S : Finset I) (q : I → ℝ) (h v : ℝ) : ℝ :=
  ∑ i ∈ S, (v - h*q i)^2
def pairs (S : Finset I) (q : I → ℝ) : ℝ :=
  ∑ i ∈ S, ∑ j ∈ S, (q i - q j)^2

variable {S : Finset I} (ne : S.Nonempty) (q : I → ℝ) (h v : ℝ)
include ne in
theorem normal : (S.card:ℝ) * meanAt S q = ∑ i ∈ S, q i := by
  have a : (S.card:ℝ) ≠ 0 := by exact_mod_cast ne.card_ne_zero
  rw [meanAt,mul_div_cancel₀ _ a]

theorem expand (T : Finset I) :
    loss T q h v = T.card*v^2 - 2*v*h*(∑ i ∈ T, q i) +
      h^2*(∑ i ∈ T, (q i)^2) := by
  unfold loss
  simp only [Finset.mul_sum]
  rw [show (T.card:ℝ)*v^2 = ∑ _ ∈ T, v^2 by simp]
  rw [← Finset.sum_sub_distrib,← Finset.sum_add_distrib]
  apply sum_congr rfl
  intro i _
  ring

theorem twice (T : Finset I) :
    pairs T q = 2*T.card*(∑ i ∈ T, (q i)^2) - 2*(∑ i ∈ T, q i)^2 := by
  have point (i : I) : (∑ j ∈ T, (q i-q j)^2) =
      T.card*(q i)^2 - 2*q i*(∑ j ∈ T,q j) + ∑ j ∈ T,(q j)^2 := by
    simpa only [loss,mul_one,one_mul,one_pow] using expand q 1 (q i) T
  unfold pairs
  simp only [point,Finset.sum_add_distrib,Finset.sum_sub_distrib,
    ← Finset.mul_sum,← Finset.sum_mul,Finset.sum_const,nsmul_eq_mul]
  ring

include ne
theorem minimum :
    loss S q h (h*meanAt S q) =
      h^2 * pairs S q / (2*S.card) := by
  have a : (S.card:ℝ) ≠ 0 := by exact_mod_cast ne.card_ne_zero
  rw [eq_div_iff (mul_ne_zero (by norm_num) a),expand,twice,← normal ne]
  ring

theorem fit :
    loss S q h v = loss S q h (h*meanAt S q) +
      S.card*(v-h*meanAt S q)^2 := by
  rw [expand,expand,← normal ne]
  ring

theorem forced :
    loss S q h v ≤ loss S q h (h*meanAt S q) ↔ v=h*meanAt S q := by
  constructor
  · intro hv
    have a : 0 < (S.card:ℝ) := by exact_mod_cast Finset.card_pos.mpr ne
    by_contra bad
    have t := mul_pos a (sq_pos_of_ne_zero (sub_ne_zero.mpr bad))
    linarith only [t, hv, fit ne q h v]
  · rintro rfl
    exact le_rfl

end
end Pace355
#print axioms Pace355.normal
#print axioms Pace355.expand
#print axioms Pace355.twice
#print axioms Pace355.minimum
#print axioms Pace355.fit
#print axioms Pace355.forced
