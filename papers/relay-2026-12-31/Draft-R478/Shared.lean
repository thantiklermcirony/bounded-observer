import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Conditional pair probabilities and exact arithmetic for a shared tick. -/
namespace Shared478

noncomputable def agree (x y : ℝ) := ((1+x)/2)*((1+y)/2)+((1-x)/2)*((1-y)/2)

theorem balanced (p q : ℝ) :
    ((2*p-1)-(2*q-1))/2 = p-q := by ring

theorem at_time (x y : ℝ) :
    agree x y = (1+x*y)/2 := by unfold agree; ring

theorem weighted_pair {ι : Type*} [Fintype ι] (p x y : ι → ℝ)
    (tot : ∑ i, p i = 1) :
    ((∑ i, p i * agree (x i) (y i)) + (1-agree 0 0))/2 =
      1/2 + (∑ i, p i*x i*y i)/4 := by
  have eq : ∀ i, p i * agree (x i) (y i) = p i/2 + (p i*x i*y i)/2 := by
    intro i
    rw [at_time]; ring
  simp_rw [eq]
  rw [Finset.sum_add_distrib,←Finset.sum_div,←Finset.sum_div,tot,at_time]
  ring

theorem independent {ι : Type*} [Fintype ι] (p q x y : ι → ℝ)
    (centred : ∑ i, p i * x i = 0) :
    ∑ i, ∑ j, (p i * x i) * (q j * y j) = 0 := by
  simp_rw [← Finset.mul_sum]
  rw [← Finset.sum_mul,centred,zero_mul]

theorem shared {ι : Type*} [Fintype ι] (p x : ι → ℝ) (hp : ∀ i, 0 ≤ p i)
    (j : ι) (hj : 0 < p j) (hx : x j ≠ 0) :
    0 < ∑ i, p i * x i * x i := by
  have nn : ∀ i, 0 ≤ p i * x i * x i := by
    intro i
    rw [mul_assoc]
    exact mul_nonneg (hp i) (mul_self_nonneg _)
  have h := Finset.single_le_sum (s := Finset.univ)
    (fun i _ => nn i) (Finset.mem_univ j)
  apply lt_of_lt_of_le _ h
  rw [mul_assoc]
  exact mul_pos hj (mul_self_pos.mpr hx)

theorem angle_cross (ci si cj sj a b : ℝ) :
    ci*sj*b-cj*si*a =
      ((b-a)*(si*cj+ci*sj)+(b+a)*(ci*sj-si*cj))/2 := by ring

theorem overlap_real (ci cj si sj hi hj : ℝ) :
    ci*cj + (1-hi)*si*(1-hj)*sj/4 + (3/4-hi*hj)*si*sj/2 =
      ci*cj + (5/2-hi-hj-hi*hj)*si*sj/4 := by ring

theorem signed_square (v : ℝ) (pos : 24+v ≠ 0) (lt : 8-v ≠ 0) :
    (1-v/8)^2/(1-((8+v)/16)^2) = 4*(8-v)/(24+v) := by
  have t : 1-((8+v)/16)^2=(8-v)*(24+v)/256 := by ring
  rw [t]
  field_simp
  ring

def shell (i j di dj li lj : ℚ) :=
  5/36 * (di*dj*(i-j))^2/(li*lj) * 4 * (768/(576-lj)-1)

theorem six_shells :
    shell 0 2 (1/2) (1/4) 6 (2/3) +
    shell 0 (-2) (1/2) (1/4) 6 (58/3) +
    shell 2 0 (1/4) (1/2) (2/3) 6 +
    shell 2 (-2) (1/4) (1/4) (2/3) (58/3) +
    shell (-2) 0 (1/4) (1/2) (58/3) 6 +
    shell (-2) 2 (1/4) (1/4) (58/3) (2/3) = 61481285/7623424416 := by
  norm_num [shell]

theorem accuracy :
    (1:ℚ)/2 + (61481285/7623424416)/4 = 15308330117/30493697664 := by
  norm_num

theorem threshold (a b y v : ℝ) (left : |a| ≤ b) (separate : b < |v|-y) :
    |a-v| > y := by
  have e := abs_sub_abs_le_abs_sub v a
  rw [abs_sub_comm v a] at e
  linarith

end Shared478

#print axioms Shared478.balanced
#print axioms Shared478.at_time
#print axioms Shared478.weighted_pair
#print axioms Shared478.independent
#print axioms Shared478.shared
#print axioms Shared478.angle_cross
#print axioms Shared478.overlap_real
#print axioms Shared478.signed_square
#print axioms Shared478.six_shells
#print axioms Shared478.accuracy
#print axioms Shared478.threshold
