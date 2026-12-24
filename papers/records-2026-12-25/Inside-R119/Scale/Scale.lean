import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.ByContra

/- Energy algebra, the finite visibility identity and its optimal pair bound.
   The relational reduction and trace-distance inequality are external hypotheses. -/
namespace Scale
open Finset
variable {ι : Type} [Fintype ι]

theorem inverse (p q a d : ℝ) (h : p^2 = q^2 + a^2) (hd : d=p-q) :
    2*p*d=a^2+d^2 := by
  rw [hd]
  linear_combination h

theorem unique (p q u v a : ℝ) (h : p^2=q^2+a^2) (k : u^2=v^2+a^2)
    (hpos : 0 < p-q) (hd : p-q=u-v) : p=u := by
  have f := inverse p q a (p-q) h rfl
  have g := inverse u v a (p-q) k hd
  apply mul_right_cancel₀ (ne_of_gt hpos)
  linarith

theorem strict_shift (p q u v a : ℝ) (h : p^2=q^2+a^2) (k : u^2=v^2+a^2)
    (hp : 0 < p-q) (hu : p < u) (hq : 0 ≤ q) (hv : 0 ≤ v) :
    u-v < p-q := by
  have lt : q < v := by nlinarith
  by_contra! bad
  have z := mul_le_mul_of_nonneg_right bad (show 0 ≤ u+v by linarith)
  nlinarith only [h,k,z,mul_pos hp (show 0 < (u+v)-(p+q) by linarith)]

theorem visibility (w x y : ι → ℝ) (hw : ∑ i, w i = 1) :
    1 - ((∑ i, w i * x i)^2 + (∑ i, w i * y i)^2) =
       ∑ i, ∑ j, w i * w j * (1-x i*x j-y i*y j) := by
  have term (i j : ι) :
      w i * w j * (1-x i*x j-y i*y j) =
        w i * w j - (w i*x i)*(w j*x j) - (w i*y i)*(w j*y j) := by ring
  simp_rw [term, sum_sub_distrib, ← mul_sum, hw, mul_one, ← sum_mul, ← pow_two, hw]
  ring

theorem compare_pairs (w x y a b : ι → ℝ) (C : ℝ)
    (hw : ∑ i, w i = 1) (hp : ∀ i, 0 ≤ w i)
    (h : ∀ i j, 1-x i*x j-y i*y j ≤ C^2*(1-a i*a j-b i*b j)) :
    1-((∑ i, w i*x i)^2+(∑ i, w i*y i)^2) ≤
      C^2*(1-((∑ i, w i*a i)^2+(∑ i, w i*b i)^2)) := by
  rw [visibility w x y hw, visibility w a b hw, mul_sum]
  apply sum_le_sum
  intro i _
  rw [mul_sum]
  apply sum_le_sum
  intro j _
  calc
    _ ≤ (w i*w j)*(C^2*(1-a i*a j-b i*b j)) :=
      mul_le_mul_of_nonneg_left (h i j) (mul_nonneg (hp i) (hp j))
    _ = _ := by ring

theorem one_momentum (x y D : ℝ) (h : x^2+y^2=1) (hd : D^2≤1-(x^2+y^2)) :
    D=0 := by nlinarith

theorem classical_invariant (Qb Qc N b c a Λ p F α η : ℝ)
    (hb : Qb*b^2=N^2) (hc : Qc*c^2=N^2)
    (hv : a*b*c=Λ*N) (ha : α*F*a^2*N^2=η*p^2) (hn : 0<N) :
    α*F*Λ^2*Qb*Qc=η*p^2 := by
  apply mul_right_cancel₀ (show N^4 ≠ 0 from ne_of_gt (pow_pos hn 4))
  calc
    _ = α*F*(Λ*N)^2*Qb*Qc*N^2 := by ring
    _ = α*F*a^2*N^2*(Qb*b^2)*(Qc*c^2) := by rw [← hv]; ring
    _ = _ := by rw [ha,hb,hc]; ring

theorem scale_twins (l Λ η z : ℝ) (h : z*Λ^2=η) :
    z*(l^2*Λ)^2=l^4*η := by
  rw [← h]
  ring

theorem scale_removed (l p q v a : ℝ) (hp : 0<p)
    (h : p^2=q^2+a^2) (k : (l*p)^2=v^2+a^2)
    (hpos : 0<p-q) (hd : p-q=l*p-v) : l=1 := by
  have he := unique p q (l*p) v a h k hpos hd
  apply mul_right_cancel₀ (ne_of_gt hp)
  rw [one_mul,← he]

end Scale
#print axioms Scale.inverse
#print axioms Scale.unique
#print axioms Scale.strict_shift
#print axioms Scale.visibility
#print axioms Scale.compare_pairs
#print axioms Scale.one_momentum
#print axioms Scale.classical_invariant
#print axioms Scale.scale_twins
#print axioms Scale.scale_removed
