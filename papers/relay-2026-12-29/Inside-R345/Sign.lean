import Mathlib.Analysis.Complex.Basic
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Tactic.Ring

/-! Finite histories under an antiunitary change of convention.
The transformation of each propagator is a hypothesis, derived in Square.md.
The final lemmas concern an independently oriented preparation. -/
namespace Sign345
noncomputable section
open scoped ComplexConjugate
variable {ι : Type*} [Fintype ι]

def turn (q : ι → ℂ) (A : Matrix ι ι ℂ) : Matrix ι ι ℂ :=
  fun i j => q i * q j * conj (A i j)

theorem compose (q : ι → ℂ) (hs : ∀ i, q i * q i = 1) (A B : Matrix ι ι ℂ) :
    turn q (A * B) = turn q A * turn q B := by
  ext i j
  simp only [turn, Matrix.mul_apply, map_sum, map_mul, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro k _
  calc
    _ = q i * q j * (conj (A i k) * conj (B k j)) * (q k * q k) := by rw [hs, mul_one]
    _ = _ := by ring

omit [Fintype ι] in
theorem diagonal (q : ι → ℂ) (hs : ∀ i, q i * q i = 1)
    (A : Matrix ι ι ℂ) (i : ι) :
    turn q A i i = conj (A i i) := by simp [turn,hs]

theorem trace_turn (q : ι → ℂ) (hs : ∀ i, q i * q i = 1) (A : Matrix ι ι ℂ) :
    Matrix.trace (turn q A) = conj (Matrix.trace A) := by
  simp only [Matrix.trace, Matrix.diag_apply, diagonal q hs, map_sum]

omit [Fintype ι] in
theorem fixed_event (q : ι → ℂ) (hs : ∀ i, q i * q i = 1)
    (P : Matrix ι ι ℂ) (off : ∀ i j, i ≠ j → P i j = 0)
    (on : ∀ i, conj (P i i) = P i i) : turn q P = P := by
  ext i j
  by_cases h : i = j
  · subst j
    exact (diagonal q hs P i).trans (on i)
  · simp [turn,off i j h]

variable [DecidableEq ι]

omit [Fintype ι] in
theorem identity_turn (q : ι → ℂ) (hs : ∀ i, q i * q i = 1) :
    turn q 1 = 1 := by
  apply fixed_event q hs
  · intro i j h
    simp [h]
  · intro i
    simp

theorem word (q : ι → ℂ) (hs : ∀ i, q i * q i = 1)
    (L : List (Matrix ι ι ℂ)) :
    (L.map (turn q)).prod = turn q L.prod := by
  induction L with
  | nil => simp [identity_turn q hs]
  | cons A L ih => simp only [List.map_cons,List.prod_cons,ih,compose q hs]

theorem real_return (q : ι → ℂ) (hs : ∀ i, q i * q i = 1)
    (L : List (Matrix ι ι ℂ)) :
    (Matrix.trace (L.map (turn q)).prod).re = (Matrix.trace L.prod).re := by
  rw [word q hs, trace_turn q hs, Complex.conj_re]

theorem contrast (d x h : ℝ) :
    (x^2 + (d/2-1)^2*h)/2 - (x^2 + (d/2+1)^2*h)/2 = -d*h := by ring

theorem recover (d x h y plus minus : ℝ) (hy : y = 1-4*h) (hny : y ≠ 1)
    (hp : plus = (x^2+(d/2-1)^2*h)/2)
    (hm : minus = (x^2+(d/2+1)^2*h)/2) :
    -4*(plus-minus)/(1-y) = d := by
  rw [hp,hm,contrast]
  apply (div_eq_iff (sub_ne_zero.mpr (Ne.symm hny))).mpr
  rw [hy]
  ring

theorem recover_one (d x h y plus : ℝ) (hy : y = 1-4*h) (hny : y ≠ 1)
    (hp : plus = (x^2+(d/2-1)^2*h)/2)
    (hn : x^2+(4+d^2/4)*h = 1) :
    (1+3*y-8*plus)/(1-y) = d := by
  apply (div_eq_iff (sub_ne_zero.mpr (Ne.symm hny))).mpr
  rw [hy,hp]
  calc
    _ = d * (1 - (1 - 4*h)) + 4*(1-(x^2+(4+d^2/4)*h)) := by ring
    _ = _ := by rw [hn]; ring

#print axioms compose
#print axioms diagonal
#print axioms trace_turn
#print axioms fixed_event
#print axioms identity_turn
#print axioms word
#print axioms real_return
#print axioms contrast
#print axioms recover
#print axioms recover_one
end
end Sign345
