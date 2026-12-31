import Mathlib.Basic.Complex.Basic
import Mathlib.Data.Fin.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

namespace Inside544
set_option maxRecDepth 4500
set_option maxHeartbeats 2400000
open Finset

theorem two_lists {I : Type*} [Fintype I] (x y : I → ℝ) (u : ℝ) :
    2*u*(∑ i, x i*y i) ≤ u^2*(∑ i, (x i)^2) + ∑ i, (y i)^2 := by
  rw [mul_sum, mul_sum, ← sum_add_distrib]
  exact sum_le_sum fun i _ => by nlinarith [sq_nonneg (u*x i-y i)]

theorem controlled_row {I : Type*} [Fintype I] (x y : I → ℝ)
    (hx : ∑ i, (x i)^2 ≤ 1) (u : ℝ) :
    2*u*(∑ i, x i*y i) ≤ u^2 + ∑ i, (y i)^2 := by
  have h := mul_le_mul_of_nonneg_left hx (sq_nonneg u)
  linarith [two_lists x y u]

theorem averaged_affinity {I J : Type*} [Fintype I] [Fintype J]
    (x y : J → I → ℝ) (w : J → ℝ)
    (hx : ∀ j, ∑ i, (x j i)^2 ≤ 1)
    (hw : ∀ j, 0 ≤ w j) (unit : ∑ j, w j = 1)
    (p : ℝ) (observed : ∑ j, w j*(∑ i, x j i*y j i) = 1-2*p) :
    (1-2*p)^2 ≤ ∑ j, w j*(∑ i, (y j i)^2) := by
  let u := 1-2*p
  have h : 2*u*(∑ j, w j*(∑ i, x j i*y j i)) ≤
      u^2*(∑ j, w j) + ∑ j, w j*(∑ i, (y j i)^2) := by
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    apply sum_le_sum
    intro j _
    linarith [mul_le_mul_of_nonneg_left (controlled_row (x j) (y j) (hx j) u) (hw j)]
  rw [unit, observed] at h
  change 2*u*u ≤ u^2*1 + _ at h
  change u^2 ≤ _
  linarith

theorem singular_budget {K : Type*} [Fintype K] (s : K → ℝ)
    (unit : ∑ k, (s k)^2 = 1) :
    (∑ k, s k)^2 ≤ (Fintype.card K : ℝ) := by
  have h := two_lists s (fun _ => 1) (∑ k, s k)
  rw [unit] at h
  simp only [mul_one, one_pow, sum_const, card_univ, nsmul_eq_mul] at h
  linarith

theorem frame_dimension {I J K : Type*} [Fintype I] [Fintype J] [Fintype K]
    (x y : J → I → ℝ) (w : J → ℝ) (s : K → ℝ)
    (hx : ∀ j, ∑ i, (x j i)^2 ≤ 1)
    (hw : ∀ j, 0 ≤ w j) (unit : ∑ j, w j = 1)
    (normal : ∑ k, (s k)^2 = 1)
    (p g q : ℝ) (gpos : 0 < g) (qpos : 0 < q)
    (observed : ∑ j, w j*(∑ i, x j i*y j i) = 1-2*p)
    (gap : (∑ j, w j*(∑ i, (y j i)^2))*q ≤ q - g*(q-(∑ k, s k)^2)) :
    q*(1-4*p*(1-p)/g) ≤ (Fintype.card K : ℝ) := by
  have ha := mul_le_mul_of_nonneg_right (averaged_affinity x y w hx hw unit p observed) qpos.le
  have hb := mul_le_mul_of_nonneg_left (singular_budget s normal) gpos.le
  rw [← mul_le_mul_iff_left₀ gpos]
  field_simp
  linarith

theorem six_action_cutoff (p d : ℝ) (rank : 27*(1-16*p*(1-p)) ≤ d)
    (small : 432*p*(1-p) < 1) : 26 < d := by
  linarith

theorem tracial_shortfall (p a : ℝ) (size : 0 ≤ a) (upper : a ≤ 1)
    (loss : 1-a^2 ≤ 16*p*(1-p)) : 2-2*a ≤ 32*p*(1-p) := by
  nlinarith [mul_nonneg size (sub_nonneg.mpr upper)]

theorem word_bessel {I J : Type*} [Fintype I] [Fintype J]
    (c : J → ℝ) (a : J → I → ℝ)
    (unit : ∑ j, (c j)^2 = 1)
    (size : Fintype.card I = 729)
    (d : ℝ) (rows : ∀ j, ∑ i, (a j i)^2 ≤ d)
    (capacity : (Fintype.card J : ℝ) ≤ d) (p : ℝ)
    (observed : ∑ j, ∑ i, c j*a j i = 729*(1-2*p)) :
    27*(1-2*p) ≤ d := by
  have h : 2*(1-2*p)*(∑ j, ∑ i, c j*a j i) ≤
      729*(1-2*p)^2*(∑ j, (c j)^2) + ∑ _j : J, d := by
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    apply sum_le_sum
    intro j _
    have z := two_lists (fun _ : I => c j) (a j) (1-2*p)
    simp only [sum_const, card_univ, nsmul_eq_mul, size, Nat.cast_ofNat] at z
    linarith [rows j]
  rw [observed, unit, sum_const, card_univ, nsmul_eq_mul] at h
  have hd : 0 ≤ d := le_trans (Nat.cast_nonneg _) capacity
  have hm := mul_le_mul_of_nonneg_right capacity hd
  by_contra! bad
  nlinarith [mul_pos (sub_pos.mpr bad) (show 0 < 27*(1-2*p)+d by linarith)]

theorem word_floor (p d : ℝ) (budget : 27*(1-2*p) ≤ d)
    (small : d ≤ 26) : 1/54 ≤ p := by
  linarith

theorem simultaneous_budget (a b c : ℕ) (ha : 3 ≤ a) (hb : 3 ≤ b) (hc : 3 ≤ c) :
    27 ≤ a*b*c := by
  exact Nat.mul_le_mul (Nat.mul_le_mul ha hb) hc

theorem full_sector (a b c r : ℕ) (ha : 3 ≤ a) (hb : 3 ≤ b) (hc : 3 ≤ c)
    (cap : a*b*c+r ≤ 27) : a=3 ∧ b=3 ∧ c=3 ∧ r=0 := by
  have hi := Nat.mul_le_mul (Nat.mul_le_mul (le_refl a) hb) hc
  have hj := Nat.mul_le_mul (Nat.mul_le_mul ha (le_refl b)) hc
  have hk := Nat.mul_le_mul (Nat.mul_le_mul ha hb) (le_refl c)
  have ht := simultaneous_budget a b c ha hb hc
  omega

theorem mixed_four (a b c u v w : ℝ) :
    -1/4*((a*v*w+u*b*w+u*v*c-a*b*c) -
      (a*v*w-u*b*w+u*v*c+a*b*c) -
      (a*v*w+u*b*w-u*v*c+a*b*c) +
      (a*v*w-u*b*w-u*v*c-a*b*c))=a*b*c := by ring

theorem absent_product (x y z : ℝ) (weak : x=0 ∨ y=0 ∨ z=0) :
    x*y*z=0 := by
  rcases weak with a|b|c
  · rw [a]; ring
  · rw [b]; ring
  · rw [c]; ring

theorem common_block {I : Type*} [Fintype I] (x y z w : I → ℝ)
    (a b c : I → ℕ)
    (ha : ∀ i, a i < 3 → x i=0)
    (hb : ∀ i, b i < 3 → y i=0)
    (hc : ∀ i, c i < 3 → z i=0)
    (data : (∑ i, w i*(x i*y i*z i)) ≠ 0) :
    ∃ i, 27 ≤ a i * b i * c i ∧ 3 ≤ a i ∧ 3 ≤ b i ∧ 3 ≤ c i := by
  by_contra! bad
  apply data
  apply sum_eq_zero
  intro i _
  have weak : x i=0 ∨ y i=0 ∨ z i=0 := by
    by_cases ax : a i<3
    · exact Or.inl (ha i ax)
    by_cases bx : b i<3
    · exact Or.inr (Or.inl (hb i bx))
    by_cases cx : c i<3
    · exact Or.inr (Or.inr (hc i cx))
    have hi := simultaneous_budget (a i) (b i) (c i) (by omega) (by omega) (by omega)
    have lo := bad i hi (by omega) (by omega)
    omega
  rw [absent_product _ _ _ weak, mul_zero]

theorem even_odd (a b c d e f : ℝ) :
    (b*c*e+a*d*e+a*c*f+b*d*f) - (a*c*e+a*d*f+b*c*f+b*d*e) =
    (b-a)*(d-c)*(f-e) := by ring

theorem parity_pairs (h : Bool → Bool → ℝ) :
    h false false + h true true + h false true + h true false =
    h true false + h false true + h false false + h true true := by ring

theorem uniform_ceiling {I : Type*} [Fintype I] (w P a : I → ℝ)
    (pos : ∀ i, 0 ≤ w i) (norm : ∑ i, w i=1)
    (limit : ∀ i, 2*P i ≤ 1 + a i) :
    2*(∑ i, w i * P i)-1 ≤ ∑ i, w i*a i := by
  have h : 2*(∑ i, w i*P i) ≤ (∑ i, w i) + (∑ i, w i*a i) := by
    rw [mul_sum, ← sum_add_distrib]
    apply sum_le_sum
    intro i _
    linarith [mul_le_mul_of_nonneg_left (limit i) (pos i)]
  linarith

theorem three_path_risk : ((1:ℝ)/2)^5 < 1/20 := by norm_num

theorem seven_of_eight :
    8*((52:ℝ)/100)^7*(48/100)+(52/100)^8 < 1/20 ∧
    1-(8*((98:ℝ)/100)^7*(2/100)+(98/100)^8) < 1/20 := by
  constructor <;> norm_num

theorem sector_weight (p a b : ℝ) (k : 0 ≤ p) (small : p ≤ 1)
    (strong : a ≤ 3) (weak : b ≤ 2) :
    p*a+(1-p)*b-2 ≤ p := by
  nlinarith [mul_le_mul_of_nonneg_left strong k,
    mul_le_mul_of_nonneg_left weak (sub_nonneg.mpr small)]

theorem slope_tolerance {I : Type*} [Fintype I] (a w : I → ℝ)
    (hw : ∀ i, 0 ≤ w i) (low high : ℝ) (ha : ∀ i, low ≤ a i ∧ a i ≤ high) :
    low*(∑ i, w i) ≤ (∑ i, a i*w i) ∧
      (∑ i, a i*w i) ≤ high*(∑ i, w i) := by
  rw [mul_sum, mul_sum]
  exact ⟨sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (ha i).1 (hw i),
         sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (ha i).2 (hw i)⟩

theorem leakage (k L : ℝ) (p : 0 ≤ k)
    (one : 3*k ≤ 2*L) (two : L ≤ 3*k) :
    3/2*k ≤ L ∧ L ≤ 3*k ∧ 0 ≤ L := by
  refine ⟨?_,two,?_⟩ <;> linarith

theorem one_wait (k L active interaction t2 s2 : ℝ)
    (t : 0 ≤ t2) (s : 0 ≤ s2)
    (lo : interaction ≤ active) (hi : active ≤ 3*interaction)
    (fl : 2*t2*s2*active ≤ k) (fu : k ≤ 2*t2*active)
    (ll : 3*k ≤ 2*L) (lu : L ≤ 3*k) :
    3*t2*s2*interaction ≤ L ∧ L ≤ 18*t2*interaction := by
  have a := mul_le_mul_of_nonneg_left lo (mul_nonneg t s)
  have b := mul_le_mul_of_nonneg_left hi t
  constructor <;> linarith

theorem no_spectator (k L active interaction t2 s2 : ℝ)
    (t : 0 ≤ t2) (s : 0 ≤ s2)
    (lo : 2*interaction ≤ active) (fl : 2*t2*s2*active ≤ k)
    (ll : 3*k ≤ 2*L) : 6*t2*s2*interaction ≤ L := by
  linarith [mul_le_mul_of_nonneg_left lo (mul_nonneg t s)]

theorem joined_bound (k L active interaction t2 s2 f lo hi : ℝ)
    (t : 0 ≤ t2) (s : 0 ≤ s2) (pos : 0 ≤ interaction)
    (a : 2*interaction ≤ active) (b : active ≤ 3*interaction)
    (fl : 2*t2*s2*active ≤ k) (fu : k ≤ 2*t2*active)
    (ll : 3*k ≤ 2*L) (lu : L ≤ 3*k)
    (cost1 : 3*L ≤ 96*f) (cost2 : 96*f ≤ 12*L)
    (cal1 : lo^2 ≤ f) (cal2 : f ≤ hi^2) :
    4*lo^2 ≤ 9*t2*interaction ∧ 3*t2*s2*interaction ≤ 16*hi^2 := by
  have lower := no_spectator k L active interaction t2 s2 t s a fl ll
  have upper := (one_wait k L active interaction t2 s2 t s (by linarith)
    b fl fu ll lu).2
  constructor <;> linarith

theorem exclusion (cost loss t2 s2 interaction : ℝ)
    (time : 0 < t2) (scale : 0 < s2)
    (low : 3*t2*s2*interaction ≤ loss)
    (high : loss ≤ 24*cost) (clean : cost=0) (nonneg : 0 ≤ interaction) :
    interaction=0 := by
  have pos : 0 < 3*t2*s2 := mul_pos (mul_pos (by norm_num) time) scale
  by_contra bad
  have gt := mul_pos pos (lt_of_le_of_ne nonneg (Ne.symm bad))
  linarith

end Inside544

#print axioms Inside544.two_lists
#print axioms Inside544.controlled_row
#print axioms Inside544.averaged_affinity
#print axioms Inside544.singular_budget
#print axioms Inside544.frame_dimension
#print axioms Inside544.six_action_cutoff
#print axioms Inside544.tracial_shortfall
#print axioms Inside544.word_bessel
#print axioms Inside544.word_floor
#print axioms Inside544.simultaneous_budget
#print axioms Inside544.full_sector
#print axioms Inside544.mixed_four
#print axioms Inside544.absent_product
#print axioms Inside544.common_block
#print axioms Inside544.even_odd
#print axioms Inside544.parity_pairs
#print axioms Inside544.uniform_ceiling
#print axioms Inside544.three_path_risk
#print axioms Inside544.seven_of_eight
#print axioms Inside544.sector_weight
#print axioms Inside544.slope_tolerance
#print axioms Inside544.leakage
#print axioms Inside544.one_wait
#print axioms Inside544.no_spectator
#print axioms Inside544.joined_bound
#print axioms Inside544.exclusion
