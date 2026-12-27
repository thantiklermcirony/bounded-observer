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
namespace Record260
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


/- Time-symmetric spherical data in Planck units.
   No field equation is inferred from the rank axioms. -/

theorem anchor_balance (b d g w : ℝ) (hd : 0 < d) (h : g ≤ 5)
    (hb : d ≤ b) (he : w = b/d - g*b*(b-d)) :
    2*Real.sqrt 5*b - 5*b^2 ≤ w := by
  have hb0 : 0 ≤ b := by linarith
  have hsq : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have hm : 2*Real.sqrt 5 ≤ 1/d + 5*d := by
    have hh : 2*Real.sqrt 5 - 5*d ≤ 1/d := by
      rw [le_div_iff₀ hd]
      nlinarith [sq_nonneg (Real.sqrt 5*d - 1),
        congrArg (fun t : ℝ => t*d^2) hsq]
    linarith
  have hk := mul_le_mul_of_nonneg_right hm hb0
  have hj := mul_le_mul_of_nonneg_right h (mul_nonneg hb0 (sub_nonneg.mpr hb))
  rw [he, div_eq_mul_inv]
  rw [one_div] at hk
  nlinarith

theorem anchor_size (b d g w : ℝ) (hd : 0 < d) (hg : g ≤ 5)
    (hb : d ≤ b) (he : w = b/d - g*b*(b-d)) (hw : w < 1) : 1 ≤ 5*b^2 := by
  have hb0 : 0 ≤ b := by linarith
  have ht := mul_le_mul_of_nonneg_right hg (mul_nonneg hb0 (sub_nonneg.mpr hb))
  have hdiv : b/d < 1+5*b*(b-d) := by nlinarith
  rw [div_lt_iff₀ hd] at hdiv
  by_contra! h
  have hc : 0 ≤ 1-5*b*d := by nlinarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hb) hc]

theorem anchor_margin (b w : ℝ) (hb : 0 < b)
    (hp : b^2 ≤ w) (ht : 2*Real.sqrt 5*b-5*b^2 ≤ w)
    (hg : w < 1 → 1 ≤ 5*b^2) : 5/9 ≤ w := by
  have hs : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  by_cases hw : w < 1
  · specialize hg hw
    by_cases h1 : b ≤ Real.sqrt 5/3
    · have h2 : Real.sqrt 5/15 ≤ b := by nlinarith [Real.sqrt_nonneg 5]
      nlinarith [mul_nonneg (sub_nonneg.mpr h1) (sub_nonneg.mpr h2)]
    · nlinarith [Real.sqrt_nonneg 5]
  · linarith

theorem rope_gradient (a P r da dp L u T : ℝ)
    (ha : a ≠ 0) (hp : a*P=u-T)
    (h1 : r*da=u-(T+L))
    (h2 : r*da*P+r*a*dp=a*((T+L)-u)-L*P) :
    r*dp=T+L-u-P^2 := by
  apply mul_left_cancel₀ ha
  linear_combination h2 - P*h1 + P*hp

theorem support_rate (P r da dp L u T : ℝ)
    (h1 : r*da=u-(T+L)) (h2 : r*dp=T+L-u-P^2) :
    r*(da+dp) = -P^2 := by linear_combination h1 + h2

theorem support_derivative (a P r dv : ℝ) (hv : a+P ≠ 0) (he : r*dv= -P^2) :
    (a*(a+P)-r*dv)/(a+P)^2 = a/(a+P) + (1-a/(a+P))^2 := by
  rw [he]
  field_simp
  ring

theorem slope_floor (x : ℝ) : (3:ℝ)/4 ≤ x+(1-x)^2 := by
  nlinarith [sq_nonneg (x-1/2)]

theorem slope_ceiling (x : ℝ) (h : 0 ≤ x) (k : x ≤ 1) :
    x+(1-x)^2 ≤ 1 := by nlinarith

theorem ratio_identity (r a P w Z : ℝ) (hp : 2*a*P=w-a^2)
    (hz : Z*(a+P)=r) : 2*r*a=Z*(w+a^2) := by
  linear_combination -2*a*hz + Z*hp

theorem shell_jump (a c w v : ℝ) (h : w = 2*v*a-a^2) :
    w-(a-c)*(2*v-a-c)=2*v*c-c^2 := by rw [h]; ring

theorem first_length (Y Z s w a : ℝ) (h : 0 ≤ s) (hw : 5/9 ≤ w)
    (hy : Y=Z*(w+a^2)) (hz : 3*s/4 ≤ Z) : 5*s/12 ≤ Y := by
  have hz0 : 0 ≤ Z := by linarith
  rw [hy]
  nlinarith [mul_le_mul_of_nonneg_left hw hz0, mul_nonneg hz0 (sq_nonneg a)]

theorem lighter_ratio (a c w : ℝ) (ha : 0 < a) (hc : a ≤ c) (hc1 : c ≤ 2/3)
    (hw : 5/9 ≤ w) : a*(w+c^2) ≤ c*(w+a^2) := by
  have h : 0 ≤ w-a*c := by nlinarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hc) h]

theorem lighter_scale (r a c Z w : ℝ) (ha : 0 < a) (hc : a ≤ c)
    (hc1 : c ≤ 2/3) (hw : 5/9 ≤ w) (hz : 0 ≤ Z) (h : 2*r*a=Z*(w+a^2)) :
    Z*(w+c^2) ≤ 2*r*c := by
  have hx := mul_le_mul_of_nonneg_left (lighter_ratio a c w ha hc hc1 hw) hz
  apply le_of_mul_le_mul_left _ ha
  nlinarith [congrArg (fun x : ℝ => x*c) h]

theorem supported_rate (r a c Z w t m : ℝ) (ha : 0 < a) (hc : a ≤ c)
    (hw : 5/9 ≤ w) (ht : 0 ≤ t) (hZ : 3*t/4 ≤ Z)
    (h : 2*r*a=Z*(w+a^2)) (hm : 2*m=r*(1-c^2)) (hl : t ≤ 4*m) :
    5*t/12 ≤ 4*m*c := by
  by_cases hc1 : c ≤ 2/3
  · have hz : 0 ≤ Z := by linarith
    have hs := lighter_scale r a c Z w ha hc hc1 hw hz h
    have hp : 0 ≤ 1-c^2 := by nlinarith
    have hprod : 5/9 ≤ (w+c^2)*(1-c^2) := by
      nlinarith [mul_le_mul_of_nonneg_right hw hp,
        mul_nonneg (sq_nonneg c) (show 0 ≤ 4/9-c^2 by nlinarith)]
    calc
      _ ≤ Z*(5/9) := by linarith
      _ ≤ Z*((w+c^2)*(1-c^2)) := mul_le_mul_of_nonneg_left hprod hz
      _ = Z*(w+c^2)*(1-c^2) := by ring
      _ ≤ 2*r*c*(1-c^2) := mul_le_mul_of_nonneg_right hs hp
      _ = _ := by linear_combination -2*c*hm
  · nlinarith

theorem support_price {ι : Type*} [Fintype ι] (L s p : ι → ℝ) (n : ℝ)
    (hl : ∀ i, 0 ≤ L i) (hp : ∀ i, 5*s i/12 ≤ p i)
    (hn : n/2 ≤ ∑ i, L i*s i) :
    5*n/12 ≤ 2*∑ i, L i*p i := by
  have h : (5/12)*(∑ i, L i*s i) ≤ ∑ i, L i*p i := by
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i _
    nlinarith [mul_le_mul_of_nonneg_left (hp i) (hl i)]
  linarith

theorem thin_change (r a c : ℝ) :
    r*(1-c^2)/2 - r*(1-a^2)/2 = (r*(a-c))*(a+c)/2 := by ring

theorem geometric_gain (m e : ℝ) :
    4*(m+e)^2-4*m^2 = 8*m*e + 4*e^2 := by ring

theorem drop_bound (M b m a k : ℝ) (hm : 0 ≤ m) (hk : 0 ≤ k)
    (h : k*b ≤ 2*M*a) (hw : 1/2 ≤ m*b) :
    2*k ≤ 4*(M+m*a)^2-4*M^2 := by
  rw [geometric_gain]
  nlinarith [mul_le_mul_of_nonneg_left h hm, mul_le_mul_of_nonneg_left hw hk,
    sq_nonneg (m*a)]

theorem radial_rate (a r da μ : ℝ) (h : 2*r*da=1-a^2-2*μ) :
    2*a*a+2*r*da=1+a^2-2*μ := by linarith

theorem comparison_gap (a c r L w A B : ℝ)
    (h : 2*(A-B)=r*(c^2-a^2)) :
    (a*(w+L)-c*L)*r*(a+c) + 2*L*(A-B) = a*w*r*(a+c) := by
  linear_combination L*h

theorem ratio_continuous (r v Z Z' : ℝ) (h : 0 < v)
    (hz : Z*v=r) (hz' : Z'*v=r) : Z=Z' :=
  mul_right_cancel₀ h.ne' (hz.trans hz'.symm)

theorem radial_layer (t U Y a M L k : ℝ) (hk : 0 ≤ k) (ha : 0 ≤ a)
    (hy : t-2*U ≤ Y) (hM : 4*M*a=Y*(1-a^2))
    (hL : t-2*U ≤ L) (hc : 0 ≤ M)
    (hs : k*L ≤ 4*M*Real.sqrt (1-k)) (h1 : k ≤ 1)
    (hx : 0 ≤ 4*M*a) : k*(t-2*U) ≤ 4*M*a := by
  rcases le_total (t-2*U) 0 with h | h
  · exact le_trans (mul_nonpos_of_nonneg_of_nonpos hk h) hx
  by_cases hlow : a ≤ Real.sqrt (1-k)
  · have hh := Real.sq_sqrt (show 0 ≤ 1-k by linarith)
    have hf : k ≤ 1-a^2 := by nlinarith
    rw [hM]
    nlinarith [mul_le_mul_of_nonneg_left hy hk,
      mul_le_mul_of_nonneg_left hf (show 0 ≤ Y by linarith)]
  · nlinarith [mul_le_mul_of_nonneg_left hL hk, mul_le_mul_of_nonneg_left
      (le_of_not_ge hlow) (show 0 ≤ 4*M by linarith)]

theorem square_telescope (p m : ℝ) : m*(2*p+m)=(p+m)^2-p^2 := by ring

theorem stack_step (n μ B : ℝ) :
    μ*((2*n+1)*B)-((n+1)*μ)^2+(n*μ)^2 =
    ((n+1)^2-n^2)*μ*(B-μ) := by ring

theorem length_cost (R₀ R s : ℝ) (h : 5/24*s^2 ≤ R^2-R₀^2) :
    5*s^2+24*R₀^2 ≤ 24*R^2 := by linarith

theorem dimer_pair : (2/5:ℚ)*(3:ℚ)-3/5=3*(1/5) ∧
    (-3/5:ℚ)*3+2=1/5 := by norm_num

theorem full_charge_cost (x : ℝ) :
    (1/2 ≤ 7/10+x ∧ 1 ≤ 1/5+x ∧ 3/2 ≤ 11/10+x ∧ 2 ≤ 4/5+x) ↔ 6/5 ≤ x := by
  constructor
  · rintro ⟨_,_,_,h⟩; linarith
  intro h
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

/- A finite observation theorem, no integral required. -/
open Set

theorem optical_residual (a P S chi r : ℝ) (hr : r ≠ 0) :
    (chi/r)^2 * ((P-a)*(a+P)+(2*S-P^2))+(chi*a/r)^2 =
    2*S*(chi/r)^2 := by
  field_simp
  ring

theorem optical_tangent (U' A A' U'' : ℝ → ℝ) (l r k : ℝ)
    (hlt : l < r) (h1 : ∀ t ∈ Icc l r, HasDerivAt U' (U'' t) t)
    (h2 : ∀ t ∈ Icc l r, HasDerivAt A (A' t) t)
    (hneg : ∀ t ∈ Icc l r, U'' t + (A' t)^2 ≤ 0) :
    2*k*(A r-A l)-k^2*(r-l) ≤ U' l-U' r := by
  let f := fun t : ℝ => U' t + 2*k*A t-k^2*t
  let g := fun t : ℝ => U'' t + 2*k*A' t-k^2*1
  have h : ∀ t ∈ Icc l r, HasDerivAt f (g t) t := by
    intro t ht
    exact ((h1 t ht).add ((h2 t ht).const_mul (2*k))).sub
      ((hasDerivAt_id' t).const_mul (k^2))
  obtain ⟨t,ht,hf⟩ := exists_hasDerivAt_eq_slope f g hlt
    (fun x hx => (h x hx).continuousAt.continuousWithinAt)
    (fun x hx => h x (Ioo_subset_Icc_self hx))
  have hle : g t ≤ 0 := by
    dsimp [g]
    nlinarith [hneg t (Ioo_subset_Icc_self ht),sq_nonneg (A' t-k)]
  rw [hf,div_le_iff₀ (sub_pos.mpr hlt)] at hle
  dsimp [f] at hle
  linarith

theorem four_stations (U U' U'' A A' : ℝ → ℝ) (w x y z : ℝ)
    (hw : w < x) (hx : x < y) (hy : y < z)
    (h0 : ∀ t ∈ Icc w z, HasDerivAt U (U' t) t)
    (h1 : ∀ t ∈ Icc w z, HasDerivAt U' (U'' t) t)
    (h2 : ∀ t ∈ Icc w z, HasDerivAt A (A' t) t)
    (hneg : ∀ t ∈ Icc w z, U'' t + (A' t)^2 ≤ 0) :
    (A y-A x)^2/(y-x) ≤ (U x-U w)/(x-w) - (U z-U y)/(z-y) := by
  have left : Icc w x ⊆ Icc w z := Icc_subset_Icc le_rfl (by linarith)
  have right : Icc y z ⊆ Icc w z := Icc_subset_Icc (by linarith) le_rfl
  obtain ⟨p,hp,hp'⟩ := exists_hasDerivAt_eq_slope U U' hw
    (fun t ht => (h0 t (left ht)).continuousAt.continuousWithinAt)
    (fun t ht => h0 t (left (Ioo_subset_Icc_self ht)))
  obtain ⟨q,hq,hq'⟩ := exists_hasDerivAt_eq_slope U U' hy
    (fun t ht => (h0 t (right ht)).continuousAt.continuousWithinAt)
    (fun t ht => h0 t (right (Ioo_subset_Icc_self ht)))
  have cmp (l r k : ℝ) (hl : w ≤ l) (hr : r ≤ z) (hs : l < r) :=
    optical_tangent U' A A' U'' l r k hs
      (fun t ht => h1 t (Icc_subset_Icc hl hr ht))
      (fun t ht => h2 t (Icc_subset_Icc hl hr ht))
      (fun t ht => hneg t (Icc_subset_Icc hl hr ht))
  have l := cmp p x 0 hp.1.le (by linarith) hp.2
  have r := cmp y q 0 (by linarith) hq.2.le hq.1
  have m := cmp x y ((A y-A x)/(y-x)) hw.le hy.le hx
  have hi : 2*((A y-A x)/(y-x))*(A y-A x)-((A y-A x)/(y-x))^2*(y-x) =
      (A y-A x)^2/(y-x) := by
    have h : y-x ≠ 0 := (sub_pos.mpr hx).ne'
    field_simp
    ring
  rw [hi] at m
  rw [← hp',← hq']
  linarith

theorem RN_control (r : ℝ) (hl : 1 < r) (hr : r < 2) :
    0 < (2-r)*(r-1)^2/r^5 := by
  have : 0 < r := by linarith
  have : 0 < 2-r := by linarith
  have : 0 < r-1 := by linarith
  positivity

theorem dust_cell (r L e m : ℝ) (h : 2*m=r*(1-e^2)) :
    (r+e*L)*(1-e^2)/2-m=e*L*(1-e^2)/2 := by
  linear_combination -h/2

theorem dust_density (r a da : ℝ) (hs : a^2 ≤ 1/1600)
    (hb : r*da ≤ 1/8) : (37:ℝ)/100 ≤ (1-a^2)/2-r*da := by linarith

theorem ordered_collapse (r a da : ℝ) (hs : a^2 ≤ 1/1600)
    (hb : -(1/8) ≤ r*da) : 0 < 1-a^2+r*da := by linarith

theorem outer_cell (length speed time : ℝ) (hl : 8 ≤ length)
    (hv : speed ≤ 2) (ht : 0 ≤ time) (hd : time < 1/2) :
    speed*time < length := by nlinarith

theorem station_cost (x y b e : ℝ) (hr : 2*e < b)
    (hd : y-x=b) : x+e<y-e := by linarith

theorem cell_centroid (R L e : ℝ) :
    -L*(R+e*L)*e + ((R+e*L)^2-R^2)/2 + L*e^2*L/2 = 0 := by ring

theorem curvature_gap (e : ℝ) :
    (1-(e/2)^2)-(1-(3*e/2)^2)=2*e^2 := by ring

theorem outer_identity (r e N L : ℝ) (hin : r*(1-e^2)=10)
    (he : N*L*e*(1-e^2)=1) :
    (r+e*L*N)*(1-e^2)/2=11/2 := by linear_combination hin/2 + he/2

theorem flat_price : 4*((11:ℝ)/2)^2-4*5^2 = 21 := by norm_num

theorem stretch_forbidden (R s : ℝ) (hR : 0 ≤ R) (hr : R ≤ 12) (hs : 64 ≤ s) :
    ¬(5*s^2+24*10^2 ≤ 24*R^2) := by
  intro
  nlinarith

theorem travel_time (e b : ℝ) (he : 0 ≤ e) (hh : e < 1/60) (hb : b ≤ 11.01)
    (hp : 0 ≤ b) (h : Real.arcsin e ≤ e / Real.sqrt (1-e^2)) :
    b*(Real.arcsin e / Real.sqrt (1-e^2)+e) < 1/2 := by
  have hsq : 0 < 1-e^2 := by nlinarith
  have hsp := Real.sqrt_pos.mpr hsq
  have hl : 9/10 ≤ Real.sqrt (1-e^2) := by
    nlinarith [Real.sq_sqrt hsq.le]
  have h1 : e / Real.sqrt (1-e^2) < 1/50 := by
    rw [div_lt_iff₀ hsp]; linarith
  have h2 : Real.arcsin e / Real.sqrt (1-e^2) < 1/45 := by
    rw [div_lt_iff₀ hsp]; linarith
  nlinarith [mul_le_mul_of_nonneg_left h2.le hp, mul_le_mul_of_nonneg_left hh.le hp]

theorem cubic_bound (x : ℝ) (hx : x ≤ 1) :
    100*(1-x) ≤ 27*(2-x)*(3-5*x+3*x^2) := by
  let z := x - (54/100:ℝ)
  have hz : z ≤ 46/100 := by dsimp [z]; linarith
  have hid : 27*(2-x)*(3-5*x+3*x^2)-100*(1-x) =
      0.310616-1.0988*z+(165.78-81*z)*z^2 := by
    dsimp [z]; ring
  nlinarith [mul_nonneg (show 0 ≤ 65.78-81*z by linarith) (sq_nonneg z),
      sq_nonneg (10*z-0.05494)]

theorem sharpened_rate (x t : ℝ) (hx : 0 ≤ x) (h : x ≤ 1)
    (ht : x*(2-x) ≤ t) :
    1 ≤ 1-x+x^2+27/100*t*(3-5*x+3*x^2) := by
  have hp : 0 ≤ 3-5*x+3*x^2 := by nlinarith [sq_nonneg (6*x-5)]
  nlinarith [mul_le_mul_of_nonneg_right (cubic_bound x h) hx,
    mul_le_mul_of_nonneg_right ht hp]

theorem sharpened_mid (y : ℝ) (hl : 31/200 ≤ y) (hu : y ≤ 81/400) :
    3/5 ≤ (1-y)*(5/9+y) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hu)]

theorem sharpened_low (y : ℝ) (hl : 0 ≤ y) (hu : y ≤ 31/200) :
    243/500*y ≤ ((1-y)*(5/9+y)-9/20)*(5/9+y)^2 := by
  have h : ∀ n : ℕ, y^n ≤ (31/200:ℝ)^n :=
    fun n => pow_le_pow_left₀ hl hu n
  have hy := sq_nonneg ((31/200:ℝ)-y)
  nlinarith [h 4, h 3]

end

#print axioms anchor_balance
#print axioms anchor_size
#print axioms anchor_margin
#print axioms rope_gradient
#print axioms support_rate
#print axioms support_derivative
#print axioms slope_floor
#print axioms slope_ceiling
#print axioms ratio_identity
#print axioms shell_jump
#print axioms first_length
#print axioms lighter_ratio
#print axioms lighter_scale
#print axioms supported_rate
#print axioms support_price
#print axioms thin_change
#print axioms geometric_gain
#print axioms drop_bound
#print axioms radial_rate
#print axioms comparison_gap
#print axioms ratio_continuous
#print axioms radial_layer
#print axioms square_telescope
#print axioms stack_step
#print axioms length_cost
#print axioms dimer_pair
#print axioms full_charge_cost
#print axioms optical_residual
#print axioms optical_tangent
#print axioms four_stations
#print axioms RN_control
#print axioms dust_cell
#print axioms dust_density
#print axioms ordered_collapse
#print axioms outer_cell
#print axioms station_cost
#print axioms cell_centroid
#print axioms curvature_gap
#print axioms outer_identity
#print axioms flat_price
#print axioms stretch_forbidden
#print axioms travel_time
#print axioms cubic_bound
#print axioms sharpened_rate
#print axioms sharpened_mid
#print axioms sharpened_low
end Record260
