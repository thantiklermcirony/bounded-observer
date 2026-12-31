import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Reach458

open Finset
variable {ι : Type} [DecidableEq ι]

-- Time runs from the tail to the head. A pair contact averages the two
-- masses. This is an auxiliary stochastic process, not the quantum device.
def touch (a b : ι) (s : Finset ι) : Finset ι :=
  if a ∈ s then insert b s else if b ∈ s then insert a s else s

noncomputable def step (a b : ι) (p : ι → ℝ) (y : ι) : ℝ :=
  if y = a ∨ y = b then (p a + p b)/2 else p y

def scope (i : ι) : List (ι × ι) → Finset ι
  | [] => {i}
  | (a,b)::gs => touch a b (scope i gs)

noncomputable def mass (i : ι) : List (ι × ι) → ι → ℝ
  | [] => fun y => if i = y then 1 else 0
  | (a,b)::gs => step a b (mass i gs)

def Good (s : Finset ι) (p : ι → ℝ) : Prop :=
  ∀ y, (y ∈ s → 2 ≤ (2:ℝ)^s.card * p y) ∧ (y ∉ s → p y = 0)

theorem oneNew (s : Finset ι) (p : ι → ℝ) (hp : Good s p)
    (a b : ι) (ha : a ∈ s) (hb : b ∉ s) :
    Good (insert b s) (step a b p) := by
  intro y
  have h := (hp a).1 ha
  have z := (hp b).2 hb
  rw [card_insert_of_notMem hb, pow_succ]
  by_cases j : y = a ∨ y = b
  · have ymem : y ∈ insert b s := by
      rcases j with rfl|rfl <;> simp [*]
    rw [step, ite_eq_left j, z]
    exact ⟨fun _ => by nlinarith, fun hn => (hn ymem).elim⟩
  · have yb : y ≠ b := fun eq => j (Or.inr eq)
    rw [step, ite_eq_right j, mem_insert]
    simp only [yb, false_or]
    exact ⟨fun hy => by nlinarith [(hp y).1 hy], (hp y).2⟩

theorem preserved (s : Finset ι) (p : ι → ℝ) (hp : Good s p) (a b : ι) :
    Good (touch a b s) (step a b p) := by
  by_cases ha : a ∈ s
  · by_cases hb : b ∈ s
    · rw [touch, ite_eq_left ha, insert_eq_of_mem hb]
      intro y
      by_cases j : y = a ∨ y = b
      · have h : y ∈ s := by rcases j with rfl|rfl <;> assumption
        rw [step, ite_eq_left j]
        exact ⟨fun _ => by nlinarith [(hp a).1 ha, (hp b).1 hb],
          fun hn => (hn h).elim⟩
      · rw [step, ite_eq_right j]
        exact hp y
    · rw [touch, ite_eq_left ha]
      exact oneNew s p hp a b ha hb
  · rw [touch, ite_eq_right ha]
    by_cases hb : b ∈ s
    · have eq : step a b p = step b a p := by
        funext y
        simp only [step, or_comm, add_comm (p a)]
      rw [ite_eq_left hb, eq]
      exact oneNew s p hp b a hb ha
    · rw [ite_eq_right hb]
      have eq : step a b p = p := by
        funext y
        rw [step]
        split
        · next j => rcases j with rfl|rfl <;> simp [(hp _).2 ha, (hp _).2 hb]
        · rfl
      rwa [eq]

theorem reachable (i : ι) (gs : List (ι × ι)) : Good (scope i gs) (mass i gs) := by
  induction gs with
  | nil =>
    intro y
    by_cases h : i = y
    · subst y
      norm_num [scope, mass]
    · simp [scope, mass, h, Ne.symm h]
  | cons g gs ih => exact preserved _ _ ih g.1 g.2

theorem nonneg (i : ι) (gs : List (ι × ι)) (y : ι) : 0 ≤ mass i gs y := by
  by_cases h : y ∈ scope i gs
  · have ht := ((reachable i gs) y).1 h
    have h2 : 0 < (2:ℝ)^(scope i gs).card := by positivity
    exact (mul_nonneg_iff_of_pos_left h2).mp (by linarith)
  · rw [((reachable i gs) y).2 h]

variable [Fintype ι]

theorem stochastic (gs : List (ι × ι)) (y : ι) : ∑ i, mass i gs y = 1 := by
  induction gs generalizing y with
  | nil => simp [mass]
  | cons g gs ih =>
    rcases g with ⟨a,b⟩
    by_cases j : y = a ∨ y = b
    · simp only [mass, step, ite_eq_left j, div_eq_mul_inv, ← sum_mul, sum_add_distrib, ih]
      norm_num
    · simp only [mass, step, ite_eq_right j, ih]

theorem overlap (gs : List (ι × ι)) (y : ι) (w : Finset ι)
    (h : ∀ i ∈ w, y ∈ scope i gs) :
    ∑ i ∈ w, (2:ℝ)/2^(scope i gs).card ≤ 1 := by
  calc
    _ ≤ ∑ i ∈ w, mass i gs y := by
      apply sum_le_sum
      intro i hi
      apply (div_le_iff₀ (by positivity : (0:ℝ) < 2^(scope i gs).card)).mpr
      rw [mul_comm]
      exact ((reachable i gs) y).1 (h i hi)
    _ ≤ ∑ i, mass i gs y := sum_le_sum_of_subset_of_nonneg (subset_univ _)
      (fun i _ _ => nonneg i gs y)
    _ = 1 := stochastic gs y

theorem overlapSize (gs : List (ι × ι)) (y : ι) (w : Finset ι) (L : ℕ)
    (h : ∀ i ∈ w, y ∈ scope i gs) (hl : ∀ i ∈ w, (scope i gs).card ≤ L) :
    (w.card : ℝ)*2 ≤ 2^L := by
  have eq : (∑ _i ∈ w, (2:ℝ)/2^L) ≤ 1 := by
    refine le_trans (sum_le_sum ?_) (overlap gs y w h)
    intro i hi
    apply div_le_div_of_nonneg_left (by norm_num) (by positivity)
    exact pow_le_pow_right₀ (by norm_num) (hl i hi)
  rw [sum_const, nsmul_eq_mul, ← mul_div_assoc] at eq
  exact (div_le_one (by positivity : (0:ℝ) < 2^L)).mp eq

-- Reweighting, with z = minus log normalizer. d0 is the ordinary slack
-- before conditioning. D denotes the filtered relative entropy per port.
theorem filterBudget (D d0 z A lam : ℝ) (hl : 0 < lam) (hu : lam ≤ 1)
    (convex : lam*A ≤ z) (budget : D ≤ d0+z+(1-lam)*A) :
    D ≤ d0+z/lam := by
  have h := mul_le_mul_of_nonneg_left convex (sub_nonneg.mpr hu)
  have u : D-d0 ≤ z/lam := by
    apply (le_div_iff₀ hl).mpr
    nlinarith [mul_le_mul_of_nonneg_left budget hl.le]
  linarith

theorem aggregate {κ : Type} (s : Finset κ) (D e : κ → ℝ) (B C T : ℝ)
    (hc : 0 ≤ C) (chain : ∑ i ∈ s, D i ≤ B*T)
    (point : ∀ i ∈ s, e i ≤ C*D i) :
    ∑ i ∈ s, e i ≤ C*B*T := by
  have h := sum_le_sum point
  rw [← mul_sum] at h
  rw [mul_assoc]
  exact le_trans h (mul_le_mul_of_nonneg_left chain hc)

theorem fraction (n k entropy ref R gain logd : ℝ)
    (hd : 0 < logd) (hn : 0 < n)
    (lower : k * logd ≤ entropy) (upper : entropy ≤ n*(R+ref)+n*gain) :
    k/n ≤ (R+ref+gain)/logd := by
  rw [div_le_div_iff₀ hn hd]
  nlinarith

theorem fractionAtRate (ref R h scale f : ℝ)
    (hd : 0 < scale) (rate : R=scale-h)
    (bound : f*scale ≤ R+ref) :
    (h-ref)/scale ≤ 1-f := by
  apply (div_le_iff₀ hd).mpr
  nlinarith

-- Importance of covering the correct number of states on both sides.
theorem spareLabels (M p h w capacity : ℝ) (hw : 0 < w) (half : 1/2 ≤ w)
    (large : 2 ≤ capacity) (rare : M*p ≤ capacity/4)
    (rounding : h ≤ M*p/w + 1) :
    h ≤ capacity := by
  have j : M*p/w ≤ capacity/2 := by
    apply (div_le_iff₀ hw).mpr
    nlinarith
  linarith

theorem strictSlack (gap : ℝ) (bound : gap < 89/1000000) :
    gap + 115/1000000 + 21 / (1000000000 * (1/800 : ℝ)) < 221/1000000 := by
  linarith

theorem rareThreshold (C slack : ℝ) (hc : 0 ≤ C) (hu : C ≤ 1115/100)
    (bound : slack < 221/1000000) :
    C * 8 * slack < 2/100 := by nlinarith

theorem entropyConflict (F : ℝ → ℝ) (x gap : ℝ)
    (mono : Monotone F) (ref : 1202/10000 < gap)
    (cap : F (2/100) < 1201/10000)
    (information : gap ≤ F x) : 2/100 < x := by
  by_contra! h
  linarith [mono h]

theorem gateTest (F : ℝ → ℝ) (C extra gap slack : ℝ)
    (mono : Monotone F) (ref : 1202/10000 < gap)
    (cap : F (2/100) < 1201/10000)
    (hc : 0 ≤ C) (hu : C ≤ 1115/100)
    (info : gap ≤ F (C*8*slack)) (cost : extra < 89/1000000) :
    extra + 115/1000000 + 21 / (1000000000 * (1/800 : ℝ)) < slack := by
  have high := entropyConflict F _ _ mono ref cap info
  by_contra! low
  exact (not_lt_of_ge high.le) (rareThreshold C slack hc hu
    (lt_of_le_of_lt low (strictSlack extra cost)))

theorem idealMiss (g : ℝ) (pos : 0 < g) (width : g < 1099/1000) :
    21 < 2*1000000000*(115/1000000)^2/g^2 := by
  apply (lt_div_iff₀ (by positivity : 0 < g^2)).mpr
  nlinarith

theorem unrestrictedMiss (g : ℝ) (pos : 0 < g) (width : g < 1099/1000) :
    12 < 2*1000000000*(88/1000000)^2/g^2 := by
  apply (lt_div_iff₀ (by positivity : 0 < g^2)).mpr
  nlinarith

theorem errorSum (passA missB tv e : ℝ) (ha : passA ≤ e) (hb : missB ≤ e)
    (event : (1-missB)-passA ≤ tv) :
    1-2*e ≤ tv := by linarith

end Reach458

#print axioms Reach458.oneNew
#print axioms Reach458.preserved
#print axioms Reach458.reachable
#print axioms Reach458.nonneg
#print axioms Reach458.stochastic
#print axioms Reach458.overlap
#print axioms Reach458.overlapSize
#print axioms Reach458.filterBudget
#print axioms Reach458.aggregate
#print axioms Reach458.fraction
#print axioms Reach458.fractionAtRate
#print axioms Reach458.spareLabels
#print axioms Reach458.strictSlack
#print axioms Reach458.rareThreshold
#print axioms Reach458.entropyConflict
#print axioms Reach458.gateTest
#print axioms Reach458.idealMiss
#print axioms Reach458.unrestrictedMiss
#print axioms Reach458.errorSum
