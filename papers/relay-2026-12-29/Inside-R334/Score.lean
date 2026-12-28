import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-!
R334. Two-bit random access with four equiprobable inputs and two uniform queries.
Entries are conditional probabilities of a correct binary answer. The operator
reduction to projections and the simultaneous block decomposition are premises.
The scalar branches allow an arbitrary permutation of the four input rows.
-/

namespace Score334
noncomputable section
open Finset

abbrev Table := Fin 4 → Fin 2 → ℝ
abbrev Profile := Fin 4 → Fin 2 → Fin 3 → ℝ

def score (p : Table) : ℝ := (∑ i, (p i 0 + p i 1)) / 8

/-- The signed operator expectation for one input, in probability coordinates. -/
def gain (p : Table) (i : Fin 4) : ℝ := 2*(p i 0 + p i 1 - 1)

def limit (a b c d : ℝ) : ℝ := 1/2 + (a+b+c+d)/16

def threshold : ℝ := (5 + Real.sqrt 5)/8

theorem identity (p : Table) (σ : Equiv.Perm (Fin 4)) :
    score p = limit (gain p (σ 0)) (gain p (σ 1)) (gain p (σ 2)) (gain p (σ 3)) := by
  unfold score
  rw [← Equiv.sum_comp σ (fun i => p i 0 + p i 1), Fin.sum_univ_four]
  unfold limit gain
  ring

/-- Four independent upper bounds suffice even when no state simultaneously
attains the four bounds. -/
def Fits (p : Table) (a b c d : ℝ) : Prop :=
  ∃ σ : Equiv.Perm (Fin 4), gain p (σ 0) ≤ a ∧ gain p (σ 1) ≤ b ∧
    gain p (σ 2) ≤ c ∧ gain p (σ 3) ≤ d

theorem fromRows {p : Table} {a b c d : ℝ} (h : Fits p a b c d) :
    score p ≤ limit a b c d := by
  obtain ⟨σ,ha,hb,hc,hd⟩ := h
  rw [identity p σ]
  unfold limit
  linarith

/-- In a commuting block the three available deterministic words are listed
with repetitions allowed. A mismatch gives signed gain at most zero. -/
def Classical (p : Table) : Prop :=
  ∃ f : Fin 3 → Fin 4, ∀ i, ∃ j, gain p i ≤ if f j = i then 2 else 0

def signedWord (bit : Fin 4 → Fin 2 → Bool) (i a : Fin 4) : ℝ :=
  (if bit i 0 = bit a 0 then 1 else -1) + (if bit i 1 = bit a 1 then 1 else -1)

theorem wordBound {bit : Fin 4 → Fin 2 → Bool} (hb : Function.Injective bit)
    (i a : Fin 4) : signedWord bit i a ≤ if a=i then 2 else 0 := by
  by_cases hx : a=i
  · subst a
    norm_num [signedWord]
  rw [ite_eq_right hx]
  unfold signedWord
  split
  next h0 =>
    split
    next h1 =>
      exfalso
      apply hx
      symm
      apply hb
      funext j
      fin_cases j
      · exact h0
      · exact h1
    · norm_num
  · split <;> norm_num

/-- Different input states may mix the same deterministic words differently. -/
theorem classicalMixture {p : Table} {bit : Fin 4 → Fin 2 → Bool}
    (hb : Function.Injective bit) (f : Fin 3 → Fin 4) (w : Fin 4 → Fin 3 → ℝ)
    (hw : ∀ i j, 0 ≤ w i j) (hs : ∀ i, ∑ j, w i j = 1)
    (hg : ∀ i, gain p i ≤ ∑ j, w i j * signedWord bit i (f j)) : Classical p := by
  refine ⟨f, fun i => ?_⟩
  have bound (b : ℝ) (h : ∀ j, signedWord bit i (f j) ≤ b) : gain p i ≤ b := by
    apply (hg i).trans
    calc
      _ ≤ ∑ j, w i j*b := sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (h j) (hw i j)
      _ = b := by rw [← sum_mul, hs, one_mul]
  by_cases represented : ∃ j, f j = i
  · obtain ⟨j,hj⟩ := represented
    refine ⟨j, ?_⟩
    simp only [hj, ↓reduceIte]
    apply bound
    intro k
    apply (wordBound hb i (f k)).trans
    split <;> norm_num
  · refine ⟨0, ?_⟩
    have absent (j) : f j ≠ i := fun he => represented ⟨j,he⟩
    rw [ite_eq_right (absent 0)]
    apply bound
    intro j
    simpa only [ite_eq_right (absent j)] using wordBound hb i (f j)

theorem missing (f : Fin 3 → Fin 4) : ∃ i, ∀ j, f j ≠ i := by
  by_contra! h
  have hh : Function.Surjective f := h
  have g := Fintype.card_le_of_surjective f hh
  simp at g

theorem commuting {p : Table} (h : Classical p) : score p ≤ 7/8 := by
  obtain ⟨f,hf⟩ := h
  have each (i : Fin 4) : gain p i ≤ 2 := by
    obtain ⟨j,hj⟩ := hf i
    split at hj <;> linarith
  obtain ⟨m,hm⟩ := missing f
  obtain ⟨j,hj⟩ := hf m
  rw [ite_eq_right (hm j)] at hj
  rw [identity p (Equiv.refl _)]
  simp only [Equiv.refl_apply,limit]
  fin_cases m <;> norm_num at hj <;> linarith [each 0, each 1, each 2, each 3]

theorem circleTwo {c s : ℝ} (h : c^2 + s^2 = 1) :
    c+s ≤ Real.sqrt 2 := by
  apply Real.le_sqrt_of_sq_le
  nlinarith [sq_nonneg (c-s)]

theorem circleThree {c s : ℝ} (h : c^2 + s^2 = 1) :
    c+2*s ≤ Real.sqrt 5 := by
  apply Real.le_sqrt_of_sq_le
  nlinarith [sq_nonneg (2*c-s)]

theorem qubit {p : Table} {c s : ℝ} (h : c^2+s^2=1)
    (b : Fits p (2*c) (2*c) (2*s) (2*s)) :
    score p ≤ 1/2 + Real.sqrt 2/4 := by
  have g := fromRows b
  unfold limit at g
  linarith [circleTwo h]

theorem qutrit {p : Table} {c s : ℝ} (h : c^2+s^2=1)
    (b : Fits p 2 (2*c) (2*s) (2*s)) :
    score p ≤ threshold := by
  have g := fromRows b
  unfold limit at g
  unfold threshold
  linarith [circleThree h]

theorem sharpTwo :
    let c := 1 / Real.sqrt 2
    0 < c ∧ c^2 + c^2 = 1 ∧
    limit (2*c) (2*c) (2*c) (2*c) = 1/2 + Real.sqrt 2/4 := by
  dsimp
  have h := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)
  have ht := Real.sqrt_pos.2 (by norm_num : (0:ℝ) < 2)
  unfold limit
  refine ⟨by positivity, ?_, ?_⟩ <;> field_simp <;> nlinarith

theorem sharpThree :
    let c := 1 / Real.sqrt 5
    let s := 2 / Real.sqrt 5
    0 < c ∧ 0 < s ∧ c^2 + s^2 = 1 ∧
    limit 2 (2*c) (2*s) (2*s) = threshold := by
  dsimp
  have h := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 5)
  have ht := Real.sqrt_pos.2 (by norm_num : (0:ℝ) < 5)
  unfold limit threshold
  refine ⟨by positivity, by positivity, ?_, ?_⟩ <;> field_simp <;> nlinarith

/-- The scalar maximiser in the one-plus-two block is unique. -/
theorem equalityThree {c s : ℝ} (h : c^2+s^2=1)
    (sat : limit 2 (2*c) (2*s) (2*s) = threshold) :
    c = 1/Real.sqrt 5 ∧ s = 2/Real.sqrt 5 := by
  unfold limit threshold at sat
  have h1 : c + 2*s = Real.sqrt 5 := by linarith
  have h2 := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 5)
  have h3 : (2*c-s)^2 = 0 := by
    nlinarith [congrArg (fun x : ℝ => x^2) h1]
  have h4 := sq_eq_zero_iff.mp h3
  have c1 : c = Real.sqrt 5 / 5 := by linarith
  have s1 : s = 2 * Real.sqrt 5 / 5 := by linarith
  have ht := Real.sqrt_pos.2 (by norm_num : (0:ℝ) < 5)
  rw [c1,s1]
  constructor <;> field_simp <;> nlinarith

theorem order :
    1/2 + Real.sqrt 2/4 < 7/8 ∧ 7/8 < threshold ∧ threshold < 1 := by
  unfold threshold
  have h := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)
  have g := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 5)
  have g0 := Real.sqrt_nonneg 5
  constructor
  · nlinarith
  constructor <;> nlinarith

/-- This is the explicit interface to the separate operator argument. -/
def Reduced (p : Table) : Prop :=
  Classical p ∨ ∃ c s : ℝ, c^2+s^2=1 ∧
    (Fits p (2*c) (2*c) (2*s) (2*s) ∨ Fits p 2 (2*c) (2*s) (2*s))

theorem lowScore {p : Table} (h : Reduced p) : score p ≤ threshold := by
  rcases h with h | ⟨c,s,h,hb|hb⟩
  · exact (commuting h).trans order.2.1.le
  · exact (qubit h hb).trans (order.1.le.trans order.2.1.le)
  · exact qutrit h hb

/-- Optimising the two measurements independently need only increase the
average. It need not preserve the success rate of each preparation. -/
def Reduction (d : ℕ) (p : Table) : Prop :=
  d ≤ 3 → ∃ r : Table, Reduced r ∧ score p ≤ score r

theorem projective {d : ℕ} {p : Table} (red : d ≤ 3 → Reduced p) : Reduction d p :=
  fun hd => ⟨p, red hd, le_rfl⟩

theorem four {p : Table} {d : ℕ} (red : Reduction d p)
    (high : threshold < score p) : 4 ≤ d := by
  by_contra! h
  obtain ⟨r,hr,hs⟩ := red (Nat.le_of_lt_succ h)
  exact (not_le_of_gt high) (hs.trans (lowScore hr))

/-- The correct answer for each input and query determines whether the
selected label or the union of the two remaining labels wins. -/
def binary (p : Profile) (bit : Fin 4 → Fin 2 → Bool) (label : Fin 2 → Fin 3) : Table :=
  fun i j => if bit i j then p i j (label j) else 1-p i j (label j)

theorem uniform {p q : Table} {ε : ℝ} (h : ∀ i j, |p i j-q i j| ≤ ε) :
    |score p-score q| ≤ ε := by
  have row (i : Fin 4) : |p i 0+p i 1-(q i 0+q i 1)| ≤ 2*ε := by
    rw [abs_le]
    constructor <;> linarith [(abs_le.mp (h i 0)).1,(abs_le.mp (h i 0)).2,
      (abs_le.mp (h i 1)).1,(abs_le.mp (h i 1)).2]
  unfold score
  rw [Fin.sum_univ_four, Fin.sum_univ_four, abs_le]
  constructor <;> linarith [(abs_le.mp (row 0)).1,(abs_le.mp (row 0)).2,
    (abs_le.mp (row 1)).1,(abs_le.mp (row 1)).2,(abs_le.mp (row 2)).1,
    (abs_le.mp (row 2)).2,(abs_le.mp (row 3)).1,(abs_le.mp (row 3)).2]

theorem profileError {p q : Profile} {ε : ℝ}
    (h : ∀ i j l, |p i j l-q i j l| ≤ ε)
    (bit : Fin 4 → Fin 2 → Bool) (label : Fin 2 → Fin 3) :
    |score (binary p bit label)-score (binary q bit label)| ≤ ε := by
  apply uniform
  intro i j
  unfold binary
  split
  · exact h i j _
  · rw [sub_sub_sub_cancel_left,abs_sub_comm]
    exact h i j _

theorem robustFour {p q : Profile} {ε : ℝ} {d : ℕ}
    (bit : Fin 4 → Fin 2 → Bool) (label : Fin 2 → Fin 3)
    (red : Reduction d (binary p bit label))
    (h : ∀ i j l, |p i j l - q i j l| ≤ ε)
    (high : threshold + ε < score (binary q bit label)) : 4 ≤ d := by
  apply four red
  have g := (abs_le.mp (profileError h bit label)).1
  linarith

#print axioms identity
#print axioms fromRows
#print axioms wordBound
#print axioms classicalMixture
#print axioms missing
#print axioms commuting
#print axioms circleTwo
#print axioms circleThree
#print axioms qubit
#print axioms qutrit
#print axioms sharpTwo
#print axioms sharpThree
#print axioms equalityThree
#print axioms order
#print axioms lowScore
#print axioms projective
#print axioms four
#print axioms uniform
#print axioms profileError
#print axioms robustFour

end
end Score334
