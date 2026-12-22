import FieldLaw
import ClockLaw
noncomputable section
open Module Sector FieldLaw WaitMap RandomDelay ClockLaw
namespace Agreement

variable {V ι κ J : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]

/-- A usable equivalence between interventions on the same laboratory.
    The premise expressed as moments follows from a vanishing
    mean square return defect at times having an accumulation point.
    The analytic step and measurement interpretation are in the note. -/
theorem one [Nonempty κ] [Fintype ι] [FiniteDimensional ℂ V]
    (u : ι → V) (S : Submodule ℂ V) (A : Subalgebra ℂ (Op V))
    (G : Set (Op V)) (K H : Op V) (R : Op V → Op V)
    (cross twice : Op V → Op V → ℝ)
    (data : spectral K R J)
    (initial : ∀ X ∈ A, stable S X)
    (delay : generated S (support u) K) (generators : A = Algebra.adjoin ℂ G)
    (lab : H ∈ A)
    (norm : ∀ X ∈ G, pair u X X = 1)
    (first : ∀ X ∈ G, cross (back H X) X = pair u (R (back H X)) X)
    (both : ∀ X ∈ G, twice (back H X) (back H X) = pair u (R (back H X)) (R (back H X)))
    (F : κ → Op V) (W : κ → Submodule ℂ V)
    (gen : A = Algebra.adjoin ℂ (diff F)) (hf : ∀ i, F i ∈ A)
    (free : ∀ i, generated S (W i) (K+F i)) :
    (∀ i, S ≤ moments (K+F i) (H+F i)) ↔
    (∀ X ∈ G, test cross twice H X = 0) := by
  rw [ClockLaw.one u S A G K H R cross twice data initial delay generators lab norm first both]
  constructor
  · intro obs
    obtain ⟨P,w,l,h⟩ := (FieldLaw.one K H A F W initial gen lab hf free).mp obs
    have incl : support u ≤ P := by
      obtain ⟨i⟩ := ‹Nonempty κ›
      exact delay.2.2 _ (by rw [← w i]; exact (free i).1) l
    have c : ∀ X ∈ G, acts (support u) (K-H) X := by
      intro X x v y
      exact (h X (by rw [generators]; exact Algebra.subset_adjoin x)).2 v (incl y)
    exact inside initial delay generators lab c
  · intro obs i
    have stay : stable (support u) (K+F i) :=
      fun v hv => (support u).add_mem (delay.2.1 v hv) ((obs _ (hf i)).1 v hv)
    have incl := (free i).2.2 _ delay.1 stay
    rw [allPowers (free i),subtract]
    exact fun v hv => (obs _ (A.add_mem lab (hf i))).2 v (incl hv)

end Agreement

#print axioms Agreement.one
