import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace ThreeReadings
open Finset

theorem contrast {c s b : ℝ} (step : c^2+s^2=1) :
    1-(c^2+(b*s)^2) = (1-b^2)*s^2 := by
  linarith

theorem link {b s r d : ℝ} (h : d^2 = (1-b^2)*s^2)
    (balance : r^2*b^2 = (1-b^2)*s^2) (hd : 0 ≤ d) (hb : 0 ≤ b*r) :
    d = b*r := by
  nlinarith [show d^2 = (b*r)^2 by rw [h,← balance];ring]

theorem identified {b d u M : ℝ} (h : d^2 = (1-b^2)*u)
    (k : M*u=M-1) : M*d^2=(1-b^2)*(M-1) := by
  rw [h,← k]
  ring

theorem moment {b r : ℝ} (e : b*(r+1)=r-1) :
    (1+b) = r*(1-b) := by linarith

theorem shiftUnique {I : Type*} [Fintype I] (r s p q : I → ℝ) (c : ℝ)
    (norm : ∑ i, r i = ∑ i, s i) (pos : 0 < ∑ i, r i)
    (freq : ∀ i, p i=c*q i) (mass : ∀ i, r i*p i=s i*q i)
    (prob : ∀ i, 0 < q i) : c=1 ∧ r=s ∧ p=q := by
  have w : ∀ i, r i*c=s i := by
    intro i
    have v := mass i
    rw [freq i,← mul_assoc] at v
    exact mul_right_cancel₀ (prob i).ne' v
  have a : (∑ i, r i)*c=∑ i, r i := by
    rw [sum_mul]
    exact (sum_congr rfl (fun i _ => w i)).trans norm.symm
  have b : c=1 := mul_left_cancel₀ pos.ne' (by rwa [mul_one])
  exact ⟨b,funext fun i => by simpa [b] using w i,
    funext fun i => by simpa [b] using freq i⟩

end ThreeReadings

#print axioms ThreeReadings.contrast
#print axioms ThreeReadings.link
#print axioms ThreeReadings.identified
#print axioms ThreeReadings.moment
#print axioms ThreeReadings.shiftUnique
