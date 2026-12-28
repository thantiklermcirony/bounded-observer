import Mathlib

/-! Scalar reductions for the internal clock test.
u is the background-corrected energy, w is the response to the reference.
m stands for the readout contrast, and b for a static log preference. -/
namespace Clock360

def score (b q u h w : ℝ) := b - q*(u+h*w)

noncomputable def parabola (b q u t : ℝ) := b-q*u-q^2*t/2

theorem quadratic_cancel (b q u t : ℝ) :
    3*parabola b 0 u t - 4*parabola b q u t + parabola b (2*q) u t = 2*q*u := by
  unfold parabola
  ring

theorem quadratic_check (b q u t : ℝ) :
    parabola b (3*q) u t - 3*parabola b (2*q) u t +
      3*parabola b q u t - parabola b 0 u t = 0 := by
  unfold parabola
  ring

theorem double_difference (b q q' u h w : ℝ) :
    score b q u h w - score b q' u h w = -(q-q')*(u+h*w) := by
  unfold score
  ring

theorem calibration (b q q' u h w : ℝ) :
    (score b q u h w - score b q' u h w) -
    (score b q u 0 w - score b q' u 0 w) = -(q-q')*h*w := by
  rw [double_difference, double_difference]
  ring

theorem cancellation (m slope h w : ℝ) :
    m + (h-slope)*w - m = (h-slope)*w := by ring

theorem nulling {s h w : ℝ} (hw : w ≠ 0) :
    (h-s)*w = 0 ↔ h=s := by
  simp [mul_eq_zero,hw,sub_eq_zero]

theorem recovery {s h w : ℝ} (hw : w ≠ 0) (hh : h ≠ 0) :
    -h * ((0-s)*w) / ((h-s)*w - (0-s)*w) = s := by
  have eq : (h-s)*w - (0-s)*w = h*w := by ring
  rw [eq]
  field_simp
  ring

theorem invisible (s h : ℝ) : (h-s)*0=0 := by ring

theorem redistribution (e s d z : ℝ) :
    (e+z*d)-(s+z)*d = e-s*d := by ring

theorem clock_rectangle (x y a b f g : ℝ) :
    ((x+a+x*f)-(x+b+x*g))-((y+a+y*f)-(y+b+y*g))=(x-y)*(f-g) := by ring

theorem same_total (e d f s t : ℝ) :
    (e-s*d + (t-e)-s*(f-d)) = t-s*f := by ring

theorem slope_shift (x e d s : ℝ) :
    x*(e-s*d) = x*e - s*(x*d) := by ring

end Clock360

#print axioms Clock360.quadratic_cancel
#print axioms Clock360.quadratic_check
#print axioms Clock360.double_difference
#print axioms Clock360.calibration
#print axioms Clock360.cancellation
#print axioms Clock360.nulling
#print axioms Clock360.recovery
#print axioms Clock360.invisible
#print axioms Clock360.redistribution
#print axioms Clock360.clock_rectangle
#print axioms Clock360.same_total
#print axioms Clock360.slope_shift
