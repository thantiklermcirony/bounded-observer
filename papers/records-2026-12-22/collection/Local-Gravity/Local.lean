import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace LocalGravity

theorem balance (j t z r : ℝ) (h : t = -j*z) (h' : r = j*z) :
    t+r = 0 := by linarith

theorem initial_match (n f b : ℝ) :
    n*(f+b)/2+(2-n)*(f+b)/2=f+b := by ring

theorem trace_variation (h a b c : ℝ) :
    2*(3*h)*(a+b+c) - (2*h*a+2*h*b+2*h*c) = 4*h*(a+b+c) := by ring

theorem clock_subtraction (dT dS source metric : ℝ)
    (h : dT + metric = source) (e : dS + metric = 0) :
    dT-dS = source := by linarith

theorem time_margin (s E d : ℝ) (hd : 0.00517 ≤ d) (he : 0 ≤ E)
    (hu : E ≤ 0.00758) (hl : 6.99 ≤ s) (hr : s ≤ 7.01) :
    -(0.015*d) < (s-7)*E ∧ (s-7)*E < 0.015*d := by
  constructor <;> nlinarith [mul_le_mul_of_nonneg_right hl he,
    mul_le_mul_of_nonneg_right hr he]

theorem coin_bound (a b c e : ℝ) (hc : 2*c=a+b)
    (ha : a ≤ e) (hb : b ≤ e) (h : 1-e ≤ c) :
    1/2 ≤ e := by linarith

theorem pure_decompositions (a b p m e : ℝ) (h : a+b=p+m)
    (ha : a ≤ e) (hb : b ≤ e) (hp : 1-e ≤ p) (hm : 1-e ≤ m) :
    1/2 ≤ e := by linarith

theorem mix_variance (a b v w : ℝ) :
    (v+a^2+w+b^2)/2 - ((a+b)/2)^2 = (v+w)/2+(a-b)^2/4 := by ring

theorem likelihood (q r : ℝ) :
    (2*q^2-1)^2/2-(2*r^2-1)^2/2 = 2*(q^2-r^2)*(q^2+r^2-1) := by ring

theorem number_spread (n : ℝ) :
    (n*(n-1)+(n+1)*(n+2))/4 = (n^2+n+1)/2 := by ring

noncomputable def noise (n l b : ℝ) : ℝ := (n^2+n+1)/2+(n+1/2)*l+b

theorem fixed_gap (l b : ℝ) :
    (noise 0 l b + noise 2 l b)/2+1-noise 1 l b=3/2 := by
  unfold noise
  ring

theorem recurrence (q p : ℝ) :
    (q^2-1/2)*p = (2*q^2*p-p)/2 ∧
    (q^2-1/2)*(2*q^2*p) = (2*q^2-1)^2*p/2 + (2*q^2*p-p)/2 := by
  constructor <;> ring

theorem calibration_zero (v e0 e1 : ℝ) :
    v+e0^2-2*((1+e1-e0)/2)+1/2 = v-1/2+e0^2-e1+e0 := by ring

theorem calibration_one (v e0 e1 e2 : ℝ) :
    v+(1+e1)^2-2*(2+e2+(1+e1-e0)/2)+5/2 =
    v-3/2+e1^2+e1+e0-2*e2 := by ring

theorem lower_bound (v b residual : ℝ) (h : v = b+residual)
    (hn : 0 ≤ residual) : b ≤ v ∧ (v = b ↔ residual = 0) := by
  constructor
  · linarith
  · constructor <;> intro _ <;> linarith

theorem two_species (h v : ℝ) (hh : 0 < h) :
    v+1-2/h+h/h^2 = v-(1/h-1) := by
  field_simp
  ring

theorem local_penalty (v : ℝ) :
    (1+v)^2/2-(1/2+v) = v^2/2 := by ring

theorem quantum_penalty (v w : ℝ) (hv : 0 < v) (hw : 0 < w) :
    v^2*(2*((1+1/v)/2)^2-1/(8*w^2)) =
      1/2+v+v^2/2*(1-1/(4*w^2)) := by
  field_simp
  ring

theorem hermite_gap (z t : ℝ) :
    (1+t*(z^2-1))-(1+(1+2*t*(z^2-1)+t^2*(z^4-6*z^2+3)/2))/2 =
    -t^2*(z^4-6*z^2+3)/4 := by ring

theorem sign_gap (p a : ℝ) : p+2*a - (p+(p+2*a))/2 = a := by ring

theorem ramsey_gap (a : ℝ) : (1/2+a/2)-(1/2-a)=3*a/2 := by ring

theorem optimal_phase (u : ℝ) (hu : 0 ≤ u) :
    5^5*u^4 ≤ 4^4*(1+u)^5 := by
  have he : 4^4*(1+u)^5-5^5*u^4 =
      (u-4)^2*(256*u^3+203*u^2+88*u+16) := by ring
  have hc : 0 ≤ 256*u^3+203*u^2+88*u+16 := by
    linarith [pow_nonneg hu 3, sq_nonneg u]
  linarith [mul_nonneg (sq_nonneg (u-4)) hc]

theorem response_split (u b g f : ℝ) (hu : u = -g*f) (hb : b = g*f) :
    u+b=0 ∧ u-b= -2*g*f := by constructor <;> linarith

theorem fixed_visibility (t p q : ℝ) :
    (t^2*p-t^2*q)=t^2*(p-q) := by ring

theorem reversal_elimination (c c0 t ell k : ℝ)
    (hc : c=c0*t^2) (he : -t*ell=k) :
    c*ell^2=c0*k^2 := by
  rw [hc, ← he]
  ring

theorem separation (c d c' d' : ℝ)
    (hc : 0.15 ≤ c) (hd : d ≤ 0.12)
    (ec : c-c' ≤ 0.123) (ed : d'-d ≤ 0.123)
    (direct : 0.027 ≤ c' → 0.39 < d') : False := by
  have h : 0.027 ≤ c' := by linarith
  linarith [direct h]

theorem noise_cancellation (g s offset : ℝ) (hg : g ≠ 0) :
    -s*offset = (2*s/g^4)*(-(g^4)*offset/2) := by
  field_simp

theorem gain_tolerance (g s : ℝ) (hg : 0.9 ≤ g) (hh : g ≤ 1.1)
    (hs : 0.98 ≤ s) : 1.3 < 2*s/g^4 := by
  have gp : 0 < g := by linarith
  rw [lt_div_iff₀ (pow_pos gp 4)]
  have h4 : g^4 ≤ (1.1 : ℝ)^4 := by gcongr
  linarith

theorem direct_contrast (c d r : ℝ) (hr : 1.3 < r) (h : d=r*c) :
    c-d/r=0 := by
  have hp : 0 < r := by linarith
  rw [h]
  field_simp
  ring

theorem both_endpoints (c d u : ℝ) (hl : 0 ≤ u) (hu : u ≤ 10/13)
    (hc : 0.105 < c) (hd : 0.105 < c-10*d/13) : 0.105 < c-u*d := by
  rcases le_total d 0 with h|h
  · linarith [mul_nonpos_of_nonneg_of_nonpos hl h]
  · linarith [mul_le_mul_of_nonneg_right hu h]

theorem clicks (a b : ℤ) :
    (0.105 < (a:ℝ)/700 ∧ 0.105 < (a:ℝ)/700-10*(b:ℝ)/9100) ↔
    (74 ≤ a ∧ 956 ≤ 13*a - 10*b) := by
  constructor
  · rintro ⟨ha,hb⟩
    have h : (73:ℤ) < a := by
      have k : (73:ℝ) < a := by linarith
      exact_mod_cast k
    have j : (955:ℤ) < 13*a - 10*b := by
      have k : (955:ℝ) < 13*(a:ℝ) - 10*(b:ℝ) := by linarith
      exact_mod_cast k
    exact ⟨h,j⟩
  · rintro ⟨ha,hb⟩
    have h : (74:ℝ) ≤ a := by exact_mod_cast ha
    have j : (956:ℝ) ≤ 13*(a:ℝ) - 10*(b:ℝ) := by exact_mod_cast hb
    constructor <;> linarith

end LocalGravity

#print axioms LocalGravity.balance
#print axioms LocalGravity.initial_match
#print axioms LocalGravity.trace_variation
#print axioms LocalGravity.clock_subtraction
#print axioms LocalGravity.time_margin
#print axioms LocalGravity.coin_bound
#print axioms LocalGravity.pure_decompositions
#print axioms LocalGravity.mix_variance
#print axioms LocalGravity.likelihood
#print axioms LocalGravity.number_spread
#print axioms LocalGravity.fixed_gap
#print axioms LocalGravity.recurrence
#print axioms LocalGravity.calibration_zero
#print axioms LocalGravity.calibration_one
#print axioms LocalGravity.lower_bound
#print axioms LocalGravity.two_species
#print axioms LocalGravity.local_penalty
#print axioms LocalGravity.quantum_penalty
#print axioms LocalGravity.hermite_gap
#print axioms LocalGravity.sign_gap
#print axioms LocalGravity.ramsey_gap
#print axioms LocalGravity.optimal_phase
#print axioms LocalGravity.response_split
#print axioms LocalGravity.fixed_visibility
#print axioms LocalGravity.reversal_elimination
#print axioms LocalGravity.separation
#print axioms LocalGravity.noise_cancellation
#print axioms LocalGravity.gain_tolerance
#print axioms LocalGravity.direct_contrast
#print axioms LocalGravity.both_endpoints
#print axioms LocalGravity.clicks
