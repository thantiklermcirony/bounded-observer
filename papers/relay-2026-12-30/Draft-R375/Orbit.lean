import Mathlib

/-!
R375. A finite record of forward cross moments determines an entire
stationary orbit once the observed span stops growing.
-/
namespace Orbit375
open Finset
open scoped InnerProductSpace
noncomputable section

variable {𝕜 E F I : Type*} [RCLike 𝕜]
    [NormedAddCommGroup E] [InnerProductSpace 𝕜 E]
    [NormedAddCommGroup F] [InnerProductSpace 𝕜 F]

section Cayley
variable {D R : E →ₗ[𝕜] E}

/-- A pointwise skew identity, with only the right inverse relation. -/
theorem cayley_inner
    (skew : ∀ a b, ⟪D a,b⟫_𝕜 + ⟪a,D b⟫_𝕜 = 0)
    (inv : ∀ x, R x - D (R x) = x) (x y : E) :
    ⟪((2:𝕜) • R - LinearMap.id : E →ₗ[𝕜] E) x,((2:𝕜) • R - LinearMap.id : E →ₗ[𝕜] E) y⟫_𝕜 = ⟪x,y⟫_𝕜 := by
  have h (a : E) : ((2:𝕜) • R - LinearMap.id : E →ₗ[𝕜] E) a = R a + D (R a) := by
    change (2:𝕜) • R a - a = R a + D (R a)
    rw [two_smul]
    have hh := inv a
    linear_combination (norm := abel) hh
  rw [h,h]
  conv_rhs => rw [← inv x,← inv y]
  simp only [inner_add_left,inner_add_right,inner_sub_left,inner_sub_right]
  have hs := skew (R x) (R y)
  linear_combination 2 * hs

def cayley (D R : E →ₗ[𝕜] E)
    (skew : ∀ a b, ⟪D a,b⟫_𝕜 + ⟪a,D b⟫_𝕜 = 0)
    (inv : ∀ x, R x - D (R x) = x) : E →ₗᵢ[𝕜] E :=
  ((2:𝕜) • R - LinearMap.id : E →ₗ[𝕜] E).isometryOfInner (cayley_inner skew inv)

theorem cayley_apply
    (skew : ∀ a b, ⟪D a,b⟫_𝕜 + ⟪a,D b⟫_𝕜 = 0)
    (inv : ∀ x, R x - D (R x) = x) (x : E) :
    cayley D R skew inv x = (2:𝕜) • R x - x := rfl

theorem onto [FiniteDimensional 𝕜 E] (U : E →ₗᵢ[𝕜] E) : Function.Surjective U :=
  (LinearMap.injective_iff_surjective (f := U.toLinearMap)).mp U.injective

end Cayley

def moment (U : E →ₗᵢ[𝕜] E) (x : I → E) (i j : I) (k : ℕ) : 𝕜 :=
  ⟪x i,(U^k) (x j)⟫_𝕜

def Match (U : E →ₗᵢ[𝕜] E) (x : I → E) (V : F →ₗᵢ[𝕜] F) (y : I → F) (L : ℕ) : Prop :=
  ∀ i j k, k ≤ L → moment U x i j k = moment V y i j k

def past (U : E →ₗᵢ[𝕜] E) (x : I → E) (L : ℕ) (p : I × Fin L) : E :=
  (U ^ (p.2.val)) (x p.1)

def ClosedAt (U : E →ₗᵢ[𝕜] E) (x : I → E) (L : ℕ) : Prop :=
  ∀ j, (U^L) (x j) ∈ Submodule.span 𝕜 (Set.range (past U x L))

variable {U : E →ₗᵢ[𝕜] E} {x : I → E} {V : F →ₗᵢ[𝕜] F} {y : I → F} {L : ℕ}

def Raw (R : Module.End 𝕜 E) (x : I → E) (S : Module.End 𝕜 F) (y : I → F) (L : ℕ) : Prop :=
  ∀ i j (k : ℕ), k ≤ L → ⟪x i,(R^k) (x j)⟫_𝕜 = ⟪y i,(S^k) (y j)⟫_𝕜

/-- An affine change of the measured operator preserves a matched prefix. -/
theorem raw_affine {R A : Module.End 𝕜 E} {S B : Module.End 𝕜 F}
    (h : Raw R x S y L) (a b : 𝕜)
    (ha : ∀ z, A z = a • R z + b • z) (hb : ∀ z, B z = a • S z + b • z) :
    Raw A x B y L := by
  intro i j k hk
  have mix (r s : ℕ) (hc : r+s ≤ L) :
      ⟪x i,(A^r) ((R^s) (x j))⟫_𝕜 = ⟪y i,(B^r) ((S^s) (y j))⟫_𝕜 := by
    induction r generalizing s with
    | zero =>
      rw [pow_zero,pow_zero]
      exact h i j s (by omega)
    | succ r ih =>
      rw [pow_succ A,pow_succ B,mul_apply_eq_comp,mul_apply_eq_comp,ha,hb,
        ← mul_apply_eq_comp R,← mul_apply_eq_comp S,← pow_succ',← pow_succ']
      simp only [map_add,map_smul,inner_add_right,inner_smul_right]
      rw [ih (s+1) (by omega),ih s (by omega)]
  have hm := mix k 0 hk
  rw [pow_zero,pow_zero] at hm
  exact hm

theorem raw_isometry :
    Raw U.toLinearMap x V.toLinearMap y L ↔ Match U x V y L := by
  unfold Raw Match moment
  simp only [pow_apply_eq_iterate U.toLinearMap,pow_apply_eq_iterate V.toLinearMap,
    LinearIsometry.coe_pow,LinearIsometry.coe_toLinearMap]

theorem raw_iff_match {R : Module.End 𝕜 E} {S : Module.End 𝕜 F}
    (hu : ∀ z, U z = (2:𝕜) • R z - z) (hv : ∀ z, V z = (2:𝕜) • S z - z) :
    Raw R x S y L ↔ Match U x V y L := by
  rw [← raw_isometry]
  constructor
  · intro h
    apply raw_affine h 2 (-1)
    · intro z
      simp [hu,sub_eq_add_neg]
    · intro z
      simp [hv,sub_eq_add_neg]
  · intro h
    apply raw_affine h (2:𝕜)⁻¹ (2:𝕜)⁻¹
    · intro z
      rw [← smul_add,LinearIsometry.coe_toLinearMap,hu,sub_add_cancel,
        inv_smul_smul₀ (by norm_num : (2:𝕜) ≠ 0)]
    · intro z
      rw [← smul_add,LinearIsometry.coe_toLinearMap,hv,sub_add_cancel,
        inv_smul_smul₀ (by norm_num : (2:𝕜) ≠ 0)]

theorem toeplitz (U : E →ₗᵢ[𝕜] E) (x : I → E) (i j : I) {a b : ℕ} (h : a ≤ b) :
    ⟪(U^a) (x i),(U^b) (x j)⟫_𝕜 = moment U x i j (b-a) := by
  unfold moment
  rw [← (U^a).inner_map_map (x i) ((U^(b-a)) (x j))]
  change _ = ⟪(U^a) (x i),(U^a * U^(b-a)) (x j)⟫_𝕜
  rw [← pow_add,Nat.add_sub_of_le h]

theorem gram (h : Match U x V y L) (i j : I) {a b : ℕ} (ha : a ≤ L) (hb : b ≤ L) :
    ⟪(U^a) (x i),(U^b) (x j)⟫_𝕜 = ⟪(V^a) (y i),(V^b) (y j)⟫_𝕜 := by
  rcases le_total a b with he|he
  · rw [toeplitz U x i j he,toeplitz V y i j he,h i j _ (by omega)]
  · rw [← inner_conj_symm,← inner_conj_symm (𝕜 := 𝕜) ((V^a) (y i)) ((V^b) (y j)),
      toeplitz U x j i he,toeplitz V y j i he,h j i _ (by omega)]

section Finite
variable [Fintype I]

theorem residual (h : Match U x V y L) (j : I) (c : I × Fin L → 𝕜) :
    let du := (∑ p, c p • past U x L p) - (U^L) (x j)
    let dv := (∑ p, c p • past V y L p) - (V^L) (y j)
    ⟪du,du⟫_𝕜 = ⟪dv,dv⟫_𝕜 := by
  have pp (p q : I × Fin L) :
      ⟪past U x L p,past U x L q⟫_𝕜 = ⟪past V y L p,past V y L q⟫_𝕜 :=
    gram h p.1 q.1 p.2.isLt.le q.2.isLt.le
  have pt (p : I × Fin L) :
      ⟪past U x L p,(U^L) (x j)⟫_𝕜 = ⟪past V y L p,(V^L) (y j)⟫_𝕜 :=
    gram h p.1 j p.2.isLt.le le_rfl
  have tp (p : I × Fin L) :
      ⟪(U^L) (x j),past U x L p⟫_𝕜 = ⟪(V^L) (y j),past V y L p⟫_𝕜 :=
    gram h j p.1 le_rfl p.2.isLt.le
  simp only [inner_sub_left,inner_sub_right,sum_inner,inner_sum,inner_smul_left,inner_smul_right,
    pp,pt,tp,gram h j j le_rfl le_rfl]

theorem transfer (h : Match U x V y L) (j : I) (c : I × Fin L → 𝕜) :
    (∑ p, c p • past U x L p) = (U^L) (x j) ↔
    (∑ p, c p • past V y L p) = (V^L) (y j) := by
  have he := residual h j c
  dsimp only at he
  rw [← sub_eq_zero,← inner_self_eq_zero (𝕜 := 𝕜),he,inner_self_eq_zero,sub_eq_zero]

theorem closed_transfer (h : Match U x V y L) :
    ClosedAt U x L ↔ ClosedAt V y L := by
  unfold ClosedAt
  apply forall_congr'
  intro j
  rw [Submodule.mem_span_range_iff_exists_fun,Submodule.mem_span_range_iff_exists_fun]
  exact exists_congr (transfer h j)

theorem recurrence (i j : I) (c : I × Fin L → 𝕜)
    (fit : (∑ p, c p • past U x L p) = (U^L) (x j)) (m : ℕ) :
    moment U x i j (m+L) = ∑ p, c p * moment U x i p.1 (m+p.2.val) := by
  unfold moment
  rw [pow_add,LinearIsometry.coe_mul,Function.comp_apply,← fit,map_sum,inner_sum]
  apply sum_congr rfl
  intro p _
  rw [map_smul,inner_smul_right,pow_add,LinearIsometry.coe_mul,Function.comp_apply]
  rfl

/-- The competing dimension is unrestricted. One observed span closure
and the forward prefix through L determine all later forward moments. -/
theorem all_future (h : Match U x V y L) (close : ClosedAt U x L) :
    ∀ k i j, moment U x i j k = moment V y i j k := by
  intro k
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    intro i j
    by_cases hp : k ≤ L
    · exact h i j k hp
    obtain ⟨c,hc⟩ := (Submodule.mem_span_range_iff_exists_fun 𝕜).mp (close j)
    have hd := (transfer h j c).mp hc
    rw [show k = k-L+L by omega,recurrence i j c hc,recurrence i j c hd]
    apply sum_congr rfl
    intro p _
    have ht := p.2.isLt
    rw [ih (k-L+p.2.val) (by omega)]

/-- The measured powers of the resolvent also agree at every future order. -/
theorem raw_future {R : Module.End 𝕜 E} {S : Module.End 𝕜 F}
    (hu : ∀ z, U z = (2:𝕜) • R z - z) (hv : ∀ z, V z = (2:𝕜) • S z - z)
    (h : Raw R x S y L) (close : ClosedAt U x L) :
    ∀ N, Raw R x S y N := by
  have hf := all_future ((raw_iff_match hu hv).mp h) close
  intro N
  exact (raw_iff_match hu hv).mpr (fun i j k _ => hf k i j)

end Finite

#print axioms cayley_inner
#print axioms cayley_apply
#print axioms onto
#print axioms raw_affine
#print axioms raw_isometry
#print axioms raw_iff_match
#print axioms toeplitz
#print axioms gram
#print axioms residual
#print axioms transfer
#print axioms closed_transfer
#print axioms recurrence
#print axioms all_future
#print axioms raw_future

end
end Orbit375
