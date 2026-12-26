import Mathlib.Algebra.Group.Subgroup.Map
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Algebra.Order.Archimedean.Basic
import Mathlib.Topology.Compactness.Compact

namespace Filter209
noncomputable section

variable {G : Type*} [Group G] {K : ℝ → Subgroup G} {c : ℝ}

def Descending (K : ℝ → Subgroup G) : Prop :=
  ∀ ⦃s t : ℝ⦄, 0 < s → s ≤ t → K t ≤ K s

-- Membership form of equality of the subgroup image, checked below.
def Transports (K : ℝ → Subgroup G) (α : G ≃* G) (c : ℝ) : Prop :=
  ∀ s : ℝ, 0 < s → ∀ x : G, x ∈ K s ↔ α x ∈ K (c*s)

def Stable (K : ℝ → Subgroup G) : Prop :=
  ∃ b : ℝ, 0 < b ∧ ∀ t : ℝ, b ≤ t → K t = K b

def Separates (K : ℝ → Subgroup G) : Prop :=
  ∀ x : G, (∀ s : ℝ, 0 < s → x ∈ K s) → x = 1

def FiniteWitness (K : ℝ → Subgroup G) : Prop :=
  ∃ S : Finset ℝ, (∀ s ∈ S, 0 < s) ∧ ∀ x : G, (∀ s ∈ S, x ∈ K s) → x = 1

variable {α : G ≃* G}

theorem transport_iff_map :
    Transports K α c ↔ ∀ s, 0 < s → (K s).map α.toMonoidHom = K (c*s) := by
  constructor
  · intro h s hs
    apply SetLike.ext
    intro y
    rw [Subgroup.mem_map]
    constructor
    · rintro ⟨x, hx, rfl⟩
      exact (h s hs x).mp hx
    · intro hy
      obtain ⟨x, rfl⟩ := α.surjective y
      exact ⟨x, (h s hs x).mpr hy, rfl⟩
  · intro h s hs x
    rw [← h s hs, Subgroup.mem_map]
    constructor
    · exact fun hx => ⟨x, hx, rfl⟩
    · rintro ⟨y, hy, e⟩
      have : y = x := α.injective e
      exact this ▸ hy

theorem transport_inverse (hc : 0 < c) (h : Transports K α c) :
    Transports K α.symm c⁻¹ := by
  intro s hs x
  have hi := h (c⁻¹*s) (mul_pos (inv_pos.mpr hc) hs) (α.symm x)
  rw [mul_inv_cancel_left₀ hc.ne', α.apply_symm_apply] at hi
  exact hi.symm

theorem pullback_equality (hc : 0 < c) (h : Transports K α c)
    {s t : ℝ} (hs : 0 < s) (ht : 0 < t) (n : ℕ)
    (he : K (c^n*s) = K (c^n*t)) : K s = K t := by
  induction n with
  | zero => simpa using he
  | succ n ih =>
    rw [pow_succ', mul_assoc, mul_assoc] at he
    apply ih
    apply SetLike.ext
    intro x
    rw [h _ (mul_pos (pow_pos hc n) hs) x, h _ (mul_pos (pow_pos hc n) ht) x, he]

-- If c > 1, every pair of positive thresholds eventually enters the same tail.
theorem expanding_constant (hc : 1 < c) (h : Transports K α c) (tail : Stable K)
    {s t : ℝ} (hs : 0 < s) (ht : 0 < t) : K s = K t := by
  obtain ⟨b, _, hb⟩ := tail
  obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt (b / min s t) hc
  have hc0 := zero_lt_one.trans hc
  have hmin := ((div_lt_iff₀ (lt_min hs ht)).mp hn).le
  have hs' := hmin.trans (mul_le_mul_of_nonneg_left (min_le_left s t) (pow_pos hc0 n).le)
  have ht' := hmin.trans (mul_le_mul_of_nonneg_left (min_le_right s t) (pow_pos hc0 n).le)
  exact pullback_equality hc0 h hs ht n ((hb _ hs').trans (hb _ ht').symm)

theorem rigidity_of_stable (hc : 0 < c) (h : Transports K α c) (tail : Stable K)
    {s t : ℝ} (hs : 0 < s) (ht : 0 < t) (change : K s ≠ K t) : c = 1 := by
  rcases lt_trichotomy c 1 with hlo | he | hhi
  · exact (change (expanding_constant ((one_lt_inv₀ hc).mpr hlo)
      (transport_inverse hc h) tail hs ht)).elim
  · exact he
  · exact (change (expanding_constant hhi h tail hs ht)).elim

-- Stabilization on a single cofinal geometric sequence is sufficient.
theorem stable_of_geometric (hd : Descending K)
    {a r : ℝ} (ha : 0 < a) (hr : 1 < r) (N : ℕ)
    (chain : ∀ n : ℕ, N ≤ n → K (r^n*a) = K (r^N*a)) : Stable K := by
  have hr0 := zero_lt_one.trans hr
  have hb := mul_pos (pow_pos hr0 N) ha
  refine ⟨r^N*a, hb, ?_⟩
  intro t ht
  obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt (t/a) hr
  have hn' := ((div_lt_iff₀ ha).mp hn).le
  have htop : t ≤ r^(max n N)*a :=
    hn'.trans (mul_le_mul_of_nonneg_right (pow_le_pow_right₀ hr.le (le_max_left n N)) ha.le)
  apply le_antisymm (hd hb ht)
  have hsub := hd (hb.trans_le ht) htop
  rwa [chain (max n N) (le_max_right n N)] at hsub

def TrivialTail (K : ℝ → Subgroup G) : Prop :=
  ∃ b : ℝ, 0 < b ∧ ∀ t : ℝ, b ≤ t → K t = ⊥

theorem tail_of_separation (hd : Descending K) (tail : Stable K)
    (sep : Separates K) : TrivialTail K := by
  obtain ⟨b, hb, h⟩ := tail
  refine ⟨b, hb, ?_⟩
  intro t ht
  rw [h _ ht, Subgroup.eq_bot_iff_forall]
  intro x hx
  apply sep x
  intro s hs
  have hmem : x ∈ K (max b s) := by rwa [h _ (le_max_left b s)]
  exact hd hs (le_max_right b s) hmem

theorem tail_of_finite_witness (hd : Descending K) (hf : FiniteWitness K) :
    TrivialTail K := by
  obtain ⟨S, hp, sep⟩ := hf
  obtain ⟨B, hB⟩ := S.exists_le
  refine ⟨max 1 B, zero_lt_one.trans_le (le_max_left _ _), ?_⟩
  intro t ht
  apply (K t).eq_bot_iff_forall.mpr
  intro x hx
  apply sep x
  intro s hs
  exact hd (hp s hs) ((hB s hs).trans ((le_max_right 1 B).trans ht)) hx

theorem rigidity_of_trivial_tail (hc : 0 < c) (h : Transports K α c) (tail : TrivialTail K)
    {s : ℝ} (hs : 0 < s) (hn : K s ≠ ⊥) : c = 1 := by
  obtain ⟨b, hb, he⟩ := tail
  have stable : Stable K := ⟨b, hb, fun t ht => (he t ht).trans (he b le_rfl).symm⟩
  apply rigidity_of_stable hc h stable hs hb
  rwa [he b le_rfl]

variable [TopologicalSpace G]

-- This is a hypothesis only on closed subgroups, not on all abstract subgroups.
def ClosedDCC (G : Type*) [Group G] [TopologicalSpace G] : Prop :=
  WellFounded (fun A B : {S : Subgroup G // IsClosed (S : Set G)} => A.val < B.val)

theorem stable_of_closed_dcc (hd : Descending K)
    (cl : ∀ s, 0 < s → IsClosed (K s : Set G)) (dcc : ClosedDCC G) : Stable K := by
  let R : Set {S : Subgroup G // IsClosed (S : Set G)} :=
    {A | ∃ s : ℝ, 0 < s ∧ A.val = K s}
  have hR : R.Nonempty := ⟨⟨K 1, cl 1 zero_lt_one⟩, 1, zero_lt_one, rfl⟩
  obtain ⟨A, ⟨b, hb, he⟩, hmin⟩ := WellFounded.has_min dcc R hR
  refine ⟨b, hb, ?_⟩
  intro t ht
  have hlt : ¬ K t < A.val :=
    hmin ⟨K t, cl t (hb.trans_le ht)⟩ ⟨t, hb.trans_le ht, rfl⟩
  rw [he] at hlt
  exact (hd hb ht).eq_of_not_lt hlt

theorem rigidity_of_closed_dcc (hd : Descending K)
    (cl : ∀ s, 0 < s → IsClosed (K s : Set G)) (dcc : ClosedDCC G)
    (hc : 0 < c) (h : Transports K α c)
    {s t : ℝ} (hs : 0 < s) (ht : 0 < t) (change : K s ≠ K t) : c = 1 :=
  rigidity_of_stable hc h (stable_of_closed_dcc hd cl dcc) hs ht change

-- A compact group with an identity neighborhood containing no nontrivial
-- subgroup needs only finitely many thresholds to witness separation.
theorem finite_witness_of_compact [CompactSpace G] (hd : Descending K)
    (cl : ∀ s, 0 < s → IsClosed (K s : Set G)) (sep : Separates K)
    {U : Set G} (op : IsOpen U) (one : (1 : G) ∈ U)
    (small : ∀ S : Subgroup G, (S : Set G) ⊆ U → S = ⊥) : FiniteWitness K := by
  classical
  have cover : Uᶜ ⊆ ⋃ s ∈ Set.Ioi (0 : ℝ), (K s : Set G)ᶜ := by
    intro x hx
    by_contra hmiss
    have h1 : x = 1 := by
      apply sep x
      intro s hs
      by_contra hxs
      exact hmiss (Set.mem_iUnion.mpr ⟨s, Set.mem_iUnion.mpr ⟨hs, hxs⟩⟩)
    exact hx (h1.symm ▸ one)
  obtain ⟨S, hp, hf, hcover⟩ :=
    op.isClosed_compl.isCompact.elim_finite_subcover_image
      (c := fun s => (K s : Set G)ᶜ) (fun s hs => (cl s hs).isOpen_compl) cover
  obtain ⟨B, hB⟩ := hf.bddAbove
  let b := max 1 B
  have hb : 0 < b := zero_lt_one.trans_le (le_max_left _ _)
  have sub : (K b : Set G) ⊆ U := by
    intro x hx
    by_contra hxu
    obtain ⟨s, hs⟩ := Set.mem_iUnion.mp (hcover hxu)
    obtain ⟨hS, hxs⟩ := Set.mem_iUnion.mp hs
    exact hxs (hd (hp hS) ((hB hS).trans (le_max_right 1 B)) hx)
  have hbot := small (K b) sub
  refine ⟨{b}, ?_, ?_⟩
  · simpa using hb
  · intro x hx
    exact ((K b).eq_bot_iff_forall.mp hbot) x (hx b (Finset.mem_singleton_self b))

theorem rigidity_of_compact [CompactSpace G] (hd : Descending K)
    (cl : ∀ s, 0 < s → IsClosed (K s : Set G)) (sep : Separates K)
    {U : Set G} (op : IsOpen U) (one : (1 : G) ∈ U)
    (small : ∀ S : Subgroup G, (S : Set G) ⊆ U → S = ⊥)
    (hc : 0 < c) (h : Transports K α c) {s : ℝ} (hs : 0 < s) (hn : K s ≠ ⊥) : c = 1 :=
  rigidity_of_trivial_tail hc h
    (tail_of_finite_witness hd (finite_witness_of_compact hd cl sep op one small)) hs hn

end
end Filter209

#print axioms Filter209.transport_iff_map
#print axioms Filter209.transport_inverse
#print axioms Filter209.pullback_equality
#print axioms Filter209.expanding_constant
#print axioms Filter209.rigidity_of_stable
#print axioms Filter209.stable_of_geometric
#print axioms Filter209.tail_of_separation
#print axioms Filter209.tail_of_finite_witness
#print axioms Filter209.rigidity_of_trivial_tail
#print axioms Filter209.stable_of_closed_dcc
#print axioms Filter209.rigidity_of_closed_dcc
#print axioms Filter209.finite_witness_of_compact
#print axioms Filter209.rigidity_of_compact
