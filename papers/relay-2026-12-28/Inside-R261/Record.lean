import Mathlib.Analysis.Calculus.Deriv.MeanValue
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
open scoped RealInnerProductSpace
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record261
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


/- Algebra for one lost direction. A and d are the two survival factors,
   B is the target. -/
theorem blend_range (A d B : ℝ) (hb : 0 < B)
    (ha : B ≤ A) (hd : B ≤ d) (h1 : A < 1) (h2 : d < 1)
    (h3 : A*d ≤ B) :
    0 ≤ (A-B)*(d-B)/(B*(1-d)*(1-A)) ∧
    (A-B)*(d-B)/(B*(1-d)*(1-A)) ≤ 1 := by
  have den : 0 < B*(1-d)*(1-A) := by
    exact mul_pos (mul_pos hb (by linarith)) (by linarith)
  constructor
  · exact div_nonneg (mul_nonneg (by linarith) (by linarith)) den.le
  · apply (div_le_iff₀ den).2
    nlinarith [mul_nonneg (show 0 ≤ 1-B by linarith) (sub_nonneg.mpr h3)]

theorem blend_trace (A d B t : ℝ)
    (h : B*(1-d)*(1-A)*t=(A-B)*(d-B)) :
    B*(A+d+(1-d)*(1-A)*t)=B^2+A*d := by
  linear_combination h

theorem blend_det (A d u v : ℝ) (h : u+v=1) :
    A*(1-(1-d)*u)*(1-(1-d)*v)-A*(1-d)^2*u*v=A*d := by
  linear_combination A*(d-1)*h

theorem blend_other (A d B : ℝ) (hb : 0 < B) (ha : B ≤ A)
    (hd : B ≤ d) (hc : A*d ≤ B) :
    B ≤ A*d/B ∧ A*d/B ≤ 1 := by
  exact ⟨(le_div_iff₀ hb).2 (mul_le_mul ha hd hb.le (by linarith)),
    (div_le_iff₀ hb).2 (by linarith)⟩

theorem cap_sum {ι : Type} [Fintype ι] [DecidableEq ι] (h : ι → ℝ) (H K : ℝ)
    (heavy : Finset ι) (hlarge : ∀ i ∈ heavy, H ≤ h i)
    (hsmall : ∀ i ∉ heavy, h i ≤ H)
    (hbal : ∑ i ∈ heavyᶜ, h i = (K - heavy.card)*H) :
    (∑ i, min (h i) H) = K*H := by
  classical
  rw [← Finset.sum_add_sum_compl heavy]
  have a : ∑ i ∈ heavy, min (h i) H = ∑ _i ∈ heavy, H :=
    Finset.sum_congr rfl fun i hi => min_eq_right (hlarge i hi)
  have b : ∑ i ∈ heavyᶜ, min (h i) H = ∑ i ∈ heavyᶜ, h i :=
    Finset.sum_congr rfl fun i hi => min_eq_left (hsmall i (Finset.mem_compl.mp hi))
  rw [a,b,hbal,Finset.sum_const,nsmul_eq_mul]
  ring

theorem tail_obstruction (K k H h : ℝ) (hk : k < K)
    (hcost : (K-k)*H ≤ h) : H ≤ h/(K-k) := by
  rw [le_div_iff₀ (by linarith : 0 < K-k)]
  linarith

theorem capped_target (D k t tail : ℝ) (h : D*t ≤ k*t+tail) :
    (D-k)*t ≤ tail := by linarith

theorem vacuum_limit (p q k : ℝ) (hp : p ≤ q) (hk : 1 ≤ k) :
    p+(1-p)/k ≤ q+(1-q)/k := by
  have hn : 0 < k := by linarith
  field_simp
  nlinarith [mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr hk)]

/- Unitary two-port plus one directional shift. Real components. -/
theorem norm_conservation (c s x y : ℝ) (h : c^2+s^2=1) :
    (c*x+s*y)^2+(s*x-c*y)^2=x^2+y^2 := by
  linear_combination (x^2+y^2)*h

theorem shifted_square (s x y : ℝ) (hs : s^2=21/25) :
    4*(x^2+y^2)-((8*x/5+s*y)^2+(s*x-y/10)^2)=
      3/5*(x-5*s*y/2)^2 := by
  linear_combination (-x^2-19*y^2/4)*hs

theorem norm_at_four (s x y : ℝ) (hs : s^2=21/25) :
    (8*x/5+s*y)^2+(s*x-y/10)^2 ≤ 4*(x^2+y^2) := by
  nlinarith [shifted_square s x y hs, sq_nonneg (x-5*s*y/2)]

theorem tilt_trace (c s z w : ℝ) (h : c^2+s^2=1) :
    (z*c)^2+2*s^2+(w*c)^2=2+(z^2+w^2-2)*c^2 := by
  linear_combination 2*h

theorem tilt_det (c s z w : ℝ) (h : c^2+s^2=1) (hw : z*w=1) :
    (z*c)*(-w*c)-s*s= -1 := by
  linear_combination -h-c^2*hw

theorem second_tilt (b : ℝ) (h : b^2-3*b/5=1) (hb : 0 ≤ b) :
    b < 27/20 := by
  by_contra! h'
  nlinarith

theorem launch (x y : ℝ) : 4*x^2 + y^2/4 ≤ 4*(x^2+y^2) := by
  nlinarith [sq_nonneg y]

theorem charge_hit (L t x : ℕ) (h : 2*L+t ≤ 2*x) :
    (16:ℝ)^L*4^t ≤ 16^x := by
  have h' := pow_le_pow_right₀ (show (1:ℝ) ≤ 4 by norm_num) h
  rw [pow_add,pow_mul,pow_mul] at h'
  norm_num at h'
  exact h'

theorem cumulative (W hit : ℕ → ℝ) (unit : ℝ)
    (step : ∀ t, W (t+1) + unit * hit t ≤ W t) (n : ℕ) :
    W n + unit * ∑ i ∈ Finset.range n, hit i ≤ W 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ,mul_add]
    linarith [step n]

theorem all_arrivals (W hit : ℕ → ℝ) (L : ℕ)
    (start : W 0 ≤ 1) (pos : ∀ t, 0 ≤ W t)
    (step : ∀ t, W (t+1) + (16:ℝ)^L/4 * hit t ≤ W t) (n : ℕ) :
    ∑ i ∈ Finset.range n, hit i ≤ 4/(16:ℝ)^L := by
  rw [le_div_iff₀ (by positivity : (0:ℝ)<16^L)]
  linarith [cumulative W hit _ step n,pos n]

theorem arrival_parity (t L x : ℕ) (hs : x < L+t)
    (ha : L+(t+1) ≤ x+1) : False := by omega

theorem left_vector (s x y : ℝ) (hs : s^2=21/25) :
    4*(2*x/5+s*y)+(40*s/21)/4*(s*x-2*y/5) =
       2*(x+40*s/21*y) := by
  linear_combination (10*x/21)*hs

theorem derivative_at_four (d : ℝ) (h : (1+1/4)*d=(2/5)*(1+1/16)) :
    d=17/50 ∧ 1/4-2*d/2= -9/100 ∧ 2-16/5+4*d=4/25 := by
  constructor
  · linarith
  constructor <;> linarith

theorem residual_base : 2*(729/800:ℝ)^200 < 1/10000000 := by norm_num

theorem exponential_tail (q : ℝ) (hq : 0 ≤ q) (hs : q ≤ 1/10000000)
    (L : ℕ) (hl : 1 ≤ L) : (L:ℝ)*q^L ≤ 1/10000000 := by
  induction L, hl using Nat.le_induction with
  | base => simpa using hs
  | succ n hn ih =>
    have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn
    rw [Nat.cast_succ,pow_succ]
    have hmul : ((n:ℝ)+1)*q ≤ n := by nlinarith
    nlinarith [mul_le_mul_of_nonneg_right hmul (pow_nonneg hq n)]

theorem two_readings (x y u v : ℝ)
    (h : 1 ≤ x+y) (hx : x ≤ u+10*v) (hy : y ≤ 6*v) :
    1/17 ≤ u ∨ 1/17 ≤ v := by
  by_contra! bad
  linarith

theorem signal (a r value : ℝ) (h : 1/17 ≤ value)
    (h1 : value ≤ a+r) (h2 : r ≤ 1/100) : 1/25 ≤ a := by linarith

theorem lower_exponent (P X L : ℝ)
    (hx : 0 < X) (hl : 0 < L)
    (h : (1/25)^2 ≤ X*(200*L)*(20*L)^2*P) :
    1/(50000000*L^3*X) ≤ P := by
  rw [div_le_iff₀ (by positivity : 0 < 50000000*L^3*X)]
  linarith

end

#print axioms blend_range
#print axioms blend_trace
#print axioms blend_det
#print axioms blend_other
#print axioms cap_sum
#print axioms tail_obstruction
#print axioms capped_target
#print axioms vacuum_limit
#print axioms norm_conservation
#print axioms shifted_square
#print axioms norm_at_four
#print axioms tilt_trace
#print axioms tilt_det
#print axioms second_tilt
#print axioms launch
#print axioms charge_hit
#print axioms cumulative
#print axioms all_arrivals
#print axioms arrival_parity
#print axioms left_vector
#print axioms derivative_at_four
#print axioms residual_base
#print axioms exponential_tail
#print axioms two_readings
#print axioms signal
#print axioms lower_exponent
end Record261
