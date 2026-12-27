import Mathlib.Tactic.Module
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.GCongr
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

open Finset
open scoped RealInnerProductSpace
namespace Record305
noncomputable section
set_option maxHeartbeats 1200000

variable {I J : Type} [Fintype I] [Fintype J]

-- Vector overlap of two count records and squared norm of the resulting chord.
def quad (p : I → ℝ) (G : I → I → ℝ) : ℝ :=
  ∑ i, ∑ j, p i * p j * G i j

theorem quad_constant (p : I → ℝ) (t : ℝ) :
    quad p (fun _ _ => t) = (∑ i, p i)^2 * t := by
  unfold quad
  simp only [← Finset.sum_mul, ← Finset.mul_sum, pow_two]

theorem quad_minus (p : I → ℝ) (G : I → I → ℝ) :
    quad p (fun i j => 1 - G i j) = (∑ i, p i)^2 - quad p G := by
  rw [← mul_one ((∑ i, p i)^2), ← quad_constant]
  simp only [quad, mul_sub, Finset.sum_sub_distrib]

theorem quad_scale (p : I → ℝ) (G : I → I → ℝ) (t : ℝ) :
    quad (fun i => t * p i) G = t^2 * quad p G := by
  simp only [quad, Finset.mul_sum]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  ring

theorem quad_binary (p c s : I → ℝ) :
    quad p (fun i j => c i * c j + s i * s j) =
    (∑ i, p i * c i)^2 + (∑ i, p i * s i)^2 := by
  simp only [quad, pow_two, Finset.sum_mul_sum, ← Finset.sum_add_distrib]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  ring

theorem plane_bound (x y a b : ℝ) (hu : a^2 + b^2 = 1) :
    (a*x+b*y)^2 ≤ x^2+y^2 := by
  nlinarith [sq_nonneg (b*x-a*y), congrArg (fun t => t*(x^2+y^2)) hu]

theorem chord_bound (p c s : I → ℝ) (a b m : ℝ)
    (hu : a^2+b^2=1) (hp : ∀ i, 0 ≤ p i) (hm : 0 ≤ m)
    (hi : ∀ i, m ≤ a*c i+b*s i) :
    (∑ i, p i)^2 * m^2 ≤ quad p (fun i j => c i*c j+s i*s j) := by
  rw [quad_binary, ← mul_pow]
  have h : (∑ i, p i)*m ≤ a*(∑ i, p i*c i)+b*(∑ i, p i*s i) := by
    rw [Finset.sum_mul, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    apply sum_le_sum
    intro i _
    nlinarith [mul_le_mul_of_nonneg_left (hi i) (hp i)]
  exact (pow_le_pow_left₀ (mul_nonneg (sum_nonneg fun i _ => hp i) hm) h 2).trans
    (plane_bound _ _ a b hu)

theorem equal_endpoints (x y z w : ℝ) (h : x^2+y^2=1) (k : z^2+w^2=1) :
    ((x+z)/2)^2+((y+w)/2)^2 = (1+x*z+y*w)/2 := by
  nlinarith

theorem mass_bound (x y : I → ℝ) (hx : ∑ i, x i ^ 2 = 1)
    (hy : ∑ i, y i ^ 2 = 1) : ∑ i, x i*y i ≤ 1 := by
  have h : ∑ i, (x i*y i+x i*y i) ≤ ∑ i, (x i^2+y i^2) :=
    sum_le_sum fun i _ => by nlinarith [sq_nonneg (x i-y i)]
  simp only [Finset.sum_add_distrib, hx, hy] at h
  linarith

theorem rayleigh (p : I → ℝ) (G : I → I → ℝ) (f : ℝ)
    (h : (∑ i, p i)^2 * f ≤ quad p G)
    (hp : 0 ≤ ∑ i, p i) (hs : ∑ i, p i ≤ 1) (hf : f ≤ 1) :
    quad p (fun i j => 1-G i j) ≤ 1-f := by
  rw [quad_minus]
  have ht : (∑ i, p i)^2 ≤ 1 := by nlinarith
  nlinarith [mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr hf)]

theorem chord_error (p c s : I → ℝ) (a b m : ℝ)
    (hu : a^2+b^2=1) (hp : ∀ i, 0 ≤ p i) (hm : 0 ≤ m)
    (hi : ∀ i, m ≤ a*c i+b*s i) (hs : ∑ i, p i ≤ 1) (hf : m^2 ≤ 1) :
    quad p (fun i j => 1-(c i*c j+s i*s j)) ≤ 1-m^2 :=
  rayleigh p _ _ (chord_bound p c s a b m hu hp hm hi)
    (sum_nonneg fun i _ => hp i) hs hf

-- Classical equality test, branchwise for any finite orthonormal alphabet.
theorem centered_variance (w z : I → ℝ) (m : ℝ)
    (hw : ∑ i, w i = 1) (hz : ∑ i, w i*z i = m) :
    ∑ i, w i*(z i-m)^2 = (∑ i, w i*z i^2)-m^2 := by
  calc
    _ = ∑ i, (w i*z i^2-2*m*(w i*z i)+m^2*w i) := by
        apply sum_congr rfl
        intro i _
        ring
    _ = _ := by
        rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
          ← Finset.mul_sum, hw, hz]
        ring

theorem branch_floor (w z : I → ℝ) (m : ℝ)
    (hw : ∑ i, w i = 1) (hz : ∑ i, w i*z i = m) (hn : ∀ i, 0 ≤ w i) :
    m^2 ≤ ∑ i, w i*z i^2 := by
  apply sub_nonneg.mp
  rw [← centered_variance w z m hw hz]
  exact sum_nonneg fun i _ => mul_nonneg (hn i) (sq_nonneg _)

theorem all_branches (w : I → ℝ) (z : J → I → ℝ) (m : J → ℝ)
    (hw : ∑ i, w i = 1) (hz : ∀ j, ∑ i, w i*z j i = m j) (hn : ∀ i, 0 ≤ w i) :
    ∑ j, m j^2 ≤ ∑ j, ∑ i, w i*z j i^2 :=
  sum_le_sum fun j _ => branch_floor w (z j) (m j) hw (hz j) hn

theorem dual_majorant {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (x y : E) : ⟪x,y⟫^2 ≤ ‖x‖^2 * ‖y‖^2 := by
  rw [← sq_abs, ← mul_pow]
  exact pow_le_pow_left₀ (abs_nonneg _) (abs_real_inner_le_norm x y) 2

theorem sum_majorant (x y : I → ℝ) (c : ℝ) (h : ∀ i, x i ≤ c*y i)
    (hy : ∑ i, y i = c) : ∑ i, x i ≤ c^2 := by
  calc
    _ ≤ ∑ i, c*y i := sum_le_sum fun i _ => h i
    _ = _ := by rw [← Finset.mul_sum, hy, pow_two]

theorem kraus_bound (a : I → ℝ) (b : I → ℝ) (h : ∀ i, |a i| ≤ b i) :
    (∑ i, a i)^2 ≤ (∑ i, b i)^2 := by
  rw [← sq_abs]
  exact pow_le_pow_left₀ (abs_nonneg _) ((Finset.abs_sum_le_sum_abs a univ).trans
    (sum_le_sum fun i _ => h i)) 2

theorem branch_perfect (z : J → I → ℝ) (w : I → ℝ)
    (hw : ∑ i, w i = 1) (hz : ∀ i, ∑ j, (z j i)^2 = 1) :
    ∑ j, ∑ i, w i*(z j i)^2 = 1 := by
  rw [Finset.sum_comm]
  simp only [← Finset.mul_sum, hz, mul_one, hw]

-- Necessity of extra guessing power for the four-outcome control.
theorem zero_sum_l1 (x : I → ℝ) (h : ∑ i, x i = 0) :
    2*(∑ i, x i^2) ≤ (∑ i, |x i|)^2 := by
  classical
  have f (i : I) : 2*|x i| ≤ ∑ j, |x j| := by
    have hh := Finset.add_sum_erase univ x (mem_univ i)
    rw [h] at hh
    have hn : ∑ j ∈ univ.erase i, x j = -x i := by linarith
    have ha := Finset.abs_sum_le_sum_abs x (univ.erase i)
    rw [hn, abs_neg] at ha
    rw [← Finset.add_sum_erase univ (fun j => |x j|) (mem_univ i)]
    linarith
  rw [Finset.mul_sum, pow_two, Finset.mul_sum]
  apply sum_le_sum
  intro i _
  nlinarith [mul_le_mul_of_nonneg_right (f i) (abs_nonneg (x i)), sq_abs (x i)]

theorem tetra_lower (x : I → ℝ) (h : ∑ i, x i = 0)
    (q : ∑ i, x i^2 = 4/3) :
    8/3 ≤ (∑ i, |x i|)^2 := by
  linarith [zero_sum_l1 x h]

theorem tetra_attained (x : ℝ) (h : x^2 = 2/3) :
    (|x| + |-x| + 0 + 0)^2 = 8/3 := by
  rw [abs_neg]
  nlinarith [sq_abs x]

theorem polar_error (e : ℝ) (he : 0 ≤ e) (h : e ≤ 1/100) :
    e*(1+e)+e+e+e ≤ 5*e := by nlinarith

theorem ring_tail : (56:ℝ)*(2/1000)^5 < 2/10^12 := by norm_num

theorem guess_gain (x y : ℝ) (hx : x ≤ 0.51808560) (hy : 0.77117165 ≤ y) :
    0.25308604 < y-x := by linarith

theorem guarantee_gap (x y : ℝ) (hx : 0.76791542 ≤ x) (hy : y ≤ 0.51191332) :
    0.25600209 < x-y := by linarith

-- Lower and upper numerical witnesses for an arbitrary finite schedule set.
theorem schedule_upper (p f : I → ℝ) (v : ℝ) (hp : ∀ i, 0 ≤ p i)
    (h : ∑ i, p i = 1) (hf : ∀ i, f i ≤ v) : ∑ i, p i*f i ≤ v := by
  calc
    _ ≤ ∑ i, p i*v := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hf i) (hp i)
    _ = v := by rw [← Finset.sum_mul, h, one_mul]

theorem witness_lower (w a x y : I → ℝ) (v : ℝ) (hw : ∀ i, 0 ≤ w i)
    (h : v ≤ ∑ i, w i*(2*a i*x i - a i^2)) :
    v ≤ ∑ i, w i*(x i^2 + y i^2) := by
  apply h.trans
  apply sum_le_sum
  intro i _
  apply mul_le_mul_of_nonneg_left _ (hw i)
  nlinarith [sq_nonneg (x i-a i), sq_nonneg (y i)]

theorem sqrt_transfer (a b e : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : |a^2-b^2| ≤ e) : (a-b)^2 ≤ e := by
  obtain ⟨hl, hr⟩ := abs_le.mp h
  rcases le_total a b with h1 | h1
  · nlinarith [mul_nonneg ha (sub_nonneg.mpr h1)]
  · nlinarith [mul_nonneg hb (sub_nonneg.mpr h1)]

theorem two_scores (a b e : ℝ) (he : 0 ≤ e)
    (hd : |a-b| ≤ e) (hs : |a+b| ≤ 2+e) :
    |a^2-b^2| ≤ e*(2+e) := by
  rw [sq_sub_sq, abs_mul, mul_comm |a+b|]
  exact mul_le_mul hd hs (abs_nonneg _) he

theorem game_margin (x y : ℝ) (hx : 0.950612 ≤ x) (hy : y ≤ 0.917405) :
    0.0332 < x-y := by linarith

theorem printed_bracket :
    (0.950612 : ℝ) < 0.950614-1/10^10-0.000001-4/10^12 ∧
    (0.9506185 : ℝ)+0.000001 < 0.950620 := by norm_num

end

#print axioms quad_constant
#print axioms quad_minus
#print axioms quad_scale
#print axioms quad_binary
#print axioms plane_bound
#print axioms chord_bound
#print axioms equal_endpoints
#print axioms mass_bound
#print axioms rayleigh
#print axioms chord_error
#print axioms centered_variance
#print axioms branch_floor
#print axioms all_branches
#print axioms dual_majorant
#print axioms sum_majorant
#print axioms kraus_bound
#print axioms branch_perfect
#print axioms zero_sum_l1
#print axioms tetra_lower
#print axioms tetra_attained
#print axioms polar_error
#print axioms ring_tail
#print axioms guess_gain
#print axioms guarantee_gap
#print axioms schedule_upper
#print axioms witness_lower
#print axioms sqrt_transfer
#print axioms two_scores
#print axioms game_margin
#print axioms printed_bracket
end Record305
