import Span
import Mathlib.Tactic.Linarith

namespace Silent485
open Span485 Module Submodule

variable {F V α : Type} [Field F] [AddCommGroup V] [Module F V]
    [FiniteDimensional F V]

theorem observe (T : α → Module.End F V) (o : V →ₗ[F] F)
    (faith : ∀ y, (∀ w, o (run T y w) = 0) → y = 0)
    (m : ℕ) (dim : finrank F V ≤ m+1)
    (y : V) (h : ∀ w : List α, w.length ≤ m → o (run T y w) = 0) : y = 0 := by
  by_cases t : y = 0
  · exact t
  exact faith _ (propagate T y t o m ((reach T y (m+1)).finrank_le.trans dim) h)

omit [FiniteDimensional F V] in
theorem diff (T : α → Module.End F V) (x y : V) (w : List α) :
    run T (x-y) w = run T x w - run T y w := by
  induction w with
  | nil => rfl
  | cons i w ih =>
    change T i (run T (x-y) w) = T i (run T x w) - T i (run T y w)
    rw [ih,map_sub]

theorem lengthBound (m k h : ℕ) (pos : 0 < k)
    (cost : m+1 + k*k ≤ h*h + k) : k + m + 1 ≤ h*h + 1 := by
  obtain _|l := k
  · omega
  nlinarith [Nat.zero_le (l*l)]

theorem silent (T : α → Module.End F V) (o : V →ₗ[F] F)
    (faith : ∀ y, (∀ w, o (run T y w) = 0) → y = 0)
    (x : V) (hx : x ≠ 0) (G : Module.End F V)
    (m k h : ℕ) (pos : 0 < k)
    (dim : finrank F V ≤ m+1)
    (small : finrank F (LinearMap.ker (G - LinearMap.id)) ≤ k)
    (cost : m+1 + k*k ≤ h*h + k)
    (test : ∀ u v : List α, u.length + v.length + 1 ≤ h*h+1 →
      o (run T (G (run T x u)) v) = o (run T (run T x u) v)) :
    ∀ u : List α, G (run T x u) = run T x u := by
  have sub : reach T x k ≤ LinearMap.ker (G - LinearMap.id) := by
    apply span_le.mpr
    rintro _ ⟨u,hu,rfl⟩
    change G (run T x u) - run T x u = 0
    apply observe T o faith m dim
    intro v hv
    rw [diff,map_sub,test u v (by have := lengthBound m k h pos cost; omega),sub_self]
  have bound := (Submodule.finrank_mono sub).trans small
  rcases progression T x hx k with impossible|stable
  · omega
  intro u
  exact sub_eq_zero.mp (show G (run T x u) - run T x u = 0 from sub (stable u))

end Silent485

#print axioms Silent485.observe
#print axioms Silent485.diff
#print axioms Silent485.lengthBound
#print axioms Silent485.silent
