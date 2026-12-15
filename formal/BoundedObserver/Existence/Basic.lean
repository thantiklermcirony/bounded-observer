import Mathlib

/-!
# Existence of the rapidity, part 1: the states as an ordered monoid

Capstone v2.1, Theorem 1 (the group case), says that conditions C1 to C4 force a rapidity to
exist. The capstone cites Aczél's representation theorem for that step. The three files in this
folder prove it from the conditions, so that the citation is no longer needed for the group case.

This file states the conditions (`Conditions`), turns the states into a type (`Pt`), and proves
the two facts about the law that use continuity: the intermediate value property of `z ↦ a + z`
and of `z ↦ z + b`.

Continuity is assumed in each argument separately. That is weaker than joint continuity, so the
theorem covers the capstone's C1. The set of states is assumed to be an interval with at least
one state on each side of the neutral state ("the neutral state lies inside"). Nothing is assumed
about the ends of the interval: that neither end is a state is a conclusion.
-/

open Set

noncomputable section

namespace BoundedObserver

/-- Conditions C1 to C4 of capstone v2.1, with the neutral state inside the set of states. -/
structure Conditions (I : Set ℝ) (op : ℝ → ℝ → ℝ) (e : ℝ) : Prop where
  /-- The states form an interval. -/
  ordConnected : I.OrdConnected
  /-- The neutral state is a state. -/
  mem_e : e ∈ I
  /-- There is a state above the neutral state. -/
  above : ∃ a ∈ I, e < a
  /-- There is a state below the neutral state. -/
  below : ∃ b ∈ I, b < e
  /-- Combining two states gives a state. -/
  closed : ∀ a ∈ I, ∀ b ∈ I, op a b ∈ I
  /-- C1, continuity in the second argument. -/
  cont_right : ∀ a ∈ I, ContinuousOn (fun x => op a x) I
  /-- C1, continuity in the first argument. -/
  cont_left : ∀ b ∈ I, ContinuousOn (fun x => op x b) I
  /-- C2, associativity. -/
  assoc : ∀ a ∈ I, ∀ b ∈ I, ∀ c ∈ I, op (op a b) c = op a (op b c)
  /-- C3, strict monotonicity in the second argument. -/
  mono_right : ∀ a ∈ I, ∀ b ∈ I, ∀ c ∈ I, b < c → op a b < op a c
  /-- C3, strict monotonicity in the first argument. -/
  mono_left : ∀ a ∈ I, ∀ b ∈ I, ∀ c ∈ I, a < b → op a c < op b c
  /-- C4, the neutral state on the right. -/
  right_neutral : ∀ a ∈ I, op a e = a
  /-- C4, the neutral state on the left. -/
  left_neutral : ∀ a ∈ I, op e a = a

variable {I : Set ℝ} {op : ℝ → ℝ → ℝ} {e : ℝ}

/-- The states of a law that meets the conditions, as a type. -/
@[ext]
structure Pt (h : Conditions I op e) where
  /-- The state, as a real number. -/
  val : ℝ
  /-- It is a state. -/
  mem : val ∈ I

namespace Pt

variable {h : Conditions I op e}

instance instAdd : Add (Pt h) :=
  ⟨fun a b => ⟨op a.val b.val, h.closed a.val a.mem b.val b.mem⟩⟩

instance instZero : Zero (Pt h) := ⟨⟨e, h.mem_e⟩⟩

theorem add_val (a b : Pt h) : (a + b).val = op a.val b.val := rfl

theorem zero_val : (0 : Pt h).val = e := rfl

instance instLinearOrder : LinearOrder (Pt h) :=
  LinearOrder.lift' (fun a : Pt h => a.val) (fun _ _ hab => Pt.ext hab)

theorem le_iff {a b : Pt h} : a ≤ b ↔ a.val ≤ b.val := Iff.rfl

theorem lt_iff {a b : Pt h} : a < b ↔ a.val < b.val := Iff.rfl

instance instAddMonoid : AddMonoid (Pt h) where
  add_assoc a b c := Pt.ext (h.assoc a.val a.mem b.val b.mem c.val c.mem)
  zero_add a := Pt.ext (h.left_neutral a.val a.mem)
  add_zero a := Pt.ext (h.right_neutral a.val a.mem)
  nsmul := nsmulRec

/-- C3 on the right: adding the same state on the left keeps strict order. -/
theorem add_lt_add_left' (a : Pt h) {b c : Pt h} (hbc : b < c) : a + b < a + c :=
  lt_iff.mpr (h.mono_right a.val a.mem b.val b.mem c.val c.mem (lt_iff.mp hbc))

/-- C3 on the left: adding the same state on the right keeps strict order. -/
theorem add_lt_add_right' {a b : Pt h} (hab : a < b) (c : Pt h) : a + c < b + c :=
  lt_iff.mpr (h.mono_left a.val a.mem b.val b.mem c.val c.mem (lt_iff.mp hab))

theorem add_le_add_left' (a : Pt h) {b c : Pt h} (hbc : b ≤ c) : a + b ≤ a + c := by
  rcases eq_or_lt_of_le hbc with heq | hlt
  · subst heq
    exact le_refl _
  · exact le_of_lt (add_lt_add_left' a hlt)

theorem add_le_add_right' {a b : Pt h} (hab : a ≤ b) (c : Pt h) : a + c ≤ b + c := by
  rcases eq_or_lt_of_le hab with heq | hlt
  · subst heq
    exact le_refl _
  · exact le_of_lt (add_lt_add_right' hlt c)

theorem lt_add_of_pos (b : Pt h) {a : Pt h} (ha : 0 < a) : b < b + a := by
  have key := add_lt_add_left' b ha
  rw [add_zero] at key
  exact key

theorem add_lt_of_neg (b : Pt h) {a : Pt h} (ha : a < 0) : b + a < b := by
  have key := add_lt_add_left' b ha
  rw [add_zero] at key
  exact key

theorem nsmul_nonneg' {a : Pt h} (ha : 0 ≤ a) (n : ℕ) : 0 ≤ n • a := by
  induction n with
  | zero => exact le_of_eq (zero_nsmul a).symm
  | succ k ih =>
    rw [succ_nsmul]
    calc (0 : Pt h) = 0 + 0 := (add_zero 0).symm
      _ ≤ k • a + 0 := add_le_add_right' ih 0
      _ ≤ k • a + a := add_le_add_left' (k • a) ha

theorem nsmul_nonpos' {a : Pt h} (ha : a ≤ 0) (n : ℕ) : n • a ≤ 0 := by
  induction n with
  | zero => exact le_of_eq (zero_nsmul a)
  | succ k ih =>
    rw [succ_nsmul]
    calc k • a + a ≤ k • a + 0 := add_le_add_left' (k • a) ha
      _ ≤ 0 + 0 := add_le_add_right' ih 0
      _ = 0 := add_zero 0

/-- The states between two states are states. -/
theorem Icc_subset (a b : Pt h) : Icc a.val b.val ⊆ I := h.ordConnected.out a.mem b.mem

/-- There is a state above the neutral state. -/
theorem exists_pos : ∃ a : Pt h, 0 < a := by
  obtain ⟨a, ha, hlt⟩ := h.above
  exact ⟨⟨a, ha⟩, lt_iff.mpr hlt⟩

/-- There is a state below the neutral state. -/
theorem exists_neg : ∃ b : Pt h, b < 0 := by
  obtain ⟨b, hb, hlt⟩ := h.below
  exact ⟨⟨b, hb⟩, lt_iff.mpr hlt⟩

/-- Between the neutral state and any state above it there is another state. -/
theorem exists_between_zero {c : Pt h} (hc : 0 < c) : ∃ y : Pt h, 0 < y ∧ y < c := by
  have hc' : e < c.val := lt_iff.mp hc
  have hmem : (e + c.val) / 2 ∈ I :=
    h.ordConnected.out h.mem_e c.mem ⟨by linarith, by linarith⟩
  refine ⟨⟨(e + c.val) / 2, hmem⟩, lt_iff.mpr ?_, lt_iff.mpr ?_⟩
  · show e < (e + c.val) / 2
    linarith
  · show (e + c.val) / 2 < c.val
    linarith

/-- C1 in the second argument, as an intermediate value property: every state between `a + x` and
`a + y` is `a + z` for some `z` between `x` and `y`. -/
theorem exists_add_eq_right (a : Pt h) {x y w : Pt h} (hxy : x ≤ y) (h1 : a + x ≤ w)
    (h2 : w ≤ a + y) : ∃ z : Pt h, x ≤ z ∧ z ≤ y ∧ a + z = w := by
  have hc : ContinuousOn (fun t => op a.val t) (Icc x.val y.val) :=
    (h.cont_right a.val a.mem).mono (Icc_subset x y)
  have hw : w.val ∈ Icc (op a.val x.val) (op a.val y.val) := ⟨le_iff.mp h1, le_iff.mp h2⟩
  obtain ⟨z, hz, hzw⟩ := intermediate_value_Icc (le_iff.mp hxy) hc hw
  exact ⟨⟨z, Icc_subset x y hz⟩, le_iff.mpr hz.1, le_iff.mpr hz.2, Pt.ext hzw⟩

/-- C1 in the first argument, as an intermediate value property. -/
theorem exists_add_eq_left (b : Pt h) {x y w : Pt h} (hxy : x ≤ y) (h1 : x + b ≤ w)
    (h2 : w ≤ y + b) : ∃ z : Pt h, x ≤ z ∧ z ≤ y ∧ z + b = w := by
  have hc : ContinuousOn (fun t => op t b.val) (Icc x.val y.val) :=
    (h.cont_left b.val b.mem).mono (Icc_subset x y)
  have hw : w.val ∈ Icc (op x.val b.val) (op y.val b.val) := ⟨le_iff.mp h1, le_iff.mp h2⟩
  obtain ⟨z, hz, hzw⟩ := intermediate_value_Icc (le_iff.mp hxy) hc hw
  exact ⟨⟨z, Icc_subset x y hz⟩, le_iff.mpr hz.1, le_iff.mpr hz.2, Pt.ext hzw⟩

end Pt

end BoundedObserver
