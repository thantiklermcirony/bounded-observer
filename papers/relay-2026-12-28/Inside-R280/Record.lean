import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Algebra.BigOperators.NatAntidiagonal
import Mathlib.Tactic.Positivity
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Analysis.Complex.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

open Matrix
open scoped ComplexOrder
namespace Record280
noncomputable section
set_option maxHeartbeats 2000000
set_option maxRecDepth 12000

def minor (a b c d : ℂ) := a*d-b*c

theorem wedge (a b c d e f g h : ℂ) :
    minor a b c d * minor e f g h =
      minor (minor a b e f) (minor a b g h) (minor c d e f) (minor c d g h) := by
  unfold minor
  ring

theorem pair_bound {u v a b c d : ℂ} (rel : u*v = minor a b c d) :
    ‖minor a b c d‖ = ‖u‖ * ‖v‖ := by
  rw [← rel, Complex.norm_mul]

theorem reconstruct (a b c d u : ℂ) (hu : u ≠ 0) :
    minor 1 0 0 u = u ∧ minor 1 0 (-c/u) a = a ∧ minor 1 0 (-d/u) b = b ∧
    minor 0 u (-c/u) a = c ∧ minor 0 u (-d/u) b = d ∧
    minor (-c/u) a (-d/u) b = minor a b c d / u := by
  unfold minor
  refine ⟨by ring,by ring,by ring,?_,?_,?_⟩
  · rw [zero_mul, mul_div_cancel₀ _ hu]; ring
  · rw [zero_mul, mul_div_cancel₀ _ hu]; ring
  · rw [div_mul_eq_mul_div, ← mul_div_assoc, ← sub_div]
    congr 1
    ring

theorem vanish {u v a b c d : ℂ} (rel : u*v = minor a b c d) (hv : v = 0) :
    a*d = b*c := by
  apply sub_eq_zero.mp
  change minor a b c d = 0
  rw [← rel,hv,mul_zero]

theorem mix {I : Type} [Fintype I] (u v : I → ℝ) :
    (∑ i, u i * v i)^2 ≤ (∑ i, (u i)^2) * (∑ i, (v i)^2) := by
  exact Finset.sum_mul_sq_le_sq_mul_sq _ u v

theorem leak {I : Type} [Fintype I] (u v z : I → ℂ)
    (rel : ∀ i, u i * v i = z i) :
    (∑ i, ‖z i‖)^2 ≤ (∑ i, ‖u i‖^2) * (∑ i, ‖v i‖^2) := by
  simp only [← rel, Complex.norm_mul]
  exact mix _ _

theorem witness {I : Type} [Fintype I] (u v : I → ℂ) (f : I → ℝ)
    (h : ∀ i, -f i ≤ ‖u i‖*‖v i‖) (hn : ∑ i, f i ≤ 0) :
    (∑ i, f i)^2 ≤ (∑ i, ‖u i‖^2) * (∑ i, ‖v i‖^2) := by
  have b := Finset.sum_le_sum (s := Finset.univ) (fun i _ => h i)
  rw [Finset.sum_neg_distrib] at b
  calc
   _ = (-∑ i, f i)^2 := by ring
   _ ≤ _ := le_trans (pow_le_pow_left₀ (neg_nonneg.mpr hn) b 2) (mix _ _)

theorem detector {a b w t : ℝ} (ha : 0 ≤ a) (hn : w < 0) (h : w^2 ≤ a*b) : 0 ≤ 2*t*w + t^2*a + b := by
  by_cases h0 : a = 0
  · subst a
    nlinarith
  · have hp : 0 < a := lt_of_le_of_ne ha (Ne.symm h0)
    apply nonneg_of_mul_nonneg_left _ hp
    nlinarith [sq_nonneg (t*a+w)]

section
variable {n : Type} [Fintype n] [DecidableEq n]

theorem schur (T : Matrix n n ℂ) :
    PosSemidef (fromBlocks 1 T Tᴴ (T*Tᴴ)) ↔ PosSemidef (T*Tᴴ - Tᴴ*T) := by
  let _ : Invertible (1 : Matrix n n ℂ) := ⟨1,one_mul _,one_mul _⟩
  simpa using (Matrix.PosDef.fromBlocks₁₁ T (T*Tᴴ) (Matrix.PosDef.one))

theorem normal_test (T : Matrix n n ℂ) :
    PosSemidef (fromBlocks 1 T Tᴴ (T*Tᴴ)) ↔ T*Tᴴ = Tᴴ*T := by
  rw [schur]
  constructor
  · intro h
    apply sub_eq_zero.mp
    apply h.trace_eq_zero_iff.mp
    rw [trace_sub,trace_mul_comm,sub_self]
  · intro h
    rw [h,sub_self]
    exact Matrix.PosSemidef.zero

theorem active (T : Matrix n n ℂ) (h : T*Tᴴ ≠ Tᴴ*T) :
    ¬ PosSemidef (fromBlocks 1 T Tᴴ (T*Tᴴ)) := by
  rw [normal_test]
  exact h
end

theorem free_cutoff {a b c d u v : ℂ} (h : u*v = minor a b c d)
    (hcut : v = 0) : ‖a*d‖ = ‖b*c‖ := by
  rw [vanish h hcut]

theorem conditional_floor {d P Q : ℝ} (hd : 0 < d) (hs : P^2 ≤ d*Q) :
    P^2/d ≤ Q := by
  rw [div_le_iff₀ hd,mul_comm]
  exact hs

theorem weight_fit {a b c : ℝ} (hc : 0 < c) (h : c^2 ≤ a*b) :
    c ≤ a * (b/c) := by
  rw [← mul_div_assoc,le_div_iff₀ hc,← sq]
  exact h

theorem weighted_loss {I : Type} [Fintype I] (x : I → ℝ) (t : ℝ) :
    (∑ i, (x i-t)^2) = (∑ i, (x i)^2) - 2*t*(∑ i, x i) +
      (Fintype.card I:ℝ)*t^2 := by
  simp only [Finset.mul_sum]
  simp only [show ∀ i, (x i - t)^2 = (x i)^2 - 2*t*x i + t^2 by intro i; ring,
    Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ,
    nsmul_eq_mul]

theorem flat_floor {I : Type} [Fintype I] (x : I → ℝ) (t : ℝ)
    (h : ∑ i, x i = (Fintype.card I:ℝ)*t) :
    (Fintype.card I:ℝ)*t^2 ≤ ∑ i, (x i)^2 := by
  have hp : 0 ≤ ∑ i, (x i - t)^2 := Finset.sum_nonneg fun _ _ => sq_nonneg _
  rw [weighted_loss,h] at hp
  linarith

theorem cutoff_witness {a b w : ℝ} (hz : b = 0) (h : w < 0 → w^2 ≤ a*b) :
    0 ≤ w := by
  by_contra! bad
  subst b
  have := h bad
  nlinarith

theorem confidence {a b R W ah bh lo up : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hl : 0 ≤ lo) (hlr : lo ≤ R)
    (haa : a ≤ ah) (hbb : b ≤ bh) (hw : W ≤ up)
    (hu : up < 0) (hf : ah*bh < (lo*up)^2) :
    R * W < 0 ∧ a*b < (R*W)^2 := by
  have hlp : 0 < lo := by
    by_contra! hx
    have h0 := le_antisymm hx hl
    rw [h0,zero_mul,zero_pow (by decide : (2:ℕ) ≠ 0)] at hf
    exact (not_lt_of_ge (mul_nonneg (ha.trans haa) (hb.trans hbb))) hf
  have h1 : R*W ≤ lo*up :=
    (mul_le_mul_of_nonneg_left hw (hl.trans hlr)).trans
      (mul_le_mul_of_nonpos_right hlr hu.le)
  have h2 := mul_neg_of_pos_of_neg hlp hu
  have h3 : (lo*up)^2 ≤ (R*W)^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr h1) (neg_nonneg.mpr h2.le)]
  exact ⟨h1.trans_lt h2,(mul_le_mul haa hbb hb (ha.trans haa)).trans_lt (hf.trans_le h3)⟩

theorem weighted_product {a b t : ℝ} (ht : 0 < t) :
    2*a*b ≤ t*a^2+b^2/t := by
  have hz := sq_nonneg (t*a-b)
  rw [add_comm (t*a^2), ← sub_le_iff_le_add,le_div_iff₀ ht]
  nlinarith

theorem minor_triangle (a b c d : ℂ) :
    ‖b‖*‖c‖ ≤ ‖a‖*‖d‖ + ‖minor a b c d‖ := by
  rw [← Complex.norm_mul,← Complex.norm_mul]
  have e := norm_sub_le (a*d) (minor a b c d)
  rw [show a*d - minor a b c d = b*c by unfold minor; ring] at e
  exact e

theorem schmidt_cost {r s x y z k : ℝ} (hr : 0 ≤ r) (hs : 0 ≤ s)
    (hn : r^2+s^2 = 1) (hk : 0 ≤ k) (hz : -z ≤ x*y+k) :
    - (r^2*x^2+s^2*y^2+2*r*s*z) ≤ k := by
  have h1 := mul_le_mul_of_nonneg_left hz (by positivity : 0 ≤ 2*r*s)
  have h2 : 2*r*s ≤ 1 := by nlinarith [sq_nonneg (r-s)]
  have h3 := mul_le_mul_of_nonneg_right h2 hk
  nlinarith [sq_nonneg (r*x-s*y)]

theorem pure_bound (a b c d u v : ℂ) (h : u*v = minor a b c d)
    (r s : ℝ) (hr : 0 ≤ r) (hs : 0 ≤ s) (hn : r^2+s^2 = 1) :
    - (r^2*‖a‖^2+s^2*‖d‖^2+2*r*s*(b*star c).re) ≤ ‖u‖*‖v‖ := by
  apply schmidt_cost hr hs hn (mul_nonneg (norm_nonneg _) (norm_nonneg _))
  have h1 := Complex.abs_re_le_norm (b*star c)
  have h2 := minor_triangle a b c d
  rw [pair_bound h] at h2
  rw [Complex.norm_mul, Complex.star_def,Complex.norm_conj] at h1
  exact (neg_le_abs _).trans (h1.trans h2)

section
variable {I : Type} [Fintype I]

theorem pairing_step {u v w z m : ℂ} (h : w*z = u*v - m) :
    ‖m‖ ≤ ‖u‖*‖v‖ + ‖w‖*‖z‖ := by
  rw [← Complex.norm_mul,← Complex.norm_mul]
  have e := norm_sub_le (u*v) (w*z)
  rw [show u*v-w*z = m by rw [h]; ring] at e
  exact e

theorem cost_sum (u v : I → ℂ) :
    (∑ i, ‖u i‖ * ‖v i‖) ≤ Real.sqrt ((∑ i, ‖u i‖^2) * (∑ i, ‖v i‖^2)) := by
  have hs := mix (fun i => ‖u i‖) (fun i => ‖v i‖)
  exact le_trans (le_abs_self _) ((Real.sqrt_sq_eq_abs _).symm.le.trans (Real.sqrt_le_sqrt hs))

theorem pairing_limit (u v w z m : I → ℂ) (h : ∀ i, w i*z i = u i*v i - m i) :
    (∑ i, ‖m i‖) ≤ Real.sqrt ((∑ i, ‖u i‖^2) * (∑ i, ‖v i‖^2)) +
      Real.sqrt ((∑ i, ‖w i‖^2) * (∑ i, ‖z i‖^2)) := by
  have g := Finset.sum_le_sum (s := Finset.univ) (fun i _ => pairing_step (h i))
  rw [Finset.sum_add_distrib] at g
  exact g.trans (add_le_add (cost_sum u v) (cost_sum w z))

theorem paired_cutoff {u v w z m : ℂ} (h : w*z = u*v - m) (hv : v = 0) (hz : z = 0) :
    m = 0 := by
  simp [hv,hz] at h
  exact h

theorem budget_split (r s t : ℂ) (h : r+s=1) :
    r*t - (-s*t) = t := by
  rw [neg_mul, sub_neg_eq_add,← add_mul,h,one_mul]
end

theorem residual {K F G X Y p : ℝ} (mixing : K ≤ F+G)
    (free : F ≤ X+Y) (any : 2*G ≤ p) : 2*(K-X-Y) ≤ p := by
  linarith

theorem paired_confidence {A B C D w u R r : ℝ}
    (hr : 0 ≤ r) (hR : r ≤ R) (hw : w ≤ u) (hu : u ≤ 0)
    (ha : A ≤ B) (hc : C ≤ D) (h : B+D < -r*u) :
    A+C < -R*w := by
  have hh : R*w ≤ r*u :=
    (mul_le_mul_of_nonneg_left hw (hr.trans hR)).trans (mul_le_mul_of_nonpos_right hR hu)
  linarith

end

#print axioms wedge
#print axioms pair_bound
#print axioms reconstruct
#print axioms vanish
#print axioms mix
#print axioms leak
#print axioms witness
#print axioms detector
#print axioms schur
#print axioms normal_test
#print axioms active
#print axioms free_cutoff
#print axioms conditional_floor
#print axioms weight_fit
#print axioms weighted_loss
#print axioms flat_floor
#print axioms cutoff_witness
#print axioms confidence
#print axioms weighted_product
#print axioms minor_triangle
#print axioms schmidt_cost
#print axioms pure_bound
#print axioms pairing_step
#print axioms cost_sum
#print axioms pairing_limit
#print axioms paired_cutoff
#print axioms budget_split
#print axioms residual
#print axioms paired_confidence
end Record280
