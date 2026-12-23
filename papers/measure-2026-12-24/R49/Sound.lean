import Mathlib

/- Fixed-density algebra of R49. Acoustics and clock conventions are in Sound.md. -/
namespace R49
noncomputable section

theorem diagonal (z q p w c b m : ℝ) :
    c*(z-w*q)^2 + 2*b*(z-w*q)*q + m*q^2 + p =
      c*z^2 + 2*(b-w*c)*z*q + (m-2*b*w+c*w^2)*q^2 + p := by ring

theorem boost (z q a d t : ℝ) :
    a*(z-t*q)^2+2*(a*t)*(z-t*q)*q+(d+a*t^2)*q^2 =
      a*z^2 + d*q^2 := by ring

theorem polynomial (a c d g e t : ℝ) :
    (c-a*t)*(g-d*t)-e^2 = (c*g-e^2)-(a*g+c*d)*t+a*d*t^2 := by ring

theorem spectral (a c d g e l u x : ℝ)
    (hs : a*d*(l+u) = a*g+c*d)
    (hp : a*d*(l*u) = c*g-e^2)
    (hx : c = a*x) :
    a*d*(u-x)*(x-l) = e^2 ∧ a*(g-d*(l+u-x))=0 := by
  subst c
  constructor
  · linear_combination x*hs - hp
  · linear_combination -hs

theorem recover (a c d g e l u x : ℝ)
    (ha : 0 < a) (he : e ≠ 0)
    (hs : a*d*(l+u) = a*g+c*d)
    (hp : a*d*(l*u) = c*g-e^2)
    (hx : c = a*x) :
    g = e^2*(l+u-x)/(a*(u-x)*(x-l)) := by
  obtain ⟨hj,hk⟩ := spectral _ _ _ _ _ _ _ _ hs hp hx
  have h : a*(u-x)*(x-l) ≠ 0 := by
    intro bad
    have ht : e^2 = 0 := by linear_combination -hj + d*bad
    exact pow_ne_zero 2 he ht
  have hm := (mul_eq_zero.mp hk).resolve_left ha.ne'
  rw [eq_div_iff h, ← hj, sub_eq_zero.mp hm]
  ring

theorem compliance (c g e y : ℝ) (hc : 0 < c) (hy : 0 < y)
    (he : e ≠ 0) (r : (c*g-e^2)*y=g) :
    1/c < y ∨ g < 0 := by
  by_cases h : g < 0
  · exact Or.inr h
  left
  have hmul : 0 < g*(c*y-1) := by
    have t : 0 < e^2*y := by positivity
    linarith
  have hpos := pos_of_mul_pos_right hmul (le_of_not_gt h)
  rw [div_lt_iff₀ hc]
  linarith

theorem staticInverse (c g e y : ℝ) (he : e ≠ 0) (hy : 0 < y)
    (r : (c*g-e^2)*y=g) : g=e^2*y/(c*y-1) := by
  have t : g*(c*y-1)=e^2*y := by linarith
  exact (eq_div_iff (right_ne_zero_of_mul (show g*(c*y-1) ≠ 0 by rw [t]; positivity))).mpr t

theorem hiddenBound (g u e : ℝ) (hu : 0 < u)
    (psd : ∀ r : ℝ, 0 ≤ g-2*r*e+r^2*u) : e^2/u ≤ g := by
  have hv := psd (e/u)
  have h : g-2*(e/u)*e+(e/u)^2*u=g-e^2/u := by
    field_simp
    ring
  rw [h] at hv
  linarith

theorem changeOfCurrent (z q t j y : ℝ) :
    2*z+(z+q)^2+j*q^2+(t+y*q)^2 =
      2*z+z^2+2*z*q+(1+j+y^2)*q^2+t^2+2*t*y*q := by ring

theorem squareSplit (z q a : ℝ) (ha : 0 < a) :
    2*z+(z+q)^2+(a-1)*q^2 =
      2*z+(1-1/a)*z^2+a*(q+z/a)^2 := by
  field_simp
  ring

theorem currentRoot (z q : ℝ) :
    1+2*z+(z+q)^2+q^2 = 1+2*z+z^2/2+2*(q+z/2)^2 := by ring

theorem acousticRead (z j : ℝ) (hz : 0 < z) (hj : 0 < j) :
    (j*z/(1+j+j*z))/(z*(1-j*z/(1+j+j*z))-j*z/(1+j+j*z)) = j := by
  have h : z*(1-j*z/(1+j+j*z))-j*z/(1+j+j*z) = z/(1+j+j*z) := by
    field_simp
    ring
  rw [h]
  field_simp

theorem relativeEnergy (k v : ℝ) (hv : 0 < v) :
    (72*k)^2/(24*18*v) = 12*k^2/v := by field_simp; ring

def inverse (a e l u x : ℝ) := e^2*(l+u-x)/(a*(u-x)*(x-l))

def endpoint (h p w : ℝ) := w^2/(h*p)

def shear (h m w : ℝ) := m/h-w^2/(2*h^3)

theorem densityDerivative (h p w : ℝ → ℝ) (z b c m g : ℝ)
    (hh : 0 < h z) (hp : 0 < p z)
    (dh : HasDerivAt h (p z/(2*h z)) z)
    (dp : HasDerivAt p c z) (dw : HasDerivAt w b z)
    (hg : g=m-2*(w z/p z)*b+(w z/p z)^2*c) :
    HasDerivAt (fun y => endpoint (h y) (p y) (w y))
      (shear (h z) m (w z) - g/h z) z := by
  have deriv := (dw.pow 2).div (dh.mul dp) (by positivity : h z*p z ≠ 0)
  apply deriv.congr_deriv
  rw [hg]
  unfold shear
  norm_num
  field_simp
  ring

theorem integratedInverse
    (h p w m c b a d g e l u x : ℝ → ℝ) (y t : ℝ)
    (pos : ∀ z ∈ Set.uIcc y t, 0 < h z ∧ 0 < p z ∧ 0 < a z ∧ e z ≠ 0)
    (der : ∀ z ∈ Set.uIcc y t, HasDerivAt h (p z/(2*h z)) z ∧
        HasDerivAt p (c z) z ∧ HasDerivAt w (b z) z)
    (eig : ∀ z ∈ Set.uIcc y t, a z*d z*(l z+u z) = a z*g z+c z*d z ∧
        a z*d z*(l z*u z) = c z*g z-e z^2 ∧ c z = a z*x z)
    (hg : ∀ z ∈ Set.uIcc y t, g z=m z-2*(w z/p z)*b z+(w z/p z)^2*c z)
    (hi : IntervalIntegrable (fun z => shear (h z) (m z) (w z)) MeasureTheory.volume y t)
    (hj : IntervalIntegrable (fun z => inverse (a z) (e z) (l z) (u z) (x z)/h z)
      MeasureTheory.volume y t) :
    (∫ z in y..t, shear (h z) (m z) (w z)) =
      endpoint (h t) (p t) (w t) - endpoint (h y) (p y) (w y) +
        ∫ z in y..t, inverse (a z) (e z) (l z) (u z) (x z)/h z := by
  rw [← sub_eq_iff_eq_add, ← intervalIntegral.integral_sub hi hj]
  apply intervalIntegral.integral_eq_sub_of_hasDerivAt _ (hi.sub hj)
  intro z hz
  obtain ⟨hh,hp,ha,he⟩ := pos z hz
  obtain ⟨dh,dp,dw⟩ := der z hz
  obtain ⟨hs,hp',hx⟩ := eig z hz
  have inc : g z = inverse (a z) (e z) (l z) (u z) (x z) :=
    recover _ _ _ _ _ _ _ _ ha he hs hp' hx
  change HasDerivAt _ (shear (h z) (m z) (w z) -
    inverse (a z) (e z) (l z) (u z) (x z) / h z) z
  rw [← inc]
  exact densityDerivative h p w z _ _ _ _ hh hp dh dp dw (hg z hz)

#print axioms diagonal
#print axioms boost
#print axioms polynomial
#print axioms spectral
#print axioms recover
#print axioms compliance
#print axioms staticInverse
#print axioms hiddenBound
#print axioms changeOfCurrent
#print axioms squareSplit
#print axioms currentRoot
#print axioms acousticRead
#print axioms relativeEnergy
#print axioms densityDerivative
#print axioms integratedInverse
end
end R49
