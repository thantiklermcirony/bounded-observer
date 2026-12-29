import Diamonds
import Records

namespace Shape387
open Relation Function
variable {ι : Type*} [Finite ι]

/-- The records and all one-cell moves follow from the two local square rules.
    Include a null move at each vertex to handle equal paths. -/
theorem classify (F : Set (Set ι)) (r : Set ι → Set ι → Prop)
    (inh : F.Nonempty)
    (varies : ∀ i, (∃ x ∈ F, i ∉ x) ∧ (∃ x ∈ F, i ∈ x))
    (closed : ∀ {x y}, r x y → x ∈ F ∧ y ∈ F)
    (inc : ∀ {x y}, r x y → x ⊆ y)
    (single : ∀ {x y}, r x y → ∀ i ∈ y, i ∉ x → ∀ j ∈ y, j ∉ x → i = j)
    (up : ∀ {x y z}, r x y → r x z → r y (y ∪ z))
    (dn : ∀ {x y z}, r y x → r z x → r (y ∩ z) y)
    (conn : ∀ x ∈ F, ∀ y ∈ F, ReflTransGen (fun u v => r u v ∨ r v u) x y) :
    ∅ ∈ F ∧ Set.univ ∈ F ∧
    (∀ s, s ∈ F ↔ ∀ b ∈ s, ∀ a, (∀ u ∈ F, b ∈ u → a ∈ u) → a ∈ s) ∧
    (∀ x ∈ F, ∀ i, i ∉ x → insert i x ∈ F → r x (insert i x)) ∧
    (∀ i j, (∀ x ∈ F, i ∈ x ↔ j ∈ x) → i = j) := by
  obtain ⟨t,ht,mt⟩ := F.toFinite.exists_maximal inh
  obtain ⟨b,hb,mb⟩ := F.toFinite.exists_minimal inh
  have rt : ∀ x, r t x → x = t :=
    fun _ h => le_antisymm (mt (closed h).2 (inc h)) (inc h)
  have rb : ∀ x, r x b → x = b :=
    fun _ h => le_antisymm (inc h) (mb (closed h).1 (inc h))
  have tot (x) (hx : x ∈ F) : ReflTransGen r x t :=
    Diamonds387.to_top inc up rt (conn _ ht x hx)
  have bot (x) (hx : x ∈ F) : ReflTransGen r b x := by
    apply reflTransGen_swap.mp
    apply Diamonds387.to_top (α := OrderDual (Set ι)) (r := swap r)
      (fun h => inc h) (fun e g => dn e g) rb
    have p := conn b hb x hx
    induction p with
    | refl => exact .refl
    | tail _ e ih => exact .tail (ih (Or.elim e (fun h => (closed h).1) (fun h => (closed h).2))) (Or.symm e)
  have le : ∀ {x y}, ReflTransGen r x y → x ⊆ y := by
    intro x y h
    induction h with
    | refl => exact Set.Subset.refl _
    | tail _ e ih => exact ih.trans (inc e)
  have eb : b = ∅ := by
    apply Set.eq_empty_of_forall_notMem
    intro i hi
    obtain ⟨x,hx,hn⟩ := (varies i).1
    exact hn (le (bot x hx) hi)
  have et : t = Set.univ := by
    apply Set.eq_univ_of_forall
    intro i
    obtain ⟨x,hx,hi⟩ := (varies i).2
    exact le (tot x hx) hi
  have he : ∅ ∈ F := eb ▸ hb
  have hf : Set.univ ∈ F := et ▸ ht
  have merge {x y} (hx : x ∈ F) (hy : y ∈ F) : ReflTransGen r x (y ∪ x) :=
    Diamonds387.grid inc up (bot y hy) (bot x hx)
  have un : ∀ x ∈ F, ∀ y ∈ F, x ∪ y ∈ F := by
    intro x hx y hy
    rcases (merge hy hx).cases_tail with e|⟨_,_,h⟩
    · rwa [e]
    · exact (closed h).2
  have inter : ∀ x ∈ F, ∀ y ∈ F, x ∩ y ∈ F := by
    intro x hx y hy
    have p : ReflTransGen (swap r) y (x ∩ y) :=
      Diamonds387.grid (α := OrderDual (Set ι)) (r := swap r)
        (fun h => inc h) (fun e g => dn e g)
        (reflTransGen_swap.mpr (tot x hx)) (reflTransGen_swap.mpr (tot y hy))
    rcases p.cases_tail with e|⟨_,_,h⟩
    · rwa [e]
    · exact (closed h).1
  refine ⟨he,hf,Records387.recover_family F he hf un inter,?_,?_⟩
  · intro x hx i hi h
    have p := merge hx h
    rw [Set.union_eq_self_of_subset_right (Set.subset_insert i x)] at p
    refine Diamonds387.no_gap p inc ?_ ?_
    · intro z l u
      by_cases hz : i ∈ z
      · exact Or.inr (le_antisymm u (Set.insert_subset hz l))
      · left
        refine le_antisymm ?_ l
        intro w hw
        rcases u hw with hwi|hwx
        · exact (hz (hwi ▸ hw)).elim
        · exact hwx
    · intro e
      exact hi (by rw [e]; exact Set.mem_insert _ _)
  · intro i j same
    have go {y} (p : ReflTransGen r b y) (hi : i ∈ y) : i = j := by
      induction p with
      | refl => rw [eb] at hi; contradiction
      | @tail a c _ e ih =>
        by_cases h : i ∈ a
        · exact ih h
        · exact single e i hi h j ((same c (closed e).2).mp hi)
            (fun hj => h ((same a (closed e).1).mpr hj))
    exact go (bot _ hf) (Set.mem_univ _)

end Shape387
#print axioms Shape387.classify
