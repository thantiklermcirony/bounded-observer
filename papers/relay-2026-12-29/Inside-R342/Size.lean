import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Analysis.InnerProductSpace.Orthonormal
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.FiniteDimensional.Basic

import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Analysis.InnerProductSpace.Dual
import Mathlib.Analysis.Complex.Circle

namespace Size342
noncomputable section
open Finset
open scoped InnerProductSpace
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    {x : H} {A B F : H →ₗ[ℂ] H} {n : ℕ}

/-- Detect the last nonzero coefficient by continuing its orbit to the first hit. -/
theorem chain
    (early : ∀ j : ℕ, j < n → F ((A^j) x) = 0)
    (hit : F ((A^n) x) ≠ 0) :
    LinearIndependent ℂ (fun i : Fin n => (A^(i.val+1)) x) := by
  classical
  rw [Fintype.linearIndependent_iff]
  intro c h i
  by_contra hi
  let S := Finset.univ.filter (fun j => c j ≠ 0)
  have hS : S.Nonempty := ⟨i, mem_filter.mpr ⟨mem_univ _,hi⟩⟩
  let m := S.max' hS
  have hm : c m ≠ 0 := (mem_filter.mp (S.max'_mem hS)).2
  let k := n - (m.val + 1)
  have step (j : Fin n) : (A^k) ((A^(j.val+1)) x) = (A^(k+(j.val+1))) x := by
    rw [pow_add A k, mul_apply_eq_comp]
  have test := congrArg (fun y => F ((A^k) y)) h
  simp only [map_sum, map_zero, map_smul, step] at test
  rw [sum_eq_single m] at test
  · have same : k+(m.val+1)=n := by unfold k; omega
    rw [same] at test
    exact (smul_ne_zero hm hit) test
  · intro j _ hj
    by_cases cj : c j = 0
    · rw [cj, zero_smul]
    have hle : j ≤ m := S.le_max' j (mem_filter.mpr ⟨mem_univ _,cj⟩)
    have lt : j.val < m.val := show j < m from lt_of_le_of_ne hle hj
    rw [early _ (by unfold k; omega), smul_zero]
  · simp

/-- Orthogonal groups of vectors cannot cancel one another. -/
theorem split {u v : H} (h : ⟪u,v⟫_ℂ = 0) (s : u+v=0) : u=0 ∧ v=0 := by
  have e : ⟪u,u+v⟫_ℂ = 0 := by rw [s,inner_zero_right]
  rw [inner_add_right, h, add_zero, inner_self_eq_zero] at e
  exact ⟨e,by simpa [e] using s⟩

/-- Two extreme paths in orthogonal sectors, plus the launch. -/
theorem count [FiniteDimensional ℂ H] (hx : x ≠ 0)
    (ea : ∀ j : ℕ, j < n → F ((A^j) x) = 0)
    (eb : ∀ j : ℕ, j < n → F ((B^j) x) = 0)
    (ha : F ((A^n) x) ≠ 0) (hb : F ((B^n) x) ≠ 0)
    (xa : ∀ i : Fin n, ⟪x,(A^(i.val+1)) x⟫_ℂ = 0)
    (xb : ∀ i : Fin n, ⟪x,(B^(i.val+1)) x⟫_ℂ = 0)
    (ab : ∀ u v, ⟪A u,B v⟫_ℂ = 0) :
    2*n+1 ≤ Module.finrank ℂ H := by
  classical
  let a := fun i : Fin n => (A^(i.val+1)) x
  let b := fun i : Fin n => (B^(i.val+1)) x
  have ab' (i j : Fin n) : ⟪a i,b j⟫_ℂ = 0 := by
    unfold a b
    rw [pow_succ', pow_succ' B, mul_apply_eq_comp, mul_apply_eq_comp]
    exact ab _ _
  let v : Option (Fin n ⊕ Fin n) → H := fun o => o.elim x (Sum.elim a b)
  have independent : LinearIndependent ℂ v := by
    rw [Fintype.linearIndependent_iff]
    intro c h
    rw [Fintype.sum_option, Fintype.sum_sum_type] at h
    let u := fun i : Fin n => c (some (.inl i))
    let w := fun i : Fin n => c (some (.inr i))
    change c none • x + ((∑ i, u i • a i) + (∑ i, w i • b i)) = 0 at h
    have orth : ⟪c none • x, (∑ i, u i • a i) + (∑ i, w i • b i)⟫_ℂ = 0 := by
      simp [inner_smul_left, inner_add_right, inner_sum, inner_smul_right, a,b,xa,xb]
    obtain ⟨hx0,hs⟩ := split orth h
    have orth' : ⟪∑ i, u i • a i, ∑ i, w i • b i⟫_ℂ = 0 := by
      simp [sum_inner, inner_sum, inner_smul_left, inner_smul_right, ab']
    obtain ⟨hu,hw⟩ := split orth' hs
    rintro (_ | (i|i))
    · exact (smul_eq_zero.mp hx0).resolve_right hx
    · exact Fintype.linearIndependent_iff.mp (chain ea ha) u hu i
    · exact Fintype.linearIndependent_iff.mp (chain eb hb) w hw i
  simpa [two_mul] using independent.fintype_card_le_finrank

/-- Any scalar reading of this vector power is polynomial in the phase. -/
theorem read_poly (A B : H →ₗ[ℂ] H) (x : H) (L : H →ₗ[ℂ] ℂ) (j : ℕ) :
    ∃ p : Polynomial ℂ, ∀ z : ℂ, p.eval z = L (((A+z • B)^j) x) := by
  induction j generalizing L with
  | zero => exact ⟨Polynomial.C (L x),fun z => by simp⟩
  | succ j h =>
    obtain ⟨p,hp⟩ := h (L.comp A)
    obtain ⟨q,hq⟩ := h (L.comp B)
    exact ⟨p+Polynomial.X*q,fun z => by
      simp only [Polynomial.eval_add,Polynomial.eval_mul,Polynomial.eval_X,hp,hq,
        LinearMap.comp_apply,pow_succ',mul_apply_eq_comp,LinearMap.add_apply,
        LinearMap.smul_apply,map_add,map_smul,smul_eq_mul]⟩

theorem extract {L : H →ₗ[ℂ] ℂ}
    (inf : Set.Infinite {z : ℂ | ‖z‖ = 1})
    (zero : ∀ z : ℂ, ‖z‖ = 1 → L (((A+z • B)^n) x) = 0) :
    L ((A^n) x) = 0 ∧ L ((B^n) x) = 0 := by
  have aux (D E : H →ₗ[ℂ] H)
      (h : ∀ z : ℂ, ‖z‖ = 1 → L (((D+z • E)^n) x) = 0) :
      L ((D^n) x) = 0 := by
    obtain ⟨p,hp⟩ := read_poly D E x L n
    have ep : p = 0 := by
      apply Polynomial.eq_of_infinite_eval_eq
      refine inf.mono ?_
      intro z hz
      exact (hp z).trans ((h z hz).trans (Polynomial.eval_zero.symm))
    simpa [ep] using (hp 0).symm
  refine ⟨aux A B zero,aux B A ?_⟩
  intro z hz
  have nz : z ≠ 0 := by intro he; simp [he] at hz
  have sw : B+z • A = z • (A+z⁻¹ • B) := by rw [smul_add,smul_inv_smul₀ nz,add_comm]
  rw [sw,smul_pow,LinearMap.smul_apply,map_smul,zero _ (by rw [norm_inv,hz,inv_one]),smul_zero]

/-- From fixed, norm-preserving steps and an exact finish on the entire
phase circle to a lower bound on the full machine. The extremes are the
constant and highest power in the terminal vector. -/
theorem timed [FiniteDimensional ℂ H] (hx : x ≠ 0)
    (inf : Set.Infinite {z : ℂ | ‖z‖ = 1})
    (symm : ∀ u v, ⟪u,F v⟫_ℂ = ⟪F u,v⟫_ℂ)
    (unit : ∀ z : ℂ, ‖z‖ = 1 → ∀ u v, ⟪(A+z • B) u,(A+z • B) v⟫_ℂ = ⟪u,v⟫_ℂ)
    (early : ∀ z : ℂ, ‖z‖ = 1 → ∀ j : ℕ, j < n → F (((A+z • B)^j) x) = 0)
    (hit : ∀ z : ℂ, ‖z‖ = 1 → F (((A+z • B)^n) x) = ((A+z • B)^n) x)
    (ha : F ((A^n) x) ≠ 0) (hb : F ((B^n) x) ≠ 0)
    (ab : ∀ u v, ⟪A u,B v⟫_ℂ = 0) :
    2*n+1 ≤ Module.finrank ℂ H := by
  have both (j : ℕ) (hj : j < n) : F ((A^j) x) = 0 ∧ F ((B^j) x) = 0 := by
    have aux (v : H) := extract (A := A) (B := B) (x := x) (n := j)
        (L := (innerₛₗ ℂ v).comp F) inf (fun z hz => by
          simp [early z hz j hj])
    exact ⟨inner_self_eq_zero.mp (aux _).1,inner_self_eq_zero.mp (aux _).2⟩
  have returns (i : Fin n) :
      ⟪x,(A^(i.val+1)) x⟫_ℂ = 0 ∧ ⟪x,(B^(i.val+1)) x⟫_ℂ = 0 := by
    apply extract (L := innerₛₗ ℂ x) inf
    intro z hz
    let V := A + z • B
    have shift (k : ℕ) (u v : H) : ⟪(V^k) u,(V^k) v⟫_ℂ = ⟪u,v⟫_ℂ := by
      induction k with
      | zero => simp
      | succ k ih =>
        rw [pow_succ',mul_apply_eq_comp,mul_apply_eq_comp]
        exact (unit z hz _ _).trans ih
    let k := n-(i.val+1)
    have hk : k+(i.val+1)=n := by unfold k;omega
    change ⟪x,(V^(i.val+1)) x⟫_ℂ = 0
    have eq : (V^k) ((V^(i.val+1)) x) = (V^n) x := by
      rw [← mul_apply_eq_comp,← pow_add,hk]
    rw [← shift k,eq]
    calc
      _ = ⟪(V^k) x,F ((V^n) x)⟫_ℂ := by rw [show F ((V^n) x) = _ from hit z hz]
      _ = 0 := by
        rw [symm,show F ((V^k) x) = 0 from early z hz k (by omega),inner_zero_left]
  exact count hx (fun j hj => (both j hj).1) (fun j hj => (both j hj).2)
    ha hb (fun i => (returns i).1) (fun i => (returns i).2) ab

/-- The two paths alone force 2n dimensions inside any common
subspace containing all their positive powers through n. For a
protected memory sector S one takes this subspace to be U(S). -/
theorem bank [FiniteDimensional ℂ H] (R : Submodule ℂ H)
    (ea : ∀ j : ℕ, j < n → F ((A^j) x) = 0)
    (eb : ∀ j : ℕ, j < n → F ((B^j) x) = 0)
    (ha : F ((A^n) x) ≠ 0) (hb : F ((B^n) x) ≠ 0)
    (ra : ∀ i : Fin n, (A^(i.val+1)) x ∈ R)
    (rb : ∀ i : Fin n, (B^(i.val+1)) x ∈ R)
    (ab : ∀ u v, ⟪A u,B v⟫_ℂ = 0) :
    2*n ≤ Module.finrank ℂ R := by
  classical
  let a := fun i : Fin n => (A^(i.val+1)) x
  let b := fun i : Fin n => (B^(i.val+1)) x
  have ab' (i j : Fin n) : ⟪a i,b j⟫_ℂ = 0 := by
    unfold a b
    rw [pow_succ', pow_succ' B, mul_apply_eq_comp, mul_apply_eq_comp]
    exact ab _ _
  let v : (Fin n ⊕ Fin n) → R :=
    Sum.elim (fun i => ⟨a i, ra i⟩) (fun i => ⟨b i, rb i⟩)
  have independent : LinearIndependent ℂ v := by
    rw [Fintype.linearIndependent_iff]
    intro c h
    have g := congrArg R.subtype h
    rw [map_sum, Fintype.sum_sum_type, map_zero] at g
    simp only [map_smul] at g
    let u := fun i : Fin n => c (.inl i)
    let w := fun i : Fin n => c (.inr i)
    change (∑ i, u i • a i) + (∑ i, w i • b i) = 0 at g
    have orth : ⟪∑ i, u i • a i, ∑ i, w i • b i⟫_ℂ = 0 := by
      simp [sum_inner, inner_sum, inner_smul_left, inner_smul_right, ab']
    obtain ⟨hu,hw⟩ := split orth g
    rintro (i|i)
    · exact Fintype.linearIndependent_iff.mp (chain ea ha) u hu i
    · exact Fintype.linearIndependent_iff.mp (chain eb hb) w hw i
  simpa [two_mul] using independent.fintype_card_le_finrank

end
#print axioms chain
#print axioms split
#print axioms count
#print axioms read_poly
#print axioms extract
#print axioms timed
#print axioms bank
end Size342
