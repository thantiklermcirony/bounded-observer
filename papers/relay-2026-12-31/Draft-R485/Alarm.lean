import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing

namespace Alarm485

variable {R : Type} [Ring R]

theorem parity (cancel : ∀ x : R, x+x = 0 → x=0) (s t : R) (h : s*s = 1) :
    s*t = t*s ↔ (1+s)*t*(1-s) = 0 ∧ (1-s)*t*(1+s) = 0 := by
  constructor
  · intro e
    have a : (1+s)*t = t*(1+s) := by rw [add_mul,one_mul,e,mul_add,mul_one]
    have b : (1-s)*t = t*(1-s) := by rw [sub_mul,one_mul,e,mul_sub,mul_one]
    rw [a,b,mul_assoc,mul_assoc t (1-s)]
    have c : (1+s)*(1-s) = 0 := by rw [add_mul,one_mul,mul_sub,mul_one,h]; abel
    have d : (1-s)*(1+s) = 0 := by rw [sub_mul,one_mul,mul_add,mul_one,h]; abel
    simp [c,d]
  · rintro ⟨p,q⟩
    have v : (1+s)*t*(1-s)-(1-s)*t*(1+s) = (s*t-t*s)+(s*t-t*s) := by noncomm_ring
    rw [p,q,sub_zero] at v
    exact sub_eq_zero.mp (by
      apply cancel
      exact v.symm)

variable {I : Type} [Fintype I]

theorem noLeak (p c : I → ℝ) (hp : ∀ i, 0 ≤ p i) (hc : ∀ i, 0 ≤ c i) :
    (∑ i, p i * c i) = 0 ↔ ∀ i, 0 < c i → p i = 0 := by
  constructor
  · intro e i h
    have a : ∀ j ∈ Finset.univ, 0 ≤ p j*c j := fun j _ => mul_nonneg (hp j) (hc j)
    have b := (Finset.sum_eq_zero_iff_of_nonneg a).mp e i (Finset.mem_univ i)
    exact (mul_eq_zero.mp b).resolve_right h.ne'
  · intro h
    apply Finset.sum_eq_zero
    intro i _
    rcases (hc i).eq_or_lt with he|he
    · rw [← he,mul_zero]
    · rw [h i he,zero_mul]

theorem purity (w p : I → ℝ) (hw : ∀ i, 0 < w i) (hp : ∀ i, p i ≤ 1)
    (norm : ∑ i, w i = 1) (pass : ∑ i, w i*p i = 1) : ∀ i, p i = 1 := by
  have z : ∑ i, (1-p i)*w i = 0 := by
    simp only [sub_mul,one_mul,Finset.sum_sub_distrib,norm]
    rw [show (∑ i, p i*w i) = ∑ i, w i*p i from Finset.sum_congr rfl fun i _ => mul_comm _ _]
    rw [pass,sub_self]
  intro i
  exact (sub_eq_zero.mp ((noLeak _ w (fun i => sub_nonneg.mpr (hp i))
    (fun i => (hw i).le)).mp z i (hw i))).symm

end Alarm485

#print axioms Alarm485.parity
#print axioms Alarm485.noLeak
#print axioms Alarm485.purity
