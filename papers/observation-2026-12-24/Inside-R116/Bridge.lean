import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.Group.Multiset
import Mathlib.Data.Fintype.Fin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FinCases

/- R116. The homogeneous fifth-order tensor for a rank-one principal symbol.
   Symmetry in the five derivative slots is built into the multiset.
   Real and imaginary parts obey the same equations in normalized coordinates. -/
namespace BO116

variable {A : Type} [Nontrivial A]
abbrev Slots (A : Type) := Multiset (Fin 4 × A)

def D (i : Fin 4) (a : A) : Slots A := {(i,a)}

/-- Each trailing r is the multiset of the remaining three derivatives.
  Only values of T on multisets of size five are used. -/
structure Tangent (A : Type) where
  T : Slots A → ℝ
  mix : ∀ {i j a b} (r : Slots A), i ≠ j → a ≠ b → r.card = 3 →
    T (D i a + D j b + r) + T (D i b + D j a + r) = 0
  pair : ∀ {i j} (a b : A) (r : Slots A), i ≠ j → r.card = 3 →
    T (D i a + D j a + r) = T (D i b + D j b + r)
  col : ∀ i j {a b : A} (r : Slots A), a ≠ b → r.card = 3 →
    T (D i a + D i b + r) = T (D j a + D j b + r)
  diag : ∀ i j (a b : A) (r : Slots A), r.card = 3 →
    T (D i a + D i a + r) - T (D i b + D i b + r) =
      T (D j a + D j a + r) - T (D j b + D j b + r)

omit [Nontrivial A] in
theorem three (i j k : Fin 4) (a b c : A) :
    (D i a + D j b + D k c).card = 3 := by simp [D]

theorem spare (i j : Fin 4) : ∃ k : Fin 4, i ≠ k ∧ j ≠ k := by
  fin_cases i <;> fin_cases j <;> decide

variable (s : Tangent A) {i j k : Fin 4}

theorem outside (h : i ≠ j) (hi : i ≠ k) (hj : j ≠ k) (a c : A)
    (l m : Fin 4) (d e : A) :
    s.T (D i a + D j a + D k c + D l d + D m e) = 0 := by
  obtain ⟨b,hb⟩ := exists_ne c
  have p := s.pair a b _ h (three k l m c d e)
  have q := s.mix _ hi hb (three j l m b d e)
  have r := s.mix _ hj hb (three i l m b d e)
  have u := s.mix _ h hb (three k l m b d e)
  simp only [add_left_comm,add_comm] at p q r u ⊢
  linarith

theorem double_cross (h : i ≠ j) {b c : A} (hbc : b ≠ c) (a : A)
    (l : Fin 4) (d : A) :
    s.T (D i a + D j a + D i b + D i c + D l d) = 0 := by
  obtain ⟨t,ht,ht'⟩ := spare i j
  have p := s.col i t _ hbc (three i j l a a d)
  have q := outside s h ht ht' a b t l c d
  simp only [add_left_comm,add_comm] at p q ⊢
  linarith

theorem replace_pair (h : i ≠ j) (a b c : A) (l : Fin 4) (d : A) :
    s.T (D i a + D j a + D i b + D i b + D l d) =
    s.T (D i c + D j c + D i c + D i c + D l d) := by
  obtain ⟨t,ht,ht'⟩ := spare i j
  have p := s.diag i t b c _ (three i j l a a d)
  have q := outside s h ht ht' a b t l b d
  have r := outside s h ht ht' a c t l c d
  have u := s.pair a c _ h (three i i l c c d)
  simp only [add_left_comm,add_comm] at p q r u ⊢
  linarith

theorem two_here (h : i ≠ j) (a b c d : A) (l : Fin 4) :
    s.T (D i a + D j a + D i b + D i c + D l d) = 0 := by
  by_cases hbc : b = c
  · subst c
    obtain ⟨f,hf⟩ := exists_ne d
    rw [replace_pair s h a b f l d]
    by_cases hi : i = l
    · subst l
      have u := double_cross s h hf f i f
      simpa only [add_assoc,add_left_comm,add_comm] using u
    by_cases hj : j = l
    · subst l
      have u := s.mix _ h hf (three i i j f f f)
      have w := double_cross s h hf f j f
      simp only [add_left_comm,add_comm] at u w ⊢
      linarith
    have u := outside s h hi hj f d i i f f
    simpa only [add_assoc,add_left_comm,add_comm] using u
  exact double_cross s h hbc a l d

theorem mixed_diagonal (h : i ≠ j) (a b c d : A) (l m n : Fin 4) :
    s.T (D i a + D j a + D l b + D m c + D n d) = 0 := by
  by_cases hl : i = l
  · subst l
    by_cases hm : i = m
    · subst m
      exact two_here s h a b c d n
    by_cases hm' : j = m
    · subst m
      by_cases hn : i = n
      · subst n
        have u := two_here s h a b d c j
        simpa only [add_assoc,add_left_comm,add_comm] using u
      by_cases hn' : j = n
      · subst n
        have u := two_here s h.symm a c d b i
        simpa only [add_assoc,add_left_comm,add_comm] using u
      have u := outside s h hn hn' a d i j b c
      simpa only [add_assoc,add_left_comm,add_comm] using u
    have u := outside s h hm hm' a c i n b d
    simpa only [add_assoc,add_left_comm,add_comm] using u
  by_cases hl' : j = l
  · subst l
    by_cases hm : j = m
    · subst m
      have u := two_here s h.symm a b c d n
      simpa only [add_assoc,add_left_comm,add_comm] using u
    by_cases hm' : i = m
    · subst m
      by_cases hn : i = n
      · subst n
        have u := two_here s h a c d b j
        simpa only [add_assoc,add_left_comm,add_comm] using u
      by_cases hn' : j = n
      · subst n
        have u := two_here s h.symm a b d c i
        simpa only [add_assoc,add_left_comm,add_comm] using u
      have u := outside s h hn hn' a d j i b c
      simpa only [add_assoc,add_left_comm,add_comm] using u
    have u := outside s h hm' hm a c j n b d
    simpa only [add_assoc,add_left_comm,add_comm] using u
  exact outside s h hl hl' a b m n c d

theorem cross_sum (h : i ≠ j) (a b c d e : A) (k l m : Fin 4) :
    s.T (D i a + D j b + D k c + D l d + D m e) +
    s.T (D i b + D j a + D k c + D l d + D m e) = 0 := by
  by_cases h' : a = b
  · subst b
    rw [mixed_diagonal s h, add_zero]
  have u := s.mix _ h h' (three k l m c d e)
  simpa only [add_assoc] using u

theorem mixed_column (h : i ≠ j) (a b c d e : A) (l m : Fin 4) :
    s.T (D i a + D i b + D j c + D l d + D m e) = 0 := by
  have p := cross_sum s h a c b d e i l m
  have q := cross_sum s h b c a d e i l m
  have r := cross_sum s h a b c d e i l m
  simp only [add_left_comm,add_comm] at p q r ⊢
  linarith

theorem two_labels (i : Fin 4) {a b : A} (hab : a ≠ b) (c d e : A) (l m : Fin 4) :
    s.T (D i a + D i b + D i c + D l d + D m e) = 0 := by
  obtain ⟨j,hj,_⟩ := spare i i
  have p := s.col i j _ hab (three i l m c d e)
  have q := mixed_column s hj.symm a b c d e l m
  simp only [add_left_comm,add_comm] at p q ⊢
  linarith

theorem same_column (i : Fin 4) (a b c d e : A) (k l m : Fin 4) :
    s.T (D i a + D i b + D k c + D l d + D m e) = 0 := by
  by_cases hik : i = k
  · subst k
    by_cases hab : a = b
    · subst b
      obtain ⟨f,hf⟩ := exists_ne c
      obtain ⟨j,hj,_⟩ := spare i i
      have p := s.diag i j a f _ (three i l m c d e)
      have q := mixed_column s hj.symm a a c d e l m
      have r := mixed_column s hj.symm f f c d e l m
      have u := two_labels s i hf f d e l m
      simp only [add_left_comm,add_comm] at p q r u ⊢
      linarith
    exact two_labels s i hab c d e l m
  exact mixed_column s hik a b c d e l m

set_option maxRecDepth 4096 in
set_option maxHeartbeats 1000000 in
theorem duplicate : ∀ i j k l m : Fin 4,
    i = j ∨ i = k ∨ i = l ∨ i = m ∨ j = k ∨ j = l ∨ j = m ∨ k = l ∨ k = m ∨ l = m := by
  decide

/-- The degree-five kernel vanishes for any number of field labels above one. -/
theorem fifth_zero (i j k l m : Fin 4) (a b c d e : A) :
    s.T (D i a + D j b + D k c + D l d + D m e) = 0 := by
  rcases duplicate i j k l m with h | h | h | h | h | h | h | h | h | h
  · subst j
    have u := same_column s i a b c d e k l m
    exact u
  · subst k
    have u := same_column s i a c b d e j l m
    simpa only [add_assoc,add_left_comm,add_comm] using u
  · subst l
    have u := same_column s i a d b c e j k m
    simpa only [add_assoc,add_left_comm,add_comm] using u
  · subst m
    have u := same_column s i a e b c d j k l
    simpa only [add_assoc,add_left_comm,add_comm] using u
  · subst k
    have u := same_column s j b c a d e i l m
    simpa only [add_assoc,add_left_comm,add_comm] using u
  · subst l
    have u := same_column s j b d a c e i k m
    simpa only [add_assoc,add_left_comm,add_comm] using u
  · subst m
    have u := same_column s j b e a c d i k l
    simpa only [add_assoc,add_left_comm,add_comm] using u
  · subst l
    have u := same_column s k c d a b e i j m
    simpa only [add_assoc,add_left_comm,add_comm] using u
  · subst m
    have u := same_column s k c e a b d i j l
    simpa only [add_assoc,add_left_comm,add_comm] using u
  · subst m
    have u := same_column s l d e a b c i j k
    simpa only [add_assoc,add_left_comm,add_comm] using u

/- The sharp purity bound uses two extreme Gibbs weights, t and r*t.
   The other k weights are arbitrary and have the prescribed remaining sum. -/
open Finset

theorem sharp_purity (k : ℕ) (p : Fin k → ℝ) (r t : ℝ) (hr : 1 ≤ r)
    (h : (∑ i, p i) = 1 - (1+r)*t) :
    (1+r^2) ≤ (k*(1+r^2)+(1+r)^2)*((1+r^2)*t^2 + ∑ i, p i^2) := by
  let W : ℝ := k*(1+r^2)+(1+r)^2
  let q : ℝ := 1+r^2
  have hw : 0 < W := by unfold W; positivity
  have hn : 0 ≤ ∑ i, (W * p i - q)^2 := sum_nonneg fun _ _ => sq_nonneg _
  have he : (∑ i, (W * p i - q)^2) =
      W^2 * (∑ i, p i^2) - 2 * W * q * (∑ i, p i) + k*q^2 := by
    simp_rw [show ∀ i, (W * p i - q)^2 = W^2 * (p i)^2 - 2 * W * q * p i + q^2
      from fun i => by ring]
    simp only [sum_add_distrib, sum_sub_distrib, ← mul_sum, sum_const, card_univ,
      Fintype.card_fin, nsmul_eq_mul]
  rw [he,h] at hn
  have hs : 0 ≤ q * (W*t-(1+r))^2 :=
    mul_nonneg (by unfold q; positivity) (sq_nonneg _)
  change q ≤ W * (q*t^2 + ∑ i, p i^2)
  apply le_of_mul_le_mul_left _ hw
  dsimp [W,q] at hn hs ⊢
  linarith only [hn, hs]

theorem attainable (k r t : ℝ) (hk : 0 ≤ k) (hr : 1 ≤ r)
    (ht : t*(k*(1+r^2)+(1+r)^2) = 1+r) :
    let z := (1+r^2)/(k*(1+r^2)+(1+r)^2)
    t ≤ z ∧ z ≤ r*t ∧ (1+r)*t+k*z=1 ∧ (1+r^2)*t^2 + k*z^2 = z := by
  let W := k*(1+r^2)+(1+r)^2
  have hw : 0 < W := by unfold W; positivity
  have he : t = (1+r)/W := (eq_div_iff hw.ne').mpr ht
  rw [he]
  change (1+r)/W ≤ (1+r^2)/W ∧ (1+r^2)/W ≤ r*((1+r)/W) ∧
    (1+r)*((1+r)/W)+k*((1+r^2)/W)=1 ∧
    (1+r^2)*((1+r)/W)^2 + k*((1+r^2)/W)^2=(1+r^2)/W
  refine ⟨(div_le_div_iff_of_pos_right hw).mpr (by nlinarith), ?_, ?_, ?_⟩
  · rw [← mul_div_assoc]
    exact (div_le_div_iff_of_pos_right hw).mpr (by nlinarith)
  · field_simp
    unfold W
    ring
  · field_simp
    unfold W
    ring

/- Rank-one lines of a polynomial gradient action. -/
open Polynomial

theorem polynomial_branch (p : Polynomial ℝ) (b s c : ℝ)
    (hs : s ≠ 0) (h0 : p.eval 0 = 1)
    (he : p^2 = (1 + C b * X)^2 - C (c*s)*X^2) : c = 0 := by
  have hd : (p^2).natDegree ≤ 2 := by
    rw [he]
    refine le_trans (natDegree_sub_le_of_le (m:=2) (n:=2) ?_ ?_) (by decide)
    · rw [natDegree_pow]
      have hl : (1 + C b * X).natDegree ≤ 1 :=
        le_trans (natDegree_add_le_of_le (m:=1) (n:=1) (by simp) (by apply le_trans (natDegree_C_mul_le _ _); simp)) (by decide)
      omega
    · apply le_trans (natDegree_C_mul_le _ _)
      simp
  rw [natDegree_pow] at hd
  obtain ⟨a,d,hp⟩ := exists_eq_X_add_C_of_natDegree_le_one
    (show p.natDegree ≤ 1 by omega)
  rw [hp] at h0 he
  simp at h0
  subst d
  have h₁ := congrArg (Polynomial.eval (1 : ℝ)) he
  have h₂ := congrArg (Polynomial.eval (-1 : ℝ)) he
  simp at h₁ h₂
  have hab : a = b := by nlinarith
  subst a
  exact (mul_eq_zero.mp (show c*s=0 by nlinarith)).resolve_right hs

theorem polynomial_shear (p : Polynomial ℝ) (b s : ℝ)
    (hs : s ≠ 0) (he : ∀ t : ℝ, (1+b*t)*p.eval t = s*t^2) : b = 0 := by
  by_contra h
  have h1 := he (-1/b)
  have h2 : (1 + b * (-1 / b)) = 0 := by field_simp; ring
  rw [h2,zero_mul] at h1
  exact (mul_ne_zero hs (pow_ne_zero 2 (div_ne_zero (by norm_num) h))) h1.symm


end BO116

#print axioms BO116.three
#print axioms BO116.spare
#print axioms BO116.outside
#print axioms BO116.double_cross
#print axioms BO116.replace_pair
#print axioms BO116.two_here
#print axioms BO116.mixed_diagonal
#print axioms BO116.cross_sum
#print axioms BO116.mixed_column
#print axioms BO116.two_labels
#print axioms BO116.same_column
#print axioms BO116.duplicate
#print axioms BO116.fifth_zero
#print axioms BO116.sharp_purity
#print axioms BO116.attainable
#print axioms BO116.polynomial_branch
#print axioms BO116.polynomial_shear
