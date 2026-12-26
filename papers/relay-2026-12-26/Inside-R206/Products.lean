import Mathlib.Analysis.Complex.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Products
open Finset
open scoped ComplexConjugate
noncomputable section

variable {ι : Type*}

-- A telescoping bound, without any choice of phase angle.
theorem two {a b c d : ℂ} {e f : ℝ} (h : ‖a‖ = 1) (k : ‖d‖ = 1)
    (ha : ‖a-b‖ ≤ e) (hc : ‖c-d‖ ≤ f) : ‖a*c-b*d‖ ≤ e+f := by
  rw [show a*c-b*d = (a-b)*d+a*(c-d) by ring]
  apply (norm_add_le _ _).trans
  rw [norm_mul, norm_mul, k, h, mul_one, one_mul]
  exact add_le_add ha hc

theorem unit {s : Finset ι} {x : ι → ℂ} (h : ∀ i ∈ s, ‖x i‖ = 1) :
    ‖∏ i ∈ s, x i‖ = 1 := by
  rw [norm_prod]
  exact prod_eq_one h

theorem lipschitz (s : Finset ι) {x y : ι → ℂ} {e : ℝ}
    (hx : ∀ i ∈ s, ‖x i‖ = 1) (hy : ∀ i ∈ s, ‖y i‖ = 1)
    (d : ∀ i ∈ s, ‖x i - y i‖ ≤ e) :
    ‖(∏ i ∈ s, x i) - ∏ i ∈ s, y i‖ ≤ (s.card : ℝ)*e := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s h ih =>
    have sub := Finset.subset_insert a s
    have hys : ∀ i ∈ s, ‖y i‖ = 1 := fun i hi => hy i (sub hi)
    have t := ih (fun i hi => hx i (sub hi)) hys (fun i hi => d i (sub hi))
    rw [prod_insert h,prod_insert h,card_insert_of_notMem h,Nat.cast_add,Nat.cast_one]
    exact (two (hx a (mem_insert_self a s)) (unit hys) (d a (mem_insert_self a s)) t).trans
      (le_of_eq (by ring))

theorem constant (s : Finset ι) {x : ι → ℂ} {z : ℂ} {e : ℝ}
    (hx : ∀ i ∈ s, ‖x i‖ = 1) (hz : ‖z‖ = 1)
    (d : ∀ i ∈ s, ‖x i-z‖ ≤ e) :
    ‖(∏ i ∈ s, x i) - z^s.card‖ ≤ (s.card : ℝ)*e := by
  rw [← prod_const]
  exact lipschitz s (y := fun _ => z) hx (fun _ _ => hz) d

-- One selected branch of the input bit. a, b, c need only be specified
-- on active readers and their unordered pairs. Extend inactive sites by
-- the ideal unit phases.
structure Data (ι : Type*) (z : ℂ) (e f : ℝ) where
  a : ι → ℂ
  b : ι → Fin 2 → ℂ
  c : Finset ι → Fin 4 → ℂ
  zunit : ‖z‖ = 1
  aunit : ∀ i, ‖a i‖ = 1
  bunit : ∀ i t, ‖b i t‖ = 1
  cunit : ∀ p t, ‖c p t‖ = 1
  aerror : ∀ i, ‖a i-(-1)‖ ≤ e
  berror : ∀ i t, ‖b i t-z‖ ≤ f
  cerror : ∀ p t, ‖c p t-(-1)‖ ≤ e

variable {z : ℂ} {e f : ℝ} (D : Data ι z e f)

def node (i : ι) : ℂ := D.a i * ∏ t, D.b i t
def cross (p : Finset ι) : ℂ := ∏ t, D.c p t
def phase (s : Finset ι) : ℂ :=
  (∏ i ∈ s, node D i) * ∏ p ∈ s.powersetCard 2, cross D p

theorem nodeUnit (i : ι) : ‖node D i‖ = 1 := by
  rw [node, norm_mul, D.aunit, one_mul]
  exact unit (fun _ _ => D.bunit i _)

theorem crossUnit (p : Finset ι) : ‖cross D p‖ = 1 :=
  unit (fun _ _ => D.cunit p _)

theorem phaseUnit (s : Finset ι) : ‖phase D s‖ = 1 := by
  rw [phase, norm_mul, unit (fun i _ => nodeUnit D i), unit (fun p _ => crossUnit D p), one_mul]

theorem nodeError (i : ι) : ‖node D i-(-(z^2))‖ ≤ e+2*f := by
  have b := constant univ (x := D.b i) (fun t _ => D.bunit i t)
    D.zunit (fun t _ => D.berror i t)
  norm_num [card_univ] at b
  have h : ‖z^2‖ = 1 := by rw [norm_pow, D.zunit, one_pow]
  simpa only [node,neg_one_mul,Fin.prod_univ_two] using two (D.aunit i) h (D.aerror i) b

theorem crossError (p : Finset ι) : ‖cross D p-1‖ ≤ 4*e := by
  have h := constant univ (x := D.c p) (fun t _ => D.cunit p t)
    (z := (-1 : ℂ)) (by simp) (fun t _ => D.cerror p t)
  norm_num [card_univ] at h
  exact h

theorem crossTotal (P : Finset (Finset ι)) :
    ‖(∏ p ∈ P, cross D p)-1‖ ≤ (P.card : ℝ)*(4*e) := by
  simpa only [one_pow] using constant P (x := cross D) (fun p _ => crossUnit D p)
    (z := 1) (by simp) (fun p _ => crossError D p)

theorem branch (s : Finset ι) :
    ‖phase D s-(-(z^2))^s.card‖ ≤
      ((s.card : ℝ) + 4*(s.card.choose 2 : ℝ))*e + 2*s.card*f := by
  have hn := constant s (x := node D) (fun i _ => nodeUnit D i)
    (z := -(z^2)) (by rw [norm_neg, norm_pow, D.zunit, one_pow]) (fun i _ => nodeError D i)
  have hc := crossTotal D (s.powersetCard 2)
  rw [card_powersetCard] at hc
  have h := two (unit (s := s) (fun i _ => nodeUnit D i)) (norm_one (α := ℂ)) hn hc
  rw [mul_one] at h
  exact h.trans (le_of_eq (by ring))

theorem uniform (s : Finset ι) {N : ℕ} (hN : s.card ≤ N) (he : 0 ≤ e) (hf : 0 ≤ f) :
    ‖phase D s-(-(z^2))^s.card‖ ≤
      ((N : ℝ) + 4*(N.choose 2 : ℝ))*e + 2*N*f := by
  apply (branch D s).trans
  have a : (s.card : ℝ) ≤ N := Nat.cast_le.mpr hN
  have b : (s.card.choose 2 : ℝ) ≤ N.choose 2 := Nat.cast_le.mpr (Nat.choose_le_choose 2 hN)
  exact add_le_add (mul_le_mul_of_nonneg_right (by linarith) he)
    (mul_le_mul_of_nonneg_right (by linarith) hf)

-- Branches which differ at one site have the same spectator factors.
-- The following comparison only charges the edges incident on that site.
theorem toggle [DecidableEq ι] (s : Finset ι) {i : ι} (hi : i ∉ s) :
    ‖phase D (insert i s)-(-(z^2))*phase D s‖ ≤
      (1+4*(s.card : ℝ))*e + 2*f := by
  let p := (insert i s).powersetCard 2 \ s.powersetCard 2
  have sub : s.powersetCard 2 ⊆ (insert i s).powersetCard 2 := by
    intro q h
    obtain ⟨a,b⟩ := mem_powersetCard.mp h
    exact mem_powersetCard.mpr ⟨a.trans (Finset.subset_insert i s), b⟩
  have card : p.card = s.card := by
    dsimp [p]
    rw [card_sdiff_of_subset sub, card_powersetCard,card_powersetCard,
        card_insert_of_notMem hi, Nat.choose_succ_succ, Nat.choose_one_right]
    exact Nat.add_sub_cancel _ _
  have h := two (nodeUnit D i) (norm_one (α := ℂ)) (nodeError D i) (crossTotal D p)
  rw [mul_one,card] at h
  have factor : phase D (insert i s) =
      (node D i * ∏ q ∈ p, cross D q) * phase D s := by
    unfold phase
    rw [prod_insert hi, ← prod_sdiff sub (f := cross D)]
    dsimp [p]
    ring
  rw [factor, ← sub_mul, norm_mul, phaseUnit, mul_one]
  exact h.trans (le_of_eq (by ring))

theorem wrongPort [DecidableEq ι] (s : Finset ι) {i : ι} (hi : i ∉ s) :
    ‖phase D (insert i s)-(-(z^2))*phase D s‖^2/4 ≤
      ((1+4*(s.card : ℝ))*e+2*f)^2/4 := by
  exact div_le_div_of_nonneg_right (pow_le_pow_left₀ (norm_nonneg _) (toggle D s hi) 2)
    (by norm_num)

theorem signs {x y : ℂ} (h : y^2 = -(x^2)) (n : ℕ) :
    (-(y^2))^n = (-1 : ℂ)^n * (-(x^2))^n := by
  rw [← mul_pow, neg_one_mul, h]

theorem orthogonal {x y : ℂ} (h : y^2 = -(x^2)) (hu : ‖x‖ = 1) :
    1+conj (-(x^2)) * (-(y^2)) = 0 := by
  have a := Complex.conj_mul' (-(x^2))
  rw [norm_neg, norm_pow, hu] at a
  rw [h, neg_neg]
  rw [mul_neg] at a
  simp only [one_pow, Complex.ofReal_one] at a
  rw [← a,neg_add_cancel]

theorem codeOrthogonal {x y : ℂ} (h : y^2 = -(x^2)) (hu : ‖x‖ = 1)
    (s : Finset ι) (hs : s.Nonempty) :
    (∑ t ∈ s.powerset, conj ((-(x^2))^t.card) * (-(y^2))^t.card) = 0 := by
  have exp := prod_one_add (f := fun _ : ι => conj (-(x^2)) * (-(y^2))) s
  simp only [prod_const, mul_pow, orthogonal h hu, zero_pow (card_pos.mpr hs).ne'] at exp
  simp only [map_pow]
  exact exp.symm

-- On a finite-width wave packet, fair random assignment outside both
-- code modes exactly recovers the average of the sharp-setting errors.
def balanced (u a : ℂ) : ℝ :=
  ‖u-a‖^2/4 + (1-‖u-a‖^2/4-‖u+a‖^2/4)/2

theorem linearScore (u a : ℂ) : balanced u a = (1-(u*conj a).re)/2 := by
  rw [balanced, ← Complex.normSq_eq_norm_sq, ← Complex.normSq_eq_norm_sq,
    Complex.normSq_sub, Complex.normSq_add]
  ring

theorem sharpScore {u a : ℂ} (hu : ‖u‖ = 1) (ha : ‖a‖ = 1) :
    balanced u a = ‖u-a‖^2/4 := by
  rw [linearScore, ← Complex.normSq_eq_norm_sq, Complex.normSq_sub,
    Complex.normSq_eq_norm_sq, Complex.normSq_eq_norm_sq, hu, ha]
  ring

theorem mixture {τ : Type*} (t : Finset τ) {w : τ → ℝ} {u : τ → ℂ} {a : ℂ}
    (total : ∑ k ∈ t, w k = 1) (hu : ∀ k ∈ t, ‖u k‖ = 1) (ha : ‖a‖ = 1) :
    balanced (∑ k ∈ t, w k • u k) a = ∑ k ∈ t, w k * (‖u k-a‖^2/4) := by
  have sum_re : ((∑ k ∈ t, w k • u k)*conj a).re =
      ∑ k ∈ t, w k * (u k*conj a).re := by
    rw [sum_mul]
    change Complex.reCLM _ = _
    rw [map_sum]
    apply sum_congr rfl
    intro k _
    rw [smul_mul_assoc, map_smul]
    rfl
  rw [linearScore, sum_re]
  calc
    _ = ∑ k ∈ t, ((w k - w k * (u k*conj a).re) * (1/2)) := by
      rw [← sum_mul, sum_sub_distrib, total]
      ring
    _ = _ := by
      apply sum_congr rfl
      intro k hk
      rw [← sharpScore (hu k hk) ha, linearScore]
      ring

theorem balancedBound {τ : Type*} (t : Finset τ) {w : τ → ℝ} {u : τ → ℂ} {a : ℂ}
    (hw : ∀ k ∈ t, 0 ≤ w k) (total : ∑ k ∈ t, w k = 1)
    (hu : ∀ k ∈ t, ‖u k‖ = 1) (ha : ‖a‖ = 1)
    {B : ℝ} (err : ∀ k ∈ t, ‖u k-a‖^2/4 ≤ B) :
    balanced (∑ k ∈ t, w k • u k) a ≤ B := by
  rw [mixture t total hu ha]
  calc
    _ ≤ ∑ k ∈ t, w k * B := sum_le_sum fun k hk =>
      mul_le_mul_of_nonneg_left (err k hk) (hw k hk)
    _ = B := by rw [← sum_mul,total,one_mul]

end
end Products

#print axioms Products.two
#print axioms Products.unit
#print axioms Products.lipschitz
#print axioms Products.constant
#print axioms Products.nodeUnit
#print axioms Products.crossUnit
#print axioms Products.phaseUnit
#print axioms Products.nodeError
#print axioms Products.crossError
#print axioms Products.crossTotal
#print axioms Products.branch
#print axioms Products.uniform
#print axioms Products.toggle
#print axioms Products.wrongPort
#print axioms Products.signs
#print axioms Products.orthogonal
#print axioms Products.codeOrthogonal
#print axioms Products.linearScore
#print axioms Products.sharpScore
#print axioms Products.mixture
#print axioms Products.balancedBound
