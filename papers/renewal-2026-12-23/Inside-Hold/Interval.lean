import Edge
noncomputable section
open Edge
namespace Interval

theorem det (u y z b r : ℝ) (h : |u| ≤ b)
    (j : |y| ≤ b) (k : |z| ≤ (1+r)*b) :
    |u*z+y^2| ≤ (2+r)*b^2 := by
  have hb : 0 ≤ b := le_trans (abs_nonneg _) h
  calc
    _ ≤ |u*z|+|y^2| := abs_add_le _ _
    _ = |u| * |z|+|y|^2 := by rw [abs_mul, abs_pow]
    _ ≤ b*((1+r)*b)+b^2 := by gcongr
    _ = _ := by ring

theorem window (u w y z b r : ℝ) (h : |u| ≤ b)
    (j : |y| ≤ b) (k : |z| ≤ (1+r)*b) :
    1-r^2/4-(2+r)*b^2/2 ≤ (1+signal r u w (u*z+y^2))/2 := by
  have a := le_trans (le_abs_self _) (det u y z b r h j k)
  unfold signal
  nlinarith only [a,sq_nonneg (r*u),sq_nonneg (r*w)]

theorem longCase (u w y z : ℝ)
    (h : |u| ≤ 51/4000) (j : |y| ≤ 51/4000) (k : |z| ≤ (1+1/50)*(51/4000)) :
    999735/1000000 ≤ (1 + signal (1/50) u w (u*z+y^2))/2 := by
  refine le_trans ?_ (window u w y z _ (1/50) h j k)
  norm_num

theorem stepBound (e : ℕ → ℝ) (d : ℝ) (h : e 0 = 0)
    (step : ∀ i, e (i+1) ≤ e i + d) (n : ℕ) : e n ≤ n*d := by
  induction n with
  | zero => simp [h]
  | succ n ih =>
    refine le_trans (step n) ?_
    push_cast
    linarith

theorem interpolate (p guess c h d : ℝ)
    (grid : c ≤ guess) (rounding : |guess-p| ≤ h)
    (s : ℝ) (near : |p-s| ≤ d) : c-h-d ≤ s := by
  linarith [(le_abs_self _).trans rounding, (le_abs_self _).trans near]

theorem smallCase (s p guess : ℝ) (grid : 993287916/1000000000 ≤ guess)
    (rounding : |guess-p| ≤ 1/10000000000000)
    (near : |p-s| ≤ 1/2560) : 9928972/10000000 ≤ s := by
  refine le_trans ?_ (interpolate p guess _ _ _ grid rounding s near)
  norm_num

theorem average (r w d m : ℝ) (nn : 0 ≤ w) (cap : d ≤ 2*m) :
    1-r^2/4-m ≤ (1+(1-r^2/2*(1-w)-d))/2 := by
  nlinarith [mul_nonneg (sq_nonneg r) nn]

theorem decay (r : ℝ) (hr : 1 < r) :
    1-r^2/2*(1-(1-r⁻¹^2)^2) = 1/(2*r^2) := by
  have hp : 0 < r := by linarith
  field_simp
  ring

end Interval

#print axioms Interval.det
#print axioms Interval.window
#print axioms Interval.longCase
#print axioms Interval.stepBound
#print axioms Interval.interpolate
#print axioms Interval.smallCase
#print axioms Interval.average
#print axioms Interval.decay
