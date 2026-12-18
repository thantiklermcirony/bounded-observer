import Std

/-!
# What can finite follow-up establish?

Each time brings a pair of binary outcomes for two options. We grant the
reader both outcomes, even if only one could actually be observed.
The property below concerns a persistent difference on this endpoint.
It says nothing by itself about a disease process.
-/

namespace IDAFollowUp

abbrev Trace := Nat → Bool × Bool

/-- All paired outcomes agree up to and including the last observed time. -/
def Agree (n : Nat) (x y : Trace) : Prop := ∀ t, t ≤ n → x t = y t

/-- From some time onward the first option always succeeds and the second fails. -/
def Lasting (x : Trace) : Prop := ∃ k, ∀ t, k ≤ t → x t = (true, false)

/-- Every finite record admits two continuations with opposite long-run outcomes. -/
theorem opposite_continuations (n : Nat) (x : Trace) :
    ∃ y z : Trace, Agree n x y ∧ Agree n x z ∧ Lasting y ∧ ¬Lasting z := by
  let y : Trace := fun t => if t ≤ n then x t else (true, false)
  let z : Trace := fun t => if t ≤ n then x t else (false, true)
  refine ⟨y, z, ?_, ?_, ?_, ?_⟩
  · intro t ht
    simp [y, ht]
  · intro t ht
    simp [z, ht]
  · refine ⟨n + 1, ?_⟩
    intro t ht
    simp [y, show ¬ t ≤ n by omega]
  · rintro ⟨k, hk⟩
    have h := hk (k + n + 1) (by omega)
    simp [z, show ¬ k + n + 1 ≤ n by omega] at h

/-- Every binary verdict based on the prefix fails on some extension of that prefix. -/
theorem finite_follow_up_cannot_decide (n : Nat) (x : Trace) (judge : Trace → Bool)
    (onlySeen : ∀ y z, Agree n y z → judge y = judge z) :
    ∃ w, Agree n x w ∧ ¬(judge w = true ↔ Lasting w) := by
  obtain ⟨y, z, hy, hz, lasting, temporary⟩ := opposite_continuations n x
  cases h : judge x with
  | true =>
    exact ⟨z, hz, fun verdict => temporary (verdict.mp ((onlySeen x z hz).symm.trans h))⟩
  | false =>
    refine ⟨y, hy, fun verdict => ?_⟩
    have bad := h.symm.trans ((onlySeen x y hy).trans (verdict.mpr lasting))
    contradiction

/-- If the whole joint state follows a fixed deterministic update and readout,
a run of favourable pairs as long as a known state bound suffices forever. -/
theorem finite_state_persistence {α : Type} (states : List α)
    (state : Nat → α) (step : α → α) (readout : α → Bool × Bool)
    (covered : ∀ t, state t ∈ states)
    (fixed : ∀ t, state (t + 1) = step (state t))
    (seen : ∀ t, t < states.length → readout (state t) = (true, false)) :
    ∀ t, readout (state t) = (true, false) := by
  -- Among the first K + 1 states two must coincide.
  have repeated : ∃ i j, i < j ∧ j ≤ states.length ∧ state i = state j := by
    apply Classical.byContradiction
    intro no
    have unique : ((List.range (states.length + 1)).map state).Nodup := by
      apply List.nodup_iff_pairwise_ne.mpr
      apply List.pairwise_map.mpr
      apply List.Pairwise.imp_of_mem _ List.pairwise_lt_range
      intro i j _ hj hij same
      exact no ⟨i, j, hij, Nat.le_of_lt_succ (List.mem_range.mp hj), same⟩
    have bound := unique.length_le_of_subset (l₂ := states) (by
      intro a ha
      obtain ⟨t, _, rfl⟩ := List.mem_map.mp ha
      exact covered t)
    simp at bound
    omega
  obtain ⟨i, j, hij, hj, equal⟩ := repeated
  -- Equal states have the same future at every lag.
  have repeats (k : Nat) : state (i + k) = state (j + k) := by
    induction k with
    | zero => exact equal
    | succ k ih =>
      rw [Nat.add_succ, Nat.add_succ, fixed, fixed, ih]
  intro t
  induction t using Nat.strongRecOn with
  | ind t earlier =>
    by_cases early : t < states.length
    · exact seen t early
    · have back := repeats (t - j)
      rw [show j + (t - j) = t by omega] at back
      rw [← back]
      exact earlier _ (by omega)

#print axioms opposite_continuations
#print axioms finite_follow_up_cannot_decide
#print axioms finite_state_persistence

end IDAFollowUp

namespace IDAFollowUp

/-- Starting from a known mass f, lose at most b and retain between zero
and m of the initially unresolved mass. Units are common to both groups. -/
def Feasible (f m b y : Rat) : Prop :=
  ∃ h z : Rat, 0 ≤ h ∧ h ≤ b ∧ b ≤ f ∧ 0 ≤ z ∧ z ≤ m ∧ y = f - h + z

/-- Bounds on a difference under separate loss budgets. Both endpoints are
attained when the two groups can vary independently. -/
theorem sharp_difference_bounds {fA mA bA fB mB bB : Rat}
    (ha : 0 ≤ bA ∧ bA ≤ fA ∧ 0 ≤ mA) (hb : 0 ≤ bB ∧ bB ≤ fB ∧ 0 ≤ mB) :
    let L := (fA - bA) - (fB + mB)
    let H := (fA + mA) - (fB - bB)
    (∀ a b, Feasible fA mA bA a → Feasible fB mB bB b → L ≤ a - b ∧ a - b ≤ H) ∧
    (∃ a b, Feasible fA mA bA a ∧ Feasible fB mB bB b ∧ a - b = L) ∧
    (∃ a b, Feasible fA mA bA a ∧ Feasible fB mB bB b ∧ a - b = H) := by
  have ends {f m b : Rat} (ok : 0 ≤ b ∧ b ≤ f ∧ 0 ≤ m) :
      Feasible f m b (f - b) ∧ Feasible f m b (f + m) :=
    ⟨⟨b, 0, by grind⟩, ⟨0, m, by grind⟩⟩
  obtain ⟨aLo, aHi⟩ := ends ha
  obtain ⟨bLo, bHi⟩ := ends hb
  refine ⟨?_, ⟨_, _, aLo, bHi, rfl⟩, ⟨_, _, aHi, bLo, rfl⟩⟩
  intro a b fa fb
  unfold Feasible at fa fb
  grind

#print axioms sharp_difference_bounds

end IDAFollowUp
