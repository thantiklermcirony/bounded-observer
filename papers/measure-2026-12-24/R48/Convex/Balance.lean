import Mathlib

/- R48. Integral response from directional convexity along a composition ray.
   h = rate, p = derivative along the ray, w = composition derivative.
   m, b, c are the composition, mixed and radial second derivatives. -/
namespace R48Balance
noncomputable section

def boundary (h p w : ℝ) := w^2 / (h*p)
def response (h w m : ℝ) := m/h - w^2/(2*h^3)
def change (h p w b c : ℝ) :=
  ((2*w*b)*(h*p) - w^2*((p/(2*h))*p+h*c)) / (h*p)^2

theorem balance (h p w m b c : ℝ) (hh : 0 < h) (hp : 0 < p) :
    response h w m = change h p w b c +
       (m-2*(w/p)*b+(w/p)^2*c)/h := by
  unfold response change
  field_simp
  ring

theorem lower (h p w m b c : ℝ) (hh : 0 < h) (hp : 0 < p)
    (convex : ∀ r : ℝ, 0 ≤ m - 2*r*b + r^2*c) :
    change h p w b c ≤ response h w m := by
  rw [balance h p w m b c hh hp]
  exact le_add_of_nonneg_right (div_nonneg (convex _) hh.le)

theorem derivative {h p w : ℝ → ℝ} {z b c : ℝ}
    (hh : 0 < h z) (hp : 0 < p z)
    (dh : HasDerivAt h (p z / (2*h z)) z)
    (dp : HasDerivAt p c z) (dw : HasDerivAt w b z) :
    HasDerivAt (fun y => boundary (h y) (p y) (w y))
      (change (h z) (p z) (w z) b c) z := by
  have e := (dw.pow 2).div (dh.mul dp) (by positivity : h z * p z ≠ 0)
  unfold boundary change
  apply e.congr_deriv
  norm_num

theorem integralResponse (h p w m b c : ℝ → ℝ) (l u : ℝ) (hl : l ≤ u)
    (hh : ∀ z ∈ Set.Icc l u, 0 < h z)
    (hp : ∀ z ∈ Set.Icc l u, 0 < p z)
    (dh : ∀ z ∈ Set.Icc l u, HasDerivAt h (p z / (2*h z)) z)
    (dp : ∀ z ∈ Set.Icc l u, HasDerivAt p (c z) z)
    (dw : ∀ z ∈ Set.Icc l u, HasDerivAt w (b z) z)
    (convex : ∀ z ∈ Set.Icc l u, ∀ r : ℝ, 0 ≤ m z - 2*r*b z + r^2*c z)
    (ia : IntervalIntegrable (fun z => change (h z) (p z) (w z) (b z) (c z))
      MeasureTheory.volume l u)
    (ig : IntervalIntegrable (fun z => response (h z) (w z) (m z))
      MeasureTheory.volume l u) :
    boundary (h u) (p u) (w u) - boundary (h l) (p l) (w l) ≤
    ∫ z in l..u, response (h z) (w z) (m z) := by
  have diff : ∀ z ∈ Set.uIcc l u,
      HasDerivAt (fun y => boundary (h y) (p y) (w y))
        (change (h z) (p z) (w z) (b z) (c z)) z := by
    rw [Set.uIcc_of_le hl]
    intro z hz
    exact derivative (hh z hz) (hp z hz) (dh z hz) (dp z hz) (dw z hz)
  exact (intervalIntegral.integral_eq_sub_of_hasDerivAt diff ia).symm.le.trans
    (intervalIntegral.integral_mono_on hl ia ig (fun z hz =>
      lower _ _ _ _ _ _ (hh z hz) (hp z hz) (convex z hz)))

theorem active (lo hi v q : ℝ) (hv : 0 < v) (hq : q ≠ 0)
    (h : q^2/v-lo ≤ hi) (hl : lo = 0) : 0 < hi := by
  rw [hl, sub_zero] at h
  exact lt_of_lt_of_le (by positivity) h

theorem calibrated (z m : ℝ) (hz : 0 ≤ z)
    (convex : ∀ r : ℝ, 0 ≤ m-2*r*2+r^2*2) :
    2*(1+2*z)/(1+z)^3 ≤ response (1+z) (2*z) m := by
  have hm : 2 ≤ m := by linarith [convex 1]
  unfold response
  have h : 0 ≤ (m-2)*(1+z)^2 :=
    mul_nonneg (by linarith) (sq_nonneg _)
  field_simp
  linarith

theorem primitive (z : ℝ) (hz : 0 ≤ z) :
    HasDerivAt (fun t : ℝ => -4/(1+t)+1/(1+t)^2)
      (2*(1+2*z)/(1+z)^3) z := by
  have e : 1 + z ≠ 0 := by positivity
  have d := (hasDerivAt_id' z).const_add 1
  have g := ((hasDerivAt_const z (-4:ℝ)).div d e).add
    ((hasDerivAt_const z (1:ℝ)).div (d.pow 2) (pow_ne_zero 2 e))
  apply g.congr_deriv
  norm_num
  field_simp
  ring

theorem calibratedTotal (m : ℝ → ℝ)
    (convex : ∀ z ∈ Set.Icc (0:ℝ) 1, ∀ r : ℝ, 0 ≤ m z-2*r*2+r^2*2)
    (hint : IntervalIntegrable (fun z => response (1+z) (2*z) (m z))
      MeasureTheory.volume 0 1) :
    (5:ℝ)/4 ≤ ∫ z in (0:ℝ)..1, response (1+z) (2*z) (m z) := by
  have hc : ContinuousOn (fun z : ℝ => 2*(1+2*z)/(1+z)^3) (Set.Icc 0 1) := by
    have h1 : ContinuousOn (fun z : ℝ => 2*(1+2*z)) (Set.Icc 0 1) := by fun_prop
    have h2 : ContinuousOn (fun z : ℝ => (1+z)^3) (Set.Icc 0 1) := by fun_prop
    have hn : ∀ z ∈ Set.Icc (0:ℝ) 1, (1+z)^3 ≠ 0 :=
      fun _ hz => pow_ne_zero 3 (by linarith [hz.1])
    exact h1.div h2 hn
  have hg := ContinuousOn.intervalIntegrable_of_Icc
    (μ:=MeasureTheory.volume) (by norm_num) hc
  have hf : ∀ z ∈ Set.uIcc (0:ℝ) 1,
      HasDerivAt (fun t : ℝ => -4/(1+t)+1/(1+t)^2)
        (2*(1+2*z)/(1+z)^3) z := by
    rw [Set.uIcc_of_le zero_le_one]
    exact fun z hz => primitive z hz.1
  have h := intervalIntegral.integral_mono_on zero_le_one hg hint
    (fun z hz => calibrated z _ hz.1 (convex z hz))
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hf hg] at h
  norm_num at h
  linarith

theorem directionalMinimum (h m b c : ℝ) (hc : 0 < c)
    (convex : ∀ r : ℝ, 0 ≤ m - 2*r*b + r^2*c) (hh : 0 < h) (w : ℝ) :
    response h w (b^2/c) ≤ response h w m := by
  have hp : b^2/c ≤ m := by
    have he := convex (b/c)
    have e : m - 2*(b/c)*b + (b/c)^2*c = m-b^2/c := by
      field_simp
      ring
    rw [e] at he
    linarith
  unfold response
  have h0 := div_le_div_of_nonneg_right hp hh.le
  linarith

theorem envelopeCurvature (b c u v : ℝ) (hc : 0 < c)
    (h : c*u = b) (hs : v = b*u) : v = b^2/c := by
  rw [eq_div_iff hc.ne']
  rw [hs]
  linear_combination b*h

theorem correction (p w b c : ℝ) (hp : 0 < p) (hc : 0 < c) :
    b^2/c-2*(w/p)*b+(w/p)^2*c = (p*b-w*c)^2/(p^2*c) := by
  field_simp
  ring

#print axioms balance
#print axioms lower
#print axioms derivative
#print axioms integralResponse
#print axioms active
#print axioms calibrated
#print axioms primitive
#print axioms calibratedTotal
#print axioms directionalMinimum
#print axioms envelopeCurvature
#print axioms correction
end
end R48Balance
