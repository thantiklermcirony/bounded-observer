import Law
import Mathlib.Data.Nat.Choose.Basic
open Finset Complex
noncomputable section
namespace RecordLaw
set_option maxHeartbeats 1600000

variable {ι E : Type*} [Fintype ι] [NormedAddCommGroup E] [NormedSpace ℂ E]

variable {n : ℕ} {x p : ι → ℝ} {v : ι → E}

def Dark (n : ℕ) (x : ι → ℝ) (v : ι → E) :=
  ∀ k ≤ n, ∑ i, (x i : ℂ)^k • v i = 0

theorem algebra (h : Dark n x v) (a : ℕ → ℝ) (b : ℝ) (S : Finset ℕ)
    (k : ℕ) (hk : S.card + k ≤ n) :
    ∑ i, (((x i : ℂ)^k) * ↑(∏ j ∈ S, (a j + b * x i) : ℝ)) • v i = 0 := by
  induction S using Finset.induction_on generalizing k with
  | empty =>
    simpa using h k (by simpa using hk)
  | @insert j s hj ih =>
    rw [card_insert_of_notMem hj] at hk
    have e := congrArg (fun y : E => (a j : ℂ) • y) (ih k (by omega))
    have f := congrArg (fun y : E => (b : ℂ) • y) (ih (k+1) (by omega))
    change (a j : ℂ) • _ = _ at e
    change (b : ℂ) • _ = _ at f
    rw [← show (a j : ℂ) • (0:E) + (b : ℂ) • (0:E) = 0 by simp, ← e, ← f,
      smul_sum, smul_sum, ← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    rw [prod_insert hj, ofReal_mul, ofReal_add, ofReal_mul,
      smul_smul, smul_smul, ← add_smul, pow_succ]
    congr 1
    ring

structure Event (n : ℕ) (x p : ι → ℝ) (v : ι → E) (L : E →ₗ[ℂ] ℂ) : Prop where
  ground : ∃ i, x i = 0
  low : ∀ i, 0 ≤ x i
  active : ∀ i, 0 < p i
  dark : Dark n x v
  pair : ∀ i, L (v i) = (p i : ℂ) * cexp (↑(x i * Real.pi) * I)
  hit : ‖∑ i, cexp (-(x i : ℂ)*Real.pi*I) • v i‖ = 1

variable {L : E →ₗ[ℂ] ℂ} (e : Event n x p v L)

include e in
theorem spectral : Moment.Spectrum n x p := by
  refine ⟨e.ground, e.low, e.active, ?_, ?_⟩
  · have f := congrArg L (algebra e.dark (fun j => j+1) (-1) (range n) 0 (by simp))
    simp only [map_sum, map_smul, e.pair, map_zero, pow_zero, one_mul,
      smul_eq_mul, neg_one_mul, ← sub_eq_add_neg] at f
    have g := congrArg Complex.im f
    simp only [im_sum, mul_im, ofReal_re, ofReal_im, exp_ofReal_mul_I_im,
      zero_mul, add_zero, zero_im] at g
    rw [← g]
    apply sum_congr rfl
    intro i _
    unfold Moment.witness
    ring
  · intro S hc
    have f := congrArg L (algebra e.dark (fun j => j) (-1) S 0 (by simpa using hc))
    simp only [map_sum, map_smul, e.pair, map_zero, pow_zero, one_mul,
      smul_eq_mul, neg_one_mul, ← sub_eq_add_neg] at f
    have g := congrArg Complex.re f
    simp only [re_sum, mul_re, ofReal_re, ofReal_im, exp_ofReal_mul_I_re,
      zero_mul, sub_zero, zero_re] at g
    rw [← g]
    apply sum_congr rfl
    intro i _
    ring

theorem falling (m k : ℕ) : (∏ j ∈ range k, ((m:ℝ)-j)) =
    (k.factorial:ℝ) * (m.choose k:ℝ) := by
  rw [← Nat.cast_mul, ← Nat.descFactorial_eq_factorial_mul_choose]
  induction k with
  | zero => simp
  | succ k ih =>
    rw [prod_range_succ, ih, Nat.descFactorial_succ, Nat.cast_mul]
    by_cases h : k ≤ m
    · rw [Nat.cast_sub h, mul_comm]
    · rw [Nat.descFactorial_eq_factorial_mul_choose,
        Nat.choose_eq_zero_of_lt (by omega : m < k)]
      simp

theorem convertMoments (h : Dark n x v) (j : ι → ℕ) (hj : ∀ i, x i = j i) :
    ∀ k < n+1, Law.coeff j v k = 0 := by
  intro k hk
  have f := algebra h (fun r => -(r:ℝ)) 1 (range k) 0 (by simp; omega)
  have r (i : ι) : (∏ l ∈ range k, (-(l:ℝ) + 1 * x i)) =
      (k.factorial:ℝ) * ((j i).choose k:ℝ) := by
    rw [← falling]
    apply prod_congr rfl
    intro l _
    rw [hj]
    ring
  simp only [r] at f
  simp only [ofReal_mul, ofReal_natCast, pow_zero, one_mul, mul_smul, ← smul_sum] at f
  exact (smul_eq_zero.mp f).resolve_left (Nat.cast_ne_zero.mpr (Nat.factorial_ne_zero k))

include e in
theorem optimum :
    (∃ i, (n:ℝ) + 1 ≤ x i) ∧
    ((∀ i, x i ≤ n+1) →
      (∀ k : ℕ, k ≤ n+1 → ∃ i, x i = k) ∧
      (∀ t : ℝ, ‖∑ i, cexp (-(2:ℂ)*t*x i*I) • v i‖^2 =
        Real.sin t ^ (2*(n+1)))) := by
  have s := spectral e
  refine ⟨Moment.speed s, fun h => ⟨Moment.filled s h, ?_⟩⟩
  choose j hj using Moment.grid s h
  have bd : ∀ i, j i ≤ n+1 := fun i => (hj i).1
  have eq : ∀ i, x i = j i := fun i => (hj i).2
  have dark := convertMoments e.dark j eq
  have hit : ‖Law.readout j v (-1)‖ = 1 := by
    rw [← e.hit]
    congr 1
    apply sum_congr rfl
    intro i _
    rw [eq, ofReal_natCast, show -(↑(j i):ℂ)*Real.pi*I =
        ↑(j i) * (-((Real.pi:ℂ)*I)) by ring, exp_natCast_mul, exp_neg, exp_pi_mul_I]
    simp
  intro t
  rw [← Law.probability bd dark t hit]
  congr 2
  apply sum_congr rfl
  intro i _
  rw [eq, ofReal_natCast, show -(2:ℂ)*t*↑(j i)*I =
    ↑(j i) * (-(2:ℂ)*t*I) by ring, exp_natCast_mul]

end RecordLaw
#print axioms RecordLaw.algebra
#print axioms RecordLaw.spectral
#print axioms RecordLaw.falling
#print axioms RecordLaw.convertMoments
#print axioms RecordLaw.optimum
