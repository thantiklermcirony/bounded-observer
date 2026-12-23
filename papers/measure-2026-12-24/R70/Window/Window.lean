import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace CausalWindow

theorem radialLaplacian (x y t f₁ f₂ : ℝ) (ht : 0<t) (hn : x^2+y^2=t^2) :
    f₂*(x/t)^2 + f₁*(1/t-x^2/t^3) +
    (f₂*(y/t)^2 + f₁*(1/t-y^2/t^3)) = f₂+f₁/t := by
  field_simp
  linear_combination (f₂*t-f₁) * hn

theorem meanProjection (avg pos neg rho : ℝ) (hr : 0<rho)
    (h : avg=(pos+neg)/(2*rho)) :
    (pos/2+neg/2)/rho=avg := by
  rw [h]
  field_simp

theorem radialRange (t R x y : ℝ) (ht : R<t) (hr : 0<R)
    (hn : x^2+y^2≤R^2) :
    (t-R)^2≤(t+x)^2+y^2 ∧ (t+x)^2+y^2≤(t+R)^2 := by
  have h : -R≤x ∧ x≤R := by constructor <;> nlinarith [sq_nonneg y]
  constructor <;> nlinarith [sq_nonneg y]

theorem hiddenRegion (p length : ℝ) (h : length<2*p) :
    ∃ r : ℝ, 0<r ∧ length/2<p-r := by
  exact ⟨(p-length/2)/2, by linarith, by linarith⟩

theorem noShortDecoder {T : Type*} (decode : T → ℝ) (p q : T) (m n : ℝ)
    (same : p=q) (different : m≠n) : ¬ (decode p=m ∧ decode q=n) := by
  rintro ⟨u,v⟩
  exact different (u.symm.trans ((congrArg decode same).trans v))

theorem slopeRemoval (m c l : ℝ) : (m+c*l)-l*c=m := by ring

theorem logarithmicEcho (l : ℝ) :
    (3/2:ℝ)*(l/2)-(1/2)*(3*l/2)=0 := by ring

theorem rawFunctional (a b r l q : ℝ) (mass : r=1) (moment : l=0) :
    a*r+b*l-q=a-q := by rw [mass,moment]; ring

theorem liftInvariant (a b m k : ℝ) :
    (a+m*k)-(b+m*k)=a-b := by ring

theorem errorBudget (late early e : ℝ) (h : |late|≤36*e) (g : |early|≤2*e) :
    |(late-early)/4|≤19*e/2 := by
  rw [abs_le] at h g ⊢
  constructor <;> linarith

theorem identifiesLaw (u v w t : ℝ)
    (trial : ∀ a b d : ℝ, a+b/t=u*a+v*b+w*d) :
    u=1 ∧ v=1/t ∧ w=0 := by
  have h := trial 1 0 0
  have g := trial 0 1 0
  have f := trial 0 0 1
  simp only [zero_div,mul_zero,zero_add,add_zero,mul_one] at h g f
  exact ⟨h.symm,g.symm,f.symm⟩

end CausalWindow

#print axioms CausalWindow.radialLaplacian
#print axioms CausalWindow.meanProjection
#print axioms CausalWindow.radialRange
#print axioms CausalWindow.hiddenRegion
#print axioms CausalWindow.noShortDecoder
#print axioms CausalWindow.slopeRemoval
#print axioms CausalWindow.logarithmicEcho
#print axioms CausalWindow.rawFunctional
#print axioms CausalWindow.liftInvariant
#print axioms CausalWindow.errorBudget
#print axioms CausalWindow.identifiesLaw
