import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace Inside
open Finset
section Routing
variable {L X : Type*}
def run (act : L → X → X) (x : X) : List L → X
  | [] => x
  | a :: w => act a (run act x w)

theorem telescope (act : L → X → X) (x : X) (d : X → X → ℝ) (ε : ℝ)
    (zero : d x x = 0)
    (tri : ∀ a b c, d a c ≤ d a b + d b c)
    (iso : ∀ i a b, d (act i a) (act i b) = d a b)
    (step : ∀ i, d (act i x) x ≤ ε) (w : List L) :
    d (run act x w) x ≤ (w.length : ℝ) * ε := by
  induction w with
  | nil => simp [run, zero]
  | cons a w ih =>
    rw [run, List.length_cons, Nat.cast_add, Nat.cast_one, add_mul, one_mul]
    exact (tri _ (act a x) _).trans (by rw [iso]; exact add_le_add ih (step a))

theorem fixed_words (act : L → X → X) (x : X)
    (h : ∀ i, act i x = x) (w : List L) : run act x w = x := by
  induction w with
  | nil => rfl
  | cons a w ih => rw [run, ih, h]
end Routing

section Sum
variable {ι : Type*} [Fintype ι]

theorem cost (p len leak : ι → ℝ) (ε : ℝ)
    (hp : ∀ i, 0 ≤ p i) (h : ∀ i, leak i ≤ len i * ε) :
    ∑ i, p i * leak i ≤ (∑ i, p i * len i) * ε := by
  rw [sum_mul]
  exact sum_le_sum fun i _ => by rw [mul_assoc]; exact mul_le_mul_of_nonneg_left (h i) (hp i)

-- Each target success is at most the trace of that effect.
theorem packing (s t : ι → ℝ) (dim p : ℝ)
    (ht : ∑ i, t i = dim) (hs : ∀ i, s i ≤ t i)
    (avg : (Fintype.card ι : ℝ) * p = ∑ i, s i) :
    (Fintype.card ι : ℝ) * p ≤ dim := by
  rw [avg, ← ht]
  exact sum_le_sum fun i _ => hs i

-- Diagonal entries of the final success projection in an evolved input basis.
theorem reset_bound {κ : Type*} [Fintype κ] (overlap : ι → κ → ℝ) (p : ℝ)
    (col : ∀ j, ∑ i, overlap i j ≤ 1)
    (avg : (Fintype.card ι : ℝ) * p = ∑ i, ∑ j, overlap i j) :
    (Fintype.card ι : ℝ) * p ≤ (Fintype.card κ : ℝ) := by
  rw [avg, sum_comm]
  calc
    _ ≤ ∑ _j : κ, (1 : ℝ) := sum_le_sum fun j _ => col j
    _ = _ := by simp

theorem hidden (s : ι → ℝ) (total : ∑ i, s i = 1) (p : ℝ)
    (hp : ∀ i, p ≤ s i) : (Fintype.card ι : ℝ) * p ≤ 1 := by
  calc
    _ = ∑ _i : ι, p := by simp
    _ ≤ ∑ i, s i := sum_le_sum fun i _ => hp i
    _ = _ := total

theorem variance_split (w x : ι → ℝ) (m : ℝ) (hw : ∑ i, w i = 1)
    (mean : ∑ i, w i * x i = m) :
    (∑ i, w i * x i * (1-x i)) + (∑ i, w i * (x i - m)^2) = m * (1-m) := by
  rw [← sum_add_distrib]
  have h (i : ι) : w i * x i * (1-x i) + w i * (x i-m)^2 =
      w i * x i * (1-2*m) + w i * m^2 := by ring
  simp_rw [h, sum_add_distrib, ← sum_mul, hw, mean]
  ring

theorem gram_loss (v b : ι → ℝ) (h : ∑ i, v i = (Fintype.card ι : ℝ)) :
    ∑ i, (1 + v i - 2*b i) = 2*(Fintype.card ι : ℝ) - 2*(∑ i, b i) := by
  rw [sum_sub_distrib, sum_add_distrib, ← mul_sum, h]
  simp [two_mul]
end Sum

-- A single amplification plane, good component s, bad component c.
def good (s c x y : ℝ) := (1-2*s^2)*x+2*s*c*y
def bad (s c x y : ℝ) := (1-2*s^2)*y-2*s*c*x

theorem rotate (s c x y : ℝ) (unit : s^2+c^2=1) :
    good s c x y ^ 2 + bad s c x y ^ 2 = x^2+y^2 := by
  unfold good bad
  linear_combination 4*s^2*(x^2+y^2)*unit

theorem triple (s c : ℝ) (unit : s^2+c^2=1) :
    good s c s c = 3*s-4*s^3 := by
  unfold good
  linear_combination 2*s*unit

theorem target_error (s c : ℝ) (unit : s^2+c^2=1) :
    (s-1)^2+c^2 = 2*(1-s) := by nlinarith

theorem scale_loss (s t : ℝ) :
    1+s^2-2*s*t = (1-s)^2+2*s*(1-t) := by ring

-- Counting lemma conditional on charging pops to runs and backward edges.
theorem deletions (k initial extra merges dropped : ℕ)
    (a : initial ≤ k) (b : extra ≤ k) (c : merges ≤ k)
    (loss : dropped = k + 2*(initial+extra) + merges) :
    dropped ≤ 6*k := by omega

theorem separate (n k d left right common : ℕ)
    (small : 6*k ≤ d) (loss : n ≤ left + 6*k)
    (same : left = right) (sub : right ≤ common)
    (code : common + d < n) : False := by omega

theorem forbidden_bonus (p : ℝ) (bonus : 1 < p) :
    ¬ (∀ x y : ℝ, 0 ≤ x^2 + 2*p*x*y + y^2) := by
  intro h
  linarith [h 1 (-1)]

theorem score_floor (s d z : ℝ) (hz : 0 ≤ z)
    (score : s = 12*(20*d+z)) : 240*d ≤ s := by linarith

end Inside
#print axioms Inside.telescope
#print axioms Inside.fixed_words
#print axioms Inside.cost
#print axioms Inside.packing
#print axioms Inside.reset_bound
#print axioms Inside.hidden
#print axioms Inside.variance_split
#print axioms Inside.gram_loss
#print axioms Inside.rotate
#print axioms Inside.triple
#print axioms Inside.target_error
#print axioms Inside.scale_loss
#print axioms Inside.deletions
#print axioms Inside.separate
#print axioms Inside.forbidden_bonus
#print axioms Inside.score_floor
