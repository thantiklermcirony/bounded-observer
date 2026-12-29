import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Nat.Choose.Basic

/-! R394. Rank coding of a fixed weight shift, with one common label
alphabet across any finite collection of source layers. Ranks start at
zero. The statement assumes a ranking within each layer. -/
namespace Rank394

/-- Output weight, rank within that weight, and memory label. -/
def encode (M : ℕ → ℕ) (l k r : ℕ) : ℕ × ℕ × ℕ :=
  (k - l, r % M (k - l), r / M (k - l))

def decode (M : ℕ → ℕ) (l : ℕ) (z : ℕ × ℕ × ℕ) : ℕ × ℕ :=
  (z.1 + l, z.2.1 + M z.1 * z.2.2)

theorem fits (N M : ℕ → ℕ) (l k r D : ℕ)
    (hr : r < N k) (hm : 0 < M (k - l)) (cap : N k ≤ D * M (k - l)) :
    (encode M l k r).1 = k - l ∧
    (encode M l k r).2.1 < M (k - l) ∧
    (encode M l k r).2.2 < D :=
  ⟨rfl, Nat.mod_lt _ hm, (Nat.div_lt_iff_lt_mul hm).mpr (lt_of_lt_of_le hr cap)⟩

theorem recover (M : ℕ → ℕ) (l k r : ℕ) (hk : l ≤ k) :
    decode M l (encode M l k r) = (k, r) := by
  simp only [encode, decode, Nat.sub_add_cancel hk, Nat.mod_add_div]

/-- A label may be reused on different layers without collisions. -/
theorem noCollision (M : ℕ → ℕ) (l k k' r r' : ℕ)
    (hk : l ≤ k) (hk' : l ≤ k')
    (same : encode M l k r = encode M l k' r') :
    k = k' ∧ r = r' := by
  have eq := congrArg (decode M l) same
  rw [recover M l k r hk, recover M l k' r' hk'] at eq
  exact Prod.mk.inj eq

/-- Every in-range pair is in the image exactly when its decoded rank
is present. This handles the possibly incomplete last label. -/
theorem occupied (N M i j : ℕ) (hi : i < M) :
    (∃ r < N, r % M = i ∧ r / M = j) ↔ i + M * j < N := by
  constructor
  · rintro ⟨r, hr, rfl, rfl⟩
    rwa [Nat.mod_add_div]
  · intro h
    refine ⟨i + M * j, h, ?_, ?_⟩
    · rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hi]
    · rw [Nat.add_mul_div_left _ _ (Nat.zero_lt_of_lt hi), Nat.div_eq_of_lt hi, zero_add]

/-- The bound applies even to a freely chosen injection within a layer. -/
theorem layerCapacity (N M D : ℕ) (hm : 0 < M) :
    (∃ f : Fin N → Fin M × Fin D, Function.Injective f) ↔ N ≤ D * M := by
  constructor
  · rintro ⟨f,hf⟩
    have h := Fintype.card_le_of_injective f hf
    simpa only [Fintype.card_prod, Fintype.card_fin, Nat.mul_comm M D] using h
  · intro cap
    let f : Fin N → Fin M × Fin D := fun r =>
      (⟨r.val % M, Nat.mod_lt _ hm⟩,
       ⟨r.val / M, (Nat.div_lt_iff_lt_mul hm).mpr (lt_of_lt_of_le r.isLt cap)⟩)
    let g : Fin M × Fin D → ℕ := fun z => z.1.val + M * z.2.val
    have back : ∀ r : Fin N, g (f r) = r.val := fun r => Nat.mod_add_div r.val M
    refine ⟨f, ?_⟩
    intro r s eq
    apply Fin.ext
    rw [← back r, ← back s, eq]

/-- Ceiling division with a positive denominator, including an empty source. -/
theorem ceilFits (N M D : ℕ) (hm : 0 < M) :
    (N + M - 1) / M ≤ D ↔ N ≤ D * M := by
  rw [← Nat.lt_succ_iff, Nat.div_lt_iff_lt_mul hm, Nat.succ_mul]
  omega

def required (S : Finset ℕ) (N M : ℕ → ℕ) (l : ℕ) : ℕ :=
  S.sup fun k => (N k + M (k - l) - 1) / M (k - l)

/-- The maximum of the layer ceilings is necessary and sufficient for
arbitrary within-layer encodings. For l ≤ k on S, noCollision proves
simultaneous achievability by the explicit encoder above. -/
theorem optimal (S : Finset ℕ) (N M : ℕ → ℕ) (l D : ℕ)
    (hm : ∀ k ∈ S, 0 < M (k - l)) :
    required S N M l ≤ D ↔
    ∀ k ∈ S, ∃ f : Fin (N k) → Fin (M (k - l)) × Fin D, Function.Injective f := by
  unfold required
  rw [Finset.sup_le_iff]
  constructor
  · intro h k hk
    exact (layerCapacity _ _ _ (hm k hk)).mpr ((ceilFits _ _ _ (hm k hk)).mp (h k hk))
  · intro h k hk
    exact (ceilFits _ _ _ (hm k hk)).mpr ((layerCapacity _ _ _ (hm k hk)).mp (h k hk))

/-- Exact threshold for the explicit code over the whole selected set.
If the cap fails, the first rank beyond the available slots is a witness. -/
theorem exactBudget (S : Finset ℕ) (N M : ℕ → ℕ) (l D : ℕ)
    (valid : ∀ k ∈ S, l ≤ k ∧ 0 < M (k - l)) :
    required S N M l ≤ D ↔
    ∀ k ∈ S, ∀ r < N k,
      let z := encode M l k r
      z.1 = k - l ∧ z.2.1 < M (k - l) ∧ z.2.2 < D ∧ decode M l z = (k,r) := by
  unfold required
  rw [Finset.sup_le_iff]
  constructor
  · intro cost k hk r hr
    obtain ⟨low, hm⟩ := valid k hk
    have cap := (ceilFits (N k) _ D hm).mp (cost k hk)
    obtain ⟨hw,hi,hj⟩ := fits N M l k r D hr hm cap
    exact ⟨hw,hi,hj,recover _ _ _ _ low⟩
  · intro success k hk
    have hm := (valid k hk).2
    apply (ceilFits _ _ _ hm).mpr
    apply Nat.le_of_not_gt
    intro fail
    have bad : D * M (k-l) / M (k-l) < D := (success k hk _ fail).2.2.1
    rw [Nat.mul_div_cancel _ hm] at bad
    exact Nat.lt_irrefl D bad

/-- A single choice of D guarantees all three output bounds for binary
weight layers and allows exact recovery across their union. -/
theorem binary (S : Finset ℕ) (n l D : ℕ)
    (valid : ∀ k ∈ S, l ≤ k ∧ k ≤ n)
    (budget : required S (Nat.choose n) (Nat.choose n) l ≤ D)
    (k r : ℕ) (hk : k ∈ S) (hr : r < n.choose k) :
    let z := encode (Nat.choose n) l k r
    z.1 = k - l ∧ z.2.1 < n.choose (k - l) ∧ z.2.2 < D ∧
    decode (Nat.choose n) l z = (k,r) := by
  have hv : ∀ j ∈ S, l ≤ j ∧ 0 < n.choose (j-l) := by
    intro j hj
    obtain ⟨low,high⟩ := valid j hj
    exact ⟨low, Nat.choose_pos (le_trans (Nat.sub_le j l) high)⟩
  exact (exactBudget S (Nat.choose n) (Nat.choose n) l D hv).mp budget k hk r hr

end Rank394
#print axioms Rank394.fits
#print axioms Rank394.recover
#print axioms Rank394.noCollision
#print axioms Rank394.occupied
#print axioms Rank394.layerCapacity
#print axioms Rank394.ceilFits
#print axioms Rank394.optimal
#print axioms Rank394.exactBudget
#print axioms Rank394.binary
