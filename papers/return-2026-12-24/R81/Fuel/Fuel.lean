import Mathlib.Analysis.Complex.Basic
import Mathlib.Data.Matrix.Mul
import Mathlib.LinearAlgebra.Matrix.ConjTranspose
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Fuel
open Finset Matrix
noncomputable section

section Top
variable {I : Type*} [Fintype I] [DecidableEq I]

theorem topWeight (w x : I → ℝ) (s : Finset I) (c : ℝ)
    (hc : 0 ≤ c) (hi : ∀ i ∈ s, c ≤ w i) (lo : ∀ i ∉ s, w i ≤ c)
    (pos : ∀ i, 0 ≤ x i) (cap : ∀ i, x i ≤ 1)
    (budget : ∑ i, x i ≤ (s.card : ℝ)) :
    ∑ i, w i * x i ≤ ∑ i ∈ s, w i := by
  calc
    _ ≤ ∑ i, (c*x i + if i ∈ s then w i - c else 0) := by
      refine sum_le_sum fun i _ => ?_
      by_cases h : i ∈ s
      · simp only [h, ↓reduceIte]
        linarith only [mul_le_mul_of_nonneg_left (cap i) (sub_nonneg.mpr (hi i h))]
      · simp only [h, ↓reduceIte, add_zero]
        exact mul_le_mul_of_nonneg_right (lo i h) (pos i)
    _ = c * ∑ i, x i + ∑ i ∈ s, (w i - c) := by
      rw [sum_add_distrib, ← mul_sum, ← sum_filter]
      simp
    _ ≤ ∑ i ∈ s, w i := by
      rw [sum_sub_distrib, sum_const, nsmul_eq_mul]
      linarith only [mul_le_mul_of_nonneg_left budget hc]

theorem attained (w : I → ℝ) (s : Finset I) :
    ∑ i, w i * (if i ∈ s then (1 : ℝ) else 0) = ∑ i ∈ s, w i := by
  simp

omit [Fintype I] [DecidableEq I] in
theorem uniformWeight (c : ℝ) (s : Finset I) :
    ∑ _i ∈ s, c = (s.card : ℝ) * c := by
  simp

end Top

section Sector
variable {I : Type*} [Fintype I] [DecidableEq I]

theorem rowMass (U : Matrix I I ℂ) (hu : U * Uᴴ = 1) (i : I) :
    ∑ j, Complex.normSq (U i j) = 1 := by
  have h := congrArg (fun M : Matrix I I ℂ => M i i) hu
  simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Matrix.one_apply_eq] at h
  apply Complex.ofReal_injective
  simp only [Complex.ofReal_sum, Complex.ofReal_one, Complex.normSq_eq_conj_mul_self]
  simpa only [Complex.star_def, mul_comm] using h

theorem colMass (U : Matrix I I ℂ) (hu : Uᴴ * U = 1) (j : I) :
    ∑ i, Complex.normSq (U i j) = 1 := by
  have h := rowMass Uᴴ (by simpa using hu) j
  simpa using h

theorem colBound (U : Matrix I I ℂ) (hu : Uᴴ * U = 1)
    (t : Finset I) (j : I) :
    ∑ i ∈ t, Complex.normSq (U i j) ≤ 1 := by
  rw [← colMass U hu j]
  exact sum_le_sum_of_subset_of_nonneg (subset_univ t)
    (fun _ _ _ => Complex.normSq_nonneg _)

theorem rowBound (U : Matrix I I ℂ) (hu : U * Uᴴ = 1)
    (r : Finset I) (i : I) :
    ∑ j ∈ r, Complex.normSq (U i j) ≤ 1 := by
  rw [← rowMass U hu i]
  exact sum_le_sum_of_subset_of_nonneg (subset_univ r)
    (fun _ _ _ => Complex.normSq_nonneg _)

theorem successBudget (U : Matrix I I ℂ) (hu : U * Uᴴ = 1)
    (t : Finset I) :
    ∑ j, ∑ i ∈ t, Complex.normSq (U i j) = (t.card : ℝ) := by
  rw [sum_comm]
  simp [rowMass U hu]

theorem shell (U : Matrix I I ℂ) (hu : U * Uᴴ = 1) (hv : Uᴴ * U = 1)
    (w : I → ℝ) (s t : Finset I) (size : t.card = s.card)
    (c : ℝ) (hc : 0 ≤ c) (hi : ∀ j ∈ s, c ≤ w j)
    (lo : ∀ j ∉ s, w j ≤ c) :
    ∑ j, w j * (∑ i ∈ t, Complex.normSq (U i j)) ≤ ∑ j ∈ s, w j := by
  refine topWeight _ _ s c hc hi lo ?_ (colBound U hv t) ?_
  · intro j
    exact sum_nonneg fun _ _ => Complex.normSq_nonneg _
  · rw [successBudget U hu, size]

end Sector

section Cancellation
variable {A B : Type*} [Fintype A] [Fintype B]

theorem factor (p : A → ℝ) (q : B → ℝ) :
    ∑ i, ∑ j, p i * q j = (∑ i, p i) * (∑ j, q j) := by
  simp only [← mul_sum, sum_mul]

theorem cancel (p r : A → ℝ) (q : B → ℝ)
    (pos : 0 < ∑ j, q j)
    (eq : ∑ i, ∑ j, p i * q j = ∑ i, ∑ j, r i * q j) :
    ∑ i, p i = ∑ i, r i := by
  rw [factor, factor] at eq
  exact mul_right_cancel₀ pos.ne' eq
end Cancellation

section Exact
variable {A : Type*} [AddCommGroup A]

def writePair (p : A × A) : A × A := (-p.2, p.2+p.1)
def undoPair (p : A × A) : A × A := (p.2+p.1, -p.1)

theorem reversible : Function.LeftInverse (undoPair (A:=A)) writePair := by
  rintro ⟨x,z⟩
  simp [writePair, undoPair, add_comm]

theorem blankIff (x z : A) :
    writePair (x,z) = (0,x) ↔ z=0 := by
  simp [writePair]

theorem prefixReady (s : Finset ℕ) (x z : ℕ → A) :
    (∀ i ∈ s, writePair (x i,z i) = (0,x i)) ↔ ∀ i ∈ s, z i=0 := by
  simp [blankIff]

end Exact

theorem defect (p good err : ℝ) (h : good ≤ p) (f : 1-good ≤ err) :
    1-p ≤ err := by linarith

theorem successive (a b g r : ℝ) (r0 : 0 < r)
    (noPeak : g ≤ r*b ∨ a ≤ b) :
    min (r * min a b) g = min (r*a) g := by
  rcases le_total a b with h|h
  · rw [min_eq_left h]
  have f : g ≤ r*b ∨ b = a := noPeak.imp_right (fun t => le_antisymm h t)
  rcases f with f|f
  · rw [min_eq_right h, min_eq_right f,
        min_eq_right (f.trans (mul_le_mul_of_nonneg_left h r0.le))]
  · rw [f,min_self]

theorem noPeak (m : ℝ) (hm : 0 < m) (g : ℕ → ℝ)
    (hg : ∀ i, 0 < g i)
    (logc : ∀ i, g (i+2)*g i ≤ g (i+1)*g (i+1)) (n : ℕ) :
    g (n+1) ≤ m * g n ∨ m^n*g 0 ≤ g n := by
  induction n with
  | zero => exact Or.inr (by simp)
  | succ n ih =>
    rcases ih with h|h
    · left
      apply le_of_mul_le_mul_right _ (hg n)
      calc
        _ ≤ _ := logc n
        _ ≤ g (n+1)*(m*g n) := mul_le_mul_of_nonneg_left h (hg (n+1)).le
        _ = _ := by ring
    · rcases le_total (g (n+1+1)) (m*g (n+1)) with lo|hi
      · exact Or.inl lo
      right
      have big : m*g n ≤ g (n+1) := by
        apply le_of_mul_le_mul_right _ (hg (n+1))
        calc
          _ = (m*g (n+1))*g n := by ring
          _ ≤ _ := mul_le_mul_of_nonneg_right hi (hg n).le
          _ ≤ _ := logc n
      rw [pow_succ', mul_assoc]
      exact (mul_le_mul_of_nonneg_left h hm.le).trans big

def reachable (m : ℝ) (g : ℕ → ℝ) : ℕ → ℝ
  | 0 => g 0
  | n+1 => min (m * reachable m g n) (g (n+1))

theorem prefixCapacity (m : ℝ) (hm : 0 < m) (g : ℕ → ℝ)
    (hg : ∀ i, 0 < g i)
    (logc : ∀ i, g (i+2)*g i ≤ g (i+1)*g (i+1)) (n : ℕ) :
    reachable m g n = min (m^n*g 0) (g n) := by
  induction n with
  | zero => simp [reachable]
  | succ n ih =>
    rw [reachable, ih, pow_succ', mul_assoc]
    exact successive _ _ _ _ hm (noPeak m hm g hg logc n)

end

#print axioms topWeight
#print axioms attained
#print axioms uniformWeight
#print axioms rowMass
#print axioms colMass
#print axioms colBound
#print axioms rowBound
#print axioms successBudget
#print axioms shell
#print axioms factor
#print axioms cancel
#print axioms reversible
#print axioms blankIff
#print axioms prefixReady
#print axioms defect
#print axioms successive
#print axioms noPeak
#print axioms prefixCapacity
end Fuel
