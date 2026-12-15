import Mathlib

/-!
# The fibre criterion

The third of the three measurements: which answers are fixed by the record an observer holds.

An observer holds a record `r`. The *fibre* of `r` is every state of the world that would have
produced that record. A question is *determined* by the record when it has the same answer on
every state in the fibre. In econometrics this is point identification, and the fibre is the
identified set.

Main results:

* `determined_sound`: if the answer is determined, any state consistent with the record gives the
  true answer.
* `undetermined_no_safe_answer`: if the answer is not determined, every point answer is wrong for
  some state consistent with the record.
* `determined_of_refines`: a finer record determines everything a coarser record determines.
* `abstain_sound`: an observer that answers only when the answer is determined is never wrong.
* `law_exists_iff`: a law for the future exists on a proposed present exactly when the future is
  determined on each of its fibres (capstone Theorem 10; Proposition 1, Case I).
* `factors_iff_determined`: the same statement in the words of the October 2026 capstone's
  Theorem 2, the physical completion criterion.

These are statements of logic. They say where an observer's blind spot is. They do not say that
checking for it improves any particular system; one test of that, in the Wake repository, failed.
-/

namespace BoundedObserver

/-- Every state of the world consistent with the record `r`. -/
def Fibre {State Record : Type*} (obs : State → Record) (r : Record) : Set State :=
  {s | obs s = r}

/-- The question `q` is determined by the record `r`: it has one answer on the whole fibre. -/
def Determined {State Record Answer : Type*} (obs : State → Record) (q : State → Answer)
    (r : Record) : Prop :=
  ∀ s ∈ Fibre obs r, ∀ s' ∈ Fibre obs r, q s = q s'

theorem mem_fibre_self {State Record : Type*} (obs : State → Record) (s : State) :
    s ∈ Fibre obs (obs s) :=
  show obs s = obs s from rfl

/-- If the answer is determined, any state consistent with the record gives the true answer. -/
theorem determined_sound {State Record Answer : Type*} {obs : State → Record}
    {q : State → Answer} {r : Record} (h : Determined obs q r) {truth witness : State}
    (ht : truth ∈ Fibre obs r) (hw : witness ∈ Fibre obs r) : q witness = q truth :=
  h witness hw truth ht

/-- If the answer is not determined, every point answer is wrong for some state consistent with
the record. Answering anyway selects a point from a set the record never narrowed. -/
theorem undetermined_no_safe_answer {State Record Answer : Type*} {obs : State → Record}
    {q : State → Answer} {r : Record} (h : ¬ Determined obs q r) (a : Answer) :
    ∃ s ∈ Fibre obs r, q s ≠ a := by
  by_contra hc
  have key : ∀ s ∈ Fibre obs r, q s = a := by
    intro s hs
    by_contra hne
    exact hc ⟨s, hs, hne⟩
  apply h
  intro s hs s' hs'
  rw [key s hs, key s' hs']

/-- More data never un-determines an answer. If the record `obs'` refines the record `obs`, then
whatever the coarser record determines, the finer record determines. -/
theorem determined_of_refines {State Record Record' Answer : Type*} {obs : State → Record}
    {obs' : State → Record'} {q : State → Answer} (coarsen : Record' → Record)
    (hc : ∀ s, coarsen (obs' s) = obs s) {r' : Record'} (h : Determined obs q (coarsen r')) :
    Determined obs' q r' := by
  intro s hs s' hs'
  have hs0 : obs' s = r' := hs
  have hs0' : obs' s' = r' := hs'
  have m : s ∈ Fibre obs (coarsen r') := by
    show obs s = coarsen r'
    rw [← hc s, hs0]
  have m' : s' ∈ Fibre obs (coarsen r') := by
    show obs s' = coarsen r'
    rw [← hc s', hs0']
  exact h s m s' m'

/-- Abstention is sound. An observer that gives an answer only when the record determines it, and
then gives the answer of a state consistent with the record, is never wrong. -/
theorem abstain_sound {State Record Answer : Type*} {obs : State → Record} {q : State → Answer}
    (answer : Record → Option Answer)
    (hpol : ∀ r a, answer r = some a → Determined obs q r ∧ ∃ s ∈ Fibre obs r, q s = a)
    (truth : State) (a : Answer) (h : answer (obs truth) = some a) : q truth = a := by
  obtain ⟨hd, s, hs, hsa⟩ := hpol _ _ h
  rw [← hsa]
  exact hd truth (mem_fibre_self obs truth) s hs

/-- Capstone Theorem 10 (state and law descent) and Proposition 1, Case I, in their logical core.
A law for the future exists on a proposed present `x` exactly when histories that `x` cannot tell
apart have the same future. Where two such histories have different futures, no rule of any kind
computes the future from `x`: the proposed present is not a state. -/
theorem law_exists_iff {History State Future : Type*} [Nonempty Future] (x : History → State)
    (fut : History → Future) :
    (∃ F : State → Future, ∀ h, fut h = F (x h)) ↔ ∀ h h', x h = x h' → fut h = fut h' := by
  constructor
  · intro hF h h' e
    obtain ⟨F, hF⟩ := hF
    rw [hF h, hF h', e]
  · intro hdet
    have hf : fut.FactorsThrough x := fun a b e => hdet a b e
    refine ⟨Function.extend x fut (fun _ => Classical.arbitrary Future), fun h => ?_⟩
    exact (hf.extend_apply _ h).symm

/-- The October 2026 capstone's Theorem 2 (physical completion criterion), second half: an
observable is a function of the data exactly when it is determined on every fibre of the data. -/
theorem factors_iff_determined {State Record Answer : Type*} [Nonempty Answer]
    (obs : State → Record) (q : State → Answer) :
    (∃ F : Record → Answer, ∀ s, q s = F (obs s)) ↔ ∀ r, Determined obs q r := by
  refine (law_exists_iff obs q).trans ⟨?_, ?_⟩
  · intro hdet r s hs s' hs'
    have e1 : obs s = r := hs
    have e2 : obs s' = r := hs'
    exact hdet s s' (e1.trans e2.symm)
  · intro hdet s s' e
    exact hdet (obs s') s e s' (show obs s' = obs s' from rfl)

end BoundedObserver
