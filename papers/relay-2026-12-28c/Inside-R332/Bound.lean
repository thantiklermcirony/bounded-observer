import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-!
# R332. An irreversible finite record needs new directions in a reversible room.

A leaf of f : X → X has no predecessor. The only readout used for the
lower bound is a linear map that preserves leaf launches and vanishes on
all tested positive ages. The final theorem derives this from the ordinary
visible sector tests. No assumption of unitary or orthogonal motion is needed.
-/

namespace Bound332

open Module

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
variable (S J : Submodule K V) (U P : V →ₗ[K] V)

/-- Depth n retains U^n S and the leaf images at ages strictly below n. -/
def stack : ℕ → Submodule K V
  | 0 => S
  | n + 1 => J ⊔ (stack n).map U

/-- Positive ages remaining in the horizon have no leaf readout. -/
theorem vanishes (hJ : J ≤ S) (T : ℕ)
    (h : ∀ t : ℕ, 0 < t → t ≤ T → ∀ x ∈ S, P ((U ^ t) x) = 0)
    (n t : ℕ) (ht : 0 < t) (hnt : n + t ≤ T) :
    ∀ x ∈ stack S J U n, P ((U ^ t) x) = 0 := by
  induction n generalizing t with
  | zero =>
    rw [stack]
    exact h t ht (by omega)
  | succ n ih =>
    intro x hx
    rw [stack, Submodule.mem_sup] at hx
    obtain ⟨a, ha, b, hb, rfl⟩ := hx
    obtain ⟨y, hy, rfl⟩ := Submodule.mem_map.mp hb
    rw [map_add, map_add, h t ht (by omega) a (hJ ha), zero_add]
    have hz := ih (t+1) (by omega) (by omega) y hy
    rw [pow_succ] at hz
    exact hz

/-- At each new depth the unevolved leaf space is independent of the rest. -/
theorem split (hJ : J ≤ S) (T : ℕ)
    (hid : ∀ x ∈ J, P x = x)
    (h : ∀ t : ℕ, 0 < t → t ≤ T → ∀ x ∈ S, P ((U ^ t) x) = 0)
    (n : ℕ) (hn : n < T) : Disjoint J ((stack S J U n).map U) := by
  refine Submodule.disjoint_def.mpr ?_
  intro x hx hmap
  obtain ⟨y, hy, rfl⟩ := Submodule.mem_map.mp hmap
  have hz := vanishes S J U P hJ T h n 1 (by omega) hn y hy
  rwa [pow_one, hid _ hx] at hz

variable [FiniteDimensional K V]

/-- Exact dimension of the stack, without requiring it to fill the room. -/
theorem stack_rank (inj : Function.Injective U) (hJ : J ≤ S) (T : ℕ)
    (hid : ∀ x ∈ J, P x = x)
    (h : ∀ t : ℕ, 0 < t → t ≤ T → ∀ x ∈ S, P ((U ^ t) x) = 0)
    (n : ℕ) (hn : n ≤ T) :
    finrank K (stack S J U n) = finrank K S + n * finrank K J := by
  induction n with
  | zero => rw [stack, zero_mul, add_zero]
  | succ n ih =>
    have hs := split S J U P hJ T hid h n hn
    have hr := Submodule.finrank_sup_add_finrank_inf_eq J ((stack S J U n).map U)
    rw [hs.eq_bot, finrank_bot, add_zero,
      ← (Submodule.equivMapOfInjective U inj (stack S J U n)).finrank_eq, ih (by omega)] at hr
    rw [stack, hr, Nat.succ_mul]
    omega

/-- The dimension bound only needs a binary readout, with no ability to
distinguish between the different non-leaves. -/
theorem room (inj : Function.Injective U) (hJ : J ≤ S) (T : ℕ)
    (hid : ∀ x ∈ J, P x = x)
    (h : ∀ t : ℕ, 0 < t → t ≤ T → ∀ x ∈ S, P ((U ^ t) x) = 0) :
    finrank K S + T * finrank K J ≤ finrank K V := by
  rw [← stack_rank S J U P inj hJ T hid h T le_rfl]
  exact Submodule.finrank_le _

variable {X : Type*} (f : X → X) (v : X → V)

/-- If a visible input has no predecessor then no positive iterate can equal it. -/
theorem reached (x : X) (t : ℕ) (ht : 0 < t) :
    f^[t] x ∈ Set.range f := by
  cases t with
  | zero => omega
  | succ t =>
    exact ⟨f^[t] x, (Function.iterate_succ_apply' f t x).symm⟩

variable [Fintype X]

/-- A visible sector family. Only one binary linear classifier of the sectors
is needed. The test at time t is on a fresh launch with no intermediate reads. -/
theorem exact_lower (inj : Function.Injective U) (T : ℕ)
    (ind : LinearIndependent K v)
    (visible : X → Submodule K V)
    (yes : ∀ y ∉ Set.range f, ∀ x ∈ visible y, P x = x)
    (no : ∀ y ∈ Set.range f, ∀ x ∈ visible y, P x = 0)
    (test : ∀ t : ℕ, t ≤ T → ∀ x : X, (U ^ t) (v x) ∈ visible (f^[t] x)) :
    Fintype.card X + T * Nat.card ↥(Set.range f)ᶜ ≤ finrank K V := by
  classical
  let w : ↥(Set.range f)ᶜ → V := v ∘ Subtype.val
  let H := Submodule.span K (Set.range v)
  let L := Submodule.span K (Set.range w)
  have li : LinearIndependent K w := ind.comp _ Subtype.val_injective
  have sub : L ≤ H := by
    apply Submodule.span_mono
    rintro x ⟨y, rfl⟩
    exact ⟨y.val, rfl⟩
  have hp : L ≤ LinearMap.ker (P - LinearMap.id) := by
    refine Submodule.span_le.mpr ?_
    rintro x ⟨y, rfl⟩
    have ht := test 0 (Nat.zero_le _) y.val
    simp only [pow_zero, one_apply_eq_self, Function.iterate_zero_apply] at ht
    exact LinearMap.mem_ker.mpr (sub_eq_zero.mpr (yes y.val y.property _ ht))
  have fixed : ∀ x ∈ L, P x = x := fun x hx => sub_eq_zero.mp (LinearMap.mem_ker.mp (hp hx))
  have off : ∀ t : ℕ, 0 < t → t ≤ T → ∀ x ∈ H, P ((U ^ t) x) = 0 := by
    intro t ht hT
    have hk : H ≤ LinearMap.ker (P.comp (U ^ t)) := by
      refine Submodule.span_le.mpr ?_
      rintro x ⟨y, rfl⟩
      exact LinearMap.mem_ker.mpr (no _ (reached f y t ht) _ (test t hT y))
    exact fun x hx => LinearMap.mem_ker.mp (hk hx)
  have bound := room H L U P inj sub T fixed off
  unfold H L at bound
  rw [finrank_span_eq_card ind, finrank_span_eq_card li] at bound
  rw [Nat.card_eq_fintype_card]
  exact bound

/-- Fixed linear outcome filters can recover the lower bound with only the
assumption that every launch vector is nonzero. Launch independence and
the leaf classifier are consequences of the tests, including the one at age zero. -/
theorem exact_labels [DecidableEq X] (inj : Function.Injective U) (T : ℕ)
    (nz : ∀ x, v x ≠ 0) (R : X → V →ₗ[K] V)
    (read : ∀ t : ℕ, t ≤ T → ∀ x i : X,
      R i ((U ^ t) (v x)) = if i = f^[t] x then (U ^ t) (v x) else 0) :
    Fintype.card X + T * Nat.card ↥(Set.range f)ᶜ ≤ finrank K V := by
  classical
  have init : ∀ x i, R i (v x) = if i = x then v x else 0 := by
    simpa only [pow_zero, one_apply_eq_self, Function.iterate_zero_apply] using
      read 0 (Nat.zero_le T)
  have ind : LinearIndependent K v := by
    apply Fintype.linearIndependent_iff.mpr
    intro g hg i
    have hit := congrArg (R i) hg
    rw [map_sum, map_zero, Finset.sum_eq_single i] at hit
    · rw [map_smul, init, ite_eq_left rfl] at hit
      exact (smul_eq_zero.mp hit).resolve_right (nz i)
    · intro j _ hji
      rw [map_smul, init, ite_eq_right (Ne.symm hji), smul_zero]
    · intro h
      exact (h (Finset.mem_univ _)).elim
  let Q : V →ₗ[K] V := ∑ i : ↥(Set.range f)ᶜ, R i.val
  let sector : X → Submodule K V := fun y =>
    if y ∈ Set.range f then Q.ker else (Q - LinearMap.id).ker
  apply exact_lower U Q f v inj T ind sector
  · intro y hy x hx
    simp only [sector, ite_eq_right hy] at hx
    exact sub_eq_zero.mp (LinearMap.mem_ker.mp hx)
  · intro y hy x hx
    simp only [sector, ite_eq_left hy] at hx
    exact LinearMap.mem_ker.mp hx
  · intro t ht x
    by_cases h : f^[t] x ∈ Set.range f
    · simp only [sector, ite_eq_left h]
      apply LinearMap.mem_ker.mpr
      unfold Q
      rw [LinearMap.sum_apply]
      apply Finset.sum_eq_zero
      intro i _
      rw [read t ht]
      apply ite_eq_right
      intro e
      exact i.property (e.symm ▸ h)
    · simp only [sector, ite_eq_right h]
      apply LinearMap.mem_ker.mpr
      apply sub_eq_zero.mpr
      change Q ((U ^ t) (v x)) = (U ^ t) (v x)
      unfold Q
      rw [LinearMap.sum_apply, Finset.sum_eq_single (⟨f^[t] x, h⟩ : ↥(Set.range f)ᶜ)]
      · rw [read t ht, ite_eq_left rfl]
      · intro j _ hj
        rw [read t ht]
        exact ite_eq_right (fun e => hj (Subtype.ext e))
      · intro hm
        exact (hm (Finset.mem_univ _)).elim

#print axioms vanishes
#print axioms split
#print axioms stack_rank
#print axioms room
#print axioms reached
#print axioms exact_lower
#print axioms exact_labels

end Bound332
