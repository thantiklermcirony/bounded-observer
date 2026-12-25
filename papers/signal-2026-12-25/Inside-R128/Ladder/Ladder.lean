import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace Ladder
open Real
noncomputable section

def signal (a b c u : ℝ) := a + b * cos u + c * sin u

theorem reflection (a b c u : ℝ) :
    signal a b (-c) (-u) = signal a b c u := by
  simp [signal]

theorem centered (a b c u t : ℝ) :
    signal a b c (u+t) + signal a b c (u-t) =
    2 * cos t * signal a b c u + 2 * (1 - cos t) * a := by
  simp only [signal, cos_add, cos_sub, sin_add, sin_sub]
  ring

theorem recurrence (a b c u t : ℝ) :
    signal a b c (u+3*t) - signal a b c u =
    (1+2*cos t) * (signal a b c (u+2*t) - signal a b c (u+t)) := by
  have h := centered a b c (u+2*t) t
  have k := centered a b c (u+t) t
  rw [show u+2*t+t=u+3*t by ring, show u+2*t-t=u+t by ring] at h
  rw [show u+t+t=u+2*t by ring, add_sub_cancel_right] at k
  linear_combination h - k

theorem local_error (p q r s P Q R S x e : ℝ)
    (hp : |p-P| ≤ e) (hq : |q-Q| ≤ e) (hr : |r-R| ≤ e) (hs : |s-S| ≤ e)
    (h : S-P = (1+2*x)*(R-Q)) :
    |s-p - (1+2*x)*(r-q)| ≤ 2*e*(1+|1+2*x|) := by
  rw [show s-p-(1+2*x)*(r-q) = ((s-S)-(p-P))-(1+2*x)*((r-R)-(q-Q)) by
    linear_combination h]
  refine (abs_sub _ _).trans ?_
  rw [abs_mul]
  have h1 := (abs_sub (s-S) (p-P)).trans (add_le_add hs hp)
  have h2 := (abs_sub (r-R) (q-Q)).trans (add_le_add hr hq)
  linarith only [h1, mul_le_mul_of_nonneg_left h2 (abs_nonneg (1+2*x))]

theorem exact_unique (d y x z : ℝ) (hd : d ≠ 0)
    (hx : y = (1+2*x)*d) (hz : y = (1+2*z)*d) : x=z := by
  have h := mul_right_cancel₀ hd (hx.symm.trans hz)
  linarith

theorem diameter (d y x z e : ℝ)
    (hx : |y-(1+2*x)*d| ≤ 2*e*(1+|1+2*x|))
    (hz : |y-(1+2*z)*d| ≤ 2*e*(1+|1+2*z|)) :
    |x-z| * |d| ≤ e * (2 + |1+2*x| + |1+2*z|) := by
  have h := (abs_sub (y-(1+2*z)*d) (y-(1+2*x)*d)).trans (add_le_add hz hx)
  rw [show y-(1+2*z)*d - (y-(1+2*x)*d) = 2*((x-z)*d) by ring, abs_mul, abs_mul,
    abs_of_pos (show (0:ℝ)<2 by norm_num)] at h
  linarith only [h]

/- Columns [1,u,v] at four arbitrary settings. -/
def det (u v s t j k : ℝ) := (s-u)*(k-v) - (j-u)*(t-v)

def row (a b c u v : ℝ) := a + b*u + c*v

def form (d f g h p q r s : ℝ) := d*p + f*q + g*r + h*s

theorem cofactor (a b c u v U V m n M N : ℝ) :
    form (det U V m n M N) (-(det u v m n M N)) (det u v U V M N) (-(det u v U V m n))
      (row a b c u v) (row a b c U V) (row a b c m n) (row a b c M N) = 0 := by
  unfold form row det
  ring

theorem weighted_error (d f g h p q r s P Q R S e : ℝ)
    (hp : |p-P| ≤ e) (hq : |q-Q| ≤ e) (hr : |r-R| ≤ e) (hs : |s-S| ≤ e)
    (cancel : form d f g h P Q R S = 0) :
    |form d f g h p q r s| ≤ e*(|d|+|f|+|g|+|h|) := by
  rw [show form d f g h p q r s = form d f g h (p-P) (q-Q) (r-R) (s-S) by
    unfold form at *
    linear_combination cancel]
  unfold form
  have h1 := abs_add_le (d*(p-P)) (f*(q-Q))
  have h2 := abs_add_le (d*(p-P)+f*(q-Q)) (g*(r-R))
  have h3 := abs_add_le (d*(p-P)+f*(q-Q)+g*(r-R)) (h*(s-S))
  have err (w t : ℝ) (ht : |t| ≤ e) : |w*t| ≤ |w| * e := by
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left ht (abs_nonneg w)
  linarith only [h1,h2,h3,err d _ hp,err f _ hq,err g _ hr,err h _ hs]

theorem all_four (a b c u v U V m n M N p q r s e : ℝ)
    (hp : |p-row a b c u v| ≤ e) (hq : |q-row a b c U V| ≤ e)
    (hr : |r-row a b c m n| ≤ e) (hs : |s-row a b c M N| ≤ e) :
    |form (det U V m n M N) (-(det u v m n M N)) (det u v U V M N)
       (-(det u v U V m n)) p q r s| ≤
    e*(|det U V m n M N|+|det u v m n M N|+|det u v U V M N|+|det u v U V m n|) := by
  simpa only [abs_neg] using
    weighted_error _ _ _ _ _ _ _ _ _ _ _ _ _ hp hq hr hs
      (cofactor a b c u v U V m n M N)

theorem next_row (a b c x u v U V m n : ℝ) :
    row a b c (u+(1+2*x)*(m-U)) (v+(1+2*x)*(n-V)) =
    row a b c u v + (1+2*x) * (row a b c m n - row a b c U V) := by
  unfold row
  ring

theorem span_first_three (p q r : ℝ) :
    row p (q-p) (r-p) 0 0 = p ∧ row p (q-p) (r-p) 1 0 = q ∧
    row p (q-p) (r-p) 0 1 = r := by
  unfold row
  constructor
  · ring
  constructor <;> ring

/- At the same angle, cancellation over all counts must be compatible
   with one constant and a pair of quadratures. -/
theorem first_determinant (t : ℝ) :
    det (cos 0) (sin 0) (cos t) (sin t) (cos (2*t)) (sin (2*t)) =
    2 * (1-cos t) * sin t := by
  rw [cos_zero,sin_zero,cos_two_mul,sin_two_mul]
  unfold det
  ring

theorem crossing_zero (m v r w : ℝ)
    (hm : |v-m| ≤ r) (hv : w < |m|-r) : w < |v| := by
  have h := abs_sub v (v-m)
  rw [sub_sub_cancel] at h
  linarith

theorem midpoint (p q e : ℝ) (h : |p-q| ≤ 2*e) :
    |(p+q)/2-p| ≤ e ∧ |(p+q)/2-q| ≤ e := by
  rw [abs_le] at h
  rw [abs_le,abs_le]
  constructor <;> constructor <;> linarith

theorem horner_step (m x v y r w c : ℝ) (hy : |y-v| ≤ r) (hx : |x-m| ≤ w) :
    |(x*y+c)-(m*v+c)| ≤ (|m|+w)*r + |v| * w := by
  have h := (abs_add_le m (x-m)).trans (add_le_add (le_refl _) hx)
  rw [add_sub_cancel] at h
  rw [show x*y+c-(m*v+c) = x*(y-v)+v*(x-m) by ring]
  apply (abs_add_le _ _).trans
  rw [abs_mul,abs_mul]
  exact add_le_add (mul_le_mul h hy (abs_nonneg _) ((abs_nonneg _).trans h))
    (mul_le_mul_of_nonneg_left hx (abs_nonneg _))

theorem drift (p q r s x a b : ℝ) (h : s-p = (1+2*x)*(r-q)) :
    (s+a+3*b)-(p+a)-(1+2*x)*((r+a+2*b)-(q+a+b)) = 2*(1-x)*b := by
  linear_combination h

theorem fit_offset (a b c t : ℝ) :
    signal a b c (2*t) + signal a b c 0 - 2*cos t*signal a b c t =
      2*(1-cos t)*a := by
  have h := centered a b c t t
  rw [← two_mul, sub_self] at h
  linarith only [h]

end
end Ladder

#print axioms Ladder.reflection
#print axioms Ladder.centered
#print axioms Ladder.recurrence
#print axioms Ladder.local_error
#print axioms Ladder.exact_unique
#print axioms Ladder.diameter
#print axioms Ladder.cofactor
#print axioms Ladder.weighted_error
#print axioms Ladder.all_four
#print axioms Ladder.next_row
#print axioms Ladder.span_first_three
#print axioms Ladder.first_determinant
#print axioms Ladder.crossing_zero
#print axioms Ladder.midpoint
#print axioms Ladder.horner_step
#print axioms Ladder.drift
#print axioms Ladder.fit_offset
