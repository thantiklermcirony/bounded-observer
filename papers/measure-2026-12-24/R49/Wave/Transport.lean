import Mathlib

/- R49. Wave normalization, scalar spectral estimates and a finite summation bound.
   The time evolution and operator argument are written in Wave.md. -/
namespace R49Wave
open Finset
noncomputable section

theorem pairFlux (t r v : ℝ) :
    (v * Real.cos t) * (-(r * Real.sin t)) +
    (v * Real.sin t) * (r * Real.cos t) = 0 := by ring

theorem pairStress (t v : ℝ) :
    (v * Real.cos t)^2 + (v * Real.sin t)^2 = v^2 := by
  linear_combination v^2 * Real.sin_sq_add_cos_sq t

theorem conserved (a b h w : ℝ) :
    3 * (b*(-3*h*b-w^2*a)-h*w^2*a^2+w^2*a*b) +
    3*h*(3/2*(b^2+w^2*a^2)+1/2*(3*b^2-w^2*a^2)) = 0 := by ring

theorem momentDrift (a b h w : ℝ) :
    6*h*(b^2+w^2*a^2)+2*b*(-3*h*b-w^2*a)-2*h*w^2*a^2+2*w^2*a*b =
    4*h*w^2*a^2 := by ring

theorem spectral (h r e v : ℝ) (hh : 1 ≤ h) (hr : h ≤ r)
    (hv : 0 < v) (he : 0 ≤ e) (hs : r^2=h^2+e/v) :
    2*v*(r-h)=2*e/(r+h) ∧
    2*v*(1-h/r) ≤ e/h^2 ∧
    0 ≤ e/h-2*e/(r+h) ∧
    e/h-2*e/(r+h) ≤ e^2/(4*v) := by
  have hp : 0 < h := by linarith
  have hq : 0 < r := by linarith
  have heq : (r-h)*(r+h)*v = e := by
    have h1 : r^2-h^2=e/v := by linarith
    rw [eq_div_iff hv.ne'] at h1
    linarith
  have eq : r-h=e/((r+h)*v) := by
    rw [eq_div_iff (by positivity : (r+h)*v ≠ 0)]
    linarith
  have g : e/h-2*e/(r+h)=e^2/(h*(r+h)^2*v) := by
    field_simp
    linear_combination e*heq
  refine ⟨?_, ?_, ?_, ?_⟩
  · field_simp
    linarith
  · rw [show 1-h/r=(r-h)/r by field_simp,eq]
    have ht : 2*h^2 ≤ (r+h)*r := by nlinarith
    field_simp
    nlinarith [mul_le_mul_of_nonneg_right ht he]
  · rw [g]
    positivity
  · rw [g]
    have hs' : 4 ≤ h*(r+h)^2 := by
      have hi : 4 ≤ (r+h)^2 := by nlinarith
      nlinarith
    exact div_le_div_of_nonneg_left (sq_nonneg e) (by positivity)
      (by nlinarith [mul_le_mul_of_nonneg_right hs' hv.le])

theorem binomialStep (p f : ℕ → ℝ) (n : ℕ) :
    ∑ j ∈ range n, p j * (f (j+1) - f j) =
    p n*f n - p 0*f 0 + ∑ j ∈ range n, (p j-p (j+1))*f (j+1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih, sum_range_succ]
    ring

theorem transfer (p f : ℕ → ℝ) (n : ℕ) (M D : ℝ) (hD : 0 ≤ D)
    (h0 : p n = 0) (hf : ∀ i : ℕ, |f i| ≤ D)
    (hv : |p 0| + ∑ j ∈ range n, |p j-p (j+1)| ≤ 2*M) :
    |∑ j ∈ range n, p j * (f (j+1) - f j)| / 2 ≤ D*M := by
  rw [binomialStep, h0, zero_mul, zero_sub]
  have h : |∑ j ∈ range n, (p j-p (j+1))*f (j+1)| ≤
      (∑ j ∈ range n, |p j-p (j+1)|)*D := by
    rw [sum_mul]
    apply le_trans (abs_sum_le_sum_abs _ _)
    apply sum_le_sum
    intro j _
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (hf _) (abs_nonneg _)
  have ha : |-(p 0*f 0)| ≤ |p 0| * D := by
    rw [abs_neg,abs_mul]
    exact mul_le_mul_of_nonneg_left (hf _) (abs_nonneg _)
  have hab := abs_add_le (-(p 0*f 0)) (∑ j ∈ range n, (p j-p (j+1))*f (j+1))
  linarith [mul_le_mul_of_nonneg_right hv hD]

theorem finiteSignal (s a b : ℝ)
    (h : |a-s| ≤ 6/(10^6)+8/(10^12))
    (g : |b-a| ≤ 109*(1.415/10^6)) : |b-s| < 0.000161 := by
  rw [abs_le] at h g
  rw [abs_lt]
  constructor <;> linarith

theorem coherent (err p : ℝ)
    (he : err ≤ 0.232*(1500/(10^6)+4*10^6/(24*10^12)))
    (hp : p ≤ 0.00053+err) : 0.9991 < 1-p := by linarith

theorem referenceBound (err d : ℝ)
    (hd : d ≤ 109) (h : err ≤ 2*d*(5*10^5)/(10^12)) :
    err < 0.0001091 := by linarith

theorem sameTrial (d r fail joint : ℝ)
    (hd : 0 ≤ d) (hup : d^2 ≤ 2/10^8)
    (hr : 0 ≤ r) (hr2 : r^2 ≤ 879/10^6)
    (hf : fail ≤ (r+d)^2)
    (hj : 1-d^2-fail ≤ joint) : 0.999112 < joint := by
  have h : d ≤ 0.0001415 := by nlinarith
  have g : r ≤ 0.02965 := by nlinarith
  nlinarith [mul_le_mul g h hd (by norm_num)]

theorem tangentGap (a b : ℝ) (ha : 0 < a) :
    a + (b^2-a^2)/(2*a)-b = (b-a)^2/(2*a) := by
  field_simp
  ring

theorem twoArms (a b c : ℝ) (ha : 0 < a) :
    (a+(b^2-a^2)/(2*a)-b) + (a+(c^2-a^2)/(2*a)-c) =
    ((b-a)^2+(c-a)^2)/(2*a) := by
  rw [tangentGap a b ha, tangentGap a c ha, add_div]

theorem gapPositive (a b c : ℝ) (ha : 0 < a) (hne : b ≠ a ∨ c ≠ a) :
    0 < ((b-a)^2+(c-a)^2)/(2*a) := by
  apply div_pos _ (by positivity)
  rcases hne with h|h
  · exact add_pos_of_pos_of_nonneg (sq_pos_of_ne_zero (sub_ne_zero.mpr h)) (sq_nonneg _)
  · exact add_pos_of_nonneg_of_pos (sq_nonneg _) (sq_pos_of_ne_zero (sub_ne_zero.mpr h))

theorem disjoint (x y r : ℝ) (hs : 0.0515 < x+y) (hx : x ≤ r) (hy : y ≤ r) :
    0.0172 < r := by linarith

#print axioms pairFlux
#print axioms pairStress
#print axioms conserved
#print axioms momentDrift
#print axioms spectral
#print axioms binomialStep
#print axioms transfer
#print axioms finiteSignal
#print axioms coherent
#print axioms referenceBound
#print axioms sameTrial
#print axioms tangentGap
#print axioms twoArms
#print axioms gapPositive
#print axioms disjoint
end
end R49Wave
