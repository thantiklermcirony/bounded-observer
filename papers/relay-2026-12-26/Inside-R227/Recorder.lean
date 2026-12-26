import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.LinearAlgebra.StdBasis
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

open Finset Set
namespace Recorder227

abbrev Coord := Fin 4
abbrev E := Coord → ℝ
abbrev Tensor := Coord → Coord → E → ℝ

open scoped Topology
noncomputable section

def axis (i : Coord) : E := Pi.single i 1

def divCol (M : Tensor) (x : E) (b : Coord) : ℝ :=
  ∑ a, fderiv ℝ (M a b) x (axis a)

def Regular (M : Tensor) (x : E) : Prop :=
  ∀ v : Coord → ℝ, (∀ b, ∑ a, M a b x * v a = 0) → ∀ a, v a = 0

theorem div_scale {M N : Tensor} {f : E → ℝ} {x : E}
    (smooth : ∀ a b, DifferentiableAt ℝ (M a b) x)
    (ds : DifferentiableAt ℝ f x)
    (fit : ∀ a b, N a b =ᶠ[𝓝 x] f * M a b) (b : Coord) :
    divCol N x b = f x * divCol M x b +
      ∑ a, M a b x * fderiv ℝ f x (axis a) := by
  unfold divCol
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro a _
  rw [(fit a b).fderiv_eq, fderiv_mul ds (smooth a b)]
  rfl

theorem derivative_zero {M N : Tensor} {f : E → ℝ} {x : E}
    (smooth : ∀ a b, DifferentiableAt ℝ (M a b) x)
    (ds : DifferentiableAt ℝ f x)
    (reg : Regular M x)
    (fit : ∀ a b, N a b =ᶠ[𝓝 x] f * M a b)
    (drift : ∀ b, divCol N x b = f x * divCol M x b) :
    fderiv ℝ f x = 0 := by
  have z := reg (fun a => fderiv ℝ f x (axis a)) (by
    intro b
    have cross := div_scale smooth ds fit b
    rw [drift] at cross
    exact (add_left_cancel (cross.symm.trans (add_zero _).symm)))
  have zero : (fderiv ℝ f x).toLinearMap = 0 := by
    apply (Pi.basisFun ℝ Coord).ext
    intro i
    rw [Pi.basisFun_apply]
    exact z i
  exact ContinuousLinearMap.ext (fun v => DFunLike.congr_fun zero v)

-- The one-dimensional null line supplies the same factor on principal
-- coefficients and drift. The divergence law makes it constant globally.
theorem one_scale {M N : Tensor} {f : E → ℝ} {s : Set E}
    (op : IsOpen s) (conn : IsPreconnected s)
    (smooth : ∀ x ∈ s, ∀ a b, DifferentiableAt ℝ (M a b) x)
    (ds : DifferentiableOn ℝ f s)
    (reg : ∀ x ∈ s, Regular M x)
    (fit : ∀ x ∈ s, ∀ a b, N a b x = f x * M a b x)
    (drift : ∀ x ∈ s, ∀ b, divCol N x b = f x * divCol M x b)
    {x y : E} (hx : x ∈ s) (hy : y ∈ s) : f x=f y := by
  apply op.is_const_of_fderiv_eq_zero conn ds _ hx hy
  intro z hz
  apply derivative_zero (smooth z hz) (ds.differentiableAt (op.mem_nhds hz))
    (reg z hz) _ (drift z hz)
  intro a b
  exact Filter.eventually_of_mem (op.mem_nhds hz) (fun v hv => fit v hv a b)


-- A pointwise common line suffices. No choice of a differentiable
-- normalization is required from the analyst.
theorem single_factor {M N : Tensor} {s : Set E}
    (op : IsOpen s) (conn : IsPreconnected s)
    (sm : ∀ x ∈ s, ∀ a b, DifferentiableAt ℝ (M a b) x)
    (sn : ∀ x ∈ s, ∀ a b, DifferentiableAt ℝ (N a b) x)
    (reg : ∀ x ∈ s, Regular M x)
    (active : ∀ x ∈ s, ∃ a b, M a b x ≠ 0)
    (line : ∀ x ∈ s, ∃ c : ℝ, (∀ a b, N a b x = c*M a b x) ∧
                              (∀ b, divCol N x b = c*divCol M x b))
    {p : E} (hp : p ∈ s) :
    ∃ c : ℝ, ∀ x ∈ s, ∀ a b, N a b x = c*M a b x := by
  classical
  have choosePoint (x : E) : ∃ c : ℝ, x ∈ s →
      (∀ a b, N a b x = c*M a b x) ∧ (∀ b, divCol N x b = c*divCol M x b) := by
    by_cases hx : x ∈ s
    · obtain ⟨c,hc⟩ := line x hx
      exact ⟨c,fun _ => hc⟩
    · exact ⟨0,fun h => (hx h).elim⟩
  let f x := Classical.choose (choosePoint x)
  have fits (x : E) (hx : x ∈ s) := Classical.choose_spec (choosePoint x) hx
  have ds : DifferentiableOn ℝ f s := by
    intro x hx
    obtain ⟨a,b,nz⟩ := active x hx
    have near : ∀ᶠ y in 𝓝 x, M a b y ≠ 0 :=
      (sm x hx a b).continuousAt.eventually_ne nz
    have eq : f =ᶠ[𝓝 x] N a b / M a b := by
      filter_upwards [op.mem_nhds hx,near] with y hy hn
      change f y = N a b y / M a b y
      exact (eq_div_iff hn).mpr ((fits y hy).1 a b).symm
    rw [div_eq_mul_inv] at eq
    have dh := (sn x hx a b).mul ((sm x hx a b).inv nz)
    exact (dh.congr_of_eventuallyEq eq).differentiableWithinAt
  refine ⟨f p,?_⟩
  intro x hx a b
  have unique : f x=f p := one_scale op conn sm ds reg
    (fun y hy => (fits y hy).1) (fun y hy => (fits y hy).2) hx hp
  rw [← unique]
  exact (fits x hx).1 a b


-- Cancellation of a common potential in the divergence identity.
theorem potential_drops (x y a b v : ℝ) (ha : a + v*x=0) (hb : b+v*y=0) :
    x*b-y*a=0 := by
  rw [eq_neg_of_add_eq_zero_left ha,eq_neg_of_add_eq_zero_left hb]
  ring

-- A local time window. Cancellation of the canonical counter force
-- holds with any finite number of windows including the spare channel.
theorem equal_occupations {ι : Type*} [Fintype ι] (w dw : ι → ℝ) (q : ℝ)
    (h : ∑ j, w j=1) (d : ∑ j, dw j=0) :
    (∑ j, w j*q)=q ∧ (∑ j, dw j*q)=0 := by
  rw [← Finset.sum_mul,← Finset.sum_mul,h,d,one_mul,zero_mul]
  exact ⟨rfl,rfl⟩

theorem phase_division (u v k : ℝ) (hu : u ≠ 0) (hk : k ≠ 0) :
    k*v^2/(k*u^2)=(v/u)^2 := by
  field_simp

theorem determinant_scale (t det c : ℝ) (ht : t ≠ 0) (hdet : det ≠ 0) (hc : c ≠ 0) :
    (t/c)/(det/c^4)/c=c^2*(t/det) := by
  field_simp

-- Trace §2, a fixed internal component.
theorem chain_rule (d y l r s : ℝ) :
    y*s+l*(r-d*s)-l*r=(y-d*l)*s := by ring

theorem pressure_trace (d n ell e en : ℝ) (hn : n ≠ 0) :
    ell/n*(n*e-d*n^2*en)=ell*e-d*(ell*n*en) := by
  field_simp

theorem trace_readable (n ell e en d : ℝ) (hn : n ≠ 0) (hl : ell ≠ 0) :
    ell*e-d*(ell*n*en)=0 ↔ n*e-d*n^2*en=0 := by
  rw [← pressure_trace d n ell e en hn,mul_eq_zero]
  simp [div_ne_zero hl hn]

theorem clock_unique (x y r d : ℝ) (h : d ≠ 0)
    (hx : r=d*x) (hy : r=d*y) : x=y :=
  mul_left_cancel₀ h (hx.symm.trans hy)

-- Passive §4, the exact three-value alias and its failure at the fourth.
theorem alias_roots (t : ℝ) :
    (64*t-7)*(t+1)^2-225*t^2=(4*t-1)*(2*t-1)*(8*t-7) := by ring

theorem fourth_value : (57:ℝ)/225-1/4=1/300 := by norm_num

theorem normalize_shift (u b d : ℝ) (hu : u ≠ 0) (hd : d ≠ 0)
    (h : (1+b/u)*d=d) : b=0 := by
  have k : 1+b/u=1 := mul_right_cancel₀ hd (h.trans (one_mul d).symm)
  exact (div_eq_zero_iff.mp (show b/u=0 by linarith)).resolve_right hu

-- Write §§1-5.
theorem shifted_generator (m b a c : ℝ) : (a+c)*m+(b-c*m)=a*m+b := by ring

theorem einstein_space (a b m k v2 accel : ℝ) (speed : v2=k*(a*m+b))
    (driver : accel=k*m/2) : v2-2*a*accel=k*b := by
  rw [speed,driver]
  ring

theorem sound_separation (E b c m : ℝ)
    (h : 3*E+b ≠ 0) (k : 3*E+b-c*m ≠ 0) :
    4*b/(3*(3*E+b))-4*(b-c*m)/(3*(3*E+b-c*m)) =
      4*E*c*m/((3*E+b)*(3*E+b-c*m)) := by
  field_simp
  ring

theorem sound_fraction (E b u : ℝ)
    (h : 3*u*(3*E+b)=4*b) :
    E*(4-12*u)=(E-b)*(4-3*u) := by linarith

theorem affine_intercept (w beta slope a speed2 acc scale : ℝ)
    (hw : w=slope*a+beta) (_hs : slope ≠ 0) (ha : acc ≠ 0)
    (h : speed2*scale=2*a*acc) :
    w-((slope^2*speed2)/(2*slope*acc))*scale=beta := by
  rw [hw]
  field_simp
  linear_combination -slope*h

theorem pointer_bound :
    let nu : ℝ := 1/2000
    let g : ℝ := 1/4
    let B := (9/2)*nu/(4*g^2)+(5/4)*nu/(4*g)
    (g/6+g/12+(2+11/7)*B)^2=961/102400 ∧ (961:ℝ)/102400<1/100 := by
  norm_num


-- A nonzero 13-column minor: injectivity of the remaining columns.
-- The two null vectors have a common scalar on all fourteen entries.
theorem kernel_ratio (L : (Fin 13 → ℝ) →ₗ[ℝ] (Fin 13 → ℝ))
    (inj : Function.Injective L) (b u v : Fin 13 → ℝ)
    (x y : ℝ) (hx : x ≠ 0)
    (fit1 : L u = x • b) (fit2 : L v = y • b) :
    ∃ c : ℝ, y=c*x ∧ v=c • u := by
  refine ⟨y/x, (div_mul_cancel₀ y hx).symm, inj ?_⟩
  rw [fit2,map_smul,fit1,smul_smul,div_mul_cancel₀ y hx]

-- Algebra for the paired standing waves and the comoving inverse.
theorem contrast (weight a b : ℝ) (hw : weight ≠ 0)
    (unit : a^2+b^2=1) :
    (weight*a^2-weight*b^2)/(weight*a^2+weight*b^2)=a^2-b^2 := by
  rw [← mul_add,unit,mul_one,← mul_sub]
  exact mul_div_cancel_left₀ _ hw

theorem dyad (a b : ℝ) : ((a+b)^2-a^2-b^2)/2=a*b := by ring

theorem time_mode (f df v acc : ℝ) (hf : f ≠ 0) (hv : v ≠ 0)
    (mode : df*v+f*acc=0) : df/f= -(acc/v) := by
  field_simp
  linarith

theorem spatial_mode (k l w v u : ℝ) (hu : u ≠ 0)
    (mode : w+l*v+k*u=0) : -(w+l*v)/u=k := by
  apply (div_eq_iff hu).mpr
  linarith

theorem lapse_recovery (volume speed : ℝ) (hv : 0<volume) (hs : 0<speed) :
    (volume/speed^2)*(speed^3/volume)=speed := by field_simp

end
end Recorder227

#print axioms Recorder227.div_scale
#print axioms Recorder227.derivative_zero
#print axioms Recorder227.one_scale
#print axioms Recorder227.single_factor
#print axioms Recorder227.potential_drops
#print axioms Recorder227.equal_occupations
#print axioms Recorder227.phase_division
#print axioms Recorder227.determinant_scale
#print axioms Recorder227.chain_rule
#print axioms Recorder227.pressure_trace
#print axioms Recorder227.trace_readable
#print axioms Recorder227.clock_unique
#print axioms Recorder227.alias_roots
#print axioms Recorder227.fourth_value
#print axioms Recorder227.normalize_shift
#print axioms Recorder227.shifted_generator
#print axioms Recorder227.einstein_space
#print axioms Recorder227.sound_separation
#print axioms Recorder227.sound_fraction
#print axioms Recorder227.affine_intercept
#print axioms Recorder227.pointer_bound
#print axioms Recorder227.kernel_ratio
#print axioms Recorder227.contrast
#print axioms Recorder227.dyad
#print axioms Recorder227.time_mode
#print axioms Recorder227.spatial_mode
#print axioms Recorder227.lapse_recovery
