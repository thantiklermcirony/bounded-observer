import Mathlib

/-!
R375. Rigidity of a real linear isometry twisting an affine sequence.
No dimension, surjectivity or spectral decomposition is required.
-/
namespace Rigid375
open scoped RealInnerProductSpace
noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

def sample (T : E →ₗᵢ[ℝ] E) (u v : E) (k : ℕ) : E :=
  (T ^ k) (u + (k : ℝ) • v)

def Flat (y : ℕ → E) (k : ℕ) : Prop := y (k+2) + y k = (2:ℝ) • y (k+1)

def Fits (y : ℕ → E) (start length : ℕ) : Prop :=
  ∃ a b : E, ∀ k : ℕ, k < length → y (start+k) = a + (k : ℝ) • b

/-- A fixed displacement of an isometry must vanish. -/
theorem fixed_displacement {T : E →ₗᵢ[ℝ] E} {x : E}
    (h : T (T x - x) = T x - x) : T x = x := by
  have hi := T.inner_map_map x (T x - x)
  rw [h] at hi
  rw [← sub_eq_zero,← inner_self_eq_zero (𝕜 := ℝ),inner_sub_left,sub_eq_zero]
  exact hi

/-- A triple is affine precisely when a certain displacement is fixed. -/
theorem flat_iff (T : E →ₗᵢ[ℝ] E) (u v : E) (k : ℕ) :
    Flat (sample T u v) k ↔
      T (T (u + ((k : ℝ)+2) • v) - (u + (k : ℝ) • v)) =
        T (u + ((k : ℝ)+2) • v) - (u + (k : ℝ) • v) := by
  unfold Flat sample
  rw [pow_add T k 2,pow_add T k 1,pow_one,pow_two]
  simp only [LinearIsometry.coe_mul,Function.comp_apply,Nat.cast_add,Nat.cast_ofNat,Nat.cast_one]
  rw [← map_add,← map_smul,(T ^ k).injective.eq_iff]
  simp only [map_add,map_smul,map_sub]
  constructor <;> intro he <;> linear_combination (norm := module) he

theorem fixed_pair {T : E →ₗᵢ[ℝ] E} {u v : E} {k : ℕ}
    (h : Flat (sample T u v) k) (h' : Flat (sample T u v) (k+1)) :
    T u = u ∧ T v = v := by
  rw [flat_iff] at h h'
  simp only [Nat.cast_add,Nat.cast_one,map_sub,map_add,map_smul] at h h'
  have hv : T v = v := by
    apply fixed_displacement
    rw [map_sub]
    linear_combination (norm := module) h' - h
  refine ⟨?_,hv⟩
  apply fixed_displacement
  rw [map_sub]
  simp only [hv] at h
  linear_combination (norm := module) h

theorem sample_of_fixed {T : E →ₗᵢ[ℝ] E} {u v : E}
    (hu : T u = u) (hv : T v = v) (k : ℕ) :
    sample T u v k = u + (k : ℝ) • v := by
  rw [sample,LinearIsometry.coe_pow]
  apply Function.iterate_fixed
  rw [map_add,map_smul,hu,hv]

/-- Four consecutive counts suffice, beginning at any natural offset. -/
theorem four_iff (T : E →ₗᵢ[ℝ] E) (u v : E) (m : ℕ) :
    Fits (sample T u v) m 4 ↔ T u = u ∧ T v = v := by
  constructor
  · rintro ⟨a,b,he⟩
    have h0 := he 0 (by decide)
    have h1 := he 1 (by decide)
    have h2 := he 2 (by decide)
    have h3 := he 3 (by decide)
    norm_num at h0 h1 h2 h3
    apply fixed_pair (k := m)
    · unfold Flat
      linear_combination (norm := module) h2 + h0 - (2:ℝ) • h1
    · unfold Flat
      change sample T u v (m+3) + sample T u v (m+1) = (2:ℝ) • sample T u v (m+2)
      linear_combination (norm := module) h3 + h1 - (2:ℝ) • h2
  · rintro ⟨hu,hv⟩
    refine ⟨u+(m:ℝ) • v,v,?_⟩
    intro k _
    rw [sample_of_fixed hu hv,Nat.cast_add,add_smul,add_assoc]

theorem four_iff_all (T : E →ₗᵢ[ℝ] E) (u v : E) (m : ℕ) :
    Fits (sample T u v) m 4 ↔ ∀ k, sample T u v k = u + (k : ℝ) • v := by
  constructor
  · intro he
    obtain ⟨hu,hv⟩ := (four_iff T u v m).mp he
    exact sample_of_fixed hu hv
  · intro he
    refine ⟨u+(m:ℝ) • v,v,?_⟩
    intro k _
    rw [he,Nat.cast_add,add_smul,add_assoc]

/-- Constant vectors require only a single consecutive comparison. -/
theorem constant_iff (T : E →ₗᵢ[ℝ] E) (u : E) (m : ℕ) :
    (T ^ (m+1)) u = (T ^ m) u ↔ T u = u := by
  rw [pow_succ,LinearIsometry.coe_mul,Function.comp_apply,(T ^ m).injective.eq_iff]

/-- On a minus-sign direction, four affine values are possible only for zero data. -/
theorem minus_iff {T : E →ₗᵢ[ℝ] E} {u v : E} (m : ℕ)
    (hu : T u = -u) (hv : T v = -v) :
    Fits (sample T u v) m 4 ↔ u = 0 ∧ v = 0 := by
  rw [four_iff,hu,hv]
  constructor
  · rintro ⟨h,g⟩
    constructor
    · linear_combination (norm := module) (-1/2:ℝ) • h
    · linear_combination (norm := module) (-1/2:ℝ) • g
  · rintro ⟨rfl,rfl⟩
    simp

def flip : ℝ →ₗᵢ[ℝ] ℝ := (LinearIsometryEquiv.neg ℝ).toLinearIsometry

/-- The values are 1, 0, -1, 2. The first three are affine. -/
theorem three_insufficient :
    Fits (sample flip 1 (-1)) 0 3 ∧ ¬Fits (sample flip 1 (-1)) 0 4 ∧
      sample flip 1 (-1) 3 = 2 := by
  have hf : ∀ x : ℝ, flip x = -x := fun _ => rfl
  refine ⟨⟨1,-1,?_⟩,?_,?_⟩
  · intro k hk
    interval_cases k <;> norm_num [sample,pow_succ,LinearIsometry.coe_mul,hf]
  · rw [four_iff]
    norm_num [hf]
  · norm_num [sample,pow_succ,LinearIsometry.coe_mul,hf]

#print axioms fixed_displacement
#print axioms flat_iff
#print axioms fixed_pair
#print axioms sample_of_fixed
#print axioms four_iff
#print axioms four_iff_all
#print axioms constant_iff
#print axioms minus_iff
#print axioms three_insufficient

end
end Rigid375
