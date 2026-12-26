import Mathlib.Analysis.Normed.Algebra.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.NoncommRing

namespace FrameAverage
variable {A : Type*} [NormedRing A] [NormedAlgebra ℝ A]

theorem denominator {u z err : ℝ} (small : err < z)
    (h : |z-u| ≤ err) : 0 < u := by
  linarith [(abs_le.mp h).2]

theorem normalize {X Y : A} {u z err : ℝ}
    (hz : 0 < z) (h : |z-u| ≤ err)
    (comp : ‖z • X - u • Y‖ ≤ err) (hy : ‖Y‖ ≤ 1) :
    ‖X-Y‖ ≤ 2*err/z := by
  have near : ‖(z-u) • Y‖ ≤ err := by
    rw [norm_smul, Real.norm_eq_abs]
    exact (mul_le_of_le_one_right (abs_nonneg _) hy).trans h
  rw [le_div_iff₀ hz, mul_comm, ← Real.norm_of_nonneg hz.le, ← norm_smul]
  have id : z • (X-Y) = (z • X-u • Y)-(z-u) • Y := by
    rw [smul_sub, sub_smul]
    abel
  rw [id]
  exact (norm_sub_le _ _).trans (by linarith)

omit [NormedAlgebra ℝ A] in
theorem product {a b : A} (ha : ‖a‖ ≤ 1) (hb : ‖b‖ ≤ 1) :
    ‖a*b‖ ≤ 1 := by
  exact (norm_mul_le _ _).trans ((mul_le_of_le_one_right (norm_nonneg _) hb).trans ha)

omit [NormedAlgebra ℝ A] in
theorem two {a b c d : A} {x y : ℝ} (ha : ‖a‖ ≤ 1) (hd : ‖d‖ ≤ 1)
    (h : ‖a-b‖ ≤ x) (k : ‖c-d‖ ≤ y) :
    ‖a*c-b*d‖ ≤ x+y := by
  have id : a*c-b*d = (a-b)*d+a*(c-d) := by noncomm_ring
  rw [id]
  refine (norm_add_le _ _).trans (add_le_add ?_ ?_)
  · exact (norm_mul_le _ _).trans ((mul_le_of_le_one_right (norm_nonneg _) hd).trans h)
  · exact (norm_mul_le _ _).trans ((mul_le_of_le_one_left (norm_nonneg _) ha).trans k)

omit [NormedAlgebra ℝ A] in
theorem four {x y : Fin 4 → A} {e : ℝ}
    (a : ∀ i, ‖x i‖ ≤ 1) (b : ∀ i, ‖y i‖ ≤ 1)
    (c : ∀ i, ‖x i-y i‖ ≤ e) :
    ‖x 0*x 1*(x 2*x 3)-y 0*y 1*(y 2*y 3)‖ ≤ 4*e := by
  have t := two (product (a 0) (a 1)) (product (b 2) (b 3))
    (two (a 0) (b 1) (c 0) (c 1)) (two (a 2) (b 3) (c 2) (c 3))
  linarith

theorem walk {x y : Fin 4 → A} {u z err : ℝ} (hz : 0 < z)
    (h : |z-u| ≤ err) (a : ∀ i, ‖x i‖ ≤ 1) (b : ∀ i, ‖y i‖ ≤ 1)
    (num : ∀ i, ‖z • x i-u • y i‖ ≤ err) :
    ‖x 0*x 1*(x 2*x 3)-y 0*y 1*(y 2*y 3)‖ ≤ 8*err/z := by
  have t := four a b (fun i => normalize hz h (num i) (b i))
  rw [show 8*err/z = 4*(2*err/z) by ring]
  exact t

end FrameAverage

#print axioms FrameAverage.denominator
#print axioms FrameAverage.normalize
#print axioms FrameAverage.product
#print axioms FrameAverage.two
#print axioms FrameAverage.four
#print axioms FrameAverage.walk
