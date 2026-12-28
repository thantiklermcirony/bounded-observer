import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! R351. Accumulated errors, a launch-only bound and a two-bit return criterion.
All probabilities refer to normalized pure states with coherent evolution.
An incorrect record is the whole wrong subspace, not one of its coordinates. -/

namespace Error351
noncomputable section

section Circuit

variable {E F : Type*} [NormedAddCommGroup E] [NormedAddCommGroup F]

def run (G : ℕ → E → E) (x : E) : ℕ → E
  | 0 => x
  | t+1 => G t (run G x t)

/-- Only the error on the ideal trajectory enters. The noisy map is nonexpansive.
    The supplied error bounds need hold only through the specified horizon. -/
theorem hybrid (G H : ℕ → E → E) (x y : E) (ε : ℕ → ℝ) (n : ℕ)
    (contract : ∀ i < n, ∀ u v, ‖H i u - H i v‖ ≤ ‖u - v‖)
    (gate : ∀ i < n, ‖H i (run G x i) - G i (run G x i)‖ ≤ ε i) :
    ‖run H y n - run G x n‖ ≤ ‖y - x‖ + ∑ i ∈ Finset.range n, ε i := by
  induction n with
  | zero => simp [run]
  | succ n ih =>
    have prior := ih (fun i hi => contract i (Nat.lt_succ_of_lt hi))
      (fun i hi => gate i (Nat.lt_succ_of_lt hi))
    rw [run, run, Finset.sum_range_succ, ← add_assoc]
    refine le_trans (norm_sub_le_norm_sub_add_norm_sub _ (H n (run G x n)) _) ?_
    exact add_le_add ((contract n (Nat.lt_succ_self n) _ _).trans prior)
      (gate n (Nat.lt_succ_self n))

/-- Read out a forbidden subspace at the end. No independence assumption. -/
theorem record (G H : ℕ → E → E) (x y : E) (ε : ℕ → ℝ) (n : ℕ)
    (contract : ∀ i < n, ∀ u v, ‖H i u - H i v‖ ≤ ‖u - v‖)
    (gate : ∀ i < n, ‖H i (run G x i) - G i (run G x i)‖ ≤ ε i)
    (bad : E → F) (read : ∀ u v, ‖bad u - bad v‖ ≤ ‖u-v‖)
    (ideal : bad (run G x n) = 0) :
    ‖bad (run H y n)‖ ≤ ‖y-x‖ + ∑ i ∈ Finset.range n, ε i ∧
    ‖bad (run H y n)‖ ^ 2 ≤ (‖y-x‖ + ∑ i ∈ Finset.range n, ε i)^2 := by
  have h := (read (run H y n) (run G x n)).trans (hybrid G H x y ε n contract gate)
  rw [ideal,sub_zero] at h
  exact ⟨h,pow_le_pow_left₀ (norm_nonneg _) h 2⟩

/-- R350 has 2 records × forward and inverse × 3 words × 2 mixer occurrences.
    Absorb fixed isometries between occurrences into the corresponding stages. -/
theorem both_records (G H : ℕ → E → E) (x : E) (ε : ℝ)
    (iso : ∀ i < 24, Isometry (H i))
    (gate : ∀ i < 24, ‖H i (run G x i) - G i (run G x i)‖ ≤ ε)
    (bad : E → F) (read : ∀ u v, ‖bad u - bad v‖ ≤ ‖u-v‖)
    (ideal : bad (run G x 24) = 0) :
    ‖bad (run H x 24)‖ ^ 2 ≤ (24 * ε)^2 := by
  have h := (record G H x x (fun _ => ε) 24 (fun i hi u v => by
    rw [← dist_eq_norm, (iso i hi).dist_eq, dist_eq_norm]) gate bad read ideal).2
  simpa only [sub_self,norm_zero,zero_add,Finset.sum_const,Finset.card_range,nsmul_eq_mul,
    Nat.cast_ofNat] using h

end Circuit

section Circle

/-- The norm gap for two points on the unit circle grows at most linearly
    under taking a power. -/
theorem power_gap {z w : ℂ} (hz : ‖z‖ = 1) (hw : ‖w‖ = 1) (n : ℕ) :
    ‖z^n - w^n‖ ≤ (n:ℝ) * ‖z-w‖ := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ,pow_succ,Nat.cast_succ,add_mul,one_mul]
    have h : z^n*z - w^n*w = (z^n-w^n)*z + w^n*(z-w) := by ring
    rw [h]
    refine le_trans (norm_add_le _ _) ?_
    rw [norm_mul,norm_mul,norm_pow,hz,hw,one_pow,mul_one,one_mul]
    exact add_le_add ih le_rfl

theorem circle_sum {z : ℂ} (hz : ‖z‖ = 1) :
    z.re^2 + z.im^2 = 1 := by
  have h := Complex.sq_norm z
  rw [hz,one_pow,Complex.normSq_apply] at h
  simpa only [sq] using h.symm

theorem cubic {z : ℂ} (hz : ‖z‖ = 1) :
    (z^3).re = z.re * (4 * z.re^2 - 3) := by
  rw [pow_succ, pow_two]
  simp only [Complex.mul_re,Complex.mul_im]
  linear_combination (-3*z.re) * circle_sum hz

/-- The pair contains lengths of the two parts of a normalized state.
    The amplified probability is the square of the real sixth-power coordinate. -/
def amplified (x : ℝ) : ℝ := (x*(4*x^2-3))^2

theorem sixth {z : ℂ} (hz : ‖z‖ = 1) :
    amplified (z^2).re = (z^6).re^2 := by
  have h : ‖z^2‖ = 1 := by rw [norm_pow,hz,one_pow]
  rw [show (6:ℕ) = 2*3 by rfl,pow_mul,cubic h]
  rfl

theorem binary {z w : ℂ} (hz : ‖z‖ = 1) (hw : ‖w‖ = 1)
    (fixed : amplified (w^2).re = 0 ∨ amplified (w^2).re = 1) :
    |amplified (z^2).re - amplified (w^2).re| ≤ (6 * ‖z-w‖)^2 := by
  rw [sixth hw] at fixed
  rw [sixth hz,sixth hw]
  have h : ‖z^6-w^6‖ ≤ 6 * ‖z-w‖ := by simpa using power_gap hz hw 6
  rcases fixed with zero|one
  · have zw := sq_eq_zero_iff.mp zero
    have r := (Complex.abs_re_le_norm (z^6-w^6)).trans h
    rw [Complex.sub_re,zw,sub_zero] at r
    rw [zero,sub_zero,abs_of_nonneg (sq_nonneg _)]
    simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg _) r 2
  · have wz := circle_sum (z := w^6) (by rw [norm_pow,hw,one_pow])
    have zz := circle_sum (z := z^6) (by rw [norm_pow,hz,one_pow])
    have iw : (w^6).im = 0 := sq_eq_zero_iff.mp (by linarith)
    have r := (Complex.abs_im_le_norm (z^6-w^6)).trans h
    rw [Complex.sub_im,iw,sub_zero] at r
    rw [one,show (z^6).re^2 - 1 = -(z^6).im^2 by linarith,abs_neg,
      abs_of_nonneg (sq_nonneg _)]
    simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg _) r 2

end Circle

section Preparation

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (A : E →ₗᵢ[ℂ] E)

/-- For a self-adjoint isometry these are the lengths of its ± components.
    For any linear isometry the coordinates recover the real part of its return. -/
def lengths (u : E) : ℂ := ⟨‖u+A u‖/2,‖u-A u‖/2⟩

def response (u : E) : ℝ := (inner ℂ u (A u)).re

theorem lengths_unit {u : E} (hu : ‖u‖ = 1) : ‖lengths A u‖ = 1 := by
  have h := parallelogram_law_with_norm ℂ u (A u)
  rw [A.norm_map,hu] at h
  have q := Complex.sq_norm (lengths A u)
  rw [lengths,Complex.normSq_mk] at q
  have q1 : ‖lengths A u‖^2 = 1 := by unfold lengths; nlinarith
  exact (sq_eq_one_iff.mp q1).resolve_right (by linarith [norm_nonneg (lengths A u)])

theorem recover (u : E) : (lengths A u ^ 2).re = response A u := by
  rw [pow_two,Complex.mul_re]
  change (‖u + A u‖/2)*(‖u + A u‖/2) - (‖u - A u‖/2)*(‖u - A u‖/2) =
    RCLike.re (inner ℂ u (A u))
  rw [← sq,← sq, div_pow, div_pow, norm_add_sq (𝕜 := ℂ),norm_sub_sq (𝕜 := ℂ)]
  ring

theorem lengths_gap (u v : E) : ‖lengths A u - lengths A v‖ ≤ ‖u-v‖ := by
  have bound (x y : E) : (‖x‖-‖y‖)^2 ≤ ‖x-y‖^2 :=
    sq_le_sq.mpr (by rw [abs_of_nonneg (norm_nonneg (x-y))]; exact abs_norm_sub_norm_le x y)
  have hp := bound (u+A u) (v+A v)
  have hm := bound (u-A u) (v-A v)
  rw [show u+A u-(v+A v)=(u-v)+A (u-v) by rw [map_sub]; abel] at hp
  rw [show u-A u-(v-A v)=(u-v)-A (u-v) by rw [map_sub]; abel] at hm
  have h := parallelogram_law_with_norm ℂ (u-v) (A (u-v))
  rw [A.norm_map] at h
  apply le_of_sq_le_sq _ (norm_nonneg _)
  rw [Complex.sq_norm,Complex.normSq_apply,Complex.sub_re,Complex.sub_im]
  simp only [lengths]
  nlinarith

/-- The real return amplitude is the one used by the sign-reflection cubic
    when A is an involution and the preparation is undone by its actual inverse.
    The bound compares launch states only. No operator norm estimate on the mixer. -/
theorem launch {u v : E} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1)
    (fixed : amplified (response A v) = 0 ∨ amplified (response A v) = 1) :
    |amplified (response A u) - amplified (response A v)| ≤ (6*‖u-v‖)^2 := by
  rw [← recover] at fixed
  rw [← recover,← recover]
  refine le_trans (binary (lengths_unit A hu) (lengths_unit A hv) fixed) ?_
  apply pow_le_pow_left₀ (mul_nonneg (by norm_num) (norm_nonneg _))
  exact mul_le_mul_of_nonneg_left (lengths_gap A u v) (by norm_num)

end Preparation

section TwoBits

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

/-- Q is the success projector pulled back through an actual circuit.
    The correct branch alone leaves Q e after copying and reversing. -/
def projective (Q : E →ₗ[ℂ] E) : Prop :=
  (∀ x, Q (Q x) = Q x) ∧ (∀ x y, inner ℂ x (Q y) = inner ℂ (Q x) y)

theorem residual {Q : E →ₗ[ℂ] E} (h : projective Q) {e : E} (he : ‖e‖ = 1) :
    ‖e-Q e‖^2 = 1 - ‖Q e‖^2 := by
  have t : inner ℂ e (Q e) = inner ℂ (Q e) (Q e) := by
    exact (h.2 e (Q e)).symm.trans (congrArg (inner ℂ e) (h.1 e)) |>.symm
  rw [norm_sub_sq (𝕜 := ℂ),he,t,inner_self_eq_norm_sq]
  ring

/-- Both answers right AND the signal restored. Conditioning on a correct first
    answer need not leave the original launch state for the second question. -/
theorem joint {P Q : E →ₗ[ℂ] E} (hp : projective P) (hq : projective Q)
    {e : E} (he : ‖e‖ = 1) {a b : ℝ} (ha : ‖e-P e‖ ≤ a) (hb : ‖e-Q e‖ ≤ b) :
    1 - ‖inner ℂ e (Q (P e))‖^2 ≤ a^2 + b^2 + (a+b)^2 := by
  have d : ‖Q e-P e‖ ≤ a+b := by
    apply le_trans (norm_sub_le_norm_sub_add_norm_sub _ e _)
    rw [norm_sub_rev (Q e),add_comm]
    exact add_le_add ha hb
  have du := pow_le_pow_left₀ (norm_nonneg _) ha 2
  have dv := pow_le_pow_left₀ (norm_nonneg _) hb 2
  have dw := pow_le_pow_left₀ (norm_nonneg _) d 2
  rw [residual hp he] at du
  rw [residual hq he] at dv
  rw [norm_sub_sq (𝕜 := ℂ)] at dw
  rw [hq.2]
  let z := inner ℂ (Q e) (P e)
  change ‖Q e‖^2 - 2*z.re + ‖P e‖^2 ≤ (a+b)^2 at dw
  change 1 - ‖z‖^2 ≤ _
  rw [Complex.sq_norm,Complex.normSq_apply]
  nlinarith [sq_nonneg (1 - z.re),sq_nonneg z.im]

/-- One imperfect prepared ray for both comparisons. Each physical test must
    realize the stated return statistic, including exact reversal of its actual
    operations. No condition is imposed on the mixer on other vectors. -/
theorem two_launch {P Q : E →ₗ[ℂ] E} (hp : projective P) (hq : projective Q)
    {e : E} (he : ‖e‖ = 1)
    (A B : E →ₗᵢ[ℂ] E) {u v : E} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1)
    (fa : amplified (response A v) = 0 ∨ amplified (response A v) = 1)
    (fb : amplified (response B v) = 0 ∨ amplified (response B v) = 1)
    (pa : 1 - ‖P e‖^2 = |amplified (response A u) - amplified (response A v)|)
    (pb : 1 - ‖Q e‖^2 = |amplified (response B u) - amplified (response B v)|) :
    1 - ‖inner ℂ e (Q (P e))‖^2 ≤ 216*‖u-v‖^2 := by
  have h : 0 ≤ 6*‖u-v‖ := mul_nonneg (by norm_num) (norm_nonneg _)
  have a : ‖e - P e‖ ≤ 6*‖u-v‖ := by
    apply le_of_sq_le_sq _ h
    rw [residual hp he,pa]
    exact launch A hu hv fa
  have b : ‖e - Q e‖ ≤ 6*‖u-v‖ := by
    apply le_of_sq_le_sq _ h
    rw [residual hq he,pb]
    exact launch B hu hv fb
  apply le_trans (joint hp hq he a b)
  exact le_of_eq (by ring)

end TwoBits

section Echo

/- Work in the moving frame of the actual mixer. The prepared vector u is fixed
   for both questions. A is either echo after removing its common tick phase. -/
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
open scoped ComplexConjugate

def ray (u : E) : E →ₗ[ℂ] E where
  toFun x := inner ℂ u x • u
  map_add' x y := by rw [inner_add_right,add_smul]
  map_smul' a x := by simp only [inner_smul_right,mul_smul,RingHom.id_apply]

theorem ray_proj {u : E} (hu : ‖u‖ = 1) : projective (ray u) := by
  constructor
  · intro x
    change inner ℂ u (inner ℂ u x • u) • u = inner ℂ u x • u
    rw [inner_smul_right,inner_self_eq_norm_sq_to_K,hu]
    simp
  · intro x y
    change inner ℂ x (inner ℂ u y • u) = inner ℂ (inner ℂ u x • u) y
    rw [inner_smul_left,inner_smul_right,inner_conj_symm,mul_comm]

theorem off_proj {P : E →ₗ[ℂ] E} (hp : projective P) :
    projective (LinearMap.id - P) := by
  constructor
  · intro x
    simp only [LinearMap.sub_apply,LinearMap.id_apply,map_sub,hp.1,sub_self,sub_zero]
  · intro x y
    simp only [LinearMap.sub_apply,LinearMap.id_apply,inner_sub_left,inner_sub_right,hp.2]

def mirror (P : E →ₗ[ℂ] E) := LinearMap.id - (P+P)

def reversible (L : E →ₗ[ℂ] E) : Prop :=
  (∀ x, L (L x) = x) ∧ (∀ x y, inner ℂ x (L y) = inner ℂ (L x) y)

theorem mirror_rev {P : E →ₗ[ℂ] E} (hp : projective P) : reversible (mirror P) := by
  constructor
  · intro x
    simp only [mirror,LinearMap.sub_apply, LinearMap.id_apply,LinearMap.add_apply,
      map_sub,map_add,hp.1]
    abel
  · intro x y
    simp only [mirror,LinearMap.sub_apply,LinearMap.id_apply,LinearMap.add_apply,
      inner_sub_left,inner_sub_right,inner_add_left,inner_add_right,hp.2]

def through (L P : E →ₗ[ℂ] E) := L.comp (P.comp L)

theorem through_rev {L P : E →ₗ[ℂ] E} (hl : reversible L) (hp : reversible P) :
    reversible (through L P) := by
  constructor
  · intro x; simp only [through,LinearMap.comp_apply,hl.1,hp.1]
  · intro x y
    simp only [through,LinearMap.comp_apply]
    rw [hl.2,hp.2,hl.2]

theorem through_proj {L P : E →ₗ[ℂ] E} (hl : reversible L) (hp : projective P) :
    projective (through L P) := by
  constructor
  · intro x; simp only [through,LinearMap.comp_apply,hl.1,hp.1]
  · intro x y
    simp only [through,LinearMap.comp_apply]
    rw [hl.2,hp.2,hl.2]

theorem preserves {L : E →ₗ[ℂ] E} (hl : reversible L) (x : E) : ‖L x‖ = ‖x‖ := by
  apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
  rw [← inner_self_eq_norm_sq (𝕜 := ℂ),← inner_self_eq_norm_sq (𝕜 := ℂ),← hl.2,hl.1]

variable (A : E →ₗᵢ[ℂ] E)

def reflect (u : E) :=
  through A.toLinearMap (through (mirror (ray u)) A.toLinearMap)

theorem self_adjoint (ha : ∀ x, A (A x) = x) : reversible A.toLinearMap := by
  refine ⟨ha,?_⟩
  intro x y
  change inner ℂ x (A y) = inner ℂ (A x) y
  rw [← A.inner_map_map x (A y),ha]

theorem reflect_rev (ha : ∀ x, A (A x) = x) {u : E} (hu : ‖u‖ = 1) :
    reversible (reflect A u) :=
  through_rev (self_adjoint A ha)
    (through_rev (mirror_rev (ray_proj hu)) (self_adjoint A ha))


theorem amplitude (ha : ∀ x, A (A x) = x) {u : E} (hu : ‖u‖ = 1) :
    inner ℂ u (reflect A u u) =
      ((response A u * (4 * response A u^2 - 3) : ℝ) : ℂ) := by
  have real : conj (inner ℂ u (A u)) = inner ℂ u (A u) := by
    rw [inner_conj_symm]
    exact ((self_adjoint A ha).2 u u).symm
  have t : inner ℂ u (A u) = (response A u:ℂ) := by
    have im := congrArg Complex.im real
    rw [Complex.conj_im] at im
    apply Complex.ext
    · rfl
    · rw [Complex.ofReal_im]
      linarith
  simp only [reflect,through,LinearMap.comp_apply,mirror,LinearMap.sub_apply,
    LinearMap.id_apply,LinearMap.add_apply,LinearIsometry.coe_toLinearMap,ray,
    LinearMap.coe_mk,AddHom.coe_mk,map_sub,map_add,map_smul,ha,
    inner_add_right,inner_sub_right,inner_smul_right,inner_self_eq_norm_sq_to_K,hu,t]
  push_cast
  ring

def yes (u : E) := through (reflect A u) (ray u)

theorem yes_proj (ha : ∀ x, A (A x) = x) {u : E} (hu : ‖u‖ = 1) :
    projective (yes A u) := through_proj (reflect_rev A ha hu) (ray_proj hu)

theorem yes_prob (ha : ∀ x, A (A x) = x) {u : E} (hu : ‖u‖ = 1) :
    ‖yes A u u‖^2 = amplified (response A u) := by
  change ‖reflect A u (inner ℂ u (reflect A u u) • u)‖^2 = _
  rw [preserves (reflect_rev A ha hu),amplitude A ha hu,norm_smul,hu,mul_one,
    Complex.norm_real,Real.norm_eq_abs,sq_abs]
  rfl


open Classical in
def correct (u v : E) :=
  if amplified (response A v) = 1 then yes A u else LinearMap.id - yes A u

theorem captured (ha : ∀ x, A (A x) = x) {u v : E} (hu : ‖u‖ = 1)
    (fixed : amplified (response A v) = 0 ∨ amplified (response A v) = 1) :
    projective (correct A u v) ∧
    1 - ‖correct A u v u‖^2 = |amplified (response A u) - amplified (response A v)| := by
  have hp := yes_proj A ha hu
  unfold correct
  rcases fixed with zero | one
  · rw [zero, ite_eq_right zero_ne_one,sub_zero]
    refine ⟨off_proj hp, ?_⟩
    rw [LinearMap.sub_apply,LinearMap.id_apply,residual hp hu,yes_prob A ha hu,
      sub_sub_cancel,abs_of_nonneg (show 0 ≤ amplified (response A u) from sq_nonneg _)]
  · rw [one,ite_eq_left rfl]
    refine ⟨hp,?_⟩
    have h := sq_nonneg ‖u-yes A u u‖
    rw [residual hp hu,yes_prob A ha hu] at h
    rw [yes_prob A ha hu,abs_of_nonpos (by linarith : amplified (response A u) - 1 ≤ 0)]
    ring

/-- After copying both answers and undoing each echo in the actual mixer's
    frame, failure includes wrong records OR failure to reset the signal.
    Neither commutation of A and B nor uniform mixer control is required. -/
theorem echo_pair (B : E →ₗᵢ[ℂ] E) (ha : ∀ x, A (A x) = x) (hb : ∀ x, B (B x) = x)
    {u v : E} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1)
    (fa : amplified (response A v) = 0 ∨ amplified (response A v) = 1)
    (fb : amplified (response B v) = 0 ∨ amplified (response B v) = 1) :
    1 - ‖inner ℂ u (correct B u v (correct A u v u))‖^2 ≤ 216*‖u-v‖^2 := by
  obtain ⟨hp, pa⟩ := captured A ha hu fa
  obtain ⟨hq, pb⟩ := captured B hb hu fb
  exact two_launch hp hq hu A B hu hv fa fb pa pb


end Echo

end
end Error351
#print axioms Error351.hybrid
#print axioms Error351.record
#print axioms Error351.both_records
#print axioms Error351.power_gap
#print axioms Error351.circle_sum
#print axioms Error351.cubic
#print axioms Error351.sixth
#print axioms Error351.binary
#print axioms Error351.lengths_unit
#print axioms Error351.recover
#print axioms Error351.lengths_gap
#print axioms Error351.launch
#print axioms Error351.residual
#print axioms Error351.joint
#print axioms Error351.two_launch
#print axioms Error351.ray_proj
#print axioms Error351.off_proj
#print axioms Error351.mirror_rev
#print axioms Error351.through_rev
#print axioms Error351.through_proj
#print axioms Error351.preserves
#print axioms Error351.self_adjoint
#print axioms Error351.reflect_rev
#print axioms Error351.amplitude
#print axioms Error351.yes_proj
#print axioms Error351.yes_prob
#print axioms Error351.captured
#print axioms Error351.echo_pair
