import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Tactic.Linarith

namespace Ledger328
noncomputable section

variable {α : Type} {L p r : ℕ}

def Period (word : ℕ → α) (size step : ℕ) : Prop :=
  ∀ i, i + step < size → word i = word (i + step)

def Least (word : ℕ → α) (size step : ℕ) : Prop :=
  0 < step ∧ step ≤ size ∧ Period word size step ∧
    ∀ d, 0 < d → d < step → ¬ Period word size d

theorem witness (w : ℕ → α) (hw : Least w L p)
    (d : ℕ) (hd : 0 < d) (hs : d < p) :
    ∃ i, i+d < L ∧ w i ≠ w (i+d) := by
  by_contra! h
  exact hw.2.2.2 d hd hs h

theorem common_test (w : ℕ → α) (hw : Least w L p)
    (a b : ℕ) (ha : a < b) (hb : b < p) :
    ∃ i, (∀ j, a ≤ j → j ≤ b → i+(j-a)<L) ∧ w i ≠ w (i+(b-a)) := by
  obtain ⟨i,hi,hwit⟩ := witness w hw (b-a) (by omega) (by omega)
  exact ⟨i, by intros; omega, hwit⟩

theorem periodic_realization (w : ℕ → α) (hw : Least w L p)
    (i : ℕ) (hi : i < L) : w i = w (i % p) := by
  induction i using Nat.strong_induction_on with
  | ind i ih =>
    by_cases h : i < p
    · rw [Nat.mod_eq_of_lt h]
    have hp := hw.1
    have hx := hw.2.2.1 (i-p) (by omega)
    rw [Nat.sub_add_cancel (by omega : p ≤ i)] at hx
    rw [← hx, ih (i-p) (by omega) (by omega)]
    exact congrArg w (Nat.mod_eq_sub_mod (by omega : p ≤ i)).symm

variable {V : Type} [NormedAddCommGroup V] [InnerProductSpace ℂ V]

theorem translated_zero (w : ℕ → α) (hw : Least w L p)
    (v : ℕ → Fin r → V)
    (shift : ∀ t d x y, inner ℂ (v t x) (v (t+d) y) =
      inner ℂ (v 0 x) (v d y))
    (readable : ∀ i j, i < L → j < L → w i ≠ w j →
      ∀ x y, inner ℂ (v i x) (v j y) = 0)
    (a b : ℕ) (ha : a < b) (hb : b < p) (x y : Fin r) :
    inner ℂ (v a x) (v b y) = 0 := by
  obtain ⟨i,hi,hwit⟩ := witness w hw (b-a) (by omega) (by omega)
  have hz := readable i (i+(b-a)) (by omega) hi hwit x y
  rw [shift] at hz
  have h := shift a (b-a) x y
  rw [Nat.add_sub_of_le ha.le] at h
  exact h.trans hz
theorem room_count [FiniteDimensional ℂ V] (w : ℕ → α) (hw : Least w L p)
    (v : ℕ → Fin r → V)
    (orth : ∀ t, Orthonormal ℂ (v t))
    (shift : ∀ t d x y, inner ℂ (v t x) (v (t+d) y) =
      inner ℂ (v 0 x) (v d y))
    (readable : ∀ i j, i < L → j < L → w i ≠ w j →
      ∀ x y, inner ℂ (v i x) (v j y) = 0) :
    p * r ≤ Module.finrank ℂ V := by
  let f : Fin p × Fin r → V := fun i => v i.1.val i.2
  have on : Orthonormal ℂ f := by
    constructor
    · exact fun j => (orth _).1 _
    · rintro ⟨a,x⟩ ⟨b,y⟩ h
      change inner ℂ (v a.val x) (v b.val y) = 0
      rcases lt_trichotomy a.val b.val with ha|ha|ha
      · exact translated_zero w hw v shift readable _ _ ha b.isLt _ _
      · have e : a = b := Fin.ext ha
        subst b
        exact (orth _).2 (show x ≠ y from fun e => h (by rw [e]))
      · rw [← inner_conj_symm]
        rw [translated_zero w hw v shift readable _ _ ha a.isLt y x]
        simp
  simpa using on.linearIndependent.fintype_card_le_finrank

end

#print axioms witness
#print axioms common_test
#print axioms periodic_realization
#print axioms translated_zero
#print axioms room_count

end Ledger328
