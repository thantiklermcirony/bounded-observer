import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Four visits. Gram dependence, equalities on a fitted plane and
loss estimates. Normalized state matrices are treated in real coordinates. -/
namespace Four404

theorem relation {ι : Type} [Fintype ι] (a b c d : ι → ℝ)
    (aa : ∑ i, a i^2=1) (bb : ∑ i, b i^2=1)
    (cc : ∑ i, c i^2=1) (dd : ∑ i, d i^2=1)
    (ab : ∑ i, a i*b i=1/3) (bc : ∑ i, b i*c i=1/3)
    (cd : ∑ i, c i*d i=1/3) (ac : ∑ i, a i*c i=1/9)
    (bd : ∑ i, b i*d i=1/9) (ad : ∑ i, a i*d i=25/27) :
    ∀ i, 3*a i+c i=b i+3*d i := by
  let u := fun i => 3*a i+c i-(b i+3*d i)
  have sq (i : ι) : u i^2 =
      9*a i^2 + b i^2 + c i^2 + 9*d i^2
      - 6*(a i*b i) - 2*(b i*c i) - 6*(c i*d i)
      + 6*(a i*c i) + 6*(b i*d i) - 18*(a i*d i) := by
    dsimp [u]
    ring
  have eq : ∑ i, u i^2=0 := by
    simp_rw [sq]
    simp only [Finset.sum_add_distrib,Finset.sum_sub_distrib, ← Finset.mul_sum,
      aa,bb,cc,dd,ab,bc,cd,ac,bd,ad]
    norm_num
  intro i
  have p := Finset.single_le_sum (f:=fun j => u j^2)
    (fun j _ => sq_nonneg (u j)) (Finset.mem_univ i)
  rw [eq] at p
  have q : u i=0 := by nlinarith [sq_nonneg (u i)]
  exact sub_eq_zero.mp q

theorem filterGap (q b : ℝ) (l : 0<q) (h : q<1) (t : b<1) :
    q^2+q*(1-q)*b<q := by
  nlinarith [mul_pos (mul_pos l (sub_pos.mpr h)) (sub_pos.mpr t)]

theorem leakage (r s : ℝ) (hr : 0≤r) (hs : s^2 ≤ 1/1000)
    (h : (3/4)*(8/9-3*s^2)*r ≤ 64*(1+1.415*s)^2) : 1+r ≤ 112 := by
  have su : s ≤ 0.032 := by nlinarith
  have t := mul_le_mul_of_nonneg_right hs hr
  nlinarith

theorem planeLoss (t x y d : ℝ) (hd : 0 ≤ d)
    (mass : 1-112*d ≤ t) (aa : x ≤ 1/3+2*d) (bb : y ≤ 1/3+7*d) :
    1-240*d ≤ 2*t-(3/2)*(x+y) := by linarith

theorem lastLoss (t x y d : ℝ) (hd : 0 ≤ d)
    (mass : t ≤ 1) (aa : 25/27-2*d ≤ x) (bb : 1/3-7*d ≤ y) :
    1-9*d ≤ -2/3*t+(3/2)*x+(5/6)*y := by linarith

end Four404

#print axioms Four404.relation
#print axioms Four404.filterGap
#print axioms Four404.leakage
#print axioms Four404.planeLoss
#print axioms Four404.lastLoss
