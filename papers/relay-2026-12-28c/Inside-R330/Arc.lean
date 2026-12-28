import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/-!
# R330. A nearly complete switch on a quarter arc

The pointwise comparison starts from angular bounds to both ends.
The last budget theorem assumes scalar inequalities for three integrals.
The analytic passage from trajectories to integrals is a written proof.
-/

namespace Arc330
noncomputable section
open scoped RealInnerProductSpace
open Finset

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem dot_bound (x y : E) : ⟪x,y⟫ ≤ ‖x‖ * ‖y‖ :=
  (le_abs_self _).trans (abs_real_inner_le_norm x y)

theorem projection (x v : E) (hv : ‖v‖ = 1) : ⟪x,v⟫ ^ 2 ≤ ‖x‖ ^ 2 := by
  have h := abs_real_inner_le_norm x v
  rw [hv, mul_one] at h
  simpa only [sq_abs] using (sq_le_sq₀ (abs_nonneg _) (norm_nonneg x)).mpr h

theorem scalar_rotation (c s t r A B : ℝ) (hc : 0 ≤ c) (hs : 0 ≤ s)
    (ht : 0 ≤ t) (hr : 0 ≤ r) (unit : c^2+s^2=1) (endpoint : t^2+r^2=1)
    (small : A^2+B^2 ≤ 1) (h : s ≤ t*A+r*B) :
    r*s-t*c ≤ B := by
  have hsq := (sq_le_sq₀ hs (hs.trans h)).mpr h
  have rot : (t*A+r*B)^2+(r*A-t*B)^2 = A^2+B^2 := by
    linear_combination (A^2+B^2)*endpoint
  have hz : r*A-t*B ≤ c := by nlinarith
  have h1 := mul_le_mul_of_nonneg_left h hr
  have h2 := mul_le_mul_of_nonneg_left hz ht
  linear_combination h1 + h2 + B*endpoint

theorem endpoint_projection (a b f w : E) (c s r : ℝ)
    (hc : 0 ≤ c) (hs : 0 ≤ s) (hr : 0 ≤ r)
    (hcs : c^2+s^2=1) (hw : ‖w‖=1) (hx : ‖a‖^2+‖b‖^2=1)
    (hf : ‖f‖^2+r^2=1) (last : s ≤ ⟪a,f⟫ + ⟪b,r • w⟫) :
    r*s-‖f‖*c ≤ ⟪b,w⟫ := by
  refine scalar_rotation c s ‖f‖ r ‖a‖ ⟪b,w⟫ hc hs (norm_nonneg _) hr hcs hf ?_ ?_
  · linarith [projection b w hw]
  · rw [real_inner_smul_right] at last
    rw [mul_comm ‖f‖]
    linarith [dot_bound a f]

theorem radius (a b v : E) (c s : ℝ) (hc : 0 ≤ c) (hs : 0 ≤ s)
    (unit : c^2+s^2=1) (hv : ‖v‖=1) (hx : ‖a‖^2+‖b‖^2=1)
    (first : c ≤ ⟪a,v⟫) : ‖b‖ ≤ s := by
  apply (sq_le_sq₀ (norm_nonneg _) hs).mp
  linarith [(sq_le_sq₀ hc (hc.trans first)).mpr first, projection a v hv]

def gap (a b v w : E) (c s : ℝ) : ℝ := ‖a - c • v‖^2 + ‖b - s • w‖^2

theorem gap_identity (a b v w : E) (c s : ℝ)
    (hcs : c^2+s^2=1) (hv : ‖v‖=1) (hw : ‖w‖=1) (hx : ‖a‖^2+‖b‖^2=1) :
    gap a b v w c s = 2*c*(c-⟪a,v⟫)+2*s*(s-⟪b,w⟫) := by
  unfold gap
  simp only [norm_sub_sq_real, real_inner_smul_right, norm_smul, hv, hw, mul_one,
    Real.norm_eq_abs, sq_abs]
  linear_combination hx - hcs

theorem gap_of_projections (a b v w : E) (c s δ : ℝ)
    (hc : 0 ≤ c) (hs : 0 ≤ s) (unit : c^2+s^2=1)
    (hv : ‖v‖=1) (hw : ‖w‖=1) (hx : ‖a‖^2+‖b‖^2=1)
    (first : c ≤ ⟪a,v⟫) (last : s-δ ≤ ⟪b,w⟫) :
    gap a b v w c s ≤ 2*s*δ := by
  rw [gap_identity a b v w c s unit hv hw hx]
  linarith [mul_le_mul_of_nonneg_left first hc, mul_le_mul_of_nonneg_left last hs]

theorem gap_estimate (a b f v w : E) (c s r : ℝ)
    (hc : 0 ≤ c) (hs : 0 ≤ s) (hr : 0 ≤ r) (unit : c^2+s^2=1)
    (hv : ‖v‖=1) (hw : ‖w‖=1) (hx : ‖a‖^2+‖b‖^2=1)
    (hf : ‖f‖^2+r^2=1) (first : c ≤ ⟪a,v⟫)
    (last : s ≤ ⟪a,f⟫ + ⟪b,r • w⟫) :
    gap a b v w c s ≤ 2*s*(‖f‖*c+(1-r)*s) := by
  apply gap_of_projections _ _ _ _ _ _ _ hc hs unit hv hw hx first
  linarith [endpoint_projection a b f w c s r hc hs hr unit hw hx hf last]

theorem gap_zero (a b v w : E) (c s : ℝ) (h : gap a b v w c s ≤ 0) :
    a = c • v ∧ b = s • w := by
  unfold gap at h
  have x := sq_nonneg ‖a-c • v‖
  have y := sq_nonneg ‖b-s • w‖
  constructor
  · exact sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp (by linarith : ‖a-c • v‖^2=0)))
  · exact sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp (by linarith : ‖b-s • w‖^2=0)))

theorem rigid (a b v w : E) (c s : ℝ)
    (hc : 0 ≤ c) (hs : 0 ≤ s) (unit : c^2+s^2=1)
    (hv : ‖v‖=1) (hw : ‖w‖=1) (hx : ‖a‖^2+‖b‖^2=1)
    (first : c ≤ ⟪a,v⟫) (last : s ≤ ⟪b,w⟫) :
    a = c • v ∧ b = s • w := by
  apply gap_zero
  simpa using gap_of_projections a b v w c s 0 hc hs unit hv hw hx first (by simpa)

theorem pair_bound (a b f g : E) (h : ‖a‖^2+‖b‖^2=1)
    (k : ‖f‖^2+‖g‖^2=1) : -1 ≤ ⟪a,f⟫+⟪b,g⟫ ∧ ⟪a,f⟫+⟪b,g⟫ ≤ 1 := by
  have h1 := abs_le.mp (abs_real_inner_le_norm a f)
  have h2 := abs_le.mp (abs_real_inner_le_norm b g)
  constructor <;> nlinarith [sq_nonneg (‖a‖-‖f‖), sq_nonneg (‖b‖-‖g‖)]

theorem arc_lower (u x : ℝ) (h : -1 ≤ x ∧ x ≤ 1) (hu : u ≤ Real.pi)
    (hux : Real.arccos x ≤ u) : Real.cos u ≤ x := by
  simpa only [Real.cos_arccos h.1 h.2] using
    Real.cos_le_cos_of_nonneg_of_le_pi (Real.arccos_nonneg x) hu hux

theorem spherical (a b f v w : E) (u r : ℝ)
    (hu : 0 ≤ u) (hL : u ≤ Real.pi/2) (hr : 0 ≤ r)
    (hv : ‖v‖=1) (hw : ‖w‖=1) (hx : ‖a‖^2+‖b‖^2=1)
    (hf : ‖f‖^2+r^2=1) (first : Real.arccos ⟪a,v⟫ ≤ u)
    (last : Real.arccos (⟪a,f⟫ + ⟪b,r • w⟫) ≤ Real.pi/2-u) :
    gap a b v w (Real.cos u) (Real.sin u) ≤
      2*Real.sin u*(‖f‖*Real.cos u+(1-r)*Real.sin u) := by
  have hπ := Real.pi_pos
  have hc := Real.cos_nonneg_of_mem_Icc (x := u) ⟨by linarith,hL⟩
  have hs := Real.sin_nonneg_of_nonneg_of_le_pi hu (by linarith)
  have unit : Real.cos u ^ 2 + Real.sin u ^ 2 = 1 := by
    linarith [Real.sin_sq_add_cos_sq u]
  apply gap_estimate _ _ _ _ _ _ _ _ hc hs hr unit hv hw hx hf
  · apply arc_lower _ _ _ (by linarith) first
    simpa only [inner_zero_right,add_zero] using
      pair_bound a b v 0 hx (by simp [hv])
  · rw [← Real.cos_pi_div_two_sub u]
    apply arc_lower _ _ _ (by linarith) last
    apply pair_bound _ _ _ _ hx
    simpa only [norm_smul, Real.norm_eq_abs, hw, mul_one, sq_abs] using hf

theorem transfer (t r ε : ℝ) (ht : 0 ≤ t) (hr : 0 ≤ r) (unit : t^2+r^2=1)
    (success : 1-ε ≤ r^2) : 1-r ≤ t ∧ t ≤ Real.sqrt ε := by
  constructor
  · nlinarith [mul_nonneg ht hr]
  · exact Real.le_sqrt_of_sq_le (by linarith)

theorem tube (a b f v w : E) (u r ε : ℝ)
    (hu : 0 ≤ u) (hL : u ≤ Real.pi/2) (hr : 0 ≤ r)
    (hv : ‖v‖=1) (hw : ‖w‖=1) (hx : ‖a‖^2+‖b‖^2=1)
    (hf : ‖f‖^2+r^2=1) (first : Real.arccos ⟪a,v⟫ ≤ u)
    (last : Real.arccos (⟪a,f⟫ + ⟪b,r • w⟫) ≤ Real.pi/2-u)
    (success : 1-ε ≤ r^2) :
    gap a b v w (Real.cos u) (Real.sin u) ≤
      2*Real.sin u*(Real.cos u+Real.sin u)*Real.sqrt ε := by
  obtain ⟨hr1,he⟩ := transfer ‖f‖ r ε (norm_nonneg _) hr hf success
  have hc := Real.cos_nonneg_of_mem_Icc (x := u) ⟨by linarith,hL⟩
  have hs := Real.sin_nonneg_of_nonneg_of_le_pi hu (by linarith)
  apply (spherical a b f v w u r hu hL hr hv hw hx hf first last).trans
  rw [mul_assoc (2*Real.sin u), add_mul]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  linarith [mul_le_mul_of_nonneg_left he hc, mul_le_mul_of_nonneg_left (hr1.trans he) hs]

theorem exact_transfer (a b f v w : E) (u r : ℝ)
    (hu : 0 ≤ u) (hL : u ≤ Real.pi/2) (hr : 0 ≤ r)
    (hv : ‖v‖=1) (hw : ‖w‖=1) (hx : ‖a‖^2+‖b‖^2=1)
    (hf : ‖f‖^2+r^2=1) (first : Real.arccos ⟪a,v⟫ ≤ u)
    (last : Real.arccos (⟪a,f⟫ + ⟪b,r • w⟫) ≤ Real.pi/2-u)
    (success : 1 ≤ r^2) :
    a = Real.cos u • v ∧ b = Real.sin u • w := by
  apply gap_zero
  simpa using tube a b f v w u r 0 hu hL hr hv hw hx hf first last (by rw [sub_zero]; exact success)

omit [InnerProductSpace ℝ E] in
theorem split_bound (x y : E) : ‖x+y‖^2 ≤ 2*(‖x‖^2+‖y‖^2) := by
  have h := (sq_le_sq₀ (norm_nonneg _) (add_nonneg (norm_nonneg x) (norm_nonneg y))).mpr
    (norm_add_le x y)
  nlinarith [sq_nonneg (‖x‖-‖y‖)]

theorem dynamics (a b da db v w : E) (C : E →ₗ[ℝ] E) (c s : ℝ)
    (hcs : c^2+s^2=1) (iso : ∀ x, ‖C x‖=‖x‖)
    (hda : C da = -b) (hdb : db = C a) :
    ‖C v-w‖^2 ≤ 2*(gap a b v w c s + gap da db v w (-s) c) := by
  have h1 := split_bound (C (da - (-s) • v)) (b - s • w)
  have h2 := split_bound (-C (a - c • v)) (db - c • w)
  have e1 : C (da - (-s) • v) + (b - s • w) = s • (C v-w) := by
    rw [map_sub, map_smul, hda, neg_smul, smul_sub]
    abel
  have e2 : -C (a - c • v) + (db - c • w) = c • (C v-w) := by
    rw [map_sub, map_smul, hdb, smul_sub]
    abel
  rw [e1, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs, iso] at h1
  rw [e2, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs, norm_neg, iso] at h2
  unfold gap
  linear_combination h1 + h2 - ‖C v-w‖^2*hcs

theorem mean_identity (m w : E) (hw : ‖w‖=1) :
    2*(1-⟪m,w⟫) = (1-‖m‖^2)+‖m-w‖^2 := by
  rw [norm_sub_sq_real, hw]
  ring

theorem mean_gap (m w : E) (L D : ℝ) (hL : 0 ≤ L)
    (hw : ‖w‖=1) (cost : D=2*L*(1-⟪m,w⟫)) :
    L*(1-‖m‖^2) ≤ D := by
  rw [cost, mul_comm 2, mul_assoc, mean_identity m w hw]
  exact mul_le_mul_of_nonneg_left (le_add_of_nonneg_right (sq_nonneg _)) hL

/-- Integral identities are assumptions. This estimate keeps the endpoint norm. -/
theorem sharpen (L t r A B d δ z : ℝ)
    (state : A ≤ t+L*(1-r)) (energy : B ≤ A+2*z) (hZ : z ≤ t)
    (motion : d ≤ 2*(A+B)) (mean : L*δ ≤ d) :
    L*δ ≤ 8*t+4*L*(1-r) := by
  linarith

theorem budget (L t r A B d δ z ε : ℝ) (hL : 0 ≤ L) (ht : 0 ≤ t) (hr : 0 ≤ r)
    (endpoint : t^2+r^2=1) (success : 1-ε ≤ r^2)
    (state : A ≤ t+L*(1-r)) (energy : B ≤ A+2*z) (hZ : z ≤ t)
    (motion : d ≤ 2*(A+B)) (mean : L*δ ≤ d) :
    L*δ ≤ (8+4*L)*Real.sqrt ε := by
  obtain ⟨hrt,hte⟩ := transfer t r ε ht hr endpoint success
  have h := sharpen L t r A B d δ z state energy hZ motion mean
  linarith [mul_le_mul_of_nonneg_left (hrt.trans hte) hL]

theorem unavoidable (L ε δ : ℝ) (hL : 0 ≤ L) (he : 0 ≤ ε) (hd : 0 ≤ δ)
    (bound : L*δ ≤ (8+4*L)*Real.sqrt ε) :
    (L*δ/(8+4*L))^2 ≤ ε := by
  apply (Real.le_sqrt (by positivity) he).mp
  rw [div_le_iff₀ (by positivity)]
  linarith

theorem pair_disparity (x y : E) (hx : ‖x‖=1) (hy : ‖y‖=1) :
    ‖x-y‖^2 = 2*(1-⟪x,y⟫) := by
  rw [norm_sub_sq_real,hx,hy]
  ring

theorem finite_mean {ι : Type*} [Fintype ι] (q : ι → ℝ) (x : ι → E)
    (hq : ∑ i, q i = 1) :
    1-‖∑ i, q i • x i‖^2 = ∑ i, ∑ j, q i*q j*(1-⟪x i,x j⟫) := by
  rw [← real_inner_self_eq_norm_sq]
  simp only [sum_inner, inner_sum, real_inner_smul_left, real_inner_smul_right, mul_sub,
    mul_one, mul_assoc, sum_sub_distrib, ← mul_sum, hq]
  congr 1
  apply sum_congr rfl
  intro i _
  congr 1
  apply sum_congr rfl
  intro j _
  rw [real_inner_comm]

theorem finite_spread {ι : Type*} [Fintype ι] (q : ι → ℝ) (x : ι → E)
    (hq : ∑ i, q i = 1) (unit : ∀ i, ‖x i‖=1) :
    2*(1-‖∑ i, q i • x i‖^2) = ∑ i, ∑ j, q i*q j*‖x i-x j‖^2 := by
  rw [finite_mean q x hq,mul_sum]
  apply sum_congr rfl
  intro i _
  rw [mul_sum]
  apply sum_congr rfl
  intro j _
  rw [pair_disparity (x i) (x j) (unit i) (unit j)]
  ring

/-- E' minus E is controlled by the derivative of the angular overlap. -/
theorem rate (a b da db v w : E) (c s : ℝ)
    (unit : ‖a‖^2+‖b‖^2=1) (speed : ‖da‖^2+‖db‖^2 ≤ 1) :
    gap da db v w (-s) c - gap a b v w c s ≤
      -2*((-s)*⟪da,v⟫+c*⟪db,w⟫-c*⟪a,v⟫-s*⟪b,w⟫) +
      (s^2-c^2)*(‖v‖^2-‖w‖^2) := by
  unfold gap
  simp only [norm_sub_sq_real, real_inner_smul_right, norm_smul, mul_pow,
    Real.norm_eq_abs, sq_abs, neg_sq]
  linear_combination speed - unit

theorem constant_speed (a b : E) (C : E →ₗ[ℝ] E) (da db : E)
    (unit : ‖a‖^2+‖b‖^2=1) (iso : ∀ x, ‖C x‖=‖x‖)
    (hda : C da = -b) (hdb : db = C a) :
    ‖da‖^2+‖db‖^2=1 := by
  rw [← iso da,hda,hdb,iso,norm_neg,add_comm]
  exact unit

theorem final_estimate (m w f v : E) (L r A B d ε : ℝ)
    (hL : 0 ≤ L) (hr : 0 ≤ r) (hv : ‖v‖=1) (hw : ‖w‖=1)
    (endpoint : ‖f‖^2+r^2=1) (success : 1-ε ≤ r^2)
    (state : A ≤ ‖f‖+L*(1-r)) (energy : B ≤ A+2*⟪f,v⟫)
    (motion : d ≤ 2*(A+B)) (cost : d=2*L*(1-⟪m,w⟫)) :
    L*(1-‖m‖^2) ≤ (8+4*L)*Real.sqrt ε := by
  refine budget L ‖f‖ r A B d _ ⟪f,v⟫ ε hL (norm_nonneg _) hr endpoint
    success state energy ?_ motion (mean_gap m w L d hL hw cost)
  simpa only [hv, mul_one] using dot_bound f v

#print axioms dot_bound
#print axioms projection
#print axioms scalar_rotation
#print axioms endpoint_projection
#print axioms radius
#print axioms gap_identity
#print axioms gap_of_projections
#print axioms gap_estimate
#print axioms gap_zero
#print axioms rigid
#print axioms pair_bound
#print axioms arc_lower
#print axioms spherical
#print axioms transfer
#print axioms tube
#print axioms exact_transfer
#print axioms split_bound
#print axioms dynamics
#print axioms mean_identity
#print axioms mean_gap
#print axioms sharpen
#print axioms budget
#print axioms unavoidable
#print axioms pair_disparity
#print axioms finite_mean
#print axioms finite_spread
#print axioms rate
#print axioms constant_speed
#print axioms final_estimate

end
end Arc330
