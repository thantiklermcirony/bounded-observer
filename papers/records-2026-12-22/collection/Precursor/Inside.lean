import Mathlib.Logic.Equiv.Defs
import Mathlib.Logic.Relation

/-!
An attainable external state and an internal record may correspond in
either direction to more than one partner. A decoder only has to operate
on records that can occur. An intervention is chosen using this record
alone. Availability and replies may depend on both sides of the pair.
-/

namespace Inside

variable {X M V N : Type*} (R : X → M → Prop)

def reverse (m : M) (x : X) : Prop := R x m

abbrev Record := {m : M // ∃ x, R x m}

def Exact (f : X → V) (d : Record R → V) : Prop :=
  ∀ (x : X) (m : Record R), R x m.val → d m = f x

def Reads (f : X → V) : Prop := ∃ d, Exact R f d

/-- One attainable record cannot support incompatible exact answers. -/
theorem decoder_iff (f : X → V) : Reads R f ↔
    ∀ x y m, R x m → R y m → f x = f y := by
  constructor
  · rintro ⟨d, hd⟩ x y m hx hy
    let a : Record R := ⟨m, x, hx⟩
    exact (hd x a hx).symm.trans (hd y a hy)
  · intro h
    refine ⟨fun m => f (Classical.choose m.property), fun x m hx => ?_⟩
    exact h _ _ _ (Classical.choose_spec m.property) hx

theorem decoder_unique (f : X → V) {d e : Record R → V}
    (hd : Exact R f d) (he : Exact R f e) : d = e := by
  funext m
  obtain ⟨x, hx⟩ := m.property
  exact (hd x m hx).trans (he x m hx).symm

theorem obstruction {f : X → V} {x y : X} {m : M}
    (hx : R x m) (hy : R y m) (hne : f x ≠ f y) : ¬ Reads R f :=
  fun h => hne ((decoder_iff R f).mp h x y m hx hy)

theorem reverse_iff (g : M → V) : Reads (reverse R) g ↔
    ∀ m n x, R x m → R x n → g m = g n :=
  decoder_iff (reverse R) g

/-- If each side recovers the full other side, the reachable parts
are in bijection, even when some records and states are unattainable. -/
theorem mutual_identity (hx : Reads R id) (hm : Reads (reverse R) id) :
    ∃ e : Record R ≃ Record (reverse R), ∀ m, R (e m).val m.val := by
  let a (m : Record R) : Record (reverse R) :=
    ⟨Classical.choose m.property, m.val, Classical.choose_spec m.property⟩
  let b (x : Record (reverse R)) : Record R :=
    ⟨Classical.choose x.property, x.val, Classical.choose_spec x.property⟩
  have ha (m : Record R) : R (a m).val m.val := Classical.choose_spec m.property
  have hb (x : Record (reverse R)) : R x.val (b x).val := Classical.choose_spec x.property
  exact ⟨⟨a, b, fun m => Subtype.ext ((reverse_iff R id).mp hm _ _ _ (hb (a m)) (ha m)),
    fun x => Subtype.ext ((decoder_iff R id).mp hx _ _ _ (ha (b x)) (hb x))⟩, ha⟩

/-- Retaining only a function of the record can never add distinctions. -/
def recode (c : M → N) (x : X) (n : N) : Prop := ∃ m, R x m ∧ c m = n

theorem coarsening (c : M → N) {f : X → V} (h : Reads (recode R c) f) :
    Reads R f := by
  apply (decoder_iff R f).mpr
  exact fun x y m hx hy => (decoder_iff _ f).mp h x y (c m) ⟨m, hx, rfl⟩ ⟨m, hy, rfl⟩

def shared (x y : X) : Prop := ∃ m, R x m ∧ R y m

/-- Shared records need not be transitive. Chains generate the exact
equivalence relation. Unattainable external states are isolated. -/
theorem same_class (x y : X) :
    Quot.mk (shared R) x = Quot.mk (shared R) y ↔ Relation.EqvGen (shared R) x y :=
  ⟨Quot.eqvGen_exact, Quot.eqvGen_sound⟩

theorem quotient_readable : Reads R (Quot.mk (shared R)) := by
  apply (decoder_iff _ _).mpr
  exact fun _ _ m hx hy => Quot.sound ⟨m, hx, hy⟩

/-- Every exact answer is a function of this one recoverable class. -/
theorem through_quotient (f : X → V) : Reads R f ↔
    ∃ g : Quot (shared R) → V, ∀ x, g (Quot.mk (shared R) x) = f x := by
  constructor
  · intro h
    have he : ∀ x y, shared R x y → f x = f y := by
      rintro x y ⟨m, hx, hy⟩
      exact (decoder_iff R f).mp h x y m hx hy
    exact ⟨Quot.lift f he, fun _ => rfl⟩
  · rintro ⟨g, hg⟩
    apply (decoder_iff R f).mpr
    intro x y m hx hy
    exact (hg x).symm.trans ((congrArg g (Quot.sound ⟨m, hx, hy⟩)).trans (hg y))

theorem chain_obstruction {f : X → V} {x y : X}
    (hxy : Relation.EqvGen (shared R) x y) (h : f x ≠ f y) : ¬ Reads R f := by
  intro hf
  obtain ⟨g, hg⟩ := (through_quotient R f).mp hf
  exact h ((hg x).symm.trans ((congrArg g ((same_class R x y).mpr hxy)).trans (hg y)))

end Inside

#print axioms Inside.decoder_iff
#print axioms Inside.decoder_unique
#print axioms Inside.obstruction
#print axioms Inside.reverse_iff
#print axioms Inside.mutual_identity
#print axioms Inside.coarsening
#print axioms Inside.same_class
#print axioms Inside.quotient_readable
#print axioms Inside.through_quotient
#print axioms Inside.chain_obstruction
