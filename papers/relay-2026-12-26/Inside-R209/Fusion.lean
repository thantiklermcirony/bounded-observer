import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Data.Set.Finite.Lattice
import Mathlib.Order.Bounds.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Basic.Finite.Prod
import Mathlib.Tactic.Linarith

namespace Fusion209
noncomputable section

variable {L : Type*} {e : L} {F : L → L → L → Prop} {m : L → ℝ}
variable {A : L → ℝ → Prop}

-- F x y z means that the product of x and y contains z. Neutral factors
-- cannot change a label. The argument does not need a choice of basis.
structure Rules (e : L) (F : L → L → L → Prop) (m : L → ℝ) : Prop where
  zero : m e = 0
  positive : ∀ x, x ≠ e → 0 < m x
  lower : ∀ {x y z}, F x y z → m z ≤ m x + m y
  left : ∀ {y z}, F e y z → y = z
  right : ∀ {x z}, F x e z → x = z

def Necessary (e : L) (F : L → L → L → Prop) (m : L → ℝ) (z : L) : Prop :=
  z ≠ e ∧ ∀ x y, x ≠ e → y ≠ e → F x y z → m z < m x + m y

-- A x t grants an elementary leaf of label x at cost t. A tree may contain
-- arbitrary neutral subtrees and may pay extra nonnegative kinetic cost.
inductive Built (F : L → L → L → Prop) (A : L → ℝ → Prop) : L → ℝ → Prop
  | leaf {x t} (ha : A x t) : Built F A x t
  | join {x y z u v} (hx : Built F A x u) (hy : Built F A y v) (hf : F x y z) :
      Built F A z (u + v)
  | increase {x u v} (hx : Built F A x u) (hle : u ≤ v) : Built F A x v

-- The infimum need not be attained by assumption.
def Realizes (F : L → L → L → Prop) (m : L → ℝ) (A : L → ℝ → Prop) : Prop :=
  ∀ x, IsGLB {t | Built F A x t} (m x)

def Minimal (e : L) (F : L → L → L → Prop) (m : L → ℝ) (x : L) (t : ℝ) : Prop :=
  (x = e ∨ Necessary e F m x) ∧ t = m x

theorem mass_nonneg (r : Rules e F m) (x : L) : 0 ≤ m x := by
  by_cases hx : x = e
  · rw [hx, r.zero]
  · exact (r.positive x hx).le

theorem tree_bound (r : Rules e F m) (leaf : ∀ x t, A x t → m x ≤ t)
    {x t} (h : Built F A x t) : m x ≤ t := by
  induction h with
  | leaf ha => exact leaf _ _ ha
  | join _ _ hf ihx ihy => exact (r.lower hf).trans (add_le_add ihx ihy)
  | increase _ hle ih => exact ih.trans hle

-- The first effective contribution to z is either an elementary z or a
-- binary product of two nonneutral labels. This set can be empty.
def Candidates (e : L) (F : L → L → L → Prop) (m : L → ℝ) (A : L → ℝ → Prop)
    (z : L) : Set ℝ :=
  {t | A z t ∨ ∃ x y, x ≠ e ∧ y ≠ e ∧ F x y z ∧ t = m x + m y}

theorem candidate_below (r : Rules e F m) (leaf : ∀ x t, A x t → m x ≤ t)
    {x t} (h : Built F A x t) (hx : x ≠ e) :
    ∃ a ∈ Candidates e F m A x, a ≤ t := by
  induction h with
  | @leaf x u ha => exact ⟨u, Or.inl ha, le_rfl⟩
  | @join x y z u v h₁ h₂ hf ihx ihy =>
    by_cases ex : x = e
    · subst x
      have ey := r.left hf
      subst y
      obtain ⟨a, ha, hle⟩ := ihy hx
      have hu := (mass_nonneg r e).trans (tree_bound r leaf h₁)
      exact ⟨a, ha, hle.trans (le_add_of_nonneg_left hu)⟩
    by_cases ey : y = e
    · subst y
      have exz := r.right hf
      subst x
      obtain ⟨a, ha, hle⟩ := ihx hx
      have hv := (mass_nonneg r e).trans (tree_bound r leaf h₂)
      exact ⟨a, ha, hle.trans (le_add_of_nonneg_right hv)⟩
    exact ⟨m x + m y, Or.inr ⟨x, y, ex, ey, hf, rfl⟩,
      add_le_add (tree_bound r leaf h₁) (tree_bound r leaf h₂)⟩
  | increase _ hle ih =>
    obtain ⟨a, ha, h'⟩ := ih hx
    exact ⟨a, ha, h'.trans hle⟩

-- Each tight split has two strictly lighter children. Positivity is essential.
theorem lighter_children (r : Rules e F m) {z : L} (hz : z ≠ e)
    (hn : ¬ Necessary e F m z) :
    ∃ x y, x ≠ e ∧ y ≠ e ∧ F x y z ∧ m z = m x + m y ∧ m x < m z ∧ m y < m z := by
  by_contra h
  apply hn
  refine ⟨hz, ?_⟩
  intro x y hx hy hf
  rcases (r.lower hf).lt_or_eq with hlt | he
  · exact hlt
  · exact (h ⟨x, y, hx, hy, hf, he, by linarith [r.positive y hy],
      by linarith [r.positive x hx]⟩).elim

-- Reduced trees use only necessary leaves. Every internal vertex is
-- nonneutral, the cost is exactly additive, and both child costs decrease.
inductive Tight (e : L) (F : L → L → L → Prop) (m : L → ℝ) : L → Prop
  | leaf {x} (hn : Necessary e F m x) : Tight e F m x
  | join {x y z} (hx : Tight e F m x) (hy : Tight e F m y)
      (hz : z ≠ e) (hf : F x y z) (he : m z = m x + m y)
      (lx : m x < m z) (ly : m y < m z) : Tight e F m z

theorem tight_cost (needed : ∀ z, Necessary e F m z → A z (m z))
    {z} (tree : Tight e F m z) : Built F A z (m z) := by
  induction tree with
  | leaf hn => exact Built.leaf (needed _ hn)
  | join _ _ _ hf he _ _ hx hy =>
    rw [he]
    exact Built.join hx hy hf

variable [Finite L]

theorem candidates_finite {z : L} (ha : Set.Finite {t | A z t}) :
    (Candidates e F m A z).Finite := by
  have hp := Set.finite_range (fun p : L × L => m p.1 + m p.2)
  apply (ha.union hp).subset
  rintro t (h | ⟨x, y, _, _, _, rfl⟩)
  · exact Or.inl h
  · exact Or.inr ⟨(x, y), rfl⟩

-- Finite elementary costs prevent a strictly positive gap being lost when
-- taking the greatest lower bound over arbitrarily large configurations.
theorem threshold_candidate (r : Rules e F m) (realizes : Realizes F m A)
    {z : L} (hz : z ≠ e) (ha : Set.Finite {t | A z t}) :
    m z ∈ Candidates e F m A z := by
  have leaf : ∀ x t, A x t → m x ≤ t := fun x _ h => (realizes x).1 (Built.leaf h)
  have hne : ∃ t, Built F A z t := by
    by_contra hn
    have hlt : m z + 1 ≤ m z :=
      (realizes z).2 (fun t ht => (hn ⟨t, ht⟩).elim)
    linarith
  obtain ⟨t, ht⟩ := hne
  obtain ⟨a, hA, _⟩ := candidate_below r leaf ht hz
  have fin := candidates_finite (e := e) (F := F) (m := m) ha
  obtain ⟨b, hb, hmin⟩ := Finset.exists_min_image fin.toFinset id
    (fin.toFinset_nonempty.mpr ⟨a, hA⟩)
  have hb' := fin.mem_toFinset.mp hb
  have hlo : m z ≤ b := by
    rcases hb' with h | ⟨x, y, _, _, hf, rfl⟩
    · exact leaf _ _ h
    · exact r.lower hf
  have hhi : b ≤ m z := by
    apply (realizes z).2
    intro u hu
    obtain ⟨v, hv, hle⟩ := candidate_below r leaf hu hz
    exact (hmin v (fin.mem_toFinset.mpr hv)).trans hle
  rwa [le_antisymm hlo hhi]

theorem necessary_leaf (r : Rules e F m) (realizes : Realizes F m A)
    {z : L} (hz : Necessary e F m z) (ha : Set.Finite {t | A z t}) :
    A z (m z) := by
  rcases threshold_candidate r realizes hz.1 ha with h | ⟨x, y, hx, hy, hf, he⟩
  · exact h
  · exact ((hz.2 x y hx hy hf).ne he).elim

-- If any label were unreachable at its assigned cost, choose a cheapest one.
-- A tight split would contradict its minimality. No particle count is assumed.
theorem tight_tree (r : Rules e F m) {z : L} (hz : z ≠ e) : Tight e F m z := by
  by_contra miss
  let bad := {x : L | x ≠ e ∧ ¬ Tight e F m x}
  have fin := bad.toFinite
  obtain ⟨a, ha, hmin⟩ := Finset.exists_min_image fin.toFinset m
    (fin.toFinset_nonempty.mpr ⟨z, hz, miss⟩)
  have fail : a ≠ e ∧ ¬ Tight e F m a := fin.mem_toFinset.mp ha
  have lighter : ∀ x, x ≠ e → m x < m a → Tight e F m x := by
    intro x hne hx
    by_contra h
    exact hx.not_ge (hmin x (fin.mem_toFinset.mpr ⟨hne, h⟩))
  have hn : ¬ Necessary e F m a := fun h => fail.2 (Tight.leaf h)
  obtain ⟨x, y, ex, ey, hf, he, hx, hy⟩ := lighter_children r fail.1 hn
  exact fail.2 (Tight.join (lighter x ex hx) (lighter y ey hy) fail.1 hf he hx hy)

theorem attained (r : Rules e F m) (vac : A e 0)
    (needed : ∀ z, Necessary e F m z → A z (m z)) (z : L) :
    Built F A z (m z) := by
  by_cases hz : z = e
  · rw [hz, r.zero]
    exact Built.leaf vac
  · exact tight_cost needed (tight_tree r hz)

-- This equivalence permits arbitrary neutral soft costs in addition to the
-- vacuum. Finiteness is imposed only on charged elementary costs.
theorem realizes_iff (r : Rules e F m) (vac : A e 0)
    (leaf : ∀ x t, A x t → m x ≤ t)
    (fin : ∀ x, x ≠ e → Set.Finite {t | A x t}) :
    Realizes F m A ↔ ∀ z, Necessary e F m z → A z (m z) := by
  constructor
  · intro h z hz
    exact necessary_leaf r h hz (fin z hz.1)
  · intro needed x
    apply IsLeast.isGLB
    exact ⟨attained r vac needed x, fun _ ht => tree_bound r leaf ht⟩

theorem minimal_realizes (r : Rules e F m) : Realizes F m (Minimal e F m) := by
  intro x
  apply IsLeast.isGLB
  have hv : Minimal e F m e 0 := ⟨Or.inl rfl, r.zero.symm⟩
  have hn : ∀ z, Necessary e F m z → Minimal e F m z (m z) :=
    fun _ hz => ⟨Or.inr hz, rfl⟩
  exact ⟨attained r hv hn x, fun _ ht => tree_bound r (fun _ _ h => h.2.ge) ht⟩

-- A least set by inclusion gives the exact minimum list, before any
-- convention pairing conjugate labels. The vacuum is not counted.
theorem least_charged_list (r : Rules e F m) :
    IsLeast {S : Set L | ∃ B : L → ℝ → Prop, Realizes F m B ∧
      (∀ z, z ≠ e → Set.Finite {t | B z t}) ∧ S = {z | z ≠ e ∧ ∃ t, B z t}}
      {z | Necessary e F m z} := by
  constructor
  · refine ⟨Minimal e F m, minimal_realizes r, ?_, ?_⟩
    · intro z _
      exact (Set.finite_singleton (m z)).subset (fun _ h => h.2)
    · ext z
      constructor
      · intro h
        exact ⟨h.1, m z, Or.inr h, rfl⟩
      · rintro ⟨hn, t, (he | h), _⟩
        · exact (hn he).elim
        · exact h
  · rintro _ ⟨B, hB, fin, rfl⟩ z hz
    exact ⟨hz.1, m z, necessary_leaf r hB hz (fin z hz.1)⟩

end
end Fusion209

#print axioms Fusion209.mass_nonneg
#print axioms Fusion209.tree_bound
#print axioms Fusion209.candidate_below
#print axioms Fusion209.lighter_children
#print axioms Fusion209.tight_cost
#print axioms Fusion209.candidates_finite
#print axioms Fusion209.threshold_candidate
#print axioms Fusion209.necessary_leaf
#print axioms Fusion209.tight_tree
#print axioms Fusion209.attained
#print axioms Fusion209.realizes_iff
#print axioms Fusion209.minimal_realizes
#print axioms Fusion209.least_charged_list
