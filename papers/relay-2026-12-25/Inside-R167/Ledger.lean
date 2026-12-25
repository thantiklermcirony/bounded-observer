import InsideKernel.Law
import Mathlib.LinearAlgebra.Matrix.PosDef
import Balance

open Matrix InsideKernel.Reconstruction
open scoped ComplexOrder

namespace Ledger
variable {ι : Type*} [Fintype ι] {D : ℕ}
abbrev Mat (d : ℕ) := Matrix (Fin d) (Fin d) ℂ

theorem complete (P : ι → Mat D) (count : Fintype.card ι = D)
    (herm : ∀ i, (P i)ᴴ=P i)
    (idem : ∀ i, P i*P i=P i)
    (separate : ∀ i j, i≠j → P i*P j=0)
    (one : ∀ i, (P i).trace=1) : (∑ i,P i)=1 := by
  classical
  let A := ∑ i,P i
  have e (i : ι) : A*P i=P i := by
    unfold A
    rw [Finset.sum_mul,Finset.sum_eq_single i,idem]
    · exact fun j _ h => separate j i h
    · simp
  have p : A*A=A := by
    change A*(∑ i,P i)=A
    simp only [Finset.mul_sum,e]
    rfl
  have hh : Aᴴ=A := by simp only [A,conjTranspose_sum,herm]
  have t : A.trace=(D:ℂ) := by simp [A,trace_sum,one,count]
  apply sub_eq_zero.mp
  change A-1=0
  rw [← trace_conjTranspose_mul_self_eq_zero_iff,conjTranspose_sub,hh,conjTranspose_one,
    sub_mul,one_mul,mul_sub,p,mul_one,sub_self,zero_sub,trace_neg,trace_sub,t,
    trace_one,Fintype.card_fin,sub_self,neg_zero]

noncomputable def mass (A : Mat D) : ℝ := (Aᴴ*A).trace.re

theorem positive (A : Mat D) : 0 ≤ mass A :=
  (Complex.nonneg_iff.mp (posSemidef_conjTranspose_mul_self A).trace_nonneg).1

theorem empty (A : Mat D) (e : mass A=0) : A=0 := by
  apply trace_conjTranspose_mul_self_eq_zero_iff.mp
  have f := Complex.nonneg_iff.mp (posSemidef_conjTranspose_mul_self A).trace_nonneg
  exact Complex.ext e f.2.symm

theorem adjoint (A : Mat D) : mass Aᴴ = mass A := by
  unfold mass
  rw [conjTranspose_conjTranspose,trace_mul_comm]

theorem splitMass (P : ι → Mat D) (allP : ∑ i,P i=1)
    (herm : ∀ i, (P i)ᴴ=P i) (idem : ∀ i, P i*P i=P i)
    (B : Mat D) : ∑ i, mass (P i*B) = mass B := by
  have f (i : ι) : (P i*B)ᴴ*(P i*B)=Bᴴ*P i*B := by
    rw [conjTranspose_mul,herm,← mul_assoc,mul_assoc Bᴴ,idem]
  simp only [mass,f,← Complex.re_sum,← trace_sum,← Finset.sum_mul,← Finset.mul_sum,
    allP,mul_one]

theorem sumColumn (P : ι → Mat D) (allP : ∑ i,P i=1)
    (herm : ∀ i, (P i)ᴴ=P i) (idem : ∀ i, P i*P i=P i)
    (one : ∀ i, (P i).trace=1) (U : Mat D) (left : Uᴴ*U=1) (j : ι) :
    ∑ i, mass (P i*U*P j) = 1 := by
  simp only [mul_assoc,splitMass P allP herm idem]
  unfold mass
  rw [conjTranspose_mul,herm,← mul_assoc,mul_assoc (P j),left,mul_one,idem,one,Complex.one_re]

theorem sumRow (P : ι → Mat D) (allP : ∑ i,P i=1)
    (herm : ∀ i, (P i)ᴴ=P i) (idem : ∀ i, P i*P i=P i)
    (one : ∀ i, (P i).trace=1) (U : Mat D) (right : U*Uᴴ=1) (i : ι) :
    ∑ j, mass (P i*U*P j) = 1 := by
  have h (j : ι) : mass (P i*U*P j) = mass (P j*Uᴴ*P i) := by
    rw [← adjoint (P i*U*P j),conjTranspose_mul,conjTranspose_mul,herm,herm,← mul_assoc]
  simp_rw [h]
  exact sumColumn P allP herm idem one Uᴴ (by rw [conjTranspose_conjTranspose,right]) i

theorem conserved (P : ι → Mat D) (allP : ∑ i,P i=1)
    (U : Mat D) (p : ι → ℝ) (h : ∀ i j, p i ≠ p j → P i*U*P j=0)
    (f : ℝ → ℂ) :
    (∑ i, f (p i) • P i)*U = U*(∑ i, f (p i) • P i) := by
  have eq (i j : ι) : f (p i) • (P i*U*P j) = f (p j) • (P i*U*P j) := by
    by_cases x : p i=p j
    · rw [x]
    · rw [h i j x,smul_zero,smul_zero]
  calc
    _ = (∑ i, f (p i) • P i)*U*(∑ i,P i) := by rw [allP,mul_one]
    _ = ∑ j, ∑ i, f (p i) • (P i*U*P j) := by
      simp only [Finset.mul_sum,Finset.sum_mul,smul_mul_assoc]
    _ = ∑ j, ∑ i, f (p j) • (P i*U*P j) := by
      exact Finset.sum_congr rfl (fun j _ => Finset.sum_congr rfl (fun i _ => eq i j))
    _ = (∑ i,P i)*U*(∑ i, f (p i) • P i) := by
      simp only [Finset.mul_sum,Finset.sum_mul,mul_smul_comm,Finset.smul_sum]
    _ = _ := by rw [allP,one_mul]

variable {M : Type*} [Monoid M] [StarMul M]

noncomputable def weight (W : M → ℂ) (e : ι → M) (u : M) (i j : ι) : ℝ :=
  (W (star (e i*u*e j)*(e i*u*e j))).re

/-- From the One Law, labelled sharp questions with a complete count, local
log-probability tests, and a reversible word. No transition law is supplied. -/
theorem fromLaw {W : M → ℂ} (law : Law W) (e : ι → M)
    (count : W 1=(Fintype.card ι:ℂ))
    (sharp : ∀ i, star (e i)=e i ∧ e i*e i=e i ∧ W (e i)=1)
    (sep : ∀ i j, i≠j → W (star (e i*e j)*(e i*e j))=0)
    (u : M) (left : star u*u=1) (right : u*star u=1)
    {κ : Type*} [Fintype κ] (r : κ → ι → ℝ) (live : ∀ a i, 0<r a i)
    (check : ∀ a, ∑ i, Balance.output (weight W e u) (fun x => ∏ b,r b x) i *
        Real.log (r a i) = ∑ i, (∏ b,r b i)*Real.log (r a i)) :
    ∃ (n : ℕ) (Q : QuantumWeb M n),
      (∀ v, (Q.act v).trace=W v) ∧
      let P := fun i => Q.act (e i)
      let U := Q.act u
      let p := fun i => ∏ a,r a i
      (∑ i,P i)=1 ∧ (∀ i j, p i ≠ p j → P i*U*P j=0) ∧
      ∀ f : ℝ → ℂ, (∑ i, f (p i) • P i)*U = U*(∑ i, f (p i) • P i) := by
  obtain ⟨n,Q,h⟩ := (one_law_iff_quantum W).mp law
  let P := fun i => Q.act (e i)
  let U := Q.act u
  let p := fun i => ∏ a,r a i
  have card : Fintype.card ι=n := by
    rw [← h,map_one,trace_one,Fintype.card_fin] at count
    exact_mod_cast count.symm
  have herm (i : ι) : (P i)ᴴ=P i := by
    unfold P
    rw [← Q.echo,(sharp i).1]
  have idem (i : ι) : P i*P i=P i := by
    unfold P
    rw [← map_mul,(sharp i).2.1]
  have one (i : ι) : (P i).trace=1 := (h _).trans (sharp i).2.2
  have orth (i j : ι) (ne : i≠j) : P i*P j=0 := by
    have z := sep i j ne
    rw [← h] at z
    simp only [map_mul,Q.echo] at z
    exact trace_conjTranspose_mul_self_eq_zero_iff.mp z
  have allP := complete P card herm idem orth one
  have l : Uᴴ*U=1 := by unfold U; rw [← Q.echo,← map_mul,left,map_one]
  have v : U*Uᴴ=1 := by unfold U; rw [← Q.echo,← map_mul,right,map_one]
  have t : weight W e u = fun i j => mass (P i*U*P j) := by
    funext i j
    unfold weight
    rw [← h]
    simp only [map_mul,Q.echo]
    rfl
  have mean := Balance.localTest (weight W e u) p (fun a i => Real.log (r a i))
    (Balance.productLog r live) check
  rw [t] at mean
  have gap := Balance.equality _ p (fun i j => positive (P i*U*P j))
    (sumRow P allP herm idem one U v) (sumColumn P allP herm idem one U l)
    (fun i => Finset.prod_pos fun a _ => live a i) mean
  have z (i j : ι) (ne : p i ≠ p j) : P i*U*P j=0 :=
    empty _ (gap i j ne)
  exact ⟨n,Q,h,allP,z,conserved P allP U p z⟩

end Ledger
#print axioms Ledger.complete
#print axioms Ledger.positive
#print axioms Ledger.empty
#print axioms Ledger.adjoint
#print axioms Ledger.splitMass
#print axioms Ledger.sumColumn
#print axioms Ledger.sumRow
#print axioms Ledger.conserved
#print axioms Ledger.fromLaw
