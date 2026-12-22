import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Signs
open Finset
variable {I : Type*} [DecidableEq I] [Fintype I]

omit [DecidableEq I] in
theorem cancellation (f : I → ℝ) (flip : Equiv.Perm I)
    (h : ∀ i, f (flip i) = -f i) : ∑ i, f i = 0 := by
  have a := Equiv.sum_comp flip f
  simp_rw [h,sum_neg_distrib] at a
  linarith

theorem simplex (a b : I → ℝ) (e : I) (flip : Equiv.Perm I)
    (zero : a e * b e = 1) (h : ∀ i, a (flip i)*b (flip i) = -(a i*b i)) :
    ∑ i ∈ univ.erase e, a i * b i = -1 := by
  have aux := cancellation (fun i => a i*b i) flip h
  have m := sum_erase_add univ (fun i => a i*b i) (mem_univ e)
  rw [zero,aux] at m
  linarith

theorem norm (a : I → ℝ) (e : I) (h : ∀ i, a i * a i = 1) :
    ∑ i ∈ univ.erase e, a i*a i = (Fintype.card I : ℝ) - 1 := by
  have m := sum_erase_add univ (fun i => a i*a i) (mem_univ e)
  rw [h e] at m
  have u : ∑ i, a i*a i = (Fintype.card I : ℝ) := by simp [h]
  linarith

theorem decoder {M x y : ℝ} (m : 1<M) (hx : M*x^2=1) (hy : x^2+y^2=1) :
    x^2+y^2*(-1/(M-1)) = 0 := by
  have d : M-1 ≠ 0 := by linarith
  field_simp
  linarith

end Signs

#print axioms Signs.cancellation
#print axioms Signs.simplex
#print axioms Signs.norm
#print axioms Signs.decoder
