import InsideKernel.Law
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Tactic.Ring

namespace LawSign485
open Matrix InsideKernel.Reconstruction
open scoped Matrix ComplexOrder
variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}

noncomputable def difference (W : M → ℂ) (a b : M) : ℂ :=
  W (star a*a) - W (star a*b) - (W (star b*a) - W (star b*b))

theorem separation (h : Law W) :
    ∃ (n : ℕ) (q : QuantumWeb M n), W 1 = n ∧ (∀ g, (q.act g).trace = W g) ∧
    ∀ a b, difference W a b = 0 ↔ q.act a = q.act b := by
  obtain ⟨n,q,hq⟩ := (one_law_iff_quantum W).mp h
  refine ⟨n,q,?_,hq,?_⟩
  · rw [← hq 1,map_one,Matrix.trace_one,Fintype.card_fin]
  intro a b
  have e : difference W a b =
      ((q.act a-q.act b)ᴴ * (q.act a-q.act b)).trace := by
    rw [Matrix.conjTranspose_sub,Matrix.sub_mul,Matrix.mul_sub,Matrix.mul_sub,
        Matrix.trace_sub,Matrix.trace_sub,Matrix.trace_sub]
    simp only [difference,← q.echo,← map_mul,hq]
  rw [e,Matrix.trace_conjTranspose_mul_self_eq_zero_iff,sub_eq_zero]

theorem returned (h : Law W) (a b : M) (ha : star a*a=1) (hb : star b*b=1) :
    difference W a b = 2*(W 1 - ((W (star a*b)).re : ℂ)) := by
  obtain ⟨n,q,hq⟩ := (one_law_iff_quantum W).mp h
  have u : W (star b*a) = star (W (star a*b)) := by
    rw [← hq, ← hq, map_mul, map_mul, q.echo, q.echo,← Matrix.trace_conjTranspose,
      Matrix.conjTranspose_mul,Matrix.conjTranspose_conjTranspose]
  have g (z : ℂ) : (2:ℂ)*z.re=z+star z := by
    apply Complex.ext <;> simp
    ring
  unfold difference
  rw [ha,hb,u,mul_sub,g]
  ring

theorem criterion (h : Law W) :
    ∃ (n : ℕ) (q : QuantumWeb M n), W 1 = n ∧ (∀ g, (q.act g).trace = W g) ∧
    ∀ a b, star a*a=1 → star b*b=1 →
      (((W (star (a*b)*(b*a))).re : ℂ) = W 1 ↔ q.act a * q.act b = q.act b * q.act a) := by
  obtain ⟨n,q,hn,hq,d⟩ := separation h
  refine ⟨n,q,hn,hq,?_⟩
  intro a b ha hb
  have t (x y : M) (p : star x*x=1) (r : star y*y=1) : star (x*y)*(x*y)=1 := by
    rw [star_mul,mul_assoc,← mul_assoc (star x),p,one_mul,r]
  rw [← map_mul,← map_mul,← d,returned h _ _ (t a b ha hb) (t b a hb ha)]
  rw [mul_eq_zero,or_iff_right (by norm_num : (2:ℂ) ≠ 0),sub_eq_zero,eq_comm]

end LawSign485

#print axioms LawSign485.separation
#print axioms LawSign485.returned
#print axioms LawSign485.criterion
