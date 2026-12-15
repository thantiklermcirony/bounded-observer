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

end BoundedObserver
