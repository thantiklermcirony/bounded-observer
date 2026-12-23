import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace LocalGravity

theorem flat_plane (A B S T rho : ℝ)
    (h : 2*B*A=rho-B^2+S^2+T^2) :
    ((A+2*B)^2 - (A^2+2*B^2+2*S^2+2*T^2))/2 = rho := by
  linarith

theorem velocity_shift (u y w v e t r : ℝ) :
    ((u-e*t) - e*(y-t) = u-e*y) ∧
    ((w-e*r) - e*(v-r) = w-e*v) := by
  constructor <;> ring

theorem momentum (A B R e u v z : ℝ)
    (hs : (R + e^2*A + B)*z=e*A*u+B*v) :
    e*(A*(u-e*z))+B*(v-z) = R*z := by
  linarith

theorem energy (A B R e p q z g : ℝ) (hA : A ≠ 0) (hB : B ≠ 0)
    (_hR : R ≠ 0) (hs : R*z=e*p+q) :
    p*(p/A+e*z)+q*(q/B+z) -
    (A*(p/A)^2+B*(q/B)^2+R*z^2-g)/2 =
      (p^2/A+q^2/B+(e*p+q)^2/R+g)/2 := by
  rw [← hs, show p* (p/A+e*z)+q*(q/B+z) =
    p^2/A+q^2/B+(e*p+q)*z by field_simp; ring, ← hs]
  field_simp
  ring

theorem jet_margin (u b : ℝ) (hu : 0 ≤ u) (hv : u ≤ 1/64)
    (hb : -1 ≤ b) :
    (83582231/141473544 + 3/2 * b*u^2 / (557/512)) * (3*(1+2*u))
      - (161/557)*(39/32+3*u) > 1 := by
  have c : b*u^2 ≥ -1/4096 := by
    nlinarith [mul_nonneg (sq_nonneg u) (show 0≤b+1 by linarith)]
  have g : 83582231/141473544 + 3/2 * b*u^2 / (557/512) ≥ 1/2 := by
    linarith
  nlinarith

theorem quiet (e p q x y d g r f : ℝ)
    (he : e≠0) (hg : g≠0) (hr : r>0)
    (a : e*p+q=0) (b : e*x+d*y=0)
    (c : g*(q-f*y)=0) (w : g*r*y=0) :
    y=0 ∧ q=0 ∧ x=0 ∧ p=0 := by
  have hy := (mul_eq_zero.mp w).resolve_left (mul_ne_zero hg hr.ne')
  have hq := (mul_eq_zero.mp c).resolve_left hg
  rw [hy,mul_zero,sub_zero] at hq
  rw [hy,mul_zero,add_zero] at b
  rw [hq,add_zero] at a
  exact ⟨hy,hq,(mul_eq_zero.mp b).resolve_left he,(mul_eq_zero.mp a).resolve_left he⟩

theorem balanced_kick (e d p q : ℝ) :
    e*(p+d)+(q-e*d) = e*p+q := by ring

theorem angle_response (V F d p v : ℝ) (hV : V≠0) (hd : d≠0)
    (hp : V*F*p=V*d) (hv : V*v=V*d) : v/p = F := by
  have h₁ : F*p=d := mul_left_cancel₀ hV (by rw [← mul_assoc,hp])
  have h₂ := mul_left_cancel₀ hV hv
  have h₃ : p ≠ 0 := by
    intro h
    rw [h,mul_zero] at h₁
    exact hd h₁.symm
  exact (div_eq_iff h₃).mpr (h₂.trans h₁.symm)

theorem pointwise_budget (u v F d b : ℝ)
    (h : v^2 = u^2 - d^2*(1/F+1)-2*b) :
    v^2/2 + d^2*(1/F+1)/2 + b = u^2/2 := by linarith

theorem clock_margin (e u d b z : ℝ) (he : e>0) (hu : u≥e/2)
    (hd : d^2≤e^2/64) (hb : 2*b≤e^2/64) (hz : z≤3) :
    u^2 - d^2*z - 2*b ≥ 3*e^2/16 := by
  nlinarith [sq_nonneg d,mul_nonneg (sq_nonneg d) (sub_nonneg.mpr hz)]

theorem sign_read (d F : ℝ) (hf : F ≠ 0) :
    d/F-d=d*(1-F)/F := by field_simp

theorem separable (e u delta : ℝ) (he : 0<e)
    (hu : e^3/2048 ≤ u) (hd : |delta| ≤ e^3/8192) :
    e^3/4096 < u+delta := by
  have hh := (abs_le.mp hd).1
  have h := pow_pos he 3
  linarith

end LocalGravity
#print axioms LocalGravity.flat_plane
#print axioms LocalGravity.velocity_shift
#print axioms LocalGravity.momentum
#print axioms LocalGravity.energy
#print axioms LocalGravity.jet_margin
#print axioms LocalGravity.quiet
#print axioms LocalGravity.balanced_kick
#print axioms LocalGravity.angle_response
#print axioms LocalGravity.pointwise_budget
#print axioms LocalGravity.clock_margin
#print axioms LocalGravity.sign_read
#print axioms LocalGravity.separable
