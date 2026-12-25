import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Turn
noncomputable section

theorem fluxRotation (d b e p x y : ℝ) (h : x^2+y^2=1) :
    (b*x+d*y)*(e*x-p*y) - (d*x-b*y)*(p*x+e*y) = b*e-d*p := by
  calc
    _ = (b*e-d*p)*(x^2+y^2) := by ring
    _ = _ := by rw [h,mul_one]

theorem gain (s t g : ℝ) (hs : 0 < s) (h : t = g*s) : t/s = g := by
  rw [h,mul_div_cancel_right₀ _ hs.ne']

theorem gap (l₀ l₁ l₂ l₃ r₀ r₁ turn : ℝ)
    (h0 : l₀ = r₀) (h1 : l₁ = r₁) (rise : r₀ < r₁)
    (fall : l₁ < l₂) (load : l₂ ≤ l₃) (h : l₃-l₀ = turn) :
    0 < r₁-r₀ ∧ r₁-r₀ < turn := by
  constructor <;> linarith

theorem returnError (x y base t d w : ℝ) (hx : |x-base| ≤ d)
    (hy : |y-(base+t)| ≤ d) (h : y-x = w) : |t-w| ≤ 2*d := by
  rw [abs_le] at *
  constructor <;> linarith

theorem cancel (x y base t r w shift d : ℝ) (hr : 0 ≤ r) (hu : r ≤ 1)
    (hx : |x-base| ≤ d) (hy : |y-(base+r*t-shift)| ≤ d)
    (ht : |t-w| ≤ 2*d) : |(y-x)-(r*w-shift)| ≤ 4*d := by
  have hn : 0 ≤ d := le_trans (abs_nonneg _) hx
  rw [abs_le] at *
  have h1 := mul_le_mul_of_nonneg_left ht.1 hr
  have h2 := mul_le_mul_of_nonneg_left ht.2 hr
  have h3 := mul_le_mul_of_nonneg_right hu hn
  constructor <;> linarith

theorem readError (x target a b c d e : ℝ)
    (hx : |x-target| ≤ c) (ha : |a| ≤ d) (hb : |b| ≤ e) :
    |x-(target+a-b)| ≤ c+d+e := by
  rw [abs_le] at *
  constructor <;> linarith

theorem term (x h l : ℝ) (hx : x ≠ l) (ha : h ≠ l) :
    -(x-h)*(1+(x-h)/(l-x)) =
    (h-l)^2*(1/(x-l)-1/(h-l)) := by
  have ax : x-l ≠ 0 := sub_ne_zero.mpr hx
  have ah : h-l ≠ 0 := sub_ne_zero.mpr ha
  have al : l-x ≠ 0 := sub_ne_zero.mpr hx.symm
  field_simp
  ring

theorem fold (x h l : ℝ) (hx : x ≠ l) (ha : h ≠ l) (hh : h ≠ x) :
    (h-l)^2*(1/(x-l)-1/(h-l)) = 1/(1/(h-x)-1/(h-l)) := by
  have ax : x-l ≠ 0 := sub_ne_zero.mpr hx
  have ah : h-l ≠ 0 := sub_ne_zero.mpr ha
  have al : h-x ≠ 0 := sub_ne_zero.mpr hh
  have hd : 1/(h-x)-1/(h-l) ≠ 0 := by
    intro h0
    field_simp at h0
    apply hx
    linarith
  apply (eq_div_iff hd).mpr
  field_simp
  ring

theorem cross (x y l : ℝ) (hx : x ≠ l) (hy : y ≠ l) (hne : x ≠ y) :
    -(1/(x-l)-1/(y-l))/(x-y) = 1/(x-l) * (1/(y-l)) := by
  have ax : x-l ≠ 0 := sub_ne_zero.mpr hx
  have ay : y-l ≠ 0 := sub_ne_zero.mpr hy
  have al : x-y ≠ 0 := sub_ne_zero.mpr hne
  field_simp
  ring

end
end Turn

#print axioms Turn.fluxRotation
#print axioms Turn.gain
#print axioms Turn.gap
#print axioms Turn.returnError
#print axioms Turn.cancel
#print axioms Turn.readError
#print axioms Turn.term
#print axioms Turn.fold
#print axioms Turn.cross
