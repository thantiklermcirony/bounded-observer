import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset

/- Selected algebra underlying the load scan. The dynamics and analytic
   reconstruction are written mathematics. -/
namespace Winding

theorem same_cost (p q h : ℝ) :
    (p^2+h)-(q^2+h) = (p-q)*(p+q) := by ring

theorem kernel (p q h t k r : ℝ)
    (f : k^2=p^2+h) (g : r^2=q^2+h) :
    (1+t^2*k^2)-(1+t^2*r^2)=t^2*(p-q)*(p+q) := by
  rw [f,g]
  ring

theorem mass {ι : Type} [Fintype ι] (w a : ι → ℝ)
    (h : ∑ i, w i = 1) (l : ℝ)
    (x : ι → ℝ) (g : ∀ i, a i*(x i^2+l^2)=w i*l^2) :
    ∑ i, a i*x i^2 = l^2*(1-∑ i, a i) := by
  have e := Finset.sum_congr (s₁ := Finset.univ) rfl (fun i _ => g i)
  simp only [mul_add,Finset.sum_add_distrib,← Finset.sum_mul,h] at e
  linarith

theorem coefficient (L c d k z w : ℝ)
    (h : 2*k*c=3) (g : d^2*w=c*L^2*(1-z)) :
    2*k*d^2*w=3*L^2*(1-z) := by
  rw [mul_assoc (2*k),g,← mul_assoc (2*k),← mul_assoc (2*k),h]

theorem identify (L d k j z w : ℝ) (hd : d ≠ 0) (hw : w ≠ 0)
    (u : 2*k*d^2*w=3*L^2*(1-z))
    (v : 2*j*d^2*w=3*L^2*(1-z)) : k=j := by
  have a := mul_right_cancel₀ (pow_ne_zero 2 hd) (mul_right_cancel₀ hw (u.trans v.symm))
  linarith

theorem three_loads (u v w h : ℝ) :
    3*(u+h*v+h^2*w)-12*(u+(h/2)*v+(h/2)^2*w)+9*(u+(h/3)*v+(h/3)^2*w)
       = h^2*w := by ring

theorem mass_shell (k r p q b : ℝ)
    (f : k^2=p^2+b^2) (g : r^2=q^2+b^2) :
    4*k*r*((p-q)^2-(k-r)^2) =
      ((p-q)^2-(k-r)^2)^2+4*b^2*(p-q)^2 := by
  have a : (k*r)^2=(p^2+b^2)*(q^2+b^2) := by rw [mul_pow,f,g]
  have u : (p-q)^2-(k-r)^2=2*(k*r-p*q-b^2) := by linear_combination -f-g
  rw [u]
  linear_combination 4*a

theorem slopes (a b c d s t : ℝ) (u : a*s+b=c*s+d)
    (v : a*t+b=c*t+d) (h : s ≠ t) : a=c ∧ b=d := by
  have z : a=c := mul_right_cancel₀ (sub_ne_zero.mpr h) (by
    linear_combination u-v)
  subst c
  exact ⟨rfl, by linarith⟩

theorem bounded_load (a b e v : ℝ) (h : a ≤ v) (k : v ≤ b) (he : 0 ≤ e) :
    (v-(a+b)/2)^2*e ≤ ((b-a)/2)^2*e := by
  apply mul_le_mul_of_nonneg_right _ he
  nlinarith only [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr k)]

#print axioms same_cost
#print axioms kernel
#print axioms mass
#print axioms coefficient
#print axioms identify
#print axioms three_loads
#print axioms mass_shell
#print axioms slopes
#print axioms bounded_load
end Winding
