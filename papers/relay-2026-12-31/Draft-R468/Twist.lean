import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! R468. Scalar parts of the degree model, finite tests and the cost of hiding data.
These statements do not formalize homotopy theory or the approximation theorem. -/
noncomputable section
namespace Twist468
open Real

def rad (x y z : ℝ) :=
  (cos x + cos y + cos z - 2)^2 + (sin x)^2 + (sin y)^2 + (sin z)^2

theorem radius_identity (x y z : ℝ) :
    rad x y z = 1 + 2*((1-cos x)*(1-cos y)+(1-cos x)*(1-cos z)+(1-cos y)*(1-cos z)) := by
  unfold rad
  linarith [sin_sq_add_cos_sq x, sin_sq_add_cos_sq y, sin_sq_add_cos_sq z]

theorem radius_range (x y z : ℝ) : 1 ≤ rad x y z ∧ rad x y z ≤ 25 := by
  rw [radius_identity]
  have a : ∀ u v : ℝ, 0 ≤ (1-cos u)*(1-cos v) ∧ (1-cos u)*(1-cos v) ≤ 4 := by
    intro u v
    constructor
    · exact mul_nonneg (sub_nonneg.mpr (cos_le_one u)) (sub_nonneg.mpr (cos_le_one v))
    · nlinarith [neg_one_le_cos u, neg_one_le_cos v, cos_le_one u, cos_le_one v]
  obtain ⟨h1,h2⟩ := a x y
  obtain ⟨h3,h4⟩ := a x z
  obtain ⟨h5,h6⟩ := a y z
  constructor <;> linarith

theorem slice_radius (x : ℝ) : rad x π 0 = 5-4*cos x := by
  rw [radius_identity, cos_pi, cos_zero]
  ring

theorem derivative_budget (x : ℝ) : (-sin x)^2+(cos x)^2 = 1 := by
  rw [neg_sq, sin_sq_add_cos_sq]

theorem quarter_contrast (a b d c : ℝ) :
    (a+b*c+d*(2*c^2-1))-(a+b*(-c)+d*(2*(-c)^2-1)) =
    c*((a+b+d)-(a-b+d)) := by ring

theorem score_cap (p q r t c : ℝ) (hr : 0 ≤ r) (ht : 0 ≤ t)
    (hc : 0 ≤ c) (hu : c ≤ 3/4) (h : p-q=c*(r-t)) :
    (4*p+4*(1-q)+3*(1-r))/11 ≤ 7/11 := by
  nlinarith [mul_nonneg hc ht,mul_le_mul_of_nonneg_right hu hr]

theorem score_gap (c : ℝ) (hc : 0 ≤ c) (hsq : c^2 = 1/2) :
    1/(2*(5-4*c)) - 1/(2*(5+4*c)) = 4*c/17 := by
  have h1 : 0 < 5-4*c := by nlinarith
  have h2 : 0 < 5+4*c := by linarith
  field_simp
  nlinarith [congrArg (fun x : ℝ => c*x) hsq]

theorem score_target (p q c : ℝ) (hc : 707/1000 ≤ c) (h : p-q=4*c/17) :
    6968/10000 ≤ (4*p+4*(1-q)+3)/11 := by linarith

theorem sign_lock (a b c T : ℝ) (ha : a < T/4)
    (hb : b < T/4) (hc : c ≤ T/2) : a+c+b < T := by linarith

theorem cover_radius (x y z T : ℝ) :
    min (x+y+z) ((T-x)+(T-y)+(T-z)) ≤ 3*T/2 := by
  rcases le_total (x+y+z) (3*T/2) with h|h
  · exact (min_le_left _ _).trans h
  · exact (min_le_right _ _).trans (by linarith)

theorem antipode_exclusion (a c T : ℝ) (ha : a < T/4) (hc : c ≤ 3*T/8) :
    a+2*c < T := by linarith

theorem shell_size (r : ℝ) : (2*r+1)^3-(2*r-1)^3 = 24*r^2+2 := by ring

theorem weighted_tail {ι : Type} (s : Finset ι) (w a : ι → ℝ)
    (hw : ∀ i ∈ s, 0 < w i) :
    (∑ i ∈ s, a i)^2 ≤
      (∑ i ∈ s, w i * (a i)^2) * ∑ i ∈ s, (w i)⁻¹ := by
  apply Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul
  · exact fun i hi => mul_nonneg (hw i hi).le (sq_nonneg _)
  · exact fun i hi => inv_nonneg.mpr (hw i hi).le
  · intro i hi
    have h := hw i hi
    field_simp
    exact le_rfl

theorem reverse_geometric (j : ℕ) :
    (∑ i ∈ Finset.range (j+1), (1/8 : ℝ)^(j-i)) ≤ 8/7 := by
  induction j with
  | zero => norm_num
  | succ j ih =>
    rw [Finset.sum_range_succ, Nat.sub_self, pow_zero]
    have h : (∑ i ∈ Finset.range (j+1), (1/8 : ℝ)^(j+1-i)) =
        (∑ i ∈ Finset.range (j+1), (1/8 : ℝ)^(j-i)) * (1/8) := by
      rw [Finset.sum_mul]
      apply Finset.sum_congr rfl
      intro i hi
      have lt := Finset.mem_range.mp hi
      rw [show j+1-i=j-i+1 by omega, pow_succ]
    rw [h]
    linarith

theorem nested_layers (n : ℕ) (b : ℕ → ℝ) (hb : ∀ i, 0 < b i)
    (S : ℝ) (hs : 0 < S) (ht : ∑ i ∈ Finset.range n, b i = S) :
    (∑ j ∈ Finset.range n, ∑ i ∈ Finset.range (j+1),
      (b i / S)*(b j / S)/b i * (1/8 : ℝ)^(j-i)) ≤ (8/7)/S := by
  calc
    _ ≤ ∑ j ∈ Finset.range n, b j * ((8/7)/S^2) := by
      apply Finset.sum_le_sum
      intro j _
      calc
        _ = b j/S^2 * ∑ i ∈ Finset.range (j+1), (1/8 : ℝ)^(j-i) := by
          rw [Finset.mul_sum]
          apply Finset.sum_congr rfl
          intro i _
          have hi := hb i
          field_simp
        _ ≤ b j/S^2 * (8/7) := mul_le_mul_of_nonneg_left (reverse_geometric j)
          (div_nonneg (hb j).le (sq_nonneg S))
        _ = _ := by ring
    _ = (8/7)/S := by
      rw [← Finset.sum_mul, ht]
      field_simp

theorem uniform_error (t a d : ℝ) (ht : t ≤ 1/112) (ha : a ≤ 1/108)
    (he : d ≤ t+27*(t+a)) : d ≤ 1/2 := by linarith


open scoped ComplexConjugate

def mag (z : ℂ) := conj z * z

theorem paired_polarizations (a b c d x y : ℂ) :
    mag (a*x+b*y)+mag (c*x+d*y)+mag (conj d*x-conj c*y)+mag (-conj b*x+conj a*y) =
    (mag a + mag b + mag c + mag d)*(mag x + mag y) := by
  simp only [mag, map_add, map_sub, map_mul, map_neg, starRingEnd_self_apply]
  ring

theorem peak_cost (c B Z : ℝ) (hc : 0 ≤ c) (hz : 0 ≤ Z) (hb : 0 ≤ B)
    (h : c ≤ 2*√(B*Z)) : c^2 ≤ 4*B*Z := by
  have t := pow_le_pow_left₀ hc h 2
  rw [mul_pow, Real.sq_sqrt (mul_nonneg hb hz)] at t
  linarith

theorem odd_slice (a u v w d e f c s : ℝ) :
    ((a+c)*(d+e*c+f*s)-s*(u+v*c+w*s)) -
      ((a+c)*(d+e*c-f*s)+s*(u+v*c-w*s)) =
      2*s*((a*f-u)+c*(f-v)) := by ring

theorem endpoint_bridge (a u v f : ℝ) :
    (a-1)*(u+v)-(a+1)*(u-v) = 2*((a*f-u)-a*(f-v)) := by ring

theorem interpolate_bridge (a c b d : ℝ) :
    (c-a)*(b+c*d)+(c+a)*(b-c*d) = 2*c*(b-a*d) := by ring

theorem hidden_ceiling (t h p : ℝ) (ht : 0 ≤ t)
    (he : t ≤ 1/5 + (282/25)*h) (hs : p*(1-h^2) ≤ t^2) :
    p*(1-h^2) ≤ (1/5 + (282/25)*h)^2 :=
  hs.trans (pow_le_pow_left₀ ht he 2)

end Twist468

#print axioms Twist468.radius_identity
#print axioms Twist468.radius_range
#print axioms Twist468.slice_radius
#print axioms Twist468.derivative_budget
#print axioms Twist468.quarter_contrast
#print axioms Twist468.score_cap
#print axioms Twist468.score_gap
#print axioms Twist468.score_target
#print axioms Twist468.sign_lock
#print axioms Twist468.cover_radius
#print axioms Twist468.antipode_exclusion
#print axioms Twist468.shell_size
#print axioms Twist468.weighted_tail
#print axioms Twist468.reverse_geometric
#print axioms Twist468.nested_layers
#print axioms Twist468.uniform_error
#print axioms Twist468.paired_polarizations
#print axioms Twist468.peak_cost
#print axioms Twist468.odd_slice
#print axioms Twist468.endpoint_bridge
#print axioms Twist468.interpolate_bridge
#print axioms Twist468.hidden_ceiling
