import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Silence

/-- Joint mass minus the mass under an independent offer of the same frequency. -/
theorem offered (h a b : ℝ) :
    h*a - h*(h*a+(1-h)*b) = h*(1-h)*(a-b) := by ring

theorem quiet (h a b : ℝ) :
    h*(1-a) - h*(1-(h*a+(1-h)*b)) = -(h*(1-h)*(a-b)) := by ring

theorem advantage (h a b d₁ d₀ : ℝ) :
    h*a*d₁ + (1-h)*b*d₀ - (h*a+(1-h)*b)*(h*d₁+(1-h)*d₀)
    = h*(1-h)*(a-b)*(d₁-d₀) := by ring

theorem twoBuckets (u v x y : ℝ) (h : u ≠ v)
    (e : u*x+(1-u)*y=v*x+(1-v)*y) : x=y := by
  have m : (u-v)*(x-y)=0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp m).resolve_left (sub_ne_zero.mpr h))

theorem perTerm (p y : ℝ) (lo : 0 ≤ p) (hi : p ≤ 1) :
    p*y ≤ max y 0 := by
  rcases le_total 0 y with h|h
  · rw [max_eq_left h]
    nlinarith
  · rw [max_eq_right h]
    nlinarith

theorem certificate {ι : Type*} (s : Finset ι) (p w c : ι → ℝ) (a b : ℝ)
    (lo : ∀ i ∈ s, 0 ≤ p i) (hi : ∀ i ∈ s, p i ≤ 1)
    (cost : a*(∑ i ∈ s, p i*c i) ≤ b) :
    ∑ i ∈ s, p i*w i ≤ b + ∑ i ∈ s, max (w i-a*c i) 0 := by
  have h : ∑ i ∈ s, p i*(w i-a*c i) ≤ ∑ i ∈ s, max (w i-a*c i) 0 :=
    Finset.sum_le_sum (fun i k => perTerm _ _ (lo i k) (hi i k))
  have eq : ∑ i ∈ s, p i*w i =
      a*(∑ i ∈ s, p i*c i) + ∑ i ∈ s, p i*(w i-a*c i) := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [eq]
  exact add_le_add cost h

theorem frontier (x y z t : ℝ) (a : x ≤ 1) (b : 0 ≤ y)
    (cap : 40*x + 20*y - 60*z ≤ 100*t) :
    18*x-18*y-6*z ≤ 14+10*t := by linarith

theorem attain (t : ℝ) :
    40 + 20*0 - 60*((40-100*t)/60)=100*t ∧
    18-18*0-6*((40-100*t)/60)=14+10*t := by
  constructor <;> ring

theorem reversal (d : ℝ) : (62:ℝ)/100 - d/2 ≤ 50/100 ↔ 24/100 ≤ d := by
  constructor <;> intro <;> linarith

end Silence
#print axioms Silence.offered
#print axioms Silence.quiet
#print axioms Silence.advantage
#print axioms Silence.twoBuckets
#print axioms Silence.perTerm
#print axioms Silence.certificate
#print axioms Silence.frontier
#print axioms Silence.attain
#print axioms Silence.reversal
