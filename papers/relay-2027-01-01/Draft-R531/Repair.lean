import Mathlib.LinearAlgebra.Dimension.RankNullity
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside531.Repair

variable {V : Type}

theorem retaining (v : V) (a b d : V → V) (matchAD : a v = d v)
    (fixed : b v = v) (other : Function.Commute b d) : b (a v) = a v := by
  rw [matchAD,other v,fixed]

theorem lift (W : Type) (encode : V → W) (f g : V → V)
    (s : Set V) (inj : Set.InjOn encode s) (v : V) (hf : f v ∈ s) (hg : g v ∈ s)
    (same : encode (f v) = encode (g v)) : f v = g v :=
  inj hf hg same

theorem sectionRank {K X Y : Type} [Field K] [AddCommGroup X] [Module K X]
    [AddCommGroup Y] [Module K Y] [FiniteDimensional K X]
    (p : X →ₗ[K] Y) (upper : Module.finrank K X ≤ 3)
    (lower : 3 ≤ Module.finrank K p.range) : Function.Injective p := by
  have cut := p.finrank_range_add_finrank_ker
  have zero : Module.finrank K p.ker = 0 := by omega
  exact LinearMap.ker_eq_bot.mp (Submodule.finrank_eq_zero.mp zero)

theorem triple {I : Type} [Fintype I] [DecidableEq I] (T : Finset I) :
    (∃ U : Finset I, U ⊆ Tᶜ ∧ U.card = 3) ↔ T.card < Fintype.card I - 2 := by
  have size := Finset.card_compl T
  constructor
  · rintro ⟨U,sub,h⟩
    have le := Finset.card_le_card sub
    omega
  · intro lt
    exact Finset.exists_subset_card_eq (show 3 ≤ Tᶜ.card by omega)

theorem schedule {I : Type} [Fintype I] [DecidableEq I] (T : Finset I) :
    (∀ U : Finset I, U.card = 3 → ¬ Disjoint U T) ↔
    Fintype.card I - 2 ≤ T.card := by
  rw [← not_lt,← triple]
  simp only [not_exists,not_and,Finset.subset_compl_iff_disjoint_right]
  exact ⟨fun f U h g => f U g h, fun f U g h => f U h g⟩

end Inside531.Repair

#print axioms Inside531.Repair.retaining
#print axioms Inside531.Repair.lift
#print axioms Inside531.Repair.sectionRank
#print axioms Inside531.Repair.triple
#print axioms Inside531.Repair.schedule
