import Capacity
noncomputable section
open Module Submodule
namespace Common
variable {V : Type} [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]
abbrev Endo (V : Type) [AddCommGroup V] [Module ℂ V] := V →ₗ[ℂ] V

theorem combine {ι : Type} (F : ι → Endo V) (r : ℕ)
    (hr : ∀ i, finrank ℂ (F i).range ≤ r) (s : Finset ι) :
    finrank ℂ (s.sup fun i => (F i).range : Submodule ℂ V) ≤ s.card * r := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    rw [Finset.sup_insert, Finset.card_insert_of_notMem ha,add_mul,one_mul,add_comm (_ * r)]
    exact (finrank_add_le_finrank_add_finrank _ _).trans (Nat.add_le_add (hr a) ih)

/-- A single input subspace contains all candidates, including uncountable families. -/
theorem one (F : Set (Endo V)) (d r : ℕ)
    (hd : finrank ℂ (span ℂ F) ≤ d)
    (hr : ∀ P ∈ F, finrank ℂ P.range ≤ r) :
    ∃ U : Submodule ℂ V, finrank ℂ U ≤ d*r ∧ ∀ P ∈ F, P.range ≤ U := by
  classical
  obtain ⟨b,sub,sp,lin⟩ := exists_linearIndependent ℂ F
  let _ := lin.finite
  let _ := Fintype.ofFinite b
  have bd : Fintype.card b ≤ d := by
    rw [← finrank_span_eq_card lin,Subtype.range_val,sp]
    exact hd
  let U : Submodule ℂ V := Finset.univ.sup (fun P : b => P.val.range)
  refine ⟨U,?_,?_⟩
  · have c := combine (fun P : b => P.val) r (fun i => hr i.val (sub i.property)) Finset.univ
    rw [Finset.card_univ] at c
    exact c.trans (Nat.mul_le_mul_right r bd)
  · intro P hP
    have h : P ∈ span ℂ b := sp.symm ▸ (subset_span hP : P ∈ span ℂ F)
    rintro _ ⟨v,rfl⟩
    clear hP
    induction h using Submodule.span_induction with
    | mem Q hQ =>
      exact (show Q.range ≤ U from Finset.le_sup (f := fun i : b => i.val.range)
        (Finset.mem_univ (⟨Q,hQ⟩ : b))) (LinearMap.mem_range_self Q v)
    | zero => exact U.zero_mem
    | add _ _ _ _ ih jh => exact U.add_mem ih jh
    | smul z _ _ ih => exact U.smul_mem z ih

/-- One source-independent sector, including threshold and space costs. -/
theorem fit (d C W : ℕ) (dc : 0 < d*C)
    (F : Set (Endo V)) (hd : finrank ℂ (span ℂ F) ≤ d)
    (hr : ∀ P ∈ F, finrank ℂ P.range * (d*C) ≤ W) :
    ∃ U : Submodule ℂ V, finrank ℂ U * C ≤ W ∧ ∀ P ∈ F, P.range ≤ U := by
  obtain ⟨U,hu,hf⟩ := one F d (W / (d*C)) hd
    (fun P hP => (Nat.le_div_iff_mul_le dc).mpr (hr P hP))
  refine ⟨U, (Nat.mul_le_mul_right C hu).trans ?_, hf⟩
  rw [Nat.mul_comm d (W / _), Nat.mul_assoc]
  exact Nat.div_mul_le_self W (d*C)

omit [FiniteDimensional ℂ V] in
theorem qualifies {X : Type} [Fintype X] (P : Endo V) (d C W : ℕ)
    (p : X → ℝ) (A : Finset X) (g t : ℝ)
    (hp : ∀ x, 0 ≤ p x) (norm : ∑ x, p x = 1)
    (top : ∀ x ∈ A, t*g ≤ p x) (h : 0 < t*g)
    (room : (C : ℝ) * d ≤ (W : ℝ) * (t*g))
    (hr : finrank ℂ P.range ≤ A.card) :
    finrank ℂ P.range * (d*C) ≤ W := by
  refine (Nat.mul_le_mul_right (d*C) hr).trans ?_
  rw [Nat.mul_comm d, ← Nat.mul_assoc]
  exact Capacity.pack p A g t W C d hp norm top h room

end Common

#print axioms Common.combine
#print axioms Common.one
#print axioms Common.fit
#print axioms Common.qualifies
