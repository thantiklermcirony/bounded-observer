import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-! Scalar gain bounds and moment identities for the two disjoint singlet meters. -/
namespace Meter

theorem swap_ceiling (d : ℝ) (hd : 1/2 ≤ d) :
    0 ≤ 1/(1+d^2) ∧ 1/(1+d^2) ≤ 4/5 := by
  have h : 0 < 1 + d^2 := by positivity
  constructor
  · positivity
  · rw [div_le_iff₀ h]
    nlinarith

theorem sum_floor (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hp : 16/81 ≤ x*y) :
    8/9 ≤ x+y := by
  nlinarith [sq_nonneg (x-y)]

theorem balanced (x y : ℝ) (hs : x+y = 8/9) (hp : 16/81 ≤ x*y) :
    x = 4/9 ∧ y = 4/9 := by
  have h : (x-y)^2 = 0 := by
    nlinarith [congrArg (fun t : ℝ => t^2) hs, sq_nonneg (x-y)]
  have hxy : x-y = 0 := sq_eq_zero_iff.mp h
  constructor <;> linarith

/-- n,m are the first transfer fractions on the two arms. f,g are
the second transfer fractions conditional on the spin remaining. -/
theorem rigidity (n m f g : ℝ) (hn : 0 ≤ n) (hm : 0 ≤ m)
    (han : n ≤ 1) (ham : m ≤ 1)
    (hf : 0 ≤ f) (hg : 0 ≤ g) (hcf : f ≤ 4/5) (hcg : g ≤ 4/5)
    (hp : 16/81 ≤ n*m) (hq : 16/81 ≤ ((1-n)*f)*((1-m)*g)) :
    n = 4/9 ∧ m = 4/9 ∧ f = 4/5 ∧ g = 4/5 := by
  have qn : 0 ≤ (1-n)*f := mul_nonneg (sub_nonneg.mpr han) hf
  have qm : 0 ≤ (1-m)*g := mul_nonneg (sub_nonneg.mpr ham) hg
  have hc := mul_le_mul_of_nonneg_left hcf (sub_nonneg.mpr han)
  have hd := mul_le_mul_of_nonneg_left hcg (sub_nonneg.mpr ham)
  have ht := sum_floor _ _ hn hm hp
  have hu := sum_floor _ _ qn qm hq
  obtain ⟨a,b⟩ := balanced n m (by linarith) hp
  obtain ⟨c,d⟩ := balanced ((1-n)*f) ((1-m)*g) (by linarith) hq
  rw [a] at c
  rw [b] at d
  exact ⟨a,b,by linarith,by linarith⟩

theorem optimal (n m f g : ℝ) (hn : 0 ≤ n) (hm : 0 ≤ m)
    (han : n ≤ 1) (ham : m ≤ 1)
    (hf : 0 ≤ f) (hg : 0 ≤ g) (hcf : f ≤ 4/5) (hcg : g ≤ 4/5) :
    min (n*m) (((1-n)*f)*((1-m)*g)) ≤ 16/81 := by
  by_contra! h
  have hx := lt_min_iff.mp h
  obtain ⟨a,b,_,_⟩ := rigidity n m f g hn hm han ham hf hg hcf hcg hx.1.le hx.2.le
  rw [a,b] at hx
  norm_num at hx

theorem realized (r : ℝ) (hr : r^2 = 5/4) :
    1/(1+r^2) = 4/9 ∧ (1-1/(1+r^2)) * (1/(1+(1/2 : ℝ)^2)) = 4/9 ∧
    (r/(1+r^2) * (4/5))^2 = 64/405 := by
  rw [hr, mul_pow, div_pow r, hr]
  norm_num

/-- Weighted upper support for the optional randomized-setting comparison. -/
theorem arm_support (n q : ℝ) (hn : 4/13 ≤ n) (hn' : n ≤ 4/5)
    (hq : 0 ≤ q) (hc : q ≤ (1-n)*(4/5)) :
    116*n^2 + 225*q^2 ≤ 80 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hn') (sub_nonneg.mpr hn),
    mul_nonneg (sub_nonneg.mpr hc) (add_nonneg (hq.trans hc) hq)]

theorem joint_support (n m q r : ℝ)
    (h : 116*n^2 + 225*q^2 ≤ 80) (k : 116*m^2 + 225*r^2 ≤ 80) :
    116*(n*m) + 225*(q*r) ≤ 80 := by
  nlinarith [sq_nonneg (n-m), sq_nonneg (q-r)]

theorem randomized_endpoint :
    (175/682 : ℝ)*(4/5)^2 + (1-175/682)*(4/13)^2 = 80/341 ∧
    (175/682 : ℝ)*(4/25)^2 + (1-175/682)*(36/65)^2 = 80/341 ∧
    (16/81 : ℝ) < 80/341 := by
  norm_num

theorem joint_formula (δ g b : ℝ) :
    (1 - 2*g*(-4*δ) + 2*b*(-4*δ))/16 = 1/16 + (g-b)*δ/2 := by
  ring

theorem spectator_average :
    (3/4 : ℝ) * ((1-1/10)*(4/13) + (4/13)*(1-4/13)*(1+1/10))/2 = 162/845 := by
  norm_num

theorem covariance (δ g b : ℝ) :
    (1/16 + (g-b)*δ/2) - (1/4 + g*δ)^2 = -b*δ/2 - (g*δ)^2 := by
  ring

theorem tuning_margin :
    (973/3380 : ℝ) - 1/4 - 2 * (7/1000) > 238/10000 := by
  norm_num

theorem classical_values :
    (1/4 : ℝ) + 16/81*(162/845) = 973/3380 ∧
    (1/16 : ℝ) + 16/81*(162/845)/2 = 1101/13520 := by
  norm_num

end Meter

#print axioms Meter.swap_ceiling
#print axioms Meter.sum_floor
#print axioms Meter.balanced
#print axioms Meter.rigidity
#print axioms Meter.optimal
#print axioms Meter.realized
#print axioms Meter.arm_support
#print axioms Meter.joint_support
#print axioms Meter.randomized_endpoint
#print axioms Meter.joint_formula
#print axioms Meter.spectator_average
#print axioms Meter.covariance
#print axioms Meter.tuning_margin
#print axioms Meter.classical_values
