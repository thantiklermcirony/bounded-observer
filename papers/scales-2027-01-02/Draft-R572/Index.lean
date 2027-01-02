import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Supporting algebra for the flat periodic index argument.
The geometric hypotheses, wall classification, volume-algebra sign theorem,
and calculation of reference matrices are external to this file. -/
namespace ReggeIndex
open Finset

theorem edge_cancellation (a b c t : ℝ) (h : (a + b + c) * t = 0) (ht : t ≠ 0) :
    a + b + c = 0 := (mul_eq_zero.mp h).resolve_right ht

theorem triangle_centres (x y z s : ℝ) :
    s*(x+y-z) + s*(y+z-x) + s*(z+x-y) = s*(x+y+z) := by ring

theorem area_row (a b c d : ℝ) :
    (a+b-c) / 4 * d = 4 * ((a+b-c) / 16 * d) := by ring

theorem zero_sum_local {ι : Type*} [Fintype ι] (Q : ι → ℝ)
    (nonneg : ∀ i, 0 ≤ Q i) (cancel : ∑ i, Q i = 0) (i : ι) : Q i = 0 := by
  have h := single_le_sum (f := Q) (fun j _ => nonneg j) (mem_univ i)
  exact le_antisymm (h.trans (le_of_eq cancel)) (nonneg i)

-- The form on T + t U has zero constant term. Hence its cross term is zero.
theorem psd_cross (b c : ℝ) (hc : 0 ≤ c)
    (h : ∀ t : ℝ, 0 ≤ 2 * b * t + c * t^2) : b = 0 := by
  have h1 : 0 < c + 1 := by linarith
  have h2 := h (-b / (c+1))
  field_simp at h2
  nlinarith [mul_nonneg hc (sq_nonneg b)]

theorem primitive_kernel {ι : Type*} [Fintype ι]
    (Q : ι → ℝ) (b c : ι → ℝ) (hc : ∀ i, 0 ≤ c i)
    (localSign : ∀ i (t : ℝ), 0 ≤ Q i + 2*b i*t + c i*t^2)
    (cancel : ∑ i, Q i = 0) (i : ι) : b i = 0 := by
  have nn : ∀ j, 0 ≤ Q j := fun j => by simpa using localSign j 0
  apply psd_cross (b i) (c i) (hc i)
  intro t
  simpa [zero_sum_local Q nn cancel i] using localSign i t

theorem cofactor_sum {ι : Type*} [Fintype ι] (w a b : ι → ℝ) (s D : ℝ)
    (z : ∑ i, w i = 0) (ha : ∑ i, w i*a i = D) (hb : ∑ i, w i*b i = D) :
    ∑ i, w i*(a i+b i-s) = 2*D := by
  simp only [mul_sub, mul_add, sum_sub_distrib, sum_add_distrib, ← sum_mul, z, ha, hb]
  ring

theorem flip_negative (D P v : ℝ) (hd : 0 < D) (hp : 0 < P) (hv : v ≠ 0) :
    -(D/(8*P)) * v^2 < 0 :=
  mul_neg_of_neg_of_pos (neg_neg_of_pos (div_pos hd (mul_pos (by norm_num) hp)))
    (sq_pos_of_ne_zero hv)

theorem new_coordinate (a b t : ℝ) (ha : a ≠ 0) :
    a * ((t-b)/a) + b = t := by field_simp; ring

theorem two_covers (a b n p q : ℝ) (h : a ≠ b)
    (ha : q+(a-1)*p = n*a-1) (hb : q+(b-1)*p = n*b-1) :
    p = n ∧ q = n-1 := by
  have hh : (a-b)*(p-n) = 0 := by linarith
  have e := sub_eq_zero.mp ((mul_eq_zero.mp hh).resolve_left (sub_ne_zero.mpr h))
  exact ⟨e, by rw [e] at ha; linarith⟩

theorem saturation {ι : Type*} [Fintype ι] (p lower : ι → ℝ)
    (h : ∀ i, lower i ≤ p i) (s : ∑ i, p i = ∑ i, lower i) (i : ι) : p i = lower i := by
  apply sub_eq_zero.mp
  exact zero_sum_local (fun j => p j - lower j) (fun j => sub_nonneg.mpr (h j))
    (by rw [sum_sub_distrib, s, sub_self]) i

def polynomial (a b x y : ℝ) : ℝ :=
  2400*(9*a+2*b)^2 + 600*a^2*(6*a+b) -
    a*(2544*x^2+896*x*y+16*y^2) - b*(552*x^2+208*x*y+8*y^2)

theorem polynomial_bound (a b x y : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hx : x^2 ≤ 10*a) (hy : y^2 ≤ 20*b) :
    164480*a^2+70560*a*b+7360*b^2 ≤ polynomial a b x y := by
  have h1 : 2544*x^2+896*x*y+16*y^2 ≤ 29920*a+9280*b := by
    linarith [sq_nonneg (x-y)]
  have h2 : 552*x^2+208*x*y+8*y^2 ≤ 6560*a+2240*b := by
    linarith [sq_nonneg (x-y)]
  unfold polynomial
  linarith only [mul_le_mul_of_nonneg_left h1 ha, mul_le_mul_of_nonneg_left h2 hb,
    mul_nonneg (sq_nonneg a) (show 0 ≤ 6*a+b by linarith)]

theorem polynomial_pos (a b x y : ℝ) (ha : 0 < a) (hb : 0 ≤ b)
    (hx : x^2 ≤ 10*a) (hy : y^2 ≤ 20*b) : 0 < polynomial a b x y := by
  linarith only [polynomial_bound a b x y ha.le hb hx hy, sq_pos_of_pos ha,
    mul_nonneg ha.le hb, sq_nonneg b]

theorem signed_support (w a x y z : ℝ) (h : x+y = z) :
    w*a*x + w*a*y = w*a*z := by rw [← mul_add, h]

theorem eliminate_vertex (a b x y u : ℝ) (h : 0 < a+b) :
    a*(x-u)^2 + b*(y-u)^2 =
      a*b/(a+b)*(x-y)^2 + (a+b)*(u-(a*x+b*y)/(a+b))^2 := by
  field_simp
  ring

theorem weighted_null {ι : Type*} [Fintype ι] (w d : ι → ℝ)
    (hw : ∀ i, 0 < w i) (h : ∑ i, w i * (d i)^2 = 0) (i : ι) : d i = 0 := by
  have hv := zero_sum_local (fun j => w j * (d j)^2)
    (fun j => mul_nonneg (hw j).le (sq_nonneg _)) h i
  exact Classical.byContradiction fun hn => (mul_pos (hw i) (sq_pos_of_ne_zero hn)).ne' hv

theorem long_wave {ι : Type*} [Fintype ι] (w d u : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (balance : ∑ i, w i * d i * u i = 0) :
    ∑ i, w i * (d i)^2 ≤ ∑ i, w i * (d i + u i)^2 := by
  have step : ∀ i, w i * (d i + u i)^2 =
      w i * (d i)^2 + 2 * (w i * d i * u i) + w i * (u i)^2 := by
    intro i; ring
  simp only [step, sum_add_distrib, ← mul_sum, balance, mul_zero, add_zero]
  exact le_add_of_nonneg_right (sum_nonneg fun j _ => mul_nonneg (hw j) (sq_nonneg _))

end ReggeIndex
#print axioms ReggeIndex.edge_cancellation
#print axioms ReggeIndex.triangle_centres
#print axioms ReggeIndex.area_row
#print axioms ReggeIndex.zero_sum_local
#print axioms ReggeIndex.psd_cross
#print axioms ReggeIndex.primitive_kernel
#print axioms ReggeIndex.cofactor_sum
#print axioms ReggeIndex.flip_negative
#print axioms ReggeIndex.new_coordinate
#print axioms ReggeIndex.two_covers
#print axioms ReggeIndex.saturation
#print axioms ReggeIndex.polynomial_bound
#print axioms ReggeIndex.polynomial_pos
#print axioms ReggeIndex.signed_support
#print axioms ReggeIndex.eliminate_vertex
#print axioms ReggeIndex.weighted_null
#print axioms ReggeIndex.long_wave
