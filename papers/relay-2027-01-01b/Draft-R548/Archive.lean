import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Inside548
noncomputable section

variable {Ω I : Type*} [Fintype Ω]

structure Pool (Ω I : Type*) [Fintype Ω] where
  w : Ω → ℝ
  pos : ∀ t, 0 < w t
  total : ∑ t, w t = 1
  b : Ω → I → ℝ

variable (P : Pool Ω I)

def D (i j : I) : ℝ := ∑ t, P.w t * (P.b t i * P.b t j)
def fourth (p : I) : ℝ := ∑ t, P.w t * (P.b t p)^4

def Fixed : Prop := ∀ t i j, P.b t i * P.b t j = D P i j

def Pass (p : I) : Prop :=
  fourth P p = D P p p ^ 2 ∧ ∀ i, D P p p * D P i i = D P i p ^ 2

theorem zero_squares (v : Ω → ℝ)
    (h : ∑ t, P.w t * v t ^ 2 = 0) (t : Ω) : v t = 0 := by
  have nn : ∀ u ∈ Finset.univ, 0 ≤ P.w u * v u ^ 2 :=
    fun u _ => mul_nonneg (P.pos u).le (sq_nonneg _)
  have a := (Finset.sum_eq_zero_iff_of_nonneg nn).mp h t (Finset.mem_univ t)
  have b := (mul_eq_zero.mp a).resolve_left (P.pos t).ne'
  nlinarith

theorem all_zero (h : ∀ i, D P i i = 0) : Fixed P := by
  have z (t : Ω) (i : I) : P.b t i = 0 := by
    apply zero_squares P (fun u => P.b u i) _ t
    simpa only [sq,D] using h i
  intro t i j
  simp [D,z]

theorem variance (p : I) :
    ∑ t, P.w t * ((P.b t p)^2 - D P p p)^2 = fourth P p - D P p p ^ 2 := by
  calc
    _ = fourth P p - 2 * D P p p * D P p p + D P p p ^ 2 * (∑ t, P.w t) := by
      conv_rhs => arg 1; arg 1; unfold fourth
      conv_rhs => arg 1; arg 2; arg 2; unfold D
      rw [Finset.mul_sum,Finset.mul_sum,← Finset.sum_sub_distrib,← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun t _ => by ring
    _ = _ := by rw [P.total]; ring

theorem residual (p i : I) :
    ∑ t, P.w t * (D P p p * P.b t i - D P i p * P.b t p)^2 =
    D P p p * (D P p p * D P i i - D P i p ^ 2) := by
  calc
    _ = D P p p ^ 2 * D P i i - 2 * D P p p * D P i p * D P i p +
        D P i p ^ 2 * D P p p := by
      conv_rhs => arg 1; arg 1; arg 2; unfold D
      conv_rhs => arg 1; arg 2; arg 2; unfold D
      conv_rhs => arg 2; arg 2; unfold D
      rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib,
        ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun t _ => by ring
    _ = _ := by ring

theorem pivot_constant (p : I) (h : Pass P p) (t : Ω) :
    P.b t p ^ 2 = D P p p := by
  apply sub_eq_zero.mp
  apply zero_squares P (fun u => P.b u p ^ 2 - D P p p) _ t
  rw [variance,h.1,sub_self]

theorem along_line (p : I) (h : Pass P p) (t : Ω) (i : I) :
    D P p p * P.b t i = D P i p * P.b t p := by
  apply sub_eq_zero.mp
  apply zero_squares P (fun u => D P p p * P.b u i - D P i p * P.b u p) _ t
  rw [residual,h.2 i,sub_self,mul_zero]

theorem single_pivot (p : I) (hp : 0 < D P p p) (h : Pass P p) (t : Ω) (i j : I) :
    P.b t i * P.b t j = D P i p * D P j p / D P p p := by
  apply (mul_left_cancel₀ hp.ne')
  rw [mul_comm (D P p p) (_ / _), div_mul_cancel₀ _ hp.ne']
  apply (mul_left_cancel₀ hp.ne')
  calc
    _ = (D P p p * P.b t i) * (D P p p * P.b t j) := by ring
    _ = D P i p * D P j p * P.b t p ^ 2 := by
      rw [along_line P p h t i, along_line P p h t j]; ring
    _ = _ := by rw [pivot_constant P p h t]; ring

theorem test_fixed (p : I) (hp : 0 < D P p p) :
    Pass P p ↔ Fixed P := by
  constructor
  · intro h t i j
    have he : D P i j = (∑ u, P.w u) * (D P i p * D P j p / D P p p) := by
      rw [Finset.sum_mul]
      apply Finset.sum_congr rfl
      intro u _
      rw [single_pivot P p hp h u i j]
    rw [he,P.total,one_mul,single_pivot P p hp h t i j]
  · intro h
    constructor
    · apply sub_eq_zero.mp
      rw [← variance]
      exact Finset.sum_eq_zero fun t _ => by rw [sq (P.b t p),h t p p]; ring
    · intro i
      have hex : ∃ t : Ω, True := by
        by_contra! no
        have emp : IsEmpty Ω := ⟨fun t => no t⟩
        have hh := P.total
        simp at hh
      obtain ⟨t,_⟩ := hex
      rw [← h t p p,← h t i i,← h t i p]
      ring

end
end Inside548

#print axioms Inside548.zero_squares
#print axioms Inside548.all_zero
#print axioms Inside548.variance
#print axioms Inside548.residual
#print axioms Inside548.pivot_constant
#print axioms Inside548.along_line
#print axioms Inside548.single_pivot
#print axioms Inside548.test_fixed
