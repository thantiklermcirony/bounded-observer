import Span
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace Pairing485

variable {I J W : Type} [Fintype I] [Fintype J] [Fintype W]

noncomputable def dot (x y : I → J → ℝ) := ∑ i, ∑ j, x i j * y i j

theorem difference (x y : I → J → ℝ) :
    dot x x - (dot x y + dot x y) + dot y y =
    ∑ i, ∑ j, (x i j-y i j)^2 := by
  unfold dot
  simp only [← Finset.sum_add_distrib,← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => ?_
  ring

theorem identify (x y : W → I → J → ℝ) (p : W → ℝ) (hp : ∀ w, 0 < p w)
    (h : (∑ w, p w * (dot (x w) (x w) -
        (dot (x w) (y w) + dot (x w) (y w)) + dot (y w) (y w))) = 0) :
    x = y := by
  simp only [difference] at h
  have q (w : W) (i : I) := Finset.sum_nonneg (s := Finset.univ)
      (fun j _ => sq_nonneg (x w i j-y w i j))
  have r (w : W) := Finset.sum_nonneg (s := Finset.univ) (fun i _ => q w i)
  have s := (Finset.sum_eq_zero_iff_of_nonneg
    (fun w _ => mul_nonneg (hp w).le (r w))).mp h
  funext w i j
  have a := (mul_eq_zero.mp (s w (Finset.mem_univ w))).resolve_left (hp w).ne'
  have b := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => q w i)).mp a i (Finset.mem_univ i)
  have c := (Finset.sum_eq_zero_iff_of_nonneg
    (fun j _ => sq_nonneg (x w i j-y w i j))).mp b j (Finset.mem_univ j)
  exact sub_eq_zero.mp (sq_eq_zero_iff.mp c)

open Module Span485

variable {V Z α : Type} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    [AddCommGroup Z] [Module ℝ Z] [FiniteDimensional ℝ Z]

theorem allLengths (T : α → Module.End ℝ V) (U : α → Module.End ℝ Z)
    (v : V) (z : Z) (hv : v ≠ 0) (l : V →ₗ[ℝ] ℝ) (r : Z →ₗ[ℝ] ℝ)
    (k : ℕ) (bound : finrank ℝ V + finrank ℝ Z ≤ k+1)
    (x y : W → I → J → ℝ) (p : W → ℝ) (hp : ∀ w, 0 < p w)
    (tables : ∀ w : List α, w.length ≤ k → ∃ a i j,
      x a i j = l (run T v w) ∧ y a i j = r (run U z w))
    (h : (∑ w, p w * (dot (x w) (x w) -
        (dot (x w) (y w) + dot (x w) (y w)) + dot (y w) (y w))) = 0) :
    ∀ w, l (run T v w) = r (run U z w) := by
  apply Span485.compare T U v z hv l r k bound
  intro w hw
  obtain ⟨a,i,j,hl,hr⟩ := tables w hw
  rw [← hl,← hr,identify x y p hp h]

end Pairing485

#print axioms Pairing485.difference
#print axioms Pairing485.identify
#print axioms Pairing485.allLengths
