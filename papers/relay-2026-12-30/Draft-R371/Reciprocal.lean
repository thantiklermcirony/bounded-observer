import Mathlib

/-!
R371. Reciprocal quadratic energy, exact and approximate material
optimization, and a separate distant readout estimate for a coercive
linear response. These are conditional mathematical statements.
-/

namespace Reciprocal371
open Finset Real
open scoped RealInnerProductSpace

noncomputable section

section Material
variable {H I : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

def joint (n : I → H) (E : I → ℝ) (p x : H) (j : I) : ℝ :=
  ‖x‖^2/2 + E j - ⟪x,p+n j⟫

def net (n : I → H) (E : I → ℝ) (j : I) : ℝ :=
  E j - ‖n j‖^2/2

def Near (n : I → H) (E : I → ℝ) (p x : H) (j : I) (ε : ℝ) : Prop :=
  ∀ (z : H) (k : I), joint n E p x j ≤ joint n E p z k + ε

def Stable (n : I → H) (E : I → ℝ) : Prop :=
  ∀ (z : H) (k : I), 0 ≤ joint n E 0 z k

def Reference (n : I → H) (E : I → ℝ) : Prop :=
  ∃ k, n k = 0 ∧ E k = 0

variable {n : I → H} {E : I → ℝ} {p q x y : H} {j k : I} {ε η : ℝ}

theorem split_energy (n : I → H) (E : I → ℝ) (p x : H) (j : I) :
    joint n E p x j =
      net n E j - ⟪p,n j⟫ - ‖p‖^2/2 + ‖x-(p+n j)‖^2/2 := by
  unfold joint net
  rw [norm_sub_sq_real,norm_add_sq_real]
  ring

theorem stability_iff : Stable n E ↔ ∀ i, 0 ≤ net n E i := by
  constructor
  · intro h i
    simpa [split_energy] using h (n i) i
  · intro h z i
    simp only [split_energy,inner_zero_left,sub_zero,norm_zero,zero_add]
    linarith [h i,sq_nonneg ‖z-n i‖]

/-- The comparison field is free to readjust when the label changes. -/
theorem label_comparison (h : Near n E p x j ε) (i : I) :
    net n E j - ⟪p,n j⟫ + ‖x-(p+n j)‖^2/2 ≤ net n E i - ⟪p,n i⟫ + ε := by
  have hb := h (p+n i) i
  rw [split_energy,split_energy,sub_self,norm_zero] at hb
  linarith only [hb]

theorem field_error (h : Near n E p x j ε) : ‖x-(p+n j)‖^2 ≤ 2*ε := by
  linarith only [label_comparison h j]

theorem field_optimum (h : Near n E p x j 0) : x = p+n j := by
  have he : ‖x-(p+n j)‖^2 = 0 := by
    linarith [field_error h,sq_nonneg ‖x-(p+n j)‖]
  rwa [sq_eq_zero_iff,norm_eq_zero,sub_eq_zero] at he

theorem material_response (empty : Stable n E) (ref : Reference n E)
    (h : Near n E p x j ε) :
    ‖x-(p+n j)‖^2/2 - ε ≤ ⟪p,n j⟫ := by
  obtain ⟨i,hi,he⟩ := ref
  have h0 : net n E i = 0 := by simp [net,hi,he]
  have hb := label_comparison h i
  rw [h0,hi,inner_zero_right] at hb
  linarith only [hb,stability_iff.mp empty j]

theorem exact_field_response (empty : Stable n E) (ref : Reference n E)
    (h : Near n E p x j ε) (field : x = p+n j) :
    ‖p‖^2 - ε ≤ ⟪p,x⟫ := by
  have hb := material_response empty ref h
  rw [field,sub_self,norm_zero] at hb
  rw [field,inner_add_right,real_inner_self_eq_norm_sq]
  linarith only [hb]

theorem equilibrium_response (empty : Stable n E) (ref : Reference n E)
    (h : Near n E p x j 0) : x = p+n j ∧ ‖p‖^2 ≤ ⟪p,x⟫ := by
  exact ⟨field_optimum h,by simpa using exact_field_response empty ref h (field_optimum h)⟩

/-- Even without an exact field optimum the error is controlled. -/
theorem approximate_response (empty : Stable n E) (ref : Reference n E)
    (h : Near n E p x j ε) :
    ‖p‖^2 - ε - ‖p‖ * √(2*ε) ≤ ⟪p,x⟫ := by
  have hb := material_response empty ref h
  have hr : ‖x-(p+n j)‖ ≤ √(2*ε) := by
    simpa using Real.sqrt_le_sqrt (field_error h)
  have he := (abs_real_inner_le_norm p (x-(p+n j))).trans
    (mul_le_mul_of_nonneg_left hr (norm_nonneg p))
  rw [inner_sub_right,inner_add_right,real_inner_self_eq_norm_sq] at he
  linarith only [hb,(abs_le.mp he).1,sq_nonneg ‖x-(p+n j)‖]

/-- Comparing the two adjusted material competitors removes both net costs.
This uses no empty stability and no reference label. -/
theorem paired_material (hp : Near n E p x j ε) (hq : Near n E q y k η) :
    (‖x-(p+n j)‖^2 + ‖y-(q+n k)‖^2)/2 ≤ ⟪p-q,n j-n k⟫ + ε + η := by
  rw [inner_sub_left,inner_sub_right,inner_sub_right]
  linarith only [label_comparison hp k,label_comparison hq j]

theorem monotone_excess (hp : Near n E p x j 0) (hq : Near n E q y k 0) :
    ‖p-q‖^2 ≤ ⟪p-q,x-y⟫ := by
  have he := paired_material hp hq
  rw [field_optimum hp,field_optimum hq,sub_self,sub_self,norm_zero] at he
  rw [field_optimum hp,field_optimum hq,add_sub_add_comm,inner_add_right,
    real_inner_self_eq_norm_sq]
  linarith only [he]

end Material

section Readout
variable {H : Type*} [AddCommGroup H] [Module ℝ H]
    {K S L : H →ₗ[ℝ] H →ₗ[ℝ] ℝ} {p : H →ₗ[ℝ] ℝ}
    {x f : H} {α ε M : ℝ}

/-- The weak equation tested at x and a dual source bound suffice.
Off-diagonal symmetry of the forms is unnecessary for this estimate. -/
theorem field_control (hK : ∀ v, 0 ≤ K v v) (hS : ∀ v, S v v ≤ α * K v v)
    (ha : α < 1) (weak : ∀ v, K v x - S v x = p v)
    (dual : ∀ v, p v ≤ M * √(K v v)) (hM : 0 ≤ M) :
    √(K x x) ≤ M/(1-α) := by
  have hd : 0 < 1-α := sub_pos.mpr ha
  rcases (hK x).eq_or_lt with hz | hpos
  · rw [← hz,sqrt_zero]
    exact div_nonneg hM hd.le
  rw [le_div_iff₀ hd]
  apply le_of_mul_le_mul_right _ (sqrt_pos.mpr hpos)
  rw [mul_right_comm,← pow_two,sq_sqrt hpos.le]
  linarith only [hS x,weak x,dual x]

/-- The error must concern the effective operator K-S on the chosen
test f. The weak source reading p(f) may be positive. -/
theorem plateau (weak : ∀ v, K v x - S v x = p v)
    (err : |L f x - (K f x - S f x)| ≤ ε * √(K f f) * √(K x x)) :
    p f - ε * √(K f f) * √(K x x) ≤ |L f x| := by
  rw [weak f] at err
  linarith only [(abs_le.mp err).1,le_abs_self (L f x)]

theorem controlled_plateau (hK : ∀ v, 0 ≤ K v v) (hS : ∀ v, S v v ≤ α * K v v)
    (ha : α < 1) (weak : ∀ v, K v x - S v x = p v)
    (dual : ∀ v, p v ≤ M * √(K v v)) (hM : 0 ≤ M) (he : 0 ≤ ε)
    (err : |L f x - (K f x - S f x)| ≤ ε * √(K f f) * √(K x x)) :
    p f - ε * √(K f f) * (M/(1-α)) ≤ |L f x| := by
  exact (sub_le_sub_left (mul_le_mul_of_nonneg_left
    (field_control hK hS ha weak dual hM)
    (mul_nonneg he (sqrt_nonneg _))) _).trans (plateau weak err)

/-- If the probe approximates K alone, symmetry and the diagonal upper
bound on S control the extra cross term, including zero-energy tests. -/
theorem material_cross (hK : ∀ v, 0 ≤ K v v) (symm : S x f = S f x)
    (hs : ∀ v, 0 ≤ S v v) (hS : ∀ v, S v v ≤ α * K v v) (ha : 0 ≤ α) :
    |S f x| ≤ α * √(K f f) * √(K x x) := by
  have pos (t : ℝ) : 0 ≤ S x x * (t*t) + (2*S f x)*t + S f f := by
    have h := hs (f + t • x)
    simp only [map_add,map_smul,LinearMap.add_apply,LinearMap.smul_apply,
      smul_eq_mul,symm] at h
    linarith only [h]
  have hd := discrim_le_zero pos
  unfold discrim at hd
  have hb := mul_le_mul (hS f) (hS x) (hs x) (mul_nonneg ha (hK f))
  apply le_of_sq_le_sq _ (by positivity)
  rw [sq_abs,mul_pow,mul_pow,sq_sqrt (hK f),sq_sqrt (hK x)]
  nlinarith only [hd,hb]

theorem bare_plateau (hK : ∀ v, 0 ≤ K v v) (symm : S x f = S f x)
    (hs : ∀ v, 0 ≤ S v v) (hS : ∀ v, S v v ≤ α * K v v) (ha : 0 ≤ α)
    (weak : ∀ v, K v x - S v x = p v)
    (err : |L f x - K f x| ≤ ε * √(K f f) * √(K x x)) :
    p f - (ε+α) * √(K f f) * √(K x x) ≤ |L f x| := by
  apply plateau weak
  rw [show L f x - (K f x - S f x) = L f x - K f x + S f x by ring,add_mul,add_mul]
  exact (abs_add_le _ _).trans
    (add_le_add err (material_cross hK symm hs hS ha))

/-- If the reading is supported on a finite nonempty shell, at least
one shell amplitude has the indicated weighted lower bound. -/
theorem shell_witness {ι : Type*} {s : Finset ι} (hs : s.Nonempty)
    (w a : ι → ℝ) {b : ℝ} (representation : L f x = ∑ i ∈ s, w i * a i)
    (hb : b ≤ |L f x|) :
    ∃ i ∈ s, b ≤ (∑ j ∈ s, |w j|) * |a i| := by
  obtain ⟨i,hi,hmax⟩ := exists_max_image s (fun j => |a j|) hs
  refine ⟨i,hi,?_⟩
  rw [representation] at hb
  rw [sum_mul]
  apply (hb.trans (abs_sum_le_sum_abs _ _)).trans
  apply sum_le_sum
  intro j hj
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (hmax j hj) (abs_nonneg _)

end Readout

#print axioms split_energy
#print axioms stability_iff
#print axioms label_comparison
#print axioms field_error
#print axioms field_optimum
#print axioms material_response
#print axioms exact_field_response
#print axioms equilibrium_response
#print axioms approximate_response
#print axioms paired_material
#print axioms monotone_excess
#print axioms field_control
#print axioms plateau
#print axioms controlled_plateau
#print axioms material_cross
#print axioms bare_plateau
#print axioms shell_witness

end
end Reciprocal371
