import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
Distributed two-branch code. Conditional on the arrival times supplied by
the transport model, the first detectable statistic is attainable by parity.
-/

namespace AssemblyCone
noncomputable section
open scoped ComplexConjugate

variable {I : Type*}
abbrev Bits (I : Type*) := I → Bool

/-- Expectation restricted to the two code vectors. The 01 entry of the
density operator is z / 2. -/
def code (z : ℂ) (E : Bits I → Bits I → ℂ) : ℂ :=
  let a : Bits I := fun _ => false
  let b : Bits I := fun _ => true
  (E a a + E b b + z * E b a + conj z * E a b) / 2

/-- A pulled-back local effect with an untouched, orthogonal share has
no matrix elements between different values of that share. -/
theorem missing_share (i : I) (E : Bits I → Bits I → ℂ)
    (h : ∀ a b, a i ≠ b i → E a b = 0) (z z' : ℂ) : code z E = code z' E := by
  have h₁ := h (fun _ => true) (fun _ => false) (by decide)
  have h₂ := h (fun _ => false) (fun _ => true) (by decide)
  simp [code, h₁, h₂]

variable [Fintype I]

def parity (s : Bits I) : ℝ := ∏ i, if s i then -1 else 1

theorem parity_sq (s : Bits I) : parity s ^ 2 = 1 := by
  unfold parity
  rw [← Finset.prod_pow]
  apply Finset.prod_eq_one
  intro i _
  split <;> norm_num

variable [DecidableEq I]

def flip (i : I) (s : Bits I) : Bits I := fun j => if j = i then !(s j) else s j

omit [Fintype I] in
theorem flip_twice (i : I) : Function.Involutive (flip i) := by
  intro s
  funext j
  by_cases h : j = i <;> simp [flip, h]

theorem parity_flip (i : I) (s : Bits I) : parity (flip i s) = -parity s := by
  have h (j : I) : (if flip i s j then (-1 : ℝ) else 1) =
      (if j = i then -1 else 1) * (if s j then -1 else 1) := by
    by_cases e : j = i
    · subst j
      cases hs : s i <;> simp [flip, hs]
    · simp [flip, e]
  simp only [parity, h, Finset.prod_mul_distrib]
  simp

/-- On each code diagonal the product of local measurement effects is
1 / count. Their lower-left factors are signed X except for one signed -Y. -/
def count (I : Type*) [Fintype I] [DecidableEq I] : ℝ := Fintype.card (Bits I)

theorem count_pos : 0 < count I := by
  unfold count
  exact_mod_cast Fintype.card_pos

def law (u : ℝ) (s : Bits I) : ℝ := (1 + u * parity s) / count I

def factors (i : I) (s : Bits I) : ℂ :=
  ∏ j, (if j = i then -Complex.I else 1) * (if s j then (-1 : ℂ) else 1)

theorem phase_factor (i : I) (s : Bits I) :
    factors i s = -Complex.I * (parity s : ℂ) := by
  rw [factors, Finset.prod_mul_distrib, parity, Complex.ofReal_prod]
  have h (j : I) : Complex.ofReal (if s j then (-1 : ℝ) else 1) =
      (if s j then (-1 : ℂ) else 1) := by cases hs : s j <;> simp
  simp [h]

/-- Evaluate the product measurement using only its four relevant entries. -/
theorem read_law (i : I) (s : Bits I) (z : ℂ) (E : Bits I → Bits I → ℂ)
    (d₁ : E (fun _ => false) (fun _ => false) = 1 / count I)
    (d₂ : E (fun _ => true) (fun _ => true) = 1 / count I)
    (off : E (fun _ => true) (fun _ => false) = factors i s / count I)
    (adj : E (fun _ => false) (fun _ => true) = conj (factors i s) / count I) :
    code z E = (law z.im s : ℂ) := by
  simp only [code, d₁, d₂, off, adj, phase_factor, law, map_mul, map_neg,
    Complex.conj_I, Complex.conj_ofReal, Complex.ofReal_div, Complex.ofReal_add,
    Complex.ofReal_mul, Complex.ofReal_one]
  have h : -z*Complex.I + conj z * Complex.I = 2*(z.im : ℂ) := by
    apply Complex.ext <;> simp
    ring
  linear_combination ((parity s : ℂ) / (count I : ℂ) / 2) * h

def mean (u : ℝ) (f : Bits I → ℝ) : ℝ := ∑ s, law u s * f s

/-- Pairing each string with its flip removes all dependence on the phase. -/
theorem blind (i : I) (f : Bits I → ℝ) (hf : ∀ s, f (flip i s) = f s)
    (u v : ℝ) : mean u f = mean v f := by
  have cancel : (∑ s : Bits I, parity s * f s) = 0 := by
    have h := Equiv.sum_comp (flip_twice i).toPerm (fun s => parity s * f s)
    change (∑ s, parity (flip i s) * f (flip i s)) = _ at h
    simp only [parity_flip, hf, neg_mul, Finset.sum_neg_distrib] at h
    linarith
  have reduce (a : ℝ) : mean a f = (∑ s, f s) / count I := by
    simp only [mean, law, div_mul_eq_mul_div, ← Finset.sum_div, add_mul, one_mul,
      mul_assoc, Finset.sum_add_distrib, ← Finset.mul_sum, cancel, mul_zero, add_zero]
  rw [reduce, reduce]

variable [Nonempty I]

theorem normalized (u : ℝ) : (∑ s : Bits I, law u s) = 1 := by
  obtain ⟨i⟩ := ‹Nonempty I›
  have h := blind i (fun _ => 1) (fun _ => rfl) u 0
  simp only [mean, mul_one] at h
  rw [h]
  simp only [law, zero_mul, add_zero, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  exact mul_div_cancel₀ _ (count_pos (I := I)).ne'

theorem signal (u : ℝ) : mean u (parity (I := I)) = u := by
  obtain ⟨i⟩ := ‹Nonempty I›
  have pair : ∀ s : Bits I, law u s * parity s + law u (flip i s) * parity (flip i s) =
      (2*u) / count I := by
    intro s
    simp only [law, parity_flip, div_mul_eq_mul_div, ← add_div]
    congr 1
    nlinarith [congrArg (fun r : ℝ => u*r) (parity_sq s)]
  have h := Finset.sum_congr (rfl : (Finset.univ : Finset (Bits I)) = Finset.univ)
    (fun s _ => pair s)
  rw [Finset.sum_add_distrib,
    show (∑ s, law u (flip i s) * parity (flip i s)) = mean u (parity (I := I)) from
      Equiv.sum_comp (flip_twice i).toPerm (fun s => law u s * parity s)] at h
  have hsum : (∑ _s : Bits I, (2*u) / count I) = 2*u := by
    rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
    exact mul_div_cancel₀ _ (count_pos (I := I)).ne'
  rw [hsum] at h
  change mean u (parity (I := I)) + mean u (parity (I := I)) = _ at h
  linarith

def deadline (arrival : I → ℝ) : ℝ := Finset.univ.sup' Finset.univ_nonempty arrival

def available (arrival : I → ℝ) (t : ℝ) (f : Bits I → ℝ) : Prop :=
  ∀ s r, (∀ i, arrival i ≤ t → s i = r i) → f s = f r

omit [DecidableEq I] in
theorem deadline_iff {arrival : I → ℝ} {t : ℝ} :
    deadline arrival ≤ t ↔ ∀ i, arrival i ≤ t := by
  simp [deadline, Finset.sup'_le_iff]

theorem before {arrival : I → ℝ} {t : ℝ} (ht : t < deadline arrival)
    (f : Bits I → ℝ) (hf : available arrival t f) (u v : ℝ) :
    mean u f = mean v f := by
  obtain ⟨i, hi⟩ := not_forall.mp (mt deadline_iff.mpr (not_le.mpr ht))
  apply blind i f _ u v
  intro s
  apply hf
  intro j hj
  have ne : j ≠ i := by rintro rfl; exact hi hj
  simp [flip, ne]

theorem detectable_iff (arrival : I → ℝ) (t u v : ℝ) (hne : u ≠ v) :
    (∃ f, available arrival t f ∧ mean u f ≠ mean v f) ↔ deadline arrival ≤ t := by
  constructor
  · rintro ⟨f, hf, diff⟩
    exact le_of_not_gt (fun h => diff (before h f hf u v))
  · intro h
    refine ⟨parity, ?_, by simpa only [signal] using hne⟩
    intro s r agree
    rw [show s = r from funext fun i => agree i (deadline_iff.mp h i)]

omit [Nonempty I] [DecidableEq I] in
theorem abs_parity (s : Bits I) : |parity s| = 1 := by
  have h : |parity s| ^ 2 = 1 := by rw [sq_abs, parity_sq]
  nlinarith [abs_nonneg (parity s)]

omit [Nonempty I] in
theorem law_nonneg (u : ℝ) (hu : |u| ≤ 1) (s : Bits I) : 0 ≤ law u s := by
  have bound : |u * parity s| ≤ 1 := by rw [abs_mul, abs_parity, mul_one]; exact hu
  exact div_nonneg (by linarith [(abs_le.mp bound).1]) count_pos.le

/-- Mean signed guess f lies in [-1,1]. The two equally likely inputs have
law parameters u and -u. -/
def success (u : ℝ) (f : Bits I → ℝ) : ℝ :=
  1/2 + (mean u f - mean (-u) f)/4

omit [Nonempty I] in
theorem best_possible (u : ℝ) (f : Bits I → ℝ) (hf : ∀ s, |f s| ≤ 1) :
    success u f ≤ (1+|u|)/2 := by
  have aux (s : Bits I) : (law u s * f s - law (-u) s * f s) ≤ 2*|u| / count I := by
    have hp : u * parity s * f s ≤ |u| := by
      apply le_trans (le_abs_self _)
      rw [abs_mul, abs_mul, abs_parity, mul_one]
      exact mul_le_of_le_one_right (abs_nonneg u) (hf s)
    rw [law, law, div_mul_eq_mul_div, div_mul_eq_mul_div, ← sub_div]
    exact div_le_div_of_nonneg_right (by linarith) count_pos.le
  have h := Finset.sum_le_sum (s := Finset.univ) (fun s _ => aux s)
  rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at h
  change mean u f - mean (-u) f ≤ count I * (2*|u| / count I) at h
  rw [mul_div_cancel₀ _ (count_pos (I := I)).ne'] at h
  unfold success
  linarith

def decoder (u : ℝ) (s : Bits I) := if 0 ≤ u then parity s else -parity s

theorem attained (u : ℝ) : success u (decoder u (I := I)) = (1+|u|)/2 := by
  have negMean (a : ℝ) : mean a (fun s : Bits I => -parity s) = -a := by
    simpa only [mean, mul_neg, Finset.sum_neg_distrib] using
      congrArg Neg.neg (signal (I := I) a)
  unfold success
  by_cases hu : 0 ≤ u
  · have hd : decoder u = parity (I := I) := by funext s; simp [decoder, hu]
    rw [hd, signal, signal, abs_of_nonneg hu]
    ring
  · have hd : decoder u = fun s : Bits I => -parity s := by funext s; simp [decoder, hu]
    rw [hd, negMean, negMean, abs_of_neg (lt_of_not_ge hu)]
    ring

/-- The exact optimum at any observation time. The witness after the deadline
uses one sign per station and only a parity correction at the sink. -/
theorem optimum (arrival : I → ℝ) (t u : ℝ) :
    IsGreatest {p : ℝ | ∃ f, available arrival t f ∧ (∀ s, |f s| ≤ 1) ∧ p = success u f}
      (if deadline arrival ≤ t then (1+|u|)/2 else 1/2) := by
  by_cases h : deadline arrival ≤ t
  · rw [ite_eq_left h]
    constructor
    · refine ⟨decoder u, ?_, ?_, (attained u).symm⟩
      · intro s r hsr
        rw [show s = r from funext fun i => hsr i (deadline_iff.mp h i)]
      · intro s
        unfold decoder
        split <;> simp [abs_parity]
    · rintro p ⟨f, _, hf, rfl⟩
      exact best_possible u f hf
  · rw [ite_eq_right h]
    constructor
    · refine ⟨fun _ => 0, fun _ _ _ => rfl, fun _ => by norm_num, ?_⟩
      simp [success, mean]
    · rintro p ⟨f, hf, _, rfl⟩
      unfold success
      rw [before (lt_of_not_ge h) f hf u (-u)]
      simp

section Contacts

variable {V : Type*} {edge : V → V → Prop} {release : I → V}

/-- Vertices are spacetime events. An edge represents either transport or
storage. Local computation can combine two previous real-valued summaries.
Only input-independent connections are used. -/
inductive Circuit (edge : V → V → Prop) (release : I → V) :
    V → (Bits I → ℝ) → Prop where
  | sign (i : I) : Circuit edge release (release i) (fun s => if s i then -1 else 1)
  | fixed (v : V) (c : ℝ) : Circuit edge release v (fun _ => c)
  | relay {v w f} : Circuit edge release v f → edge v w → Circuit edge release w f
  | combine {v f g} (op : ℝ → ℝ → ℝ) : Circuit edge release v f →
      Circuit edge release v g → Circuit edge release v (fun s => op (f s) (g s))

omit [Fintype I] [DecidableEq I] [Nonempty I] in
theorem causal {v : V} {f : Bits I → ℝ} (p : Circuit edge release v f)
    (s r : Bits I) (agree : ∀ i, Relation.ReflTransGen edge (release i) v → s i = r i) :
    f s = f r := by
  induction p with
  | sign i => simp [agree i .refl]
  | fixed => rfl
  | relay _ e ih => exact ih (fun i path => agree i (path.tail e))
  | combine op _ _ ih₁ ih₂ => exact congrArg₂ op (ih₁ agree) (ih₂ agree)

omit [Fintype I] [DecidableEq I] [Nonempty I] in
theorem send {v : V} (i : I) (path : Relation.ReflTransGen edge (release i) v) :
    Circuit edge release v (fun s => if s i then -1 else 1) := by
  induction path with
  | refl => exact .sign i
  | tail _ e ih => exact ih.relay e

omit [Nonempty I] [DecidableEq I] in
theorem collect {v : V} (paths : ∀ i, Relation.ReflTransGen edge (release i) v) :
    Circuit edge release v parity := by
  classical
  suffices h : ∀ T : Finset I,
      Circuit edge release v (fun s => ∏ j ∈ T, if s j then -1 else 1) from h Finset.univ
  intro T
  induction T using Finset.induction_on with
  | empty =>
    simp only [Finset.prod_empty]
    exact .fixed v 1
  | @insert i T hi ih =>
    simp only [Finset.prod_insert hi]
    exact .combine (· * ·) (send i (paths i)) ih

theorem contact_iff {v : V} {u w : ℝ} (diff : u ≠ w) :
    (∃ f, Circuit edge release v f ∧ mean u f ≠ mean w f) ↔
    ∀ i, Relation.ReflTransGen edge (release i) v := by
  constructor
  · rintro ⟨f, p, notBlind⟩ i
    by_contra missing
    apply notBlind
    apply blind i
    intro s
    apply causal p
    intro j reaches
    have h : j ≠ i := by rintro rfl; exact missing reaches
    simp [flip, h]
  · intro paths
    exact ⟨parity, collect paths, by simpa only [signal] using diff⟩

theorem contact_deadline {v : V} {u w : ℝ} (diff : u ≠ w) (arrival : I → ℝ) (t : ℝ)
    (timing : ∀ i, Relation.ReflTransGen edge (release i) v ↔ arrival i ≤ t) :
    (∃ f, Circuit edge release v f ∧ mean u f ≠ mean w f) ↔ deadline arrival ≤ t := by
  rw [contact_iff diff, deadline_iff]
  exact forall_congr' timing

end Contacts

#print axioms missing_share
#print axioms parity_sq
#print axioms flip_twice
#print axioms parity_flip
#print axioms count_pos
#print axioms phase_factor
#print axioms read_law
#print axioms blind
#print axioms normalized
#print axioms signal
#print axioms deadline_iff
#print axioms before
#print axioms detectable_iff
#print axioms abs_parity
#print axioms law_nonneg
#print axioms best_possible
#print axioms attained
#print axioms optimum
#print axioms causal
#print axioms send
#print axioms collect
#print axioms contact_iff
#print axioms contact_deadline

end
end AssemblyCone
