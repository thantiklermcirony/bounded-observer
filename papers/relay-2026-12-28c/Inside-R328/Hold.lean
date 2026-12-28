import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-!
# R328. A delayed, injective readout requires independent clock images

The launch counts as time zero. There are m blank observations, then one
faithful readout at time m. Thus the number of images counted is n = m + 1.
The detector can have a different codomain from the clock and its record.
-/

namespace Hold328

open Module

variable {F V W : Type*} [Field F] [AddCommGroup V] [Module F V]
  [AddCommGroup W] [Module F W]

variable (S : Submodule F V) (A : V →ₗ[F] V)

/-- The span of the first k clock images, starting with S. -/
def prefixSpace : ℕ → Submodule F V
  | 0 => ⊥
  | k + 1 => prefixSpace k ⊔ S.map (A ^ k)

theorem prefix_le (k : ℕ) (C : Submodule F V)
    (hC : ∀ j < k, S.map (A ^ j) ≤ C) : prefixSpace S A k ≤ C := by
  induction k with
  | zero => exact bot_le
  | succ k ih =>
    rw [prefixSpace]
    exact sup_le (ih (fun j hj => hC j (by omega))) (hC k (by omega))

variable (E : V →ₗ[F] W) {m k : ℕ}

/-- E applied after another m-k ticks. -/
def probe (m k : ℕ) : V →ₗ[F] W := E.comp (A ^ (m - k))

theorem probe_apply (m k j : ℕ) (x : V) :
    probe A E m k ((A ^ j) x) = E ((A ^ (m - k + j)) x) := by
  rw [pow_add]
  rfl

variable (blank : ∀ j < m, S.map (A ^ j) ≤ LinearMap.ker E)
  (read : Set.InjOn (E.comp (A ^ m)) (S : Set V))

include blank in
/-- Waiting m-k steps still leaves every earlier image blank. -/
theorem earlier_blank (hk : k ≤ m) :
    prefixSpace S A k ≤ LinearMap.ker (probe A E m k) := by
  apply prefix_le
  intro j hj y hy
  obtain ⟨x, hx, rfl⟩ := Submodule.mem_map.mp hy
  rw [LinearMap.mem_ker, probe_apply]
  exact blank (m - k + j) (by omega) (Submodule.mem_map_of_mem hx)

include read in
/-- The k-th image still carries all the launch information. -/
theorem image_injective (hk : k ≤ m) :
    Set.InjOn (A ^ k) (S : Set V) := by
  intro x hx y hy hxy
  apply read hx hy
  have h := congrArg (probe A E m k) hxy
  rw [probe_apply, probe_apply, Nat.sub_add_cancel hk] at h
  exact h

include blank read in
/-- The k-th image meets the whole span of earlier images only at zero. -/
theorem triangular (hk : k ≤ m) :
    Disjoint (prefixSpace S A k) (S.map (A ^ k)) := by
  rw [Submodule.disjoint_def]
  intro y hy hy'
  obtain ⟨x, hx, rfl⟩ := Submodule.mem_map.mp hy'
  have h := LinearMap.mem_ker.mp (earlier_blank S A E blank hk hy)
  rw [probe_apply, Nat.sub_add_cancel hk] at h
  have hx0 : x = 0 := read hx (S.zero_mem) (by
    rw [map_zero]
    exact h)
  rw [hx0, map_zero]

theorem image_rank {T : V →ₗ[F] W} (h : Set.InjOn T (S : Set V)) :
    finrank F (S.map T) = finrank F S := by
  rw [← LinearMap.range_domRestrict]
  apply LinearMap.finrank_range_of_inj
  intro x y hxy
  exact Subtype.ext (h x.property y.property hxy)

variable [FiniteDimensional F V]

include blank read in
/-- Exact dimension of every prefix through the first faithful readout. -/
theorem prefix_rank (hk : k ≤ m + 1) :
    finrank F (prefixSpace S A k) = k * finrank F S := by
  induction k with
  | zero => rw [prefixSpace, finrank_bot, zero_mul]
  | succ k ih =>
    have hkm : k ≤ m := by omega
    have hd := triangular S A E blank read hkm
    have h := Submodule.finrank_sup_add_finrank_inf_eq
      (prefixSpace S A k) (S.map (A ^ k))
    rw [hd.eq_bot, finrank_bot, add_zero, ih (by omega),
      image_rank S (image_injective S A E read hkm)] at h
    rw [prefixSpace, Nat.succ_mul]
    exact h

include blank read in
/-- The entire run fits in C only if C can hold one launch space per time. -/
theorem capacity (C : Submodule F V) (hC : ∀ j ≤ m, S.map (A ^ j) ≤ C) :
    (m + 1) * finrank F S ≤ finrank F C := by
  rw [← prefix_rank S A E blank read (le_refl (m + 1))]
  exact Submodule.finrank_mono (prefix_le S A (m + 1) C (fun j hj => hC j (by omega)))

include blank read in
/-- The m blank images fit inside the blank part of C. -/
theorem blank_capacity (C : Submodule F V) (hC : ∀ j < m, S.map (A ^ j) ≤ C) :
    m * finrank F S ≤ finrank F ↥(C ⊓ LinearMap.ker E) := by
  rw [← prefix_rank S A E blank read (Nat.le_succ m)]
  exact Submodule.finrank_mono (le_inf (prefix_le S A m C hC)
    (prefix_le S A m (LinearMap.ker E) blank))

include read in
/-- The detector on C must have rank at least the launch dimension. -/
theorem detector_capacity (C : Submodule F V) (hC : S.map (A ^ m) ≤ C) :
    finrank F S ≤ finrank F (C.map E) := by
  rw [← image_rank S read, Submodule.map_comp]
  exact Submodule.finrank_mono (Submodule.map_mono hC)

include read in
/-- Allow for the whole blank sector, including unused blank directions. -/
theorem reserve_capacity (C : Submodule F V) (hC : S.map (A ^ m) ≤ C) :
    finrank F ↥(C ⊓ LinearMap.ker E) + finrank F S ≤ finrank F C := by
  have hd : Disjoint (C ⊓ LinearMap.ker E) (S.map (A ^ m)) := by
    rw [Submodule.disjoint_def]
    intro y hy hy'
    obtain ⟨x, hx, rfl⟩ := Submodule.mem_map.mp hy'
    have hx0 : x = 0 := read hx S.zero_mem (by
      rw [map_zero]
      exact hy.2)
    rw [hx0, map_zero]
  have h := Submodule.finrank_sup_add_finrank_inf_eq
    (C ⊓ LinearMap.ker E) (S.map (A ^ m))
  rw [hd.eq_bot, finrank_bot, add_zero,
    image_rank S (image_injective S A E read (le_refl m))] at h
  rw [← h]
  exact Submodule.finrank_mono (sup_le inf_le_left hC)

/-! ## Holding the answer for several consecutive observations -/

section Holding

variable (P : V →ₗ[F] V)

omit [FiniteDimensional F V] in
theorem shift_images (a b : ℕ) :
    (S.map (A ^ a)).map (A ^ b) = S.map (A ^ (a + b)) := by
  rw [← Submodule.map_comp, Nat.add_comm a b, pow_add]
  rfl

omit [FiniteDimensional F V] in
theorem shift_prefix (j : ℕ) :
    prefixSpace S A (j + 1) = S ⊔ (prefixSpace S A j).map A := by
  induction j with
  | zero =>
    rw [prefixSpace, prefixSpace, prefixSpace, pow_zero, Submodule.map_bot, sup_bot_eq, bot_sup_eq]
    exact Submodule.map_id S
  | succ j ih =>
    calc
      prefixSpace S A (j + 2) =
          (S ⊔ (prefixSpace S A j).map A) ⊔ S.map (A ^ (j + 1)) := by
        rw [prefixSpace, ih]
      _ = S ⊔ (prefixSpace S A (j + 1)).map A := by
        rw [prefixSpace, Submodule.map_sup, ← Submodule.map_comp,
          pow_succ', sup_assoc]
        rfl

omit [FiniteDimensional F V] in
theorem power_injective (ha : Function.Injective A) (j : ℕ) :
    Function.Injective (A ^ j : V →ₗ[F] V) := by
  induction j with
  | zero =>
    rw [pow_zero]
    exact fun _ _ h => h
  | succ j ih =>
    rw [pow_succ']
    exact ha.comp ih

omit [FiniteDimensional F V] in
/-- A blank and a written record belong to disjoint linear subspaces.
No idempotence or self-adjointness is needed. -/
theorem blank_disjoint_written :
    Disjoint (LinearMap.ker P) (LinearMap.ker (P - LinearMap.id)) := by
  rw [Submodule.disjoint_def]
  intro x h0 h1
  have hx := LinearMap.mem_ker.mp h1
  rw [LinearMap.sub_apply, LinearMap.id_apply, sub_eq_zero] at hx
  exact hx.symm.trans (LinearMap.mem_ker.mp h0)

/-- Y is the last blank image. The span of j successive written images
following it has exactly j times its dimension. -/
theorem held_rank (ha : Function.Injective A) (Y : Submodule F V)
    (hy : Y ≤ LinearMap.ker P) (j : ℕ)
    (held : ∀ i < j, (Y.map A).map (A ^ i) ≤ LinearMap.ker (P - LinearMap.id)) :
    finrank F (prefixSpace (Y.map A) A j) = j * finrank F Y := by
  induction j with
  | zero => rw [prefixSpace, finrank_bot, zero_mul]
  | succ j ih =>
    have hw : ∀ i < j, (Y.map A).map (A ^ i) ≤ LinearMap.ker (P - LinearMap.id) :=
      fun i hi => held i (by omega)
    have hd := (blank_disjoint_written P).mono hy (prefix_le (Y.map A) A j _ hw)
    have heq := Submodule.finrank_sup_add_finrank_inf_eq Y (prefixSpace (Y.map A) A j)
    rw [hd.eq_bot, finrank_bot, add_zero, ih hw] at heq
    rw [shift_prefix, ← Submodule.map_sup, image_rank _ (Set.injOn_of_injective ha),
      heq, Nat.succ_mul, add_comm]

/-- If a fixed injective tick first has m blank observations and then holds
the written record for l observations, all inside C, C pays for both runs. -/
theorem hold_capacity (C : Submodule F V) (ha : Function.Injective A)
    (hm : 0 < m) {l : ℕ} (hl : 0 < l)
    (silent : ∀ j < m, S.map (A ^ j) ≤ LinearMap.ker P)
    (held : ∀ i < l, S.map (A ^ (m + i)) ≤ LinearMap.ker (P - LinearMap.id))
    (hC : ∀ j < m + l, S.map (A ^ j) ≤ C) :
    (m + l) * finrank F S ≤ finrank F C := by
  have hread : Set.InjOn (P.comp (A ^ m)) (S : Set V) := by
    have hf : ∀ x ∈ S, P ((A ^ m) x) = (A ^ m) x := by
      intro x hx
      have hv := LinearMap.mem_ker.mp (held 0 hl (Submodule.mem_map_of_mem hx))
      exact sub_eq_zero.mp hv
    intro x hx y hy hxy
    apply power_injective A ha m
    exact (hf x hx).symm.trans (hxy.trans (hf y hy))
  let Y := S.map (A ^ (m - 1))
  have hy : Y ≤ LinearMap.ker P := silent (m - 1) (by omega)
  have hshift : ∀ i : ℕ, (Y.map A).map (A ^ i) = S.map (A ^ (m + i)) := by
    intro i
    have ht := shift_images S A (m - 1) 1
    rw [pow_one, Nat.sub_add_cancel hm] at ht
    rw [show Y.map A = S.map (A ^ m) from ht, shift_images]
  have hhold : ∀ i < l, (Y.map A).map (A ^ i) ≤ LinearMap.ker (P - LinearMap.id) := by
    intro i hi
    rw [hshift]
    exact held i hi
  let D := prefixSpace (Y.map A) A l
  have hD : D ≤ C := by
    apply prefix_le
    intro i hi
    rw [hshift]
    exact hC (m + i) (by omega)
  have hr : finrank F D = l * finrank F S := by
    have hyDim : finrank F Y = finrank F S :=
      image_rank S (Set.injOn_of_injective (power_injective A ha (m - 1)))
    exact (held_rank A P ha Y hy l hhold).trans (by rw [hyDim])
  have hb := blank_capacity S A P silent hread C (fun j hj => hC j (by omega))
  have hd : Disjoint (C ⊓ LinearMap.ker P) D :=
    (blank_disjoint_written P).mono inf_le_right (prefix_le (Y.map A) A l _ hhold)
  have heq := Submodule.finrank_sup_add_finrank_inf_eq (C ⊓ LinearMap.ker P) D
  rw [hd.eq_bot, finrank_bot, add_zero, hr] at heq
  have htotal := Submodule.finrank_mono (sup_le (inf_le_left (a := C) (b := LinearMap.ker P)) hD)
  rw [heq] at htotal
  rw [Nat.add_mul]
  exact (Nat.add_le_add_right hb _).trans htotal

/-- An exact new record cannot remain written indefinitely on every launch
in a nonzero subspace under finite, injective, autonomous evolution. -/
theorem no_permanent_write (ha : Function.Injective A) (hm : 0 < m)
    (hs : 0 < finrank F S)
    (silent : ∀ j < m, S.map (A ^ j) ≤ LinearMap.ker P) :
    ¬ ∀ i : ℕ, S.map (A ^ (m + i)) ≤ LinearMap.ker (P - LinearMap.id) := by
  intro h
  have hdim := hold_capacity S A P ⊤ ha hm (Nat.succ_pos (finrank F V))
    silent (fun i _ => h i) (fun _ _ => le_top)
  rw [finrank_top] at hdim
  have hle := Nat.le_mul_of_pos_right (m + (finrank F V + 1)) hs
  exact (by omega : ¬ m + (finrank F V + 1) ≤ finrank F V) (hle.trans hdim)

end Holding

#print axioms prefix_le
#print axioms probe_apply
#print axioms earlier_blank
#print axioms image_injective
#print axioms triangular
#print axioms image_rank
#print axioms prefix_rank
#print axioms capacity
#print axioms blank_capacity
#print axioms detector_capacity
#print axioms reserve_capacity
#print axioms shift_images
#print axioms shift_prefix
#print axioms power_injective
#print axioms blank_disjoint_written
#print axioms held_rank
#print axioms hold_capacity
#print axioms no_permanent_write

end Hold328
