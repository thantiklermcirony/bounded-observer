import Mathlib
noncomputable section
open Finset
namespace Modes

theorem oneMode (a b z : ℝ) (h : 2*|z| ≤ 2-a^2-b^2) :
    a*b*z ≤ |a*b| * (1-|a*b|) ∧ 2*|a*b| ≤ a^2+b^2 := by
  have t : 2*|a*b| ≤ a^2+b^2 := by
    rw [abs_mul]
    nlinarith [sq_abs a,sq_abs b,sq_nonneg (|a|-|b|)]
  refine ⟨?_, t⟩
  calc
    _ ≤ |a*b*z| := le_abs_self _
    _ = |a*b| * |z| := abs_mul _ _
    _ ≤ _ := mul_le_mul_of_nonneg_left (by linarith) (abs_nonneg _)

theorem tail {ι : Type} [Fintype ι] (u v : ι → ℝ) (a b : ℝ)
    (hu : a^2 + ∑ i, u i ^ 2 = 1) (hv : b^2 + ∑ i, v i ^ 2 = 1) :
    2*|∑ i, u i * v i| ≤ 2-a^2-b^2 := by
  have lo : 0 ≤ ∑ i, ((u i)^2 + (v i)^2 - 2*(u i * v i)) :=
    sum_nonneg fun i _ => by nlinarith [sq_nonneg (u i-v i)]
  have hi : 0 ≤ ∑ i, ((u i)^2 + (v i)^2 + 2*(u i * v i)) :=
    sum_nonneg fun i _ => by nlinarith [sq_nonneg (u i+v i)]
  simp only [sum_add_distrib,sum_sub_distrib,← Finset.mul_sum] at lo hi
  rcases le_total 0 (∑ i, u i * v i) with h|h
  · rw [abs_of_nonneg h];linarith
  · rw [abs_of_nonpos h];linarith

theorem tangent (z u : ℝ) : z*(1-z) ≤ (1-2*u)*z+u^2 := by
  nlinarith [sq_nonneg (z-u)]

theorem one {ι : Type} [Fintype ι] (a b z : ι → ℝ) (u : ℝ)
    (hu : 2*u ≤ 1) (scale : (Fintype.card ι : ℝ)*u=1)
    (ha : ∑ i, a i ^ 2 = 1) (hb : ∑ i, b i ^ 2 = 1)
    (unit : ∀ i, 2*|z i| ≤ 2-a i ^2-b i ^2) :
    ∑ i, a i * b i * z i ≤ 1-u := by
  have bound := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => (oneMode _ _ _ (unit i)).2)
  rw [sum_add_distrib,ha,hb,← Finset.mul_sum] at bound
  calc
    _ ≤ ∑ i, ((1-2*u)*|a i*b i|+u^2) :=
      sum_le_sum fun i _ => (oneMode _ _ _ (unit i)).1.trans (tangent _ _)
    _ = (1-2*u)*(∑ i, |a i*b i|) + (Fintype.card ι : ℝ)*u^2 := by
      rw [sum_add_distrib,← Finset.mul_sum,sum_const,card_univ,nsmul_eq_mul]
    _ ≤ (1-2*u)*1 + (Fintype.card ι : ℝ)*u^2 := by
      exact add_le_add (mul_le_mul_of_nonneg_left (by linarith) (by linarith)) le_rfl
    _ = _ := by linear_combination u*scale

theorem width {ι : Type} [Fintype ι] (p energy : ι → ℝ) (w : ℝ)
    (cap : ∀ i, p i ≤ w) (pos : ∀ i, 0 ≤ energy i * p i)
    (norm : ∑ i, energy i * p i = 1) :
    ∑ i, energy i * p i ^ 2 ≤ w := by
  calc
    _ ≤ ∑ i, (energy i*p i)*w := by
      refine sum_le_sum (fun i _ => ?_)
      rw [sq,← mul_assoc]
      exact mul_le_mul_of_nonneg_left (cap i) (pos i)
    _ = _ := by rw [← Finset.sum_mul,norm,one_mul]

theorem floor (p loss m : ℝ) (hi : 2*p-1 ≤ 1-m) (eq : loss = 1-p) :
    m/2 ≤ loss := by linarith

end Modes

#print axioms Modes.oneMode
#print axioms Modes.tail
#print axioms Modes.tangent
#print axioms Modes.one
#print axioms Modes.width
#print axioms Modes.floor
