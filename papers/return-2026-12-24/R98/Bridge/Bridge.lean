import Certificate

namespace BO98.Bridge
open InsideKernel.Reconstruction Matrix BO98.Certificate
open scoped ComplexOrder Matrix
variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}

theorem two {W : M → ℂ} (hw : Law W) (hd : W 1=2) :
    ∃ Q : QuantumWeb M 2, ∀ g, (Q.act g).trace=W g := by
  obtain ⟨d,Q,h⟩ := (one_law_iff_quantum W).mp hw
  have v := h 1
  rw [map_one, trace_one, Fintype.card_fin,hd] at v
  have d2 : d=2 := by exact_mod_cast v
  subst d
  exact ⟨Q,h⟩

variable {I J S T : Type*} [Fintype I] [Fintype J] [Fintype S] [Fintype T]
omit [Fintype I] [Fintype J] in
theorem table (hw : Law W) (hd : W 1=2) (s : I → S → M) (m : J → T → M)
    (hn : ∀ i, ∑ a, W (star (s i a)*s i a)=1) :
    ∃ (P : I → Two) (E : J → Two), (∀ i, trace (P i)=1) ∧
      ∀ i j, trace (P i * E j) =
        ∑ a, ∑ b, W (star (m j b*s i a)*(m j b*s i a)) := by
  obtain ⟨Q,h⟩ := two hw hd
  refine ⟨fun i => ∑ a, Q.act (s i a)*(Q.act (s i a))ᴴ,
          fun j => ∑ b, (Q.act (m j b))ᴴ * Q.act (m j b), ?_, ?_⟩
  · intro i
    rw [trace_sum, ← hn i]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [trace_mul_comm, ← Q.echo, ← map_mul,h]
  · intro i j
    rw [Finset.sum_mul,trace_sum]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [Finset.mul_sum,trace_sum]
    refine Finset.sum_congr rfl fun b _ => ?_
    rw [trace_mul_comm]
    simpa using (BO98.Foundation.outcome h (s i a) 1 (m j b)).symm

theorem incompatibility (hw : Law W) (hd : W 1=2) (s : I → S → M) (m : J → T → M)
    (hn : ∀ i, ∑ a, W (star (s i a)*s i a)=1)
    (r : Fin 4 → I → ℂ) (c : Fin 4 → J → ℂ) (hr : ∀ i, ∑ a, r i a=0) :
    ¬ ∀ i j, ‖(∑ a, ∑ b, r i a * (c j b *
       ∑ u, ∑ v, W (star (m b v*s a u)*(m b v*s a u)))) -
       (observed i j : ℂ)‖ ≤ 54000 := by
  obtain ⟨P,E,hp,he⟩ := table hw hd s m hn
  let A := fun i => ∑ a, r i a • P a
  let B := fun j => ∑ b, c j b • E b
  have ha : ∀ i, trace (A i)=0 := by
    intro i
    simp only [A,trace_sum,trace_smul,hp,smul_eq_mul,mul_one,hr]
  intro fit
  apply reject A B ha
  intro i j
  unfold A B
  rw [Finset.sum_mul,trace_sum]
  simp_rw [Finset.mul_sum, trace_sum, Matrix.smul_mul, Matrix.mul_smul, trace_smul, smul_eq_mul, he]
  exact fit i j

#print axioms two
#print axioms table
#print axioms incompatibility
end BO98.Bridge
