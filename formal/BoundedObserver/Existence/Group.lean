import Mathlib
import BoundedObserver.Existence.Basic

/-!
# Existence of the rapidity, part 2: the states are an Archimedean ordered group

From conditions C1 to C4 alone this file proves that:

* repeated addition of a state above the neutral state passes every state (`unbounded_above`),
  and symmetrically below (`unbounded_below`);
* every state has an opposite (`exists_right_neg`), so the states form a group;
* every state above the neutral state can be halved, in the sense `d + d ≤ c` (`exists_half`);
* the law is commutative (`add_comm'`). This is Hölder's argument. Commutativity is not assumed
  anywhere in the conditions.

The only use of continuity is through the two intermediate value lemmas of `Basic.lean`.
-/

open Set

noncomputable section

namespace BoundedObserver

variable {I : Set ℝ} {op : ℝ → ℝ → ℝ} {e : ℝ}

namespace Pt

variable {h : Conditions I op e}

/-- A sequence of states that climbs by the same positive step each time passes every state. -/
theorem unbounded_above {b : Pt h} (hb : 0 < b) (u : ℕ → Pt h) (hu : ∀ n, u (n + 1) = u n + b)
    (x : Pt h) : ∃ n : ℕ, x < u n := by
  by_contra hcon
  have hle : ∀ n : ℕ, u n ≤ x := fun n => not_lt.mp (fun hlt => hcon ⟨n, hlt⟩)
  have hne : (Set.range fun n : ℕ => (u n).val).Nonempty := ⟨(u 0).val, ⟨0, rfl⟩⟩
  have hbdd : BddAbove (Set.range fun n : ℕ => (u n).val) :=
    ⟨x.val, by rintro _ ⟨n, rfl⟩; exact le_iff.mp (hle n)⟩
  have hs0 : (u 0).val ≤ sSup (Set.range fun n : ℕ => (u n).val) := le_csSup hbdd ⟨0, rfl⟩
  have hsx : sSup (Set.range fun n : ℕ => (u n).val) ≤ x.val :=
    csSup_le hne (by rintro _ ⟨n, rfl⟩; exact le_iff.mp (hle n))
  have hsI : sSup (Set.range fun n : ℕ => (u n).val) ∈ I := Icc_subset (u 0) x ⟨hs0, hsx⟩
  obtain ⟨s, hs⟩ : ∃ s : Pt h, s.val = sSup (Set.range fun n : ℕ => (u n).val) :=
    ⟨⟨_, hsI⟩, rfl⟩
  have hus : ∀ n : ℕ, u n ≤ s := by
    intro n
    apply le_iff.mpr
    rw [hs]
    exact le_csSup hbdd ⟨n, rfl⟩
  have h1 : s < s + b := lt_add_of_pos s hb
  have h2 : u 0 + b ≤ s := by
    rw [← hu 0]
    exact hus 1
  obtain ⟨y, -, hys, hyeq⟩ := exists_add_eq_left b (hus 0) h2 (le_of_lt h1)
  have hylt : y < s := by
    rcases eq_or_lt_of_le hys with heq | hlt
    · exfalso
      rw [heq] at hyeq
      rw [hyeq] at h1
      exact lt_irrefl s h1
    · exact hlt
  have hylt' : y.val < sSup (Set.range fun n : ℕ => (u n).val) := by
    rw [← hs]
    exact lt_iff.mp hylt
  obtain ⟨_, ⟨n, rfl⟩, hn⟩ := exists_lt_of_lt_csSup hne hylt'
  have h3 : s < u (n + 1) := by
    rw [hu n, ← hyeq]
    exact add_lt_add_right' (lt_iff.mpr hn) b
  exact absurd (hus (n + 1)) (not_le.mpr h3)

/-- A sequence of states that falls by the same negative step each time passes every state. -/
theorem unbounded_below {b : Pt h} (hb : b < 0) (u : ℕ → Pt h) (hu : ∀ n, u (n + 1) = u n + b)
    (x : Pt h) : ∃ n : ℕ, u n < x := by
  by_contra hcon
  have hle : ∀ n : ℕ, x ≤ u n := fun n => not_lt.mp (fun hlt => hcon ⟨n, hlt⟩)
  have hne : (Set.range fun n : ℕ => (u n).val).Nonempty := ⟨(u 0).val, ⟨0, rfl⟩⟩
  have hbdd : BddBelow (Set.range fun n : ℕ => (u n).val) :=
    ⟨x.val, by rintro _ ⟨n, rfl⟩; exact le_iff.mp (hle n)⟩
  have hs0 : sInf (Set.range fun n : ℕ => (u n).val) ≤ (u 0).val := csInf_le hbdd ⟨0, rfl⟩
  have hsx : x.val ≤ sInf (Set.range fun n : ℕ => (u n).val) :=
    le_csInf hne (by rintro _ ⟨n, rfl⟩; exact le_iff.mp (hle n))
  have hsI : sInf (Set.range fun n : ℕ => (u n).val) ∈ I := Icc_subset x (u 0) ⟨hsx, hs0⟩
  obtain ⟨s, hs⟩ : ∃ s : Pt h, s.val = sInf (Set.range fun n : ℕ => (u n).val) :=
    ⟨⟨_, hsI⟩, rfl⟩
  have hus : ∀ n : ℕ, s ≤ u n := by
    intro n
    apply le_iff.mpr
    rw [hs]
    exact csInf_le hbdd ⟨n, rfl⟩
  have h1 : s + b < s := add_lt_of_neg s hb
  have h2 : s ≤ u 0 + b := by
    rw [← hu 0]
    exact hus 1
  obtain ⟨y, hsy, -, hyeq⟩ := exists_add_eq_left b (hus 0) (le_of_lt h1) h2
  have hylt : s < y := by
    rcases eq_or_lt_of_le hsy with heq | hlt
    · exfalso
      rw [← heq] at hyeq
      rw [hyeq] at h1
      exact lt_irrefl s h1
    · exact hlt
  have hylt' : sInf (Set.range fun n : ℕ => (u n).val) < y.val := by
    rw [← hs]
    exact lt_iff.mp hylt
  obtain ⟨_, ⟨n, rfl⟩, hn⟩ := exists_lt_of_csInf_lt hne hylt'
  have h3 : u (n + 1) < s := by
    rw [hu n, ← hyeq]
    exact add_lt_add_right' (lt_iff.mpr hn) b
  exact absurd (hus (n + 1)) (not_le.mpr h3)

/-- The Archimedean property: the multiples of a state above the neutral state pass every
state. -/
theorem exists_lt_nsmul (a x : Pt h) (ha : 0 < a) : ∃ n : ℕ, x < n • a :=
  unbounded_above ha (fun n => n • a) (fun n => succ_nsmul a n) x

/-- Every state has an opposite on the right. -/
theorem exists_right_neg (a : Pt h) : ∃ b : Pt h, a + b = 0 := by
  rcases lt_trichotomy a 0 with hneg | hzero | hpos
  · obtain ⟨b, hb⟩ := exists_pos (h := h)
    have hstep : ∀ n : ℕ, a + (n + 1) • b = a + n • b + b := by
      intro n
      rw [succ_nsmul, add_assoc]
    obtain ⟨n, hn⟩ := unbounded_above hb (fun n => a + n • b) hstep 0
    have hn' : 0 ≤ a + n • b := le_of_lt hn
    have ha0 : a + 0 ≤ 0 := by
      rw [add_zero]
      exact le_of_lt hneg
    obtain ⟨z, -, -, hz⟩ := exists_add_eq_right a (nsmul_nonneg' (le_of_lt hb) n) ha0 hn'
    exact ⟨z, hz⟩
  · refine ⟨0, ?_⟩
    rw [hzero, add_zero]
  · obtain ⟨b, hb⟩ := exists_neg (h := h)
    have hstep : ∀ n : ℕ, a + (n + 1) • b = a + n • b + b := by
      intro n
      rw [succ_nsmul, add_assoc]
    obtain ⟨n, hn⟩ := unbounded_below hb (fun n => a + n • b) hstep 0
    have hn' : a + n • b ≤ 0 := le_of_lt hn
    have ha0 : 0 ≤ a + 0 := by
      rw [add_zero]
      exact le_of_lt hpos
    obtain ⟨z, -, -, hz⟩ := exists_add_eq_right a (nsmul_nonpos' (le_of_lt hb) n) hn' ha0
    exact ⟨z, hz⟩

instance instNeg : Neg (Pt h) := ⟨fun a => Classical.choose (exists_right_neg a)⟩

theorem add_neg_self' (a : Pt h) : a + -a = 0 := Classical.choose_spec (exists_right_neg a)

theorem neg_add_self' (a : Pt h) : -a + a = 0 := by
  have h1 : a + -a = 0 := add_neg_self' a
  have h2 : -a + - -a = 0 := add_neg_self' (-a)
  have h3 : a = - -a := by
    calc a = a + 0 := (add_zero a).symm
      _ = a + (-a + - -a) := by rw [h2]
      _ = a + -a + - -a := (add_assoc a (-a) (- -a)).symm
      _ = 0 + - -a := by rw [h1]
      _ = - -a := zero_add _
  calc -a + a = -a + - -a := by rw [← h3]
    _ = 0 := h2

instance instAddGroup : AddGroup (Pt h) where
  neg_add_cancel := neg_add_self'
  zsmul := zsmulRec

theorem neg_pos_of_neg {a : Pt h} (ha : a < 0) : 0 < -a := by
  have key := add_lt_add_right' ha (-a)
  rw [add_neg_cancel, zero_add] at key
  exact key

theorem neg_neg_of_pos {a : Pt h} (ha : 0 < a) : -a < 0 := by
  have key := add_lt_add_right' ha (-a)
  rw [zero_add, add_neg_cancel] at key
  exact key

theorem neg_le_neg' {a b : Pt h} (hab : a ≤ b) : -b ≤ -a := by
  by_contra hcon
  have h1 : -a < -b := not_le.mp hcon
  have h2 : a + -a < a + -b := add_lt_add_left' a h1
  rw [add_neg_cancel] at h2
  have h3 : a + -b ≤ b + -b := add_le_add_right' hab (-b)
  rw [add_neg_cancel] at h3
  exact absurd h3 (not_le.mpr h2)

/-- Every state above the neutral state can be halved, in the sense `d + d ≤ c`. -/
theorem exists_half {c : Pt h} (hc : 0 < c) : ∃ d : Pt h, 0 < d ∧ d + d ≤ c := by
  obtain ⟨y, hy0, hyc⟩ := exists_between_zero hc
  have hz : 0 < -y + c := by
    have key := add_lt_add_left' (-y) hyc
    rw [neg_add_cancel] at key
    exact key
  have hyz : y + (-y + c) = c := by
    rw [← add_assoc, add_neg_cancel, zero_add]
  rcases le_total y (-y + c) with hle | hle
  · refine ⟨y, hy0, ?_⟩
    calc y + y ≤ y + (-y + c) := add_le_add_left' y hle
      _ = c := hyz
  · refine ⟨-y + c, hz, ?_⟩
    calc -y + c + (-y + c) ≤ y + (-y + c) := add_le_add_right' hle (-y + c)
      _ = c := hyz

/-- Every state at or above the neutral state sits between two consecutive multiples of any state
above the neutral state. -/
theorem exists_floor {a d : Pt h} (ha : 0 ≤ a) (hd : 0 < d) :
    ∃ n : ℕ, n • d ≤ a ∧ a < (n + 1) • d := by
  have key : ∀ n : ℕ, a < n • d → ∃ m : ℕ, m • d ≤ a ∧ a < (m + 1) • d := by
    intro n
    induction n with
    | zero =>
      intro hlt
      rw [zero_nsmul] at hlt
      exact absurd ha (not_le.mpr hlt)
    | succ k ih =>
      intro hlt
      rcases lt_or_ge a (k • d) with hk | hk
      · exact ih hk
      · exact ⟨k, hk, hlt⟩
  obtain ⟨n, hn⟩ := exists_lt_nsmul d a hd
  exact key n hn

/-- Hölder's argument: two states above the neutral state commute. -/
theorem add_comm_of_pos {a b : Pt h} (ha : 0 < a) (hb : 0 < b) : a + b = b + a := by
  have key : ∀ {a b : Pt h}, 0 < a → 0 < b → ¬ (b + a < a + b) := by
    intro a b ha hb hlt
    have hc : 0 < a + b + -(b + a) := by
      have k := add_lt_add_right' hlt (-(b + a))
      rw [add_neg_cancel] at k
      exact k
    obtain ⟨d, hd, hdd⟩ := exists_half hc
    obtain ⟨n, hn1, hn2⟩ := exists_floor (le_of_lt ha) hd
    obtain ⟨m, hm1, hm2⟩ := exists_floor (le_of_lt hb) hd
    have h1 : a + b < (n + 1) • d + (m + 1) • d :=
      lt_trans (add_lt_add_right' hn2 b) (add_lt_add_left' ((n + 1) • d) hm2)
    have h2 : m • d + n • d ≤ b + a :=
      le_trans (add_le_add_right' hm1 (n • d)) (add_le_add_left' b hn1)
    have e1 : d + d = ((1 + 1 : ℕ)) • d := by
      rw [add_nsmul, one_nsmul]
    have e2 : (n + 1) • d + (m + 1) • d = d + d + (m • d + n • d) := by
      rw [e1, ← add_nsmul, ← add_nsmul, ← add_nsmul]
      congr 1
      omega
    rw [e2] at h1
    have h3 : a + b + -(b + a) < d + d + (m • d + n • d) + -(b + a) :=
      add_lt_add_right' h1 (-(b + a))
    have h4 : d + d + (m • d + n • d) + -(b + a) ≤
        d + d + (m • d + n • d) + -(m • d + n • d) :=
      add_le_add_left' (d + d + (m • d + n • d)) (neg_le_neg' h2)
    rw [add_neg_cancel_right] at h4
    exact lt_irrefl _ (lt_of_lt_of_le h3 (le_trans h4 hdd))
  rcases lt_trichotomy (a + b) (b + a) with hlt | heq | hgt
  · exact absurd hlt (key hb ha)
  · exact heq
  · exact absurd hgt (key ha hb)

/-- The law is commutative. This is a consequence of C1 to C4, not one of them. -/
theorem add_comm' (a b : Pt h) : a + b = b + a := by
  rcases lt_trichotomy a 0 with ha | ha | ha
  · rcases lt_trichotomy b 0 with hb | hb | hb
    · have k : AddCommute (-a) (-b) := add_comm_of_pos (neg_pos_of_neg ha) (neg_pos_of_neg hb)
      exact (AddCommute.neg_left_iff.mp (AddCommute.neg_right_iff.mp k)).eq
    · rw [hb, add_zero, zero_add]
    · have k : AddCommute (-a) b := add_comm_of_pos (neg_pos_of_neg ha) hb
      exact (AddCommute.neg_left_iff.mp k).eq
  · rw [ha, add_zero, zero_add]
  · rcases lt_trichotomy b 0 with hb | hb | hb
    · have k : AddCommute a (-b) := add_comm_of_pos ha (neg_pos_of_neg hb)
      exact (AddCommute.neg_right_iff.mp k).eq
    · rw [hb, add_zero, zero_add]
    · exact add_comm_of_pos ha hb

instance instAddCommGroup : AddCommGroup (Pt h) where
  __ := instAddGroup
  add_comm := add_comm'

instance instIsOrderedAddMonoid : IsOrderedAddMonoid (Pt h) where
  add_le_add_left _ _ hab c := add_le_add_right' hab c

instance instArchimedean : Archimedean (Pt h) :=
  ⟨fun x {y} hy => (exists_lt_nsmul y x hy).imp fun _ hn => le_of_lt hn⟩

end Pt

end BoundedObserver
