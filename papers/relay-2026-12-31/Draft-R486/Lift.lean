import InsideKernel.Law
import Mathlib.LinearAlgebra.Multilinear.Basic

namespace Lift486
open InsideKernel.Reconstruction Function
open scoped ComplexOrder
variable {A : Type} [Ring A] [Algebra ℂ A]

theorem slot (l : A →ₗ[ℂ] ℂ) {k : ℕ} (s : Equiv.Perm (Fin k)) (a : Fin k → A)
    (i : Fin k) : ∃ f : A →ₗ[ℂ] ℂ, ∀ z, side l s (update a i z) = f z := by
  induction k with
  | zero => exact Fin.elim0 i
  | succ k ih =>
    obtain ⟨⟨b,e⟩,rfl⟩ := Equiv.Perm.decomposeFin.symm.surjective s
    cases b using Fin.cases with
    | zero =>
      cases i using Fin.cases with
      | zero =>
        refine ⟨(LinearMap.mulRight ℂ (side l e (Fin.tail a))).comp l,fun z => ?_⟩
        rw [side_stay,Fin.tail_update_zero,update_self]
        rfl
      | succ t =>
        obtain ⟨f,h⟩ := ih e (Fin.tail a) t
        refine ⟨(LinearMap.mulLeft ℂ (l (a 0))).comp f,fun z => ?_⟩
        rw [side_stay,Fin.tail_update_succ,update_of_ne (Fin.succ_ne_zero t).symm,h]
        rfl
    | succ b =>
      obtain ⟨j,rfl⟩ := e.surjective b
      cases i using Fin.cases with
      | zero =>
        obtain ⟨f,h⟩ := ih e (Fin.tail a) j
        refine ⟨f.comp (LinearMap.mulLeft ℂ (Fin.tail a j)),fun z => ?_⟩
        rw [side_join,Fin.tail_update_zero,update_self,h]
        rfl
      | succ t =>
        by_cases he : t=j
        · subst t
          obtain ⟨f,h⟩ := ih e (Fin.tail a) j
          refine ⟨f.comp (LinearMap.mulRight ℂ (a 0)),fun z => ?_⟩
          rw [side_join,Fin.tail_update_succ,update_of_ne (Fin.succ_ne_zero j).symm,
              update_self,update_idem,h]
          rfl
        · obtain ⟨f,h⟩ := ih e (update (Fin.tail a) j (Fin.tail a j * a 0)) t
          refine ⟨f,fun z => ?_⟩
          rw [side_join,Fin.tail_update_succ,update_of_ne (Fin.succ_ne_zero t).symm,
              update_of_ne (Ne.symm he),update_comm he,h]

noncomputable def loops (l : A →ₗ[ℂ] ℂ) {k : ℕ} (s : Equiv.Perm (Fin k)) :
    MultilinearMap (RingHom.id ℂ) (fun _ : Fin k => A) ℂ where
  toFun := side l s
  map_update_add' := by
    let d : DecidableEq (Fin k) := inferInstance
    intro de a i x y
    have e : de = d := Subsingleton.elim _ _
    obtain ⟨f,h⟩ := slot l s a i
    rw [e,h,h,h,map_add]
  map_update_smul' := by
    let d : DecidableEq (Fin k) := inferInstance
    intro de a i c x
    have e : de = d := Subsingleton.elim _ _
    obtain ⟨f,h⟩ := slot l s a i
    rw [e,h,h,map_smul]
    rfl

theorem expand (l : A →ₗ[ℂ] ℂ) {k : ℕ} (s : Equiv.Perm (Fin k))
    {ι : Type} [Fintype ι] (z : ι → ℂ) (a : ι → A) :
    side l s (fun _ => ∑ t, z t • a t) =
      ∑ r : Fin k → ι, (∏ i, z (r i)) * side l s (fun i => a (r i)) := by
  change (loops l s) (fun _ => ∑ t, z t • a t) = _
  rw [MultilinearMap.map_sum (α := fun _ => ι) _ (fun _ t => z t • a t)]
  refine Finset.sum_congr rfl fun r _ => ?_
  rw [MultilinearMap.map_smul_univ _ (fun i => z (r i)) (fun i => a (r i))]
  rfl

variable [StarRing A] [StarModule ℂ A] {ι : Type} [Fintype ι]

theorem double (l : A →ₗ[ℂ] ℂ) {k : ℕ} (s σ : Equiv.Perm (Fin k))
    (z : ι → ℂ) (a : ι → A) (p : A) (hp : p = ∑ t, z t • a t) :
    side l s (fun _ => star p * p) =
     ∑ u : Fin k → ι, ∑ v : Fin k → ι, star (∏ i, z (u i)) * (∏ i, z (v i)) *
       side l s (fun t => star (a (u (σ⁻¹ t))) * a (v (σ⁻¹ t))) := by
  classical
  have decomp : star p * p = ∑ t : ι × ι, (star (z t.1)*z t.2) • (star (a t.1)*a t.2) := by
    rw [hp,star_sum,Finset.sum_mul,Fintype.sum_prod_type]
    refine Finset.sum_congr rfl fun x _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun y _ => ?_
    simp only [star_smul,smul_mul_assoc,mul_smul_comm,smul_smul]
    rw [mul_comm (z y)]
  rw [decomp,expand,← Fintype.sum_prod_type' ]
  let e : ((Fin k → ι) × (Fin k → ι)) ≃ (Fin k → ι × ι) :=
    (Equiv.arrowProdEquivProdArrow (Fin k) (fun _ => ι) (fun _ => ι)).symm.trans
      (Equiv.arrowCongr σ (Equiv.refl _))
  symm
  refine Fintype.sum_equiv e _ _ ?_
  rintro ⟨u,v⟩
  change _ = (∏ i, star (z (u (σ⁻¹ i))) * z (v (σ⁻¹ i))) *
       side l s (fun t => star (a (u (σ⁻¹ t))) * a (v (σ⁻¹ t)))
  rw [Equiv.prod_comp (σ⁻¹ : Equiv.Perm (Fin k)) (fun i => star (z (u i))*z (v i)),
      Finset.prod_mul_distrib,star_prod]


variable {M : Type} [Monoid M] [StarMul M]

def PositiveAt (k : ℕ) (W : M → ℂ) : Prop :=
  ∀ (I : Type) [Fintype I] (σ : I → Equiv.Perm (Fin k)) (a : I → Fin k → M) (c : I → ℂ),
   0 ≤ ∑ i, ∑ j, star (c i) * c j *
     side W (σ j * (σ i)⁻¹) fun t => star (a i ((σ i)⁻¹ t)) * a j ((σ i)⁻¹ t)

theorem fromLaw {W : M → ℂ} (H : Law W) (k : ℕ) : PositiveAt k W := by
  intro I inst σ a c
  exact H.listed k σ a c

theorem projection (l : A →ₗ[ℂ] ℂ) {k : ℕ} (f : M →* A) (fs : ∀ x, f (star x) = star (f x))
    (pos : PositiveAt k (fun x => l (f x))) (z : ι → ℂ) (a : ι → M)
    (p : A) (hp : p = ∑ i, z i • f (a i)) (self : star p = p) (square : p*p=p) :
    0 ≤ (k.factorial : ℂ) * ∏ i ∈ Finset.range k, (l p - i) := by
  classical
  let I := Equiv.Perm (Fin k) × (Fin k → ι)
  let sg := fun s : Equiv.Perm (Fin k) => ((Equiv.Perm.sign s : ℤ) : ℂ)
  let c := fun b : I => sg b.1 * ∏ i, z (b.2 i)
  have pp := pos I Prod.fst (fun b i => a (b.2 i)) c
  rw [← joined_const (⇑l) p square,← sign_twice k (⇑l) p]
  apply le_of_le_of_eq pp
  simp only [I,c,sg,Fintype.sum_prod_type]
  refine Finset.sum_congr rfl fun σ _ => ?_
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun τ _ => ?_
  have e := double l (τ*σ⁻¹) σ z (fun i => f (a i)) p hp
  rw [self,square] at e
  rw [e,Finset.mul_sum]
  refine Finset.sum_congr rfl fun u _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun v _ => ?_
  rw [side_map]
  simp only [map_mul,fs,star_mul]
  ring

theorem three (l : A →ₗ[ℂ] ℂ) (f : M →* A) (fs : ∀ x, f (star x) = star (f x))
    (z : ι → ℂ) (a : ι → M)
    (p : A) (hp : p = ∑ i, z i • f (a i)) (self : star p = p) (square : p*p=p)
    (mass : l p = 3/2) : ¬ PositiveAt 3 (fun x => l (f x)) := by
  intro h
  have bad := projection l f fs h z a p hp self square
  rw [mass] at bad
  have obs := (Complex.nonneg_iff.mp bad).1
  norm_num [Nat.factorial,Finset.prod_range_succ,Complex.div_re] at obs

end Lift486
#print axioms Lift486.fromLaw
#print axioms Lift486.three
#print axioms Lift486.projection
#print axioms Lift486.double
#print axioms Lift486.slot
#print axioms Lift486.expand
