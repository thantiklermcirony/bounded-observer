import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Algebra for the R395 memory-only readout. The dynamical response,
interpolation nodes, integration by parts and sampling are separate arguments. -/
namespace Memory395

theorem comparison (r t a b x y dx dy eps : ℝ)
    (response₀ : x = 2*r*t*a + dx) (response₁ : y = 2*r*t*b + dy)
    (rem₀ : |dx| ≤ 2*t^2) (rem₁ : |dy| ≤ 2*t^2)
    (matchRead : |x-y| ≤ 2*eps) :
    |2*r*t*(a-b)| ≤ 2*eps + 4*t^2 := by
  have d₀ := abs_le.mp rem₀
  have d₁ := abs_le.mp rem₁
  have h := abs_le.mp matchRead
  apply abs_le.mpr
  constructor <;> linarith

theorem primitive (r t z eps : ℝ) (hr : 0 < r) (ht : 0 < t)
    (raw : |2*r*t*z| ≤ 2*eps+4*t^2) :
    |z| ≤ (eps+2*t^2)/(r*t) := by
  rw [abs_mul, abs_of_pos (show 0 < 2*r*t by positivity)] at raw
  rw [le_div_iff₀ (mul_pos hr ht)]
  linarith

theorem interpolation {ι : Type} (s : Finset ι) (w y : ι → ℝ) (m b : ℝ)
    (norm : ∑ i ∈ s, |w i| = m)
    (obs : ∀ i ∈ s, |y i| ≤ b) :
    |∑ i ∈ s, w i * y i| ≤ m*b := by
  calc
    _ ≤ ∑ i ∈ s, |w i * y i| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ s, |w i| * b := by
      apply Finset.sum_le_sum
      intro i hi
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (obs i hi) (abs_nonneg _)
    _ = m*b := by rw [← Finset.sum_mul, norm]

theorem multilevel (r L m eps rem z : ℝ) (hr : 0 < r) (hL : 0 < L)
    (raw : |2*r*L*z| ≤ m*(2*eps+2*rem)) :
    |z| ≤ m*(eps+rem)/(r*L) := by
  rw [abs_mul, abs_of_pos (show 0 < 2*r*L by positivity)] at raw
  rw [le_div_iff₀ (mul_pos hr hL)]
  linarith

theorem current (angle z a b eps : ℝ) (ht : 0 < angle)
    (integral : b-a = -2*angle*z)
    (start : |a| ≤ 2*eps) (stop : |b| ≤ 2*eps) :
    |z| ≤ 2*eps/angle := by
  have ha := abs_le.mp start
  have hb := abs_le.mp stop
  rw [abs_le]
  constructor
  · rw [← neg_div, div_le_iff₀ ht]
    linarith
  · rw [le_div_iff₀ ht]
    linarith

end Memory395
#print axioms Memory395.comparison
#print axioms Memory395.primitive
#print axioms Memory395.interpolation
#print axioms Memory395.multilevel
#print axioms Memory395.current
