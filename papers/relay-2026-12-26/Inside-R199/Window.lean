import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Window

-- Scalar coefficient after subtracting the coherent displacement.
theorem cancel {g v w z u c r : ℝ} (target : c*(1-u)=v) :
    -g*(v+w)+g*c*(1-u-z+r/2) = -g*(w+c*z-c*r/2) := by
  rw [← target]
  ring

-- L is a supremum of the shell residual over a spectral subspace.
theorem absorb {L d A : ℝ} (hL : 0 ≤ L) (half : d ≤ 1/2)
    (est : L ≤ d*L+A) : L ≤ 2*A := by
  linarith [mul_le_mul_of_nonneg_right half hL]

theorem weight {F L x t : ℝ}
    (projected : F ≤ (x+L)^2) (vacuum : x^2 ≤ t)
    (residual : L^2 ≤ t) : F ≤ 4*t := by
  nlinarith [sq_nonneg (x-L)]

theorem scales {a B : ℝ} (ha : 0 < a) (hB : 0 < B) :
    let z := B/(1+B*(1+1/a))
    0 < z ∧ z/a < 1-z ∧ B*((1-z)-z/a) = z := by
  dsimp
  have hp : 0 < 1+B*(1+1/a) :=
    add_pos zero_lt_one (mul_pos hB (add_pos zero_lt_one (one_div_pos.mpr ha)))
  have eq : B*((1-B/(1+B*(1+1/a)))-B/(1+B*(1+1/a))/a) =
      B/(1+B*(1+1/a)) := by
    field_simp
    ring
  have pos := div_pos hB hp
  refine ⟨pos, ?_, eq⟩
  by_contra! bad
  have minus : 1-B/(1+B*(1+1/a))-B/(1+B*(1+1/a))/a ≤ 0 := by linarith
  have := mul_nonpos_of_nonneg_of_nonpos hB.le minus
  linarith

-- Transfer the exponent to an exclusion of a proposed upper estimate.
theorem rate {G Z D t : ℝ} (inverse : G*Z = 1)
    (g0 : 0 ≤ G) (z0 : 0 ≤ Z) (response : G ≤ D) (small : D*t < 1) :
    t < Z := by
  by_contra! hi
  linarith [mul_le_mul_of_nonneg_right response z0,
    mul_le_mul_of_nonneg_left hi (le_trans g0 response)]

-- After k eliminations multiply the remaining vacuum norm by c^k.
-- Each weighted residual is at most U.
theorem bands {c U : ℝ} (q e : ℕ → ℝ)
    (pos : 0 ≤ c)
    (peel : ∀ k, q k ≤ c*q (k+1)+e k)
    (err : ∀ k, c^k*e k ≤ U) (n : ℕ) :
    q 0 ≤ c^n*q n + (n:ℝ)*U := by
  induction n with
  | zero => simp
  | succ k ih =>
    have h := mul_le_mul_of_nonneg_left (peel k) (pow_nonneg pos k)
    rw [pow_succ, Nat.cast_succ]
    linarith [err k]

theorem ordered {k m a N B : ℝ} (s : 0 ≤ B) (h : 0 ≤ m)
    (early : N-a*m-2 ≤ k) (weak : a*B ≤ 1) :
    B*N-2*B ≤ B*k+m := by
  linarith [mul_le_mul_of_nonneg_left early s, mul_le_mul_of_nonneg_right weak h]

#print axioms cancel
#print axioms absorb
#print axioms weight
#print axioms scales
#print axioms rate
#print axioms bands
#print axioms ordered
end Window
