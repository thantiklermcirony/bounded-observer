import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Evidence220

theorem cascade {a g x y : ℝ} (hx : a+g^2*x ≠ 0) (hy : a+g^2*y ≠ 0) :
    1/(a+g^2*x) - 1/(a+g^2*y) =
    -g^2*(1/(a+g^2*x))*(1/(a+g^2*y))*(x-y) := by
  field_simp
  ring

theorem deficit {p r d w δ : ℝ} (hr : r=p-d/2)
    (hw : w^2=(1-p)^2-δ^2) (h : 1-p+w ≠ 0) :
    1-(r+w) = d/2 + δ^2/(1-p+w) := by
  rw [hr]
  field_simp
  nlinarith only [hw]

theorem split (q t d δ : ℝ) :
    (q-(1-t)*δ)*(q+(1-t)*δ)-(q-(1-t)*d/2)^2 =
    q*(1-t)*d-(1-t)^2*(δ^2+d^2/4) := by ring

theorem block (x y c : ℝ) :
    (x-y)^2-4*(c^2-x*y)=4*(((x+y)/2)^2-c^2) := by ring

-- The radicand for a block is H^2-C^2.  D is its nonnegative root.
theorem tangent (H C D u F : ℝ) (hF : F^2=1-u^2) (hD : D^2=H^2-C^2) :
    (H-u*C-F*D)*(H-u*C+F*D)=(C-u*H)^2 := by
  calc
    _ = (H-u*C)^2-F^2*D^2 := by ring
    _ = _ := by rw [hF,hD]; ring

theorem penalty (H C D u F : ℝ) (hF : F^2=1-u^2) (hD : D^2=H^2-C^2)
    (hu : 0 ≤ u) (hc : 0 ≤ C) (h : C ≤ H) (hf : 0 < F) (hd : 0 ≤ D) :
    (C-u*H)^2 ≤ 2*H*(H-u*C-F*D) := by
  have h1 : F ≤ 1 := by nlinarith [sq_nonneg u]
  have h2 : u < 1 := by nlinarith
  have h3 : D ≤ H := by nlinarith [sq_nonneg C]
  have h4 : u*C ≤ H := le_trans (mul_le_of_le_one_left hc h2.le) h
  have h5 : F*D ≤ H := le_trans (mul_le_of_le_one_left hd h1) h3
  have h6 := tangent H C D u F hF hD
  have h7 : 0 ≤ H-u*C-F*D := by
    by_contra! hn
    have h8 : 0 < H-u*C+F*D := by linarith
    have := mul_neg_of_neg_of_pos hn h8
    nlinarith [sq_nonneg (C-u*H)]
  rw [← h6, mul_comm (2*H)]
  exact mul_le_mul_of_nonneg_left (by linarith [mul_nonneg hu hc]) h7

open Finset in
theorem aggregate {α : Type} (s : Finset α) (H C D : α → ℝ) (u F : ℝ)
    (hF : F^2=1-u^2) (hu : 0 ≤ u) (hf : 0 < F)
    (mass : ∑ i ∈ s, H i = 1)
    (h : ∀ i ∈ s, 0 ≤ C i ∧ C i ≤ H i ∧ 0 ≤ D i ∧ D i ^ 2= H i ^ 2-C i ^ 2) :
    (∑ i ∈ s, (C i-u*H i)^2/(2*H i)) + u*((∑ i ∈ s, C i)-u) ≤
      F*(F-∑ i ∈ s, D i) := by
  have he : (∑ i ∈ s, (C i-u*H i)^2/(2*H i)) ≤
      ∑ i ∈ s, (H i-u*C i-F*D i) := by
    refine sum_le_sum fun i hi => ?_
    obtain ⟨hc,hh,hd,hD⟩ := h i hi
    rcases (le_trans hc hh).eq_or_lt with h0 | hp
    · have hc0 : C i = 0 := by linarith
      have hd0 : D i = 0 := by nlinarith
      simp [← h0,hc0,hd0]
    · apply (div_le_iff₀ (by positivity : 0 < 2*H i)).mpr
      rw [mul_comm _ (2*H i)]
      exact penalty _ _ _ _ _ hF hD hu hc hh hf hd
  rw [sum_sub_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, mass] at he
  nlinarith only [hF,he]

end Evidence220

#print axioms Evidence220.cascade
#print axioms Evidence220.deficit
#print axioms Evidence220.split
#print axioms Evidence220.block
#print axioms Evidence220.tangent
#print axioms Evidence220.penalty
#print axioms Evidence220.aggregate
