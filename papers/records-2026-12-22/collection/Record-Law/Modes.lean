import Mathlib
namespace PatternChecks

-- Three distinct critical values kill the residual quadratic
-- k + c u - b u²/2, componentwise.
theorem roots (u v w b c k : ℝ) (uv : u ≠ v) (uw : u ≠ w) (vw : v ≠ w)
    (hu : c*u-b*u^2/2+k = 0) (hv : c*v-b*v^2/2+k = 0)
    (hw : c*w-b*w^2/2+k = 0) : b = 0 ∧ c = 0 ∧ k = 0 := by
  have a : (u-v)*(2*c-b*(u+v))=0 := by linear_combination 2*hu-2*hv
  have d : (u-w)*(2*c-b*(u+w))=0 := by linear_combination 2*hu-2*hw
  have a' := (mul_eq_zero.mp a).resolve_left (sub_ne_zero.mpr uv)
  have d' := (mul_eq_zero.mp d).resolve_left (sub_ne_zero.mpr uw)
  have h : b*(v-w)=0 := by linear_combination d'-a'
  have hb := (mul_eq_zero.mp h).resolve_right (sub_ne_zero.mpr vw)
  rw [hb] at a' hu
  have hc : c = 0 := by linarith
  rw [hc] at hu
  exact ⟨hb,hc,by linarith⟩

-- Multiply (2 a u'' + a' u' + b u) = c by u' for the first integral.
theorem firstIntegral (a da u du ddu b c : ℝ)
    (h : 2*a*ddu+da*du+b*u=c) :
    da*du^2+a*2*du*ddu = c*du-b*u*du := by
  linear_combination du*h

-- In the local fifth-order counterexample p'=q and q'=r.
theorem materialCharge (p q r : ℝ) :
    p*(2*q^3+2*p*q*r) = 2*p*q*q^2 + p^2*2*q*r := by ring

theorem fifthOrderCurl (a c : ℝ) : -32*a*c-(-128*a*c) = 96*a*c := by ring

theorem pathDifference :
    ((-1:ℝ)/8 - 128 - 8) - (-128 - 1/8 - 32) = 24 := by norm_num

-- Fourier recurrence after elimination of lower terms.
theorem modeStep (N j : ℕ) (hj : j < N) (t B : ℂ) (ht : t ≠ 0)
    (test : Complex.I*((N:ℂ)-j)*t*B = 0) : B = 0 := by
  have ne : (N:ℂ) ≠ (j:ℂ) := by exact_mod_cast (Nat.ne_of_gt hj)
  exact (mul_eq_zero.mp test).resolve_left
    (mul_ne_zero (mul_ne_zero Complex.I_ne_zero (sub_ne_zero.mpr ne)) ht)

-- A nonzero pattern makes the three-parameter curvature zero
-- after the two slots involving uniform time have vanished.
theorem pattern (a b K : ℝ) (h : a ≠ 0 ∨ b ≠ 0)
    (ha : a*K=0) (hb : b*K=0) : K=0 := by
  rcases h with h | h
  · exact (mul_eq_zero.mp ha).resolve_left h
  · exact (mul_eq_zero.mp hb).resolve_left h

#print axioms roots
#print axioms firstIntegral
#print axioms materialCharge
#print axioms fifthOrderCurl
#print axioms pathDifference
#print axioms modeStep
#print axioms pattern
end PatternChecks
