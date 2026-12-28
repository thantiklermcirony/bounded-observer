import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-!
# R332. An exact cost for each readout, separately.

The end-of-window histories from all launches and earlier histories from
leaves force independent directions inside each specified readout space.
An arbitrary collection of final labels is allowed. In particular this
bounds the largest hidden capacity required when all sectors have equal size.
-/

namespace Sector332

open Module

variable {K V X : Type*} [Field K] [AddCommGroup V] [Module K V]
variable (U P : V →ₗ[K] V) (f : X → X) (v : X → V)

/-- Launch directions with the selected labels. -/
def launches (p : X → Prop) : Submodule K V :=
  Submodule.span K (Set.range (fun i : {x // p x} => v i.val))

/-- The directions ending with labels satisfying p. -/
def stack : ℕ → (X → Prop) → Submodule K V
  | 0, p => launches (K := K) v p
  | n + 1, p => launches (K := K) v (fun x => x ∉ Set.range f ∧ p x) ⊔
    (stack n (fun x => p (f x))).map U

/-- A space containing the tested histories with a chosen final label set
contains their stack. -/
theorem contains (A : Submodule K V) (n : ℕ) (p : X → Prop)
    (h : ∀ t : ℕ, t ≤ n → ∀ x : X, p (f^[t] x) → (U ^ t) (v x) ∈ A) :
    stack U f v n p ≤ A := by
  induction n generalizing p A with
  | zero =>
    rw [stack, launches]
    apply Submodule.span_le.mpr
    rintro x ⟨y, rfl⟩
    change v y.val ∈ A
    simpa only [pow_zero, one_apply_eq_self] using h 0 le_rfl y y.property
  | succ n ih =>
    rw [stack]
    apply sup_le
    · unfold launches
      apply Submodule.span_le.mpr
      rintro x ⟨y, rfl⟩
      change v y.val ∈ A
      simpa only [pow_zero, one_apply_eq_self] using h 0 (Nat.zero_le _) y y.property.2
    · apply Submodule.map_le_iff_le_comap.mpr
      apply ih
      intro t ht x hx
      have hz := h (t+1) (Nat.succ_le_succ ht) x
      rw [Function.iterate_succ_apply', pow_succ'] at hz
      exact hz hx

/-- The leaf filter kills the evolved stack before the horizon. -/
theorem null_image (T : ℕ)
    (off : ∀ t : ℕ, 0 < t → t ≤ T → ∀ x : X, P ((U ^ t) (v x)) = 0)
    (n : ℕ) (hn : n < T) (p : X → Prop) :
    (stack U f v n p).map U ≤ P.ker := by
  apply Submodule.map_le_iff_le_comap.mpr
  apply contains
  intro t ht x _
  have h := off (t+1) (by omega) (by omega) x
  rw [pow_succ'] at h
  exact LinearMap.mem_ker.mpr h

/-- Newly admitted leaf directions are disjoint from the shifted stack. -/
theorem split (T : ℕ) (yes : ∀ x ∉ Set.range f, P (v x) = v x)
    (off : ∀ t : ℕ, 0 < t → t ≤ T → ∀ x : X, P ((U ^ t) (v x)) = 0)
    (n : ℕ) (hn : n < T) (p : X → Prop) :
    Disjoint (launches (K := K) v (fun x => x ∉ Set.range f ∧ p x))
      ((stack U f v n (fun x => p (f x))).map U) := by
  have hit : launches (K := K) v (fun x => x ∉ Set.range f ∧ p x) ≤
      LinearMap.ker (P - LinearMap.id) := by
    unfold launches
    apply Submodule.span_le.mpr
    rintro x ⟨y, rfl⟩
    exact LinearMap.mem_ker.mpr (sub_eq_zero.mpr (yes y y.property.1))
  apply Submodule.disjoint_def.mpr
  intro x hx hx'
  have h₁ : P x = x := sub_eq_zero.mp (LinearMap.mem_ker.mp (hit hx))
  have h₂ : P x = 0 :=
    LinearMap.mem_ker.mp (null_image U P f v T off n hn (fun y => p (f y)) hx')
  exact h₁.symm.trans h₂

/-- Endpoint multiplicity and each earlier multiplicity from leaves. -/
noncomputable def demand (n : ℕ) (p : X → Prop) : ℕ :=
  Nat.card {x // p (f^[n] x)} +
    ∑ t ∈ Finset.range n, Nat.card {x // x ∉ Set.range f ∧ p (f^[t] x)}

theorem demand_step (n : ℕ) (p : X → Prop) :
    demand f (n+1) p = Nat.card {x // x ∉ Set.range f ∧ p x} +
      demand f n (fun x => p (f x)) := by
  unfold demand
  rw [Finset.sum_range_succ']
  simp only [Function.iterate_succ_apply', Function.iterate_zero_apply]
  omega

variable [Finite X]

theorem count (ind : LinearIndependent K v) (p : X → Prop) :
    finrank K (launches (K := K) v p) = Nat.card {x // p x} := by
  let _ := Fintype.ofFinite {x // p x}
  rw [Nat.card_eq_fintype_card]
  exact finrank_span_eq_card (ind.comp _ Subtype.val_injective)

variable [FiniteDimensional K V]

theorem rank (inj : Function.Injective U) (ind : LinearIndependent K v)
    (T : ℕ) (yes : ∀ x ∉ Set.range f, P (v x) = v x)
    (off : ∀ t : ℕ, 0 < t → t ≤ T → ∀ x : X, P ((U ^ t) (v x)) = 0)
    (n : ℕ) (hn : n ≤ T) (p : X → Prop) :
    finrank K (stack U f v n p) = demand f n p := by
  induction n generalizing p with
  | zero =>
    rw [stack, count v ind, demand]
    simp
  | succ n ih =>
    have hs := split U P f v T yes off n hn p
    have hr := Submodule.finrank_sup_add_finrank_inf_eq
      (launches (K := K) v (fun x => x ∉ Set.range f ∧ p x))
      ((stack U f v n (fun x => p (f x))).map U)
    rw [hs.eq_bot, finrank_bot, add_zero, count v ind,
      ← (Submodule.equivMapOfInjective U inj _).finrank_eq, ih (by omega)] at hr
    rw [stack, hr, demand_step]

/-- Take p to be equality to a particular output label. The sector A must
then have capacity at least the stated sum of multiplicities. -/
theorem sector_lower (inj : Function.Injective U) (ind : LinearIndependent K v)
    (T : ℕ) (yes : ∀ x ∉ Set.range f, P (v x) = v x)
    (off : ∀ t : ℕ, 0 < t → t ≤ T → ∀ x : X, P ((U ^ t) (v x)) = 0)
    (A : Submodule K V) (p : X → Prop)
    (test : ∀ t : ℕ, t ≤ T → ∀ x : X, p (f^[t] x) → (U ^ t) (v x) ∈ A) :
    demand f T p ≤ finrank K A := by
  rw [← rank U P f v inj ind T yes off T le_rfl p]
  exact Submodule.finrank_mono (contains U f v A T p test)

#print axioms contains
#print axioms null_image
#print axioms split
#print axioms demand_step
#print axioms count
#print axioms rank
#print axioms sector_lower

end Sector332
