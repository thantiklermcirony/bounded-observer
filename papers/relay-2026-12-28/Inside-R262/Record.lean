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
namespace Record262
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


/- The last polynomial in the derivative argument for the limiting optimum. -/
def P (c : ℝ) := 8*c^6+16*c^5-12*c^4-12*c^3+2*c+1
def Q (d : ℝ) := 3*d^6-10*d^5-108*d^4-244*d^3-204*d^2-32*d+24
def R (d : ℝ) := Q d / d
def Z (z : ℝ) := 40*z+324*z^2+488*z^3+204*z^4+24*z^6
def ratio (x : ℝ) := (2*x-1)/(1-x)

theorem transform (c : ℝ) (h : c < 1) :
    (1-c)^6*Q (ratio c) = P c := by
  have hn : 1-c ≠ 0 := by linarith
  unfold P Q ratio
  field_simp
  ring

theorem ratio_strict {x y : ℝ} (hxy : x < y) (hy : y < 1) :
    ratio x < ratio y := by
  unfold ratio
  rw [div_lt_div_iff₀ (by linarith : 0 < 1-x) (by linarith : 0 < 1-y)]
  nlinarith

theorem R_zero {c : ℝ} (hc : c < 1) (hp : P c = 0) : R (ratio c) = 0 := by
  have h := transform c hc
  rw [hp] at h
  have hd : 0 < (1-c)^6 := pow_pos (by linarith) _
  unfold R
  rw [(mul_eq_zero.mp h).resolve_left hd.ne',zero_div]

theorem Z_strict {x y : ℝ} (hx : 0 < x) (hxy : x < y) :
    Z x < Z y := by
  unfold Z
  linarith [pow_le_pow_left₀ hx.le hxy.le 2, pow_le_pow_left₀ hx.le hxy.le 3,
    pow_le_pow_left₀ hx.le hxy.le 4,pow_le_pow_left₀ hx.le hxy.le 6]

theorem R_deriv {x : ℝ} (hx : 0 < x) :
    deriv R x=x^4*(15-Z (1/x)) := by
  have d : HasDerivAt Q
      (3*(6*x^5)-10*(5*x^4)-108*(4*x^3)-244*(3*x^2)-204*(2*x)-32) x := by
    unfold Q
    convert (((((((hasDerivAt_pow 6 x).const_mul (3:ℝ)).sub
      ((hasDerivAt_pow 5 x).const_mul 10)).sub
      ((hasDerivAt_pow 4 x).const_mul 108)).sub
      ((hasDerivAt_pow 3 x).const_mul 244)).sub
      ((hasDerivAt_pow 2 x).const_mul 204)).sub
      ((hasDerivAt_id' x).const_mul 32)).add_const 24 using 1
    norm_num
  refine (d.div (hasDerivAt_id' x) hx.ne').deriv.trans ?_
  unfold Q Z
  field_simp
  ring

theorem stationary_R {a b : ℝ} (ha : 0 < a) (hab : a < b)
    (he : R a = R b) : ∃ t ∈ Ioo a b, Z (1/t) = 15 := by
  have hc : ContinuousOn R (Icc a b) := by
    have cp : Continuous Q := by unfold Q; fun_prop
    exact cp.continuousOn.div continuousOn_id (fun x hx => (ha.trans_le hx.1).ne')
  obtain ⟨t,ht,hd⟩ := exists_deriv_eq_zero hab hc he
  have hp : 0 < t := ha.trans ht.1
  rw [R_deriv hp] at hd
  exact ⟨t,ht,by linarith [(mul_eq_zero.mp hd).resolve_left (pow_pos hp 4).ne']⟩

theorem only_two_positive (a b c : ℝ) (ha : 0 < a) (hb : a < b) (hc : b < c)
    (h1 : R a=0) (h2 : R b=0) (h3 : R c=0) : False := by
  obtain ⟨s,hs,es⟩ := stationary_R ha hb (h1.trans h2.symm)
  obtain ⟨t,ht,et⟩ := stationary_R (ha.trans hb) hc (h2.trans h3.symm)
  have hp := ha.trans hs.1
  have hl := one_div_lt_one_div_of_lt hp (hs.2.trans ht.1)
  have h := Z_strict (one_div_pos.mpr ((ha.trans hb).trans ht.1)) hl
  linarith

theorem polynomial_cap (a b c : ℝ) (ha : 1/2 < a) (hb : a < b) (hc : b < c)
    (hd : c < 1) (h1 : P a=0) (h2 : P b=0) (h3 : P c=0) : False := by
  exact only_two_positive (ratio a) (ratio b) (ratio c)
    (div_pos (by linarith) (by linarith)) (ratio_strict hb (hc.trans hd))
    (ratio_strict hc hd) (R_zero (hb.trans (hc.trans hd)) h1)
    (R_zero (hc.trans hd) h2) (R_zero hd h3)

/- Abstract Rolle step. The identities for the two real derivative factors
   and endpoint extensions are explicit hypotheses in this formalization. -/
theorem step_down (u v : ℝ → ℝ) (x y : ℝ) (hx : 1/2 ≤ x)
    (hy : y ≤ 1) (hxy : x < y) (hu : ContinuousOn u (Icc x y))
    (lift : ∀ z ∈ Ioo (1/2:ℝ) 1, deriv u z = 0 → v z = 0)
    (e : u x=u y) : ∃ z ∈ Ioo x y, v z=0 := by
  obtain ⟨z,hz,r⟩ := exists_deriv_eq_zero hxy hu e
  exact ⟨z,hz,lift z ⟨hx.trans_lt hz.1,hz.2.trans_le hy⟩ r⟩

theorem only_one_zero (h f : ℝ → ℝ)
    (ch : ContinuousOn h (Icc (1/2:ℝ) 1)) (cf : ContinuousOn f (Ico (1/2:ℝ) 1))
    (hl : h (1/2)=0) (hr : h 1=0) (fl : f (1/2)=0)
    (dh : ∀ x ∈ Ioo (1/2:ℝ) 1, deriv h x=0 → f x=0)
    (df : ∀ x ∈ Ioo (1/2:ℝ) 1, deriv f x=0 → P x=0)
    (a b : ℝ) (ha : a ∈ Ioo (1/2:ℝ) 1) (hb : b ∈ Ioo (1/2:ℝ) 1)
    (ea : h a=0) (eb : h b=0) (lt : a < b) : False := by
  have hseg : ∀ x y : ℝ, 1/2 ≤ x → y ≤ 1 → ContinuousOn h (Icc x y) :=
    fun _ _ l r => ch.mono (Icc_subset_Icc l r)
  have fseg : ∀ x y : ℝ, 1/2 ≤ x → y < 1 → ContinuousOn f (Icc x y) :=
    fun _ _ l r => cf.mono (fun _ hx => ⟨l.trans hx.1,hx.2.trans_lt r⟩)
  obtain ⟨p,hp,ep⟩ := step_down h f _ _ le_rfl ha.2.le ha.1
    (hseg _ _ le_rfl ha.2.le) dh (hl.trans ea.symm)
  obtain ⟨q,hq,eq⟩ := step_down h f _ _ ha.1.le hb.2.le lt
    (hseg _ _ ha.1.le hb.2.le) dh (ea.trans eb.symm)
  obtain ⟨r,hr',er⟩ := step_down h f _ _ hb.1.le le_rfl hb.2
    (hseg _ _ hb.1.le le_rfl) dh (eb.trans hr.symm)
  have pu := hp.2.trans ha.2
  have qu := hq.2.trans hb.2
  have ql := ha.1.trans hq.1
  obtain ⟨i,hi,ei⟩ := step_down f P _ _ le_rfl pu.le hp.1
    (fseg _ _ le_rfl pu) df (fl.trans ep.symm)
  obtain ⟨j,hj,ej⟩ := step_down f P _ _ hp.1.le qu.le (hp.2.trans hq.1)
    (fseg _ _ hp.1.le qu) df (ep.trans eq.symm)
  obtain ⟨k,hk,ek⟩ := step_down f P _ _ ql.le hr'.2.le (hq.2.trans hr'.1)
    (fseg _ _ ql.le hr'.2) df (eq.trans er.symm)
  exact polynomial_cap i j k hi.1 (hi.2.trans hj.1) (hj.2.trans hk.1)
    (hk.2.trans hr'.2) ei ej ek

theorem unique_optimum (F h f : ℝ → ℝ)
    (cF : ContinuousOn F (Icc (1/2:ℝ) 1))
    (lF : F (1/2)=0) (rF : F 1=0) (some : 0 < F (3/4))
    (dF : ∀ x ∈ Ioo (1/2:ℝ) 1, deriv F x=0 → h x=0)
    (ch : ContinuousOn h (Icc (1/2:ℝ) 1)) (cf : ContinuousOn f (Ico (1/2:ℝ) 1))
    (hl : h (1/2)=0) (hr : h 1=0) (fl : f (1/2)=0)
    (dh : ∀ x ∈ Ioo (1/2:ℝ) 1, deriv h x=0 → f x=0)
    (df : ∀ x ∈ Ioo (1/2:ℝ) 1, deriv f x=0 → P x=0) :
    ∃! x, x ∈ Icc (1/2:ℝ) 1 ∧ ∀ y ∈ Icc (1/2:ℝ) 1, F y ≤ F x := by
  have mid : (3/4:ℝ) ∈ Icc (1/2:ℝ) 1 := by constructor <;> norm_num
  have crit : ∀ x ∈ Icc (1/2:ℝ) 1, (∀ y ∈ Icc (1/2:ℝ) 1, F y ≤ F x) →
      x ∈ Ioo (1/2:ℝ) 1 ∧ h x=0 := by
    intro x hx hmax
    have pp := some.trans_le (hmax _ mid)
    have hi : x ∈ Ioo (1/2:ℝ) 1 := by
      constructor
      · exact lt_of_le_of_ne hx.1 (fun e => by rw [← e,lF] at pp; exact lt_irrefl _ pp)
      · exact lt_of_le_of_ne hx.2 (fun e => by rw [e,rF] at pp; exact lt_irrefl _ pp)
    have hm : IsLocalMax F x := by
      filter_upwards [Icc_mem_nhds hi.1 hi.2] with y hy
      exact hmax y hy
    exact ⟨hi,dF _ hi hm.deriv_eq_zero⟩
  obtain ⟨x,hx,hmax⟩ := isCompact_Icc.exists_isMaxOn ⟨_,mid⟩ cF
  have hx' : ∀ y ∈ Icc (1/2:ℝ) 1, F y ≤ F x := fun _ hy => hmax hy
  refine ⟨x,⟨hx,hx'⟩,?_⟩
  rintro y ⟨hy,hy'⟩
  obtain ⟨ix,ex⟩ := crit x hx hx'
  obtain ⟨iy,ey⟩ := crit y hy hy'
  have one := only_one_zero h f ch cf hl hr fl dh df
  exact le_antisymm (le_of_not_gt (one _ _ ix iy ex ey)) (le_of_not_gt (one _ _ iy ix ey ex))

/- Matrix and scalar identities for the two-way step and the angular measure. -/
theorem partial_shift {S : Type} [Ring S] (A B U V : S)
    (rows : A*U+B*V=1) (cross : V*A=0) : A*U*A=A := by
  have h := congrArg (fun x => x*A) rows
  rw [add_mul,one_mul,mul_assoc B,cross,mul_zero,add_zero] at h
  exact h

theorem complementary {S : Type} [Ring S] (A B U V : S)
    (rows : A*U+B*V=1) (cross : U*B=0) : A*U*(A*U)=A*U := by
  have h := congrArg (fun x => A*U*x) rows
  rw [mul_add,mul_one,← mul_assoc (A*U) B V,mul_assoc A U B,cross,mul_zero,zero_mul,
    add_zero] at h
  exact h

theorem polarization_norm (c s a b : ℝ) (h : c^2+s^2=1) :
    (c*a+s*b)^2+(s*a-c*b)^2=a^2+b^2 := by
  linear_combination (a^2+b^2)*h

theorem transfer_polynomial (a c q t : ℂ)
    (h₁ : t*(1-q*a)=c*(1-a^2)) (h₂ : t^2*q=a) :
    c^2*q*(1-a^2)^2=a*(1-q*a)^2 := by
  calc
    _ = q*(c*(1-a^2))^2 := by ring
    _ = _ := by rw [← h₁]; linear_combination (1-q*a)^2*h₂

theorem two_peaks (a : ℂ) :
    (1/2:ℂ)^2*(1-a^2)^2-a*(1-a)^2=(1-a)^4/4 := by ring

theorem angles (X S J : ℝ) (hx : 1 ≤ X)
    (hS : 0 ≤ S) (hu : S ≤ 1)
    (hJ : J*(4*X^2-S)=4*X*(X-1)+(8*X+1)*S) :
    0 ≤ J ∧ J ≤ 3 := by
  have d : 0 < 4*X^2-S := by nlinarith
  have n : 0 ≤ 4*X*(X-1)+(8*X+1)*S := by
    have a : 0 ≤ X-1 := by linarith
    have b : 0 ≤ X := by linarith
    positivity
  have p : (8*X+1)*S ≤ 8*X+1 := by nlinarith
  constructor
  · exact nonneg_of_mul_nonneg_left (hJ.symm ▸ n) d
  · apply le_of_mul_le_mul_right _ d
    nlinarith

theorem arc_test (c u v : ℝ) (hu : 0 ≤ u) (hv : 0 < v)
    (hc : 0 < c) (hw : v^2=1-c^2*(1-u^2)) :
    (v ≤ 2*c*u ↔ 1-c^2 ≤ 3*c^2*u^2) := by
  have hp : 0 ≤ 2*c*u := by positivity
  constructor
  · intro h
    nlinarith [pow_le_pow_left₀ hv.le h 2]
  · intro h
    by_contra! bad
    nlinarith [mul_pos (sub_pos.mpr bad) (add_pos_of_pos_of_nonneg hv hp)]

theorem damping_bound (r : ℝ) (hr : 1 < r) (b : ℝ)
    (hb : r*(1+b)=r^2+b/r^2) : b ≤ r := by
  have hr0 : 0 < r := by linarith
  field_simp at hb
  have h : (r^2+r+1)*b=r^3 := by
    apply mul_left_cancel₀ (show r-1≠0 by linarith)
    linarith
  apply le_of_mul_le_mul_left _ (show 0 < r^2+r+1 by positivity)
  nlinarith

theorem zero_product (s c t p b w : ℂ)
    (hw : s*t*w^2+c*(1+t)*w-s=0) :
    (p+w*b)*(s*t*p-(s*t*w+c*(1+t))*b)=s*t*p^2-c*(1+t)*p*b-s*b^2 := by
  linear_combination -b^2*hw

theorem scaled_cubic (a b m : ℝ) (ha : a^2=3*b^2-16*m) :
    (a^3-3*a*b^2)/8+2*m*a=0 ∧
      (3*a^2*b-b^3)/8+2*m*b=b^3-4*m*b := by
  constructor
  · linear_combination a/8*ha
  · linear_combination 3*b/8*ha

theorem smooth_join (p m : ℝ) (h : 3*p^2=16*m) :
    2*m*p-p^3/8=p^3-4*m*p := by
  linear_combination -3*p/8*h

theorem schur_identity (a b d x : ℝ) (ha : 0 < a) :
    a*x^2+2*b*x+d=(d-b^2/a)+a*(x+b/a)^2 := by
  field_simp
  ring

theorem critical_constants (J : ℝ) (hj : 0 < J) :
    (4/3)*(J/2)=2*J/3 ∧
    (4*(J/2)-(3/2*(J/2))^2/(J/2))/4=7*J/32 := by
  constructor
  · ring
  · field_simp
    ring

theorem lifetime_sector (c A B : ℝ) (hc : 0 < c) (h : B < A) :
    (A+B)/2-(A-B)/(2*c)<(A+B)/2+(A-B)/(2*c) := by
  linarith [div_pos (sub_pos.mpr h) (show 0 < 2*c by positivity)]

theorem threshold_plus (m p : ℝ) (h : 3*p^2=16*m) :
    2*m*p-p^3/8=4*m*p/3 ∧
    2*m*p^3/3-3*p^5/40=(4*m*p/3)*p^2/5 := by
  constructor
  · linear_combination -p/24*h
  · linear_combination -p^3/40*h

theorem two_time_det (B D r : ℝ) :
    (r^2*(1+B^2))*(r^2*D^2)-(r^2*B*D)^2 = r^4*D^2 := by ring

theorem first_only (c s : ℝ) : c*(-s)+s*c=0 := by ring

theorem two_time_read (B D x y : ℝ) (hd : 0 < D)
    (hx : x=0) (hy : B*x+D*y=0) : x=0 ∧ y=0 := by
  rw [hx,mul_zero,zero_add] at hy
  exact ⟨hx,(mul_eq_zero.mp hy).resolve_left hd.ne'⟩

theorem earliest_sign (r : ℝ) :
    (1-r)*(1+r^2)-2*r*r=1-r-r^2-r^3 := by ring

theorem earliest_unique : ∃! r : ℝ, 0 ≤ r ∧ 1-r-r^2-r^3=0 := by
  let g := fun r : ℝ => 1-r-r^2-r^3
  have one : ∀ a b : ℝ, 0 ≤ a → a < b → g a = 0 → g b = 0 → False := by
    intro a b ha hb h1 h2
    unfold g at h1 h2
    linarith [pow_le_pow_left₀ ha hb.le 2,pow_le_pow_left₀ ha hb.le 3]
  have h : ContinuousOn g (Icc (0:ℝ) 1) := by unfold g; fun_prop
  obtain ⟨r,hr,he⟩ := intermediate_value_Icc' (by norm_num : (0:ℝ) ≤ 1) h
      (show (0:ℝ) ∈ Icc (g 1) (g 0) by unfold g; constructor <;> norm_num)
  refine ⟨r,⟨hr.1,he⟩,?_⟩
  rintro y ⟨hy,ey⟩
  exact le_antisymm (le_of_not_gt (fun hl => one r y hr.1 hl he ey))
      (le_of_not_gt (fun hl => one y r hy hl ey he))

theorem source_power (m : ℕ) (h : 0 < m) : 3+2*(2*m-1)=4*m+1 := by omega

theorem successive_power (j : ℕ) :
    (j+1)*(j+3)=j*(j+2)+(3+2*j) := by ring

/- Two placements, two time bins. An unknown common mixing scale cancels. -/
theorem overlap_rows (c s u v : ℝ) (h : c^2+s^2=1) :
    c*(u*c+v*s)+s*(u*s-v*c)=u ∧
    (u*c+v*s)^2+(u*s-v*c)^2=u^2+v^2 := by
  constructor
  · linear_combination u*h
  · linear_combination (u^2+v^2)*h

theorem overlap_reduction (c s n d : ℝ) (hc : 0 < c) (hs : 0 < s)
    (h : d*((n*s^2*c^2)^2+(s*c^3)^2)=(n*s^2*c^2)^2) :
    d*c^2=n^2*s^2*(1-d) := by
  apply mul_left_cancel₀ (show s^2*c^4≠0 by positivity)
  linear_combination h

theorem eliminate_coin (c s n m d e : ℝ) (hc : 0 < c)
    (h : d*c^2=n^2*s^2*(1-d)) (k : e*c^2=m^2*s^2*(1-e)) :
    n^2*e*(1-d)=m^2*d*(1-e) := by
  apply mul_left_cancel₀ (show c^2 ≠ 0 by positivity)
  linear_combination n^2*(1-d)*k - m^2*(1-e)*h

theorem four_bins (c s d e : ℝ) (hc : 0 < c)
    (h : d*c^2=9*s^2*(1-d)) (k : e*c^2=25*s^2*(1-e)) :
    9*e*(1-d)=25*d*(1-e) := by
  apply mul_left_cancel₀ (show c^2 ≠ 0 by positivity)
  linear_combination 9*(1-d)*k - 25*(1-e)*h

theorem common_gain (x y g : ℝ) (hg : 0 < g) :
    g*x/(g*x+g*y)=x/(x+y) := by
  rw [← mul_add,mul_div_mul_left _ _ hg.ne']

theorem radius_error (a : ℝ) (h : a^2 ≤ 12*(7/1000)^2) :
    a+a^2/2 < 1/40 := by
  have b : a < 243/10000 := by
    by_contra! hn
    nlinarith
  linarith

def E (d e : ℝ) := 9*e*(1-d)-25*d*(1-e)

theorem rectangle (d e x y : ℝ)
    (hd : 0 ≤ x) (hx : x ≤ d) (he : e ≤ y) (hy : y ≤ 1) :
    E d e ≤ E x y := by
  unfold E
  nlinarith [mul_nonneg (sub_nonneg.mpr hx) (show 0 ≤ 25-16*y by linarith),
    mul_nonneg (sub_nonneg.mpr he) (show 0 ≤ 9+16*d by linarith)]

theorem sign_control : E (1/2) (25/34)=0 ∧ E (1/10) (1/2)=14/5 ∧
    E (1/10+1/20) (1/2-1/20)=69/50 := by
  unfold E
  norm_num

end

#print axioms transform
#print axioms ratio_strict
#print axioms R_zero
#print axioms Z_strict
#print axioms R_deriv
#print axioms stationary_R
#print axioms only_two_positive
#print axioms polynomial_cap
#print axioms step_down
#print axioms only_one_zero
#print axioms unique_optimum
#print axioms partial_shift
#print axioms complementary
#print axioms polarization_norm
#print axioms transfer_polynomial
#print axioms two_peaks
#print axioms angles
#print axioms arc_test
#print axioms damping_bound
#print axioms zero_product
#print axioms scaled_cubic
#print axioms smooth_join
#print axioms schur_identity
#print axioms critical_constants
#print axioms lifetime_sector
#print axioms threshold_plus
#print axioms two_time_det
#print axioms first_only
#print axioms two_time_read
#print axioms earliest_sign
#print axioms earliest_unique
#print axioms source_power
#print axioms successive_power
#print axioms overlap_rows
#print axioms overlap_reduction
#print axioms eliminate_coin
#print axioms four_bins
#print axioms common_gain
#print axioms radius_error
#print axioms rectangle
#print axioms sign_control
end Record262
