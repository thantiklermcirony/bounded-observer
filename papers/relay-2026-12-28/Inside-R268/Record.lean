import Mathlib.Analysis.SpecialFunctions.Trigonometric.InverseDeriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.ArctanDeriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.NoncommRing
import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.LinearAlgebra.Matrix.Rank
import InsideKernel.Law
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.InnerProductSpace.PiL2
open Set
open scoped RealInnerProductSpace
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record268
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


/- R268. Algebra for Shell.md and Meeting.md. The spectral limits are on paper. -/
section Shell
open Real
variable {p B M b z c m a d v w r X Y : ℝ}

theorem angular_data (B M : ℝ) :
    (sin (B+M) + sin (B-M))/2 = sin B * cos M ∧
    (sin (B+M) - sin (B-M))/2 = cos B * sin M := by
  rw [sin_add, sin_sub]
  constructor <;> ring

theorem admissible (B M p : ℝ) :
    p*(1-p-(sin B*cos M)^2) - (cos B*sin M)^2*(1-p) =
    (p-sin M^2)*(cos B^2-p) := by
  simp only [mul_pow, show cos B^2=1-sin B^2 by linarith [sin_sq_add_cos_sq B],
    show cos M^2=1-sin M^2 by linarith [sin_sq_add_cos_sq M]]
  ring

theorem speed_support (B M w v : ℝ)
    (h : (w-cos B*sin M)^2+v^2*(1-w^2)=(sin B*cos M)^2) :
    (sin B^2-v^2)*(1-w^2)=(cos B*w-sin M)^2 := by
  linear_combination -h + (sin M^2-w^2) * (sin_sq_add_cos_sq B) - (sin B)^2 * (sin_sq_add_cos_sq M)

theorem velocity_discriminant (B M v : ℝ) :
    (cos B*sin M)^2-(1-v^2)*((cos B*sin M)^2+v^2-(sin B*cos M)^2)
    = (sin B^2-v^2)*(cos M^2-v^2) := by
  simp only [mul_pow, show cos B^2=1-sin B^2 by linarith [sin_sq_add_cos_sq B],
    show cos M^2=1-sin M^2 by linarith [sin_sq_add_cos_sq M]]
  ring

theorem stationary_quadratic (B M v w : ℝ)
    (h : (w-cos B*sin M)^2+v^2*(1-w^2)=(sin B*cos M)^2) :
    ((1-v^2)*w-cos B*sin M)^2 = (sin B^2-v^2)*(cos M^2-v^2) := by
  rw [← velocity_discriminant]
  linear_combination (1-v^2)*h

/- X = sqrt(z^2-v^2), Y = either sign of sqrt(b^2-v^2).
   w = sin omega. The next two equalities are the original unsquared equations. -/
theorem lifted_roots {E P D Q : ℝ}
    (hr : r^2=1-v^2) (hr0 : r≠0) (hb : b≠0) (hz : z≠0)
    (e : sin E=m/r) (e' : cos E=X/r)
    (k : sin P=v*m/(z*r)) (k' : cos P=X/(z*r))
    (f : sin D=Y/r) (f' : cos D=c/r)
    (l : sin Q=Y/(b*r)) (l' : cos Q=v*c/(b*r)) :
    sin (E+D) = b*z*sin (P+Q)+c*m ∧
    b*z*cos (P+Q)=v*cos (E+D) := by
  rw [sin_add,sin_add,cos_add,cos_add,e,e',k,k',f,f',l,l']
  constructor
  · field_simp
    linear_combination -c*m*hr
  · field_simp

theorem paired_action (E D P Q v : ℝ) :
    ((E+D-v*(P+Q))+(E-D-v*(P-Q)))/2 = E-v*P := by ring

theorem discrete_shell {E P M : ℝ} (h : cos E=cos M*cos P) :
    (sin E)^2 - (cos M*sin P)^2 = sin M^2 := by
  simp only [sin_sq E,h,mul_pow,sin_sq P,sin_sq M]
  ring

theorem observable_shell {E P M v : ℝ} (h : cos E=cos M*cos P)
    (k : cos M*sin P=v*sin E) :
    (1-v^2)*sin E^2=sin M^2 ∧ sin E-v*(cos M*sin P)=(1-v^2)*sin E := by
  have q := discrete_shell h
  rw [k] at q
  constructor
  · linear_combination q
  · rw [k]
    ring

theorem different_curvature {v M : ℝ} (hv : v≠0)
    (h : 0<cos M^2) (hs : sin M≠0) : 1-v^2/cos M^2 < 1-v^2 := by
  have ht : cos M^2 < 1 := by nlinarith [sq_pos_of_ne_zero hs, sin_sq_add_cos_sq M]
  have e : v^2 < v^2/cos M^2 := by
    rw [lt_div_iff₀ h]
    exact mul_lt_of_lt_one_right (sq_pos_of_ne_zero hv) ht
  linarith

theorem contrast_identity (B M v : ℝ) :
    cos B^2*(cos M^2-v^2)-sin M^2*(sin B^2-v^2) =
    (1-v^2)*(cos M^2-sin B^2) := by
  simp only [show cos B^2=1-sin B^2 by linarith [sin_sq_add_cos_sq B],
    show cos M^2=1-sin M^2 by linarith [sin_sq_add_cos_sq M]]
  ring

theorem trace_overlap {e g q C p : ℝ}
    (h : (1-2*g) - 2*C*(1-g-e)=p-(1-p)*(2*q-1)) :
    C*(1-g-e)=(1-p)*q-g := by
  linear_combination -h / 2

theorem visibility (C p b z v : ℝ) (h : z≠0)
    (hC : C*(z^2-b^2)=(1-p)*((z^2-v^2)/z^2)-(b^2-v^2)) :
    (1-C)*(z^2-b^2)*z^2=(p-(1-z^2))*(z^2-v^2) := by
  field_simp at hC
  linear_combination -hC

theorem opposite_weights (f g : ℝ) :
    (f-g)*(f+g)=f^2-g^2 := by ring

theorem three_endpoints (x y z a b c : ℝ) (h0 : a+b+c=0)
    (h1 : a*x+b*y+c*z=0) (h2 : a*x^2+b*y^2+c*z^2=0)
    (xy : x≠y) (xz : x≠z) (yz : y≠z) :
    a=0 ∧ b=0 ∧ c=0 := by
  have ha : a*(x-y)*(x-z)=0 := by
    linear_combination h2-(y+z)*h1+y*z*h0
  have hb : b*(y-z)=0 := by
    have a0 := (mul_eq_zero.mp ((mul_eq_zero.mp ha).resolve_right (sub_ne_zero.mpr xz))).resolve_right (sub_ne_zero.mpr xy)
    linear_combination h1-z*h0-(x-z)*a0
  have b0 := (mul_eq_zero.mp hb).resolve_right (sub_ne_zero.mpr yz)
  have a0 : a*(x-z)=0 := by linear_combination h1-z*h0-(y-z)*b0
  have ea := (mul_eq_zero.mp a0).resolve_right (sub_ne_zero.mpr xz)
  exact ⟨ea,b0,by linarith⟩
end Shell

section Detection
theorem separate_arms (x y : ℝ) :
    (1+x)*(1+y)+(1-x)*(1-y)=2*(1+x*y) ∧
    (1+x)*(1-y)+(1-x)*(1+y)=2*(1-x*y) := by
  constructor <;> ring

theorem parity_moments (x y : ℝ) :
    ((1+x)*(1+y)-(1-x)*(1+y)+(1+x)*(1-y)-(1-x)*(1-y))/4=x ∧
    ((1+x)*(1+y)-(1-x)*(1+y)-(1+x)*(1-y)+(1-x)*(1-y))/4=x*y := by
  constructor <;> ring

end Detection

section Clock
open Real

def action (v r x : ℝ) : ℝ :=
  arcsin (sin x/r) - v * arcsin (v*tan x/r)

theorem arc_scale {x u : ℝ} (hu : 0<u) (h : 1-x^2=u^2) :
    HasDerivAt arcsin (1/u) x := by
  have h1 : x≠-1 := by rintro rfl; nlinarith
  have h2 : x≠1 := by rintro rfl; nlinarith
  simpa only [h, Real.sqrt_sq hu.le] using hasDerivAt_arcsin h1 h2

theorem clockDerivative {v r x : ℝ} (hr : 0<r) (h : r^2=1-v^2)
    (hc : 0<cos x) (hv : v^2<cos x^2) :
    HasDerivAt (action v r) (√(cos x^2-v^2)/cos x) x := by
  let y := √(cos x^2-v^2)
  have hy : 0 < y := sqrt_pos.mpr (by linarith)
  have ys : y^2=cos x^2-v^2 := sq_sqrt (by linarith)
  have e : 1-(sin x/r)^2=(y/r)^2 := by
    field_simp
    nlinarith [sin_sq_add_cos_sq x]
  have k : 1-(v*tan x/r)^2=(y/(r*cos x))^2 := by
    rw [tan_eq_sin_div_cos]
    field_simp
    linear_combination cos x^2*h - v^2*(sin_sq_add_cos_sq x) - ys
  have A := (arc_scale (div_pos hy hr) e).comp x ((hasDerivAt_sin x).div_const r)
  have P := (arc_scale (div_pos hy (mul_pos hr hc)) k).comp x
    (((hasDerivAt_tan hc.ne').const_mul v).div_const r)
  change HasDerivAt (action v r) (y/cos x) x
  convert A.sub (P.const_mul v) using 1
  · rfl
  · field_simp
    nlinarith

theorem normalized_clock_slow {v r M : ℝ} (hr : 0<r) (h : r^2=1-v^2)
    (hM : 0<M) (hM' : M<π/2) (hz : v≠0) (hv : v^2<cos M^2) :
    action v r M / M < r := by
  have H : ∀ x ∈ Icc 0 M, HasDerivAt (action v r) (√(cos x^2-v^2)/cos x) x := by
    intro x hx
    have hp := cos_pos_of_mem_Ioo (x:=M) ⟨by linarith [Real.pi_pos], hM'⟩
    have he := cos_le_cos_of_nonneg_of_le_pi hx.1 (by linarith [Real.pi_pos] : M ≤ π) hx.2
    exact clockDerivative hr h (by linarith) (by nlinarith)
  obtain ⟨x,hx,eq⟩ := exists_hasDerivAt_eq_slope (action v r)
    (fun t => √(cos t^2-v^2)/cos t) hM
    (fun t ht => (H t ht).continuousAt.continuousWithinAt)
    (fun t ht => H t ⟨ht.1.le,ht.2.le⟩)
  have hc : 0 < cos x := cos_pos_of_mem_Ioo
    ⟨by linarith [hx.1, Real.pi_pos],by linarith [hx.2]⟩
  have e := cos_le_cos_of_nonneg_of_le_pi hx.1.le (by linarith [Real.pi_pos] : M ≤ π) hx.2.le
  have hp := cos_pos_of_mem_Ioo (x:=M) ⟨by linarith [Real.pi_pos], hM'⟩
  have hs := sin_pos_of_pos_of_lt_pi hx.1 (by linarith [hx.2,Real.pi_pos])
  have hd := different_curvature hz (sq_pos_of_ne_zero hc.ne') hs.ne'
  have h0 : action v r 0 = 0 := by simp [action]
  rw [h0,sub_zero,sub_zero] at eq
  rw [← eq,div_lt_iff₀ hc]
  have ht : v^2/cos x^2 > v^2 := by linarith
  rw [gt_iff_lt, lt_div_iff₀ (sq_pos_of_ne_zero hc.ne')] at ht
  apply Real.sqrt_lt' (mul_pos hr hc) |>.mpr
  rw [mul_pow,h]
  nlinarith
end Clock

end

#print axioms angular_data
#print axioms admissible
#print axioms speed_support
#print axioms velocity_discriminant
#print axioms stationary_quadratic
#print axioms lifted_roots
#print axioms paired_action
#print axioms discrete_shell
#print axioms observable_shell
#print axioms different_curvature
#print axioms contrast_identity
#print axioms trace_overlap
#print axioms visibility
#print axioms opposite_weights
#print axioms three_endpoints
#print axioms separate_arms
#print axioms parity_moments
#print axioms arc_scale
#print axioms clockDerivative
#print axioms normalized_clock_slow
end Record268
