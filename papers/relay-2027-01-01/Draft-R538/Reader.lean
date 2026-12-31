import Mathlib.Basic.Complex.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Group.Equiv.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

open Finset

namespace Inside538.Reader

theorem cancelled {G : Type*} [AddCommGroup G] [Fintype G]
    (m : G → ℂ) (a : G) (c : ℂ) (hc : c ≠ 1)
    (shift : ∀ x, m (x+a) = c * m x) : ∑ x, m x = 0 := by
  have h : c * (∑ x, m x) = ∑ x, m x := by
    rw [mul_sum]
    calc
      _ = ∑ x, m (x+a) := sum_congr rfl (fun x _ => (shift x).symm)
      _ = _ := Equiv.sum_comp (Equiv.addRight a) m
  exact (mul_eq_zero.mp (show (c-1) * (∑ x, m x) = 0 by
    rw [sub_mul, one_mul, h, sub_self])).resolve_left (sub_ne_zero.mpr hc)

theorem characterRead {G D : Type*} [AddCommGroup G] [Fintype G] [Fintype D]
    (m : D → G → ℂ) (score : G → ℂ) (amp : D → ℂ) (i : D)
    (align : ∀ x, score x * m i x = 1)
    (separate : ∀ j, j ≠ i → ∃ a : G, ∃ c : ℂ, c ≠ 1 ∧
      ∀ x, score (x+a) * m j (x+a) = c * (score x * m j x)) :
    (∑ x, score x * ∑ j, m j x * amp j) = (Fintype.card G : ℂ) * amp i := by
  simp only [mul_sum, ← mul_assoc]
  rw [sum_comm, sum_eq_single i]
  · simp [align]
  · intro j _ hj
    obtain ⟨a,c,hc,h⟩ := separate j hj
    have zero := cancelled (fun x => score x * m j x) a c hc h
    rw [← sum_mul, zero, zero_mul]
  · simp

theorem twoBlocks {I : Type*} [Fintype I] (x y : I → ℝ)
    (a b u v : ℝ) :
    (∑ i, ∑ j, (if v*a = u*b then x i * y j else 0))^2 =
       if v*a = u*b then ((∑ i, x i) * (∑ j, y j))^2 else 0 := by
  by_cases h : v*a = u*b
  · simp only [h, ite_true, ← mul_sum, ← sum_mul]
  · simp [h]

theorem strictlyVisible (p q K D hp hq : ℝ) (pos : 0 < K+1)
    (size : 2*D^2 ≤ K) (range : p^2+q^2 ≤ D^2)
    (bp : (1-hp)*(K+1) ≤ p^2) (bq : (1-hq)*(K+1) ≤ q^2)
    (cp : hp ≤ 1) (cq : hq ≤ 1) : 1/4 < (hp*hq)^2 := by
  have h : 1/2 < hp*hq := by
    have h1 : 1/2 < hp+hq-1 := by
      apply lt_of_mul_lt_mul_right _ pos.le
      linarith only [bp,bq,size,range]
    linarith only [h1,mul_nonneg (sub_nonneg.mpr cp) (sub_nonneg.mpr cq)]
  nlinarith only [h, mul_self_pos.mpr (sub_pos.mpr h).ne']

theorem identify (a b u v h r x : ℝ) (hb : b ≠ 0) (hv : v ≠ 0)
    (upper : x ≤ (if v*a=u*b then h else 0) + r)
    (picked : r < x) : a / b = u / v := by
  by_cases good : v*a=u*b
  · apply (div_eq_div_iff hb hv).mpr
    rw [mul_comm a, good]
  · simp only [good, ite_false, zero_add] at upper
    exact (not_lt.mpr upper picked).elim

end Inside538.Reader

#print axioms Inside538.Reader.cancelled
#print axioms Inside538.Reader.characterRead
#print axioms Inside538.Reader.twoBlocks
#print axioms Inside538.Reader.strictlyVisible
#print axioms Inside538.Reader.identify
