import Mathlib
open Finset
namespace Reuse
-- Aggregate the projection constraints on a helper face.
theorem face (a b : ℝ) (norm : a+b=2) (left : 1 ≤ a) (right : 1 ≤ b) :
    a=1 ∧ b=1 := by constructor <;> linarith

-- The nontrivial helper component on one allowed double flip has opposite signs.
-- On two different flip types this removes the constant and two linear terms.
theorem cancel {E : Type} [AddCommGroup E] [Module ℝ E] (a d : E)
    (u : a+d+a+d=0) (v : a-d+a-d=0) : a=0 ∧ d=0 := by
  have four : (4:ℝ) ≠ 0 := by norm_num
  have ha : (4:ℝ) • a=0 := by
    rw [show (4:ℝ) • a = (a+d+a+d)+(a-d+a-d) by module,u,v,add_zero]
  have hd : (4:ℝ) • d=0 := by
    rw [show (4:ℝ) • d = (a+d+a+d)-(a-d+a-d) by module,u,v,sub_self]
  exact ⟨(smul_eq_zero.mp ha).resolve_left four,(smul_eq_zero.mp hd).resolve_left four⟩

-- An exact sum of projection diagonals equal to the identity kills all the other terms.
theorem vanish {ι : Type} [Fintype ι] (p : ι → ℝ) (nn : ∀ i, 0 ≤ p i)
    (h : ∑ i, p i = 0) (i : ι) : p i = 0 := by
  have t : p i ≤ ∑ j, p j := single_le_sum (fun j _ => nn j) (mem_univ i)
  linarith [nn i]

-- The noncommutative control algebra for the order-sensitive test.
theorem order {R : Type} [Ring R] (a b s t : R) (ca : ∀ z, a*z=z*a)
    (cb : ∀ z, b*z=z*b) :
    (a+b*s)*(a+b*t)-(a+b*t)*(a+b*s)=b*b*(s*t-t*s) := by
  simp only [add_mul,mul_add,mul_sub,← mul_assoc]
  have ha (x : R) : b*x*a = a*b*x := by rw [← ca (b*x),mul_assoc]
  have hb (x : R) : b*x*b = b*b*x := by rw [← cb (b*x),mul_assoc]
  rw [ha s,ha t,hb s,hb t]
  abel

theorem square {R : Type} [Ring R] (s t : R) (hs : s*s=1) (ht : t*t=1)
    (anti : t*s= -(s*t)) : (s*t)*(s*t)= -1 := by
  rw [← mul_assoc,mul_assoc s t s,anti,mul_neg,← mul_assoc s s t,hs,
      one_mul,neg_mul,ht]

theorem split {R : Type} [Ring R] (s t : R) (hs : s*s=1) (ht : t*t=1)
    (anti : t*s= -(s*t)) :
    (s+t)*(s+t)=1+1 ∧ (s-t)*(s-t)=1+1 ∧
    (s+t)*(s-t) = -((s-t)*(s+t)) := by
  simp only [add_mul,sub_mul,mul_add,mul_sub,hs,ht,anti]
  exact ⟨by abel,by abel,by abel⟩

-- Spectral moments of the difference superoperator. If the second and fourth
-- normalized moments match one unit, every occupied line is +1 or -1.
theorem lines {ι : Type} [Fintype ι] (w x : ι → ℝ) (nn : ∀ i, 0 ≤ w i)
    (one : ∑ i, w i = 1) (two : ∑ i, w i * (x i)^2 = 1)
    (four : ∑ i, w i * (x i)^4 = 1) (i : ι) (pos : 0 < w i) :
    x i = 1 ∨ x i = -1 := by
  have eq : ∑ j, w j * ((x j)^2 - 1)^2 = 0 := by
    have h (j : ι) : w j * ((x j)^2-1)^2 =
        w j * (x j)^4 - 2 * (w j * (x j)^2) + w j := by ring
    simp_rw [h]
    rw [sum_add_distrib,sum_sub_distrib,← mul_sum,one,two,four]
    norm_num
  have g := vanish _ (fun j => mul_nonneg (nn j) (sq_nonneg _)) eq i
  have h := (mul_eq_zero.mp g).resolve_left pos.ne'
  have v : (x i-1)*(x i+1)=0 := by nlinarith
  rcases mul_eq_zero.mp v with l|r
  · exact Or.inl (by linarith)
  · exact Or.inr (by linarith)

-- The signed double commutator splits into its Hermitian and skew-Hermitian parts.
theorem sides {R : Type} [Ring R] [Module.IsTorsionFree ℕ R] (a b : R)
    (h : a*a-2*a*b+b*b=1) (g : a*a-2*b*a+b*b=1) :
    a*b=b*a ∧ (a-b)*(a-b)=1 := by
  have d : (2:ℕ) • (a*b)=(2:ℕ) • (b*a) := by
    simp only [two_nsmul]
    simp only [two_mul,add_mul] at h g
    calc
      a*b+a*b = a*a+b*b-(a*a-(a*b+a*b)+b*b) := by abel
      _ = a*a+b*b-(a*a-(b*a+b*a)+b*b) := by rw [h,g]
      _ = b*a+b*a := by abel
  have c : a*b=b*a := smul_right_injective R (by decide : (2:ℕ) ≠ 0) d
  refine ⟨c,?_⟩
  simp only [two_mul,add_mul,c] at h
  rw [sub_mul,mul_sub,mul_sub,c]
  exact (by abel_nf at h ⊢; exact h)

end Reuse
#print axioms Reuse.face
#print axioms Reuse.cancel
#print axioms Reuse.vanish
#print axioms Reuse.order
#print axioms Reuse.square
#print axioms Reuse.split
#print axioms Reuse.lines
#print axioms Reuse.sides
