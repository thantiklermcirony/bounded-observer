import Mathlib
namespace Gain

theorem disk {a b r : ℝ} (hr : 0 ≤ r) :
    (∀ x y : ℝ, x^2+y^2=1 → a*x+b*y≤r) ↔ a^2+b^2≤r^2 := by
  constructor
  · intro test
    by_cases z : a^2+b^2 = 0
    · rw [z]; exact sq_nonneg _
    let h := Real.sqrt (a^2+b^2)
    have pos : 0<h := Real.sqrt_pos.mpr (lt_of_le_of_ne (by positivity) (Ne.symm z))
    have sq : h^2=a^2+b^2 := Real.sq_sqrt (by positivity)
    have t := test (a/h) (b/h) (by field_simp; linarith)
    have q : a*(a/h)+b*(b/h) = h := by field_simp;linarith
    rw [q] at t
    nlinarith
  · intro q x y xy
    have z : (a*x+b*y)^2 ≤ r^2 := by
      calc
        _ ≤ (a^2+b^2)*(x^2+y^2) := by nlinarith [sq_nonneg (a*y-b*x)]
        _ ≤ _ := by rwa [xy,mul_one]
    nlinarith

/-- Compare ratios for all relative phases of two local rotations. -/
def All (m q c s k : ℝ) : Prop := ∀ x y : ℝ, x^2+y^2=1 →
  m-q*(c*x+s*y) ≤ k^2*(m-q*x)

theorem sharp {m q c s k : ℝ} (m0 : 0≤ m) (k1 : 1≤k) (circle : c^2+s^2=1) :
    All m q c s k ↔ 2*q^2*k^2*(1-c) ≤ (k^2-1)^2*(m^2-q^2) := by
  have t : All m q c s k ↔
      ∀ x y : ℝ, x^2+y^2=1 → (q*(k^2-c))*x+(-q*s)*y≤(k^2-1)*m := by
    constructor <;> intro f x y h <;> linarith only [f x y h]
  rw [t, disk (mul_nonneg (by nlinarith) m0)]
  have a := congrArg (fun w : ℝ => q^2*w) circle
  constructor <;> intro h <;> linarith only [h,a]

theorem spiral {m q c s k r : ℝ} (m0 : 0≤ m) (k1 : 1≤k) (circle : c^2+s^2=1)
    (positive : 0< m^2-q^2) (pr : 0≤r) (ratio : 2*r^2*(m^2-q^2)=q^2*(1-c)) :
    All m q c s k ↔ 2*r*k ≤ k^2-1 := by
  rw [sharp m0 k1 circle]
  calc
    _ ↔ (2*r*k)^2*(m^2-q^2) ≤ (k^2-1)^2*(m^2-q^2) := by
      have a := congrArg (fun w : ℝ => 2*k^2*w) ratio
      constructor <;> intro h <;> linarith only [a,h]
    _ ↔ _ := by
      rw [mul_le_mul_iff_left₀ positive]
      exact sq_le_sq₀ (by exact mul_nonneg (by positivity) (by linarith)) (by nlinarith)

theorem solve {k r : ℝ} (k1 : 1≤k) (pr : 0≤r) :
    2*r*k ≤ k^2-1 ↔ r + Real.sqrt (1+r^2) ≤ k := by
  rw [← le_sub_iff_add_le', Real.sqrt_le_iff]
  constructor
  · intro h
    constructor
    · by_contra! a
      nlinarith
    · nlinarith
  · intro h
    nlinarith [h.2]

theorem product {a b : ℝ} (ha : 1≤a) (hb : 1≤b) :
    (a*b-1)/(a*b+1)=((a-1)/(a+1)+(b-1)/(b+1))/(1+(a-1)/(a+1)*((b-1)/(b+1))) := by
  have pa : 0<a := by linarith
  have pb : 0<b := by linarith
  have z : 0<1+(a-1)/(a+1)*((b-1)/(b+1)) :=
    add_pos_of_pos_of_nonneg one_pos (mul_nonneg
      (div_nonneg (by linarith) (by positivity)) (div_nonneg (by linarith) (by positivity)))
  rw [eq_div_iff z.ne']
  field_simp
  ring

end Gain

#print axioms Gain.disk
#print axioms Gain.sharp
#print axioms Gain.spiral
#print axioms Gain.solve
#print axioms Gain.product
