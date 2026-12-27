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
namespace Record256
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000

/- Two observable responses, one finite spectral distribution. -/
open Finset
variable {ι : Type*} [Fintype ι] (w t : ι → ℝ)

theorem moment_pair (h : ∀ i, 0 < t i) (a : ℝ) :
    (∑ i, w i * ((t i - a)^2 / t i)) =
    (∑ i, w i * t i) - 2*a*(∑ i, w i) + a^2*(∑ i, w i / t i) := by
  rw [mul_sum, mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  have ht := h i
  field_simp
  ring

theorem moment_square (a : ℝ) :
    (∑ i, w i * (t i - a)^2) =
    (∑ i, w i * (t i)^2) - 2*a*(∑ i, w i * t i) + a^2*(∑ i, w i) := by
  rw [mul_sum, mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  ring

theorem response_constraint (hw : ∀ i, 0 ≤ w i) (h : ∀ i, 0 < t i)
    (hn : ∑ i, w i = 1) (u v : ℝ) (hu : ∑ i, w i / t i = u)
    (hv : ∑ i, w i*t i = v) (hv0 : 0 < v) : 1 ≤ u*v := by
  have s := moment_pair w t h v
  rw [hu,hv,hn] at s
  have hp : 0 ≤ ∑ i, w i * ((t i - v)^2 / t i) :=
    sum_nonneg fun i _ => mul_nonneg (hw i) (div_nonneg (sq_nonneg _) (h i).le)
  rw [s] at hp
  apply le_of_mul_le_mul_left _ hv0
  nlinarith

theorem second_constraint (hw : ∀ i, 0 ≤ w i)
    (hn : ∑ i, w i = 1) (v : ℝ) (hs : ∑ i, w i * (t i)^2 = 1)
    (hv : ∑ i, w i*t i = v) : v^2 ≤ 1 := by
  have s := moment_square w t v
  rw [hs,hv,hn] at s
  have hp : 0 ≤ ∑ i, w i * (t i - v)^2 :=
    sum_nonneg fun i _ => mul_nonneg (hw i) (sq_nonneg _)
  rw [s] at hp
  nlinarith

def mass (T : ℝ) := ∑ i, if T ≤ t i then w i else 0

theorem inverse_witness (a T x : ℝ) (ha : 0 ≤ a) (hs : a < T) (hx : T ≤ x) :
    (T-a)^2/T ≤ (x-a)^2/x := by
  have ht : 0 < T := by linarith
  have hp : 0 < x := by linarith
  have hc : a^2 ≤ x*T := by nlinarith [mul_nonneg (sub_nonneg.mpr hx) ht.le]
  field_simp
  nlinarith [mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hc)]

theorem upper_inverse (hw : ∀ i, 0 ≤ w i) (h : ∀ i, 0 < t i)
    (hn : ∑ i, w i = 1) (u v T a : ℝ) (hu : ∑ i, w i / t i = u)
    (hv : ∑ i, w i*t i = v) (ha : 0 ≤ a) (hs : a < T) :
    mass w t T * ((T-a)^2/T) ≤ v-2*a+u*a^2 := by
  have s := moment_pair w t h a
  rw [hu,hv,hn] at s
  unfold mass
  rw [sum_mul]
  calc
    _ ≤ ∑ i, w i * ((t i - a)^2 / t i) := by
      apply sum_le_sum
      intro i _
      split
      · next hi => exact mul_le_mul_of_nonneg_left (inverse_witness a T _ ha hs hi) (hw i)
      · rw [zero_mul]
        exact mul_nonneg (hw i) (div_nonneg (sq_nonneg _) (h i).le)
    _ = _ := by rw [s]; ring

theorem upper_square (hw : ∀ i, 0 ≤ w i) (hn : ∑ i, w i = 1)
    (v T a : ℝ) (hs : ∑ i, w i * (t i)^2 = 1)
    (hv : ∑ i, w i*t i = v) (ha : a < T) :
    mass w t T * (T-a)^2 ≤ 1-2*a*v+a^2 := by
  have s := moment_square w t a
  rw [hs,hv,hn] at s
  unfold mass
  rw [sum_mul]
  calc
    _ ≤ ∑ i, w i * (t i - a)^2 := by
      apply sum_le_sum
      intro i _
      split
      · next hi =>
          apply mul_le_mul_of_nonneg_left _ (hw i)
          nlinarith [mul_nonneg (sub_nonneg.mpr hi) (sub_nonneg.mpr ha.le)]
      · rw [zero_mul]
        exact mul_nonneg (hw i) (sq_nonneg _)
    _ = _ := by rw [s]; ring

theorem inverse_opt (u v T a : ℝ) (ht : 0 < T) (hs : a < T)
    (ha : a*(u*T-1)=T-v) (hd : 0 < u*T^2-2*T+v) :
    (v-2*a+u*a^2)/((T-a)^2/T) = T*(u*v-1)/(u*T^2-2*T+v) := by
  have h : 0 < T-a := by linarith
  rw [div_eq_div_iff (by positivity) hd.ne']
  rw [show T*(u*v-1)*((T-a)^2/T)=(u*v-1)*(T-a)^2 by field_simp]
  linear_combination (a*(u*T-1) - (T-v)) * ha

theorem square_opt (v T a : ℝ) (hs : a < T)
    (ha : a*(T-v)=v*T-1) (hd : 0 < 1-2*v*T+T^2) :
    (1-2*a*v+a^2)/(T-a)^2 = (1-v^2)/(1-2*v*T+T^2) := by
  have h : 0 < T-a := by linarith
  field_simp
  linear_combination (a*(T-v) - (v*T-1)) * ha

def poly (u v T : ℝ) := (u*v-1)*T^2-(u-v)*T+1-v^2

theorem crossover (u v T : ℝ) :
    T*(u*v-1)*(T^2-2*v*T+1) - (1-v^2)*(u*T^2-2*T+v) = (T-v)*poly u v T := by
  unfold poly
  ring

theorem residual_variance (v T p : ℝ) :
    (1-p)*(1-p*T^2)-(v-p*T)^2 = 1-v^2-p*(1-2*v*T+T^2) := by ring

theorem residual_inverse (u v T p : ℝ) :
    (u*T-p)*(v-p*T)-T*(1-p)^2 = T*(u*v-1)-p*(u*T^2-2*T+v) := by ring

theorem rayleigh (u v T : ℝ) :
    (T*u-1)*(T*v-1)-(T-v)^2 = poly u v T := by unfold poly; ring

theorem residual_at_threshold (u v T p : ℝ) (ht : 0 < T) :
    let n := 1-p
    let m := v-p*T
    let s := 1-p*T^2
    let r := u-p/T
    (r*m-n^2)*T^2-(r*s-n*m)*T+n*s-m^2 = poly u v T := by
  dsimp [poly]
  field_simp
  ring

theorem both_bounds (hw : ∀ i, 0 ≤ w i) (h : ∀ i, 0 < t i)
    (hn : ∑ i, w i = 1) (u v T : ℝ) (hu : ∑ i, w i / t i = u)
    (hv : ∑ i, w i*t i = v) (hs : ∑ i, w i * (t i)^2 = 1)
    (hu0 : 0 < u) (hv0 : 0 < v) (hv1 : v < 1) (hz : 1 < u*v) (ht : v < T) :
    mass w t T ≤ min ((1-v^2)/(1-2*v*T+T^2)) (T*(u*v-1)/(u*T^2-2*T+v)) := by
  have ht0 : 0 < T := by linarith
  have hd : 0 < T-v := by linarith
  have he : 0 < u*T-1 := by nlinarith
  have dd : 0 < 1-2*v*T+T^2 := by nlinarith [sq_nonneg (T-v)]
  have de : 0 < u*T^2-2*T+v := by nlinarith [mul_pos he hd,mul_pos (sub_pos.mpr hz) ht0]
  let a := (v*T-1)/(T-v)
  let b := (T-v)/(u*T-1)
  have ha : a*(T-v)=v*T-1 := div_mul_cancel₀ _ hd.ne'
  have hb : b*(u*T-1)=T-v := div_mul_cancel₀ _ he.ne'
  have h1 : a < T := by apply (div_lt_iff₀ hd).mpr; nlinarith
  have h2 : b < T := by apply (div_lt_iff₀ he).mpr; nlinarith
  have h3 : 0 < b := div_pos hd he
  apply le_min
  · rw [← square_opt v T a h1 ha dd]
    exact (le_div_iff₀ (pow_pos (sub_pos.mpr h1) 2)).mpr (upper_square w t hw hn v T a hs hv h1)
  · rw [← inverse_opt u v T b ht0 h2 hb de]
    exact (le_div_iff₀ (div_pos (pow_pos (sub_pos.mpr h2) 2) ht0)).mpr
      (upper_inverse w t hw h hn u v T b hu hv h3.le h2)

theorem two_root (u v s P S : ℝ) (hp : (u*v-1)*P=s-v^2) (hs : S=v+u*P) :
    S*v-P=s ∧ S-v=u*P := by
  rw [hs]
  constructor
  · linear_combination hp
  · ring

theorem fifth : min ((1-(4/5:ℝ)^2)/(1-2*(4/5)*2+2^2)) (2*(2*(4/5)-1)/(2*2^2-2*2+4/5)) = 1/5 := by
  rw [min_eq_left (by norm_num)]
  norm_num

def swing (x s : ℝ) := x*(1+s)^2/(x^2+s)-(1+s)

theorem swing_difference (x a b : ℝ) (hx : 0 < x) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    swing x b-swing x a =
    (b-a)*(x-1-x*(1-x^2)^2/((x^2+a)*(x^2+b))) := by
  unfold swing
  field_simp
  ring

theorem swing_bound (x a b : ℝ) (hx : 0 < x) (ha : 0 ≤ a) (hb : a < b) :
    swing x b-swing x a ≤ (b-a)*(x-1) := by
  have hp : 0 < b := by linarith
  rw [swing_difference x a b hx ha hp.le]
  exact mul_le_mul_of_nonneg_left (sub_le_self _ (by positivity)) (sub_nonneg.mpr hb.le)

theorem swing_strict (hw : ∀ i, 0 ≤ w i) (h : ∀ i, 0 < t i) (hn : ∑ i, w i = 1)
    (v a b : ℝ) (hv : ∑ i, w i*t i = v) (hv1 : v < 1) (ha : 0 ≤ a) (hb : a < b) :
    (∑ i, w i * swing (t i) b) < ∑ i, w i * swing (t i) a := by
  apply sub_neg.mp
  rw [← sum_sub_distrib]
  calc
    _ ≤ ∑ i, (b-a)*(w i*t i-w i) := by
      apply sum_le_sum
      intro i _
      have r := mul_le_mul_of_nonneg_left (swing_bound _ a b (h i) ha hb) (hw i)
      linarith
    _ = (b-a)*(v-1) := by rw [← mul_sum, sum_sub_distrib, hv, hn]
    _ < 0 := mul_neg_of_pos_of_neg (by linarith) (by linarith)

theorem reciprocal_gap (d c : ℝ) (hd : 0 < d) (hc : 0 < c) :
    1/d - (2/c-d/c^2) = (d-c)^2/(d*c^2) := by field_simp; ring

theorem tangent_gap (x v : ℝ) (hx : 0 < x) (hv : 0 < v) :
    1/(1+v)+(1-v)*(x-v)/(v*(1+v)^2)-x/(x^2+v) =
    (x-v)^2*((1-v)*x+2*v)/(v*(1+v)^2*(x^2+v)) := by field_simp; ring

theorem calibration (omega z : ℝ) (h : 0 < omega) (hz : 0 < z) :
    2*z/(2*z/omega) = omega := by field_simp

end

#print axioms moment_pair
#print axioms moment_square
#print axioms response_constraint
#print axioms second_constraint
#print axioms inverse_witness
#print axioms upper_inverse
#print axioms upper_square
#print axioms inverse_opt
#print axioms square_opt
#print axioms crossover
#print axioms residual_variance
#print axioms residual_inverse
#print axioms rayleigh
#print axioms residual_at_threshold
#print axioms both_bounds
#print axioms two_root
#print axioms fifth
#print axioms swing_difference
#print axioms swing_bound
#print axioms swing_strict
#print axioms reciprocal_gap
#print axioms tangent_gap
#print axioms calibration
end Record256
