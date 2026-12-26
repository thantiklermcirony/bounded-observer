import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Module

namespace ContactEnergy
noncomputable section
open scoped InnerProductSpace

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

def mean (H : V →ₗ[ℝ] V) (x : V) := ⟪x,H x⟫_ℝ
def fluctuation (H : V →ₗ[ℝ] V) (x : V) := H x - mean H x • x
def sigma (H : V →ₗ[ℝ] V) (x : V) := ‖fluctuation H x‖

theorem orthogonal (H : V →ₗ[ℝ] V) (x : V) (hx : ‖x‖ = 1) :
    ⟪x,fluctuation H x⟫_ℝ = 0 := by
  rw [fluctuation,inner_sub_right,real_inner_smul_right,real_inner_self_eq_norm_sq,hx]
  simp [mean]

theorem residual (x y : V) (hx : ‖x‖ = 1) (hy : ‖y‖ = 1)
    {c : ℝ} (overlap : ⟪x,y⟫_ℝ = c) :
    ‖y - c • x‖ = Real.sqrt (1-c^2) := by
  have sqr : ‖y - c • x‖^2 = 1-c^2 := by
    rw [← real_inner_self_eq_norm_sq,inner_sub_left,inner_sub_right,inner_sub_right,
        real_inner_smul_right,real_inner_smul_left,real_inner_smul_left,
        real_inner_smul_right,real_inner_comm x y,overlap,
        real_inner_self_eq_norm_sq,real_inner_self_eq_norm_sq,hx,hy]
    ring
  rw [← sqr,Real.sqrt_sq (norm_nonneg _)]

theorem difference (H : V →ₗ[ℝ] V) (symm : H.IsSymmetric) (x y : V)
    (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) {c : ℝ} (overlap : ⟪x,y⟫_ℝ = c) :
    c*(mean H x - mean H y) =
    ⟪x-c • y,fluctuation H y⟫_ℝ - ⟪fluctuation H x,y-c • x⟫_ℝ := by
  rw [inner_sub_left,inner_sub_right,real_inner_smul_left,real_inner_smul_right,
      real_inner_comm x (fluctuation H x),orthogonal H x hx,orthogonal H y hy]
  rw [fluctuation,fluctuation,inner_sub_left,inner_sub_right,
      real_inner_smul_left,real_inner_smul_right,overlap,symm x y]
  ring

/- The absolute overlap also handles opposite real signs. In the real
   representation of complex modes use a phase-aligned target. -/
theorem contact (H : V →ₗ[ℝ] V) (symm : H.IsSymmetric) (x y : V)
    (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) {c : ℝ} (overlap : ⟪x,y⟫_ℝ = c) :
    |c| * |mean H x - mean H y| ≤
      (sigma H x + sigma H y) * Real.sqrt (1-c^2) := by
  have opposite : ⟪y,x⟫_ℝ = c := by rw [real_inner_comm,overlap]
  rw [← abs_mul,difference H symm x y hx hy overlap]
  apply le_trans (abs_sub _ _)
  apply le_trans (add_le_add (abs_real_inner_le_norm _ _) (abs_real_inner_le_norm _ _))
  rw [residual x y hx hy overlap,residual y x hy hx opposite]
  unfold sigma
  exact le_of_eq (by ring)

theorem aligned (H : V →ₗ[ℝ] V) (symm : H.IsSymmetric) (x y : V)
    (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) {c : ℝ} (hc : 0 ≤ c) (overlap : ⟪x,y⟫_ℝ = c) :
    c * |mean H x - mean H y| ≤
      (sigma H x + sigma H y) * Real.sqrt (1-c^2) := by
  simpa only [abs_of_nonneg hc] using contact H symm x y hx hy overlap

theorem transport (H : V →ₗ[ℝ] V) (U : V →ₗᵢ[ℝ] V)
    (comm : ∀ x, H (U x) = U (H x)) (x : V) :
    mean H (U x) = mean H x ∧ sigma H (U x) = sigma H x := by
  have m : mean H (U x) = mean H x := by
    rw [mean, comm, U.inner_map_map]
    rfl
  refine ⟨m, ?_⟩
  unfold sigma fluctuation
  rw [comm,m,← U.map_smul,← U.map_sub,U.norm_map]

theorem transition (H : V →ₗ[ℝ] V) (symm : H.IsSymmetric) (U : V →ₗᵢ[ℝ] V)
    (comm : ∀ x, H (U x) = U (H x)) (x y : V) (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) :
    |⟪U x,y⟫_ℝ| * |mean H x - mean H y| ≤
      (sigma H x + sigma H y) * Real.sqrt (1-⟪U x,y⟫_ℝ^2) := by
  obtain ⟨m,s⟩ := transport H U comm x
  simpa only [m,s] using contact H symm (U x) y (by rw [U.norm_map,hx]) hy rfl

/- Saturation for every normalized pair by the projection away from x.
   Nonparallel, nonorthogonal pairs attain a strictly positive bound. -/
def away (x : V) : V →ₗ[ℝ] V where
  toFun y := y - ⟪x,y⟫_ℝ • x
  map_add' y z := by rw [inner_add_right]; module
  map_smul' a y := by rw [real_inner_smul_right]; simp; module

theorem awaySymmetric (x : V) : (away x).IsSymmetric := by
  intro y z
  change ⟪y - ⟪x,y⟫_ℝ • x,z⟫_ℝ = ⟪y,z - ⟪x,z⟫_ℝ • x⟫_ℝ
  rw [inner_sub_left,inner_sub_right,real_inner_smul_left,real_inner_smul_right,
      real_inner_comm x y,mul_comm]

theorem sharp (x y : V) (hx : ‖x‖ = 1) (hy : ‖y‖ = 1)
    {c : ℝ} (overlap : ⟪x,y⟫_ℝ = c) :
    |c| * |mean (away x) x - mean (away x) y| =
      (sigma (away x) x + sigma (away x) y) * Real.sqrt (1-c^2) := by
  have z : away x x = 0 := by
    change x - ⟪x,x⟫_ℝ • x = 0
    rw [real_inner_self_eq_norm_sq,hx,one_pow,one_smul,sub_self]
  have m : mean (away x) x = 0 := by rw [mean,z,inner_zero_right]
  have a : sigma (away x) x = 0 := by
    rw [sigma,fluctuation,z,m,zero_smul,sub_zero,norm_zero]
  have b : mean (away x) y = 1-c^2 := by
    change ⟪y,y-⟪x,y⟫_ℝ • x⟫_ℝ = _
    rw [inner_sub_right,real_inner_smul_right,real_inner_self_eq_norm_sq,
        real_inner_comm x y,overlap,hy]
    ring
  have r : fluctuation (away x) y = -c • (x-c • y) := by
    rw [fluctuation,b]
    change y-⟪x,y⟫_ℝ • x - (1-c^2) • y = _
    rw [overlap]
    module
  have opp : ⟪y,x⟫_ℝ = c := by rw [real_inner_comm,overlap]
  have nn : 0 ≤ 1-c^2 := by
    have s := abs_real_inner_le_norm x y
    rw [overlap,hx,hy,one_mul] at s
    nlinarith [sq_abs c,abs_nonneg c]
  rw [a,m,b,zero_sub,abs_neg,abs_of_nonneg nn,zero_add,sigma,r,norm_smul,
      Real.norm_eq_abs,abs_neg,residual y x hy hx opp,mul_assoc,← sq,Real.sq_sqrt nn]

/- The complex version works directly with the modulus of the overlap. -/
open scoped ComplexConjugate
variable {W : Type*} [NormedAddCommGroup W] [InnerProductSpace ℂ W]

def expect (H : W →ₗ[ℂ] W) (x : W) := (⟪x,H x⟫_ℂ).re
def center (H : W →ₗ[ℂ] W) (x : W) := H x - (expect H x : ℂ) • x

theorem complexOrthogonal (H : W →ₗ[ℂ] W) (symm : H.IsSymmetric) (x : W) (hx : ‖x‖ = 1) :
    ⟪x,center H x⟫_ℂ = 0 := by
  have m : (expect H x : ℂ) = ⟪x,H x⟫_ℂ :=
    Complex.conj_eq_iff_re.mp (by rw [inner_conj_symm,symm x x])
  rw [center,inner_sub_right,inner_smul_right,inner_self_eq_norm_sq_to_K,hx,m]
  simp

theorem complexResidual (x y : W) (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) :
    ‖y - ⟪x,y⟫_ℂ • x‖ = Real.sqrt (1-‖⟪x,y⟫_ℂ‖^2) := by
  have a : RCLike.re ⟪y,⟪x,y⟫_ℂ • x⟫_ℂ = ‖⟪x,y⟫_ℂ‖^2 := by
    rw [inner_smul_right,← inner_conj_symm y x, Complex.mul_conj,Complex.normSq_eq_norm_sq]
    exact Complex.ofReal_re _
  have b : ‖y-⟪x,y⟫_ℂ • x‖^2 = 1-‖⟪x,y⟫_ℂ‖^2 := by
    rw [norm_sub_sq (𝕜 := ℂ),a,norm_smul,hx,hy]
    ring
  rw [← b,Real.sqrt_sq (norm_nonneg _)]

theorem complexContact (H : W →ₗ[ℂ] W) (symm : H.IsSymmetric) (x y : W)
    (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) :
    ‖⟪x,y⟫_ℂ‖ * |expect H x - expect H y| ≤
      (‖center H x‖ + ‖center H y‖) * Real.sqrt (1-‖⟪x,y⟫_ℂ‖^2) := by
  have diff : ⟪x,y⟫_ℂ * ((expect H x-expect H y : ℝ) : ℂ) =
      ⟪x-⟪y,x⟫_ℂ • y,center H y⟫_ℂ - ⟪center H x,y-⟪x,y⟫_ℂ • x⟫_ℂ := by
    have z : ⟪center H x,x⟫_ℂ = 0 := by
      rw [← inner_conj_symm,complexOrthogonal H symm x hx,map_zero]
    rw [inner_sub_left, inner_sub_right,inner_smul_left,inner_smul_right,z,
        complexOrthogonal H symm y hy,center,center,inner_sub_left,inner_sub_right,
        inner_smul_left,inner_smul_right,Complex.conj_ofReal,symm x y,Complex.ofReal_sub]
    ring
  have cn : ‖⟪y,x⟫_ℂ‖ = ‖⟪x,y⟫_ℂ‖ := by rw [← inner_conj_symm y x,Complex.norm_conj]
  rw [← Real.norm_eq_abs,← Complex.norm_real,← norm_mul,diff]
  apply le_trans (norm_sub_le _ _)
  apply le_trans (add_le_add (norm_inner_le_norm _ _) (norm_inner_le_norm _ _))
  rw [complexResidual x y hx hy,complexResidual y x hy hx,cn]
  exact le_of_eq (by ring)

theorem complexTransport (H : W →ₗ[ℂ] W) (U : W →ₗᵢ[ℂ] W)
    (comm : ∀ x, H (U x) = U (H x)) (x : W) :
    expect H (U x) = expect H x ∧ ‖center H (U x)‖ = ‖center H x‖ := by
  have m : expect H (U x) = expect H x := by
    rw [expect, comm, U.inner_map_map]
    rfl
  refine ⟨m, ?_⟩
  unfold center
  rw [comm,m,← U.map_smul,← U.map_sub,U.norm_map]

theorem complexTransition (H : W →ₗ[ℂ] W) (symm : H.IsSymmetric) (U : W →ₗᵢ[ℂ] W)
    (comm : ∀ x, H (U x) = U (H x)) (x y : W) (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) :
    ‖⟪U x,y⟫_ℂ‖ * |expect H x - expect H y| ≤
      (‖center H x‖ + ‖center H y‖) * Real.sqrt (1-‖⟪U x,y⟫_ℂ‖^2) := by
  obtain ⟨m,s⟩ := complexTransport H U comm x
  simpa only [m,s] using complexContact H symm (U x) y (by rw [U.norm_map,hx]) hy

theorem probabilityBound (H : W →ₗ[ℂ] W) (symm : H.IsSymmetric) (U : W →ₗᵢ[ℂ] W)
    (comm : ∀ x, H (U x) = U (H x)) (x y : W) (hx : ‖x‖ = 1) (hy : ‖y‖ = 1)
    (p : ℝ) (measured : p = ‖⟪U x,y⟫_ℂ‖^2) :
    p * ((expect H x - expect H y)^2 + (‖center H x‖ + ‖center H y‖)^2) ≤
      (‖center H x‖ + ‖center H y‖)^2 := by
  have h := complexTransition H symm U comm x y hx hy
  have sqr := pow_le_pow_left₀ (mul_nonneg (norm_nonneg _) (abs_nonneg _)) h 2
  have b := norm_inner_le_norm (𝕜 := ℂ) (U x) y
  rw [U.norm_map,hx,hy,one_mul] at b
  have nn : 0 ≤ 1-‖⟪U x,y⟫_ℂ‖^2 :=
    sub_nonneg.mpr (by simpa using pow_le_pow_left₀ (norm_nonneg _) b 2)
  rw [mul_pow,mul_pow,sq_abs,Real.sq_sqrt nn] at sqr
  rw [measured]
  linarith only [sqr]

end
end ContactEnergy

#print axioms ContactEnergy.orthogonal
#print axioms ContactEnergy.residual
#print axioms ContactEnergy.difference
#print axioms ContactEnergy.contact
#print axioms ContactEnergy.aligned
#print axioms ContactEnergy.transport
#print axioms ContactEnergy.transition
#print axioms ContactEnergy.awaySymmetric
#print axioms ContactEnergy.sharp
#print axioms ContactEnergy.complexOrthogonal
#print axioms ContactEnergy.complexResidual
#print axioms ContactEnergy.complexContact
#print axioms ContactEnergy.complexTransport
#print axioms ContactEnergy.complexTransition
#print axioms ContactEnergy.probabilityBound
