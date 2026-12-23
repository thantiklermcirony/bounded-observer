import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

namespace SoundMargin

theorem absorb_mixed (d s : ℝ) (hs : 0≤s) :
    2*s^2*|d| ≤ s*d^2+s^3 := by
  have h:=mul_nonneg hs (sq_nonneg (|d|-s))
  nlinarith [congrArg (fun t : ℝ => s*t) (sq_abs d)]

theorem unforced_lower (s v d : ℝ) (hs : 0≤s) (hv : 1≤v) :
    3/8*s*d^2+3/32*s^3 ≤
      6/16*v^2*s*d^2+3/16*s^3*(1/2+d^2/6) := by
  have h1 : 0≤ v^2-1 := by nlinarith
  have h2 := mul_nonneg (mul_nonneg h1 hs) (sq_nonneg d)
  have h3 := mul_nonneg (pow_nonneg hs 3) (sq_nonneg d)
  nlinarith

theorem control (K K₀ s d : ℝ) (hs : 0≤s)
    (base : 3/8*s*d^2+3/32*s^3 ≤ K₀)
    (err : |K-K₀| ≤ 32/1000*s*d^2+75/1000*s^3) :
    18/1000*s^3 ≤ K := by
  linarith [(abs_le.mp err).1, mul_nonneg hs (sq_nonneg d),pow_nonneg hs 3]

theorem endpoint (K M A R : ℝ) (k : 0≤K) (u : K<68/100)
    (m : 92/100<M) (p : 14/10<A) (q : A<12) (r : |R|≤5) :
    0 < (K+A/256)/(M+R/256) ∧ (K+A/256)/(M+R/256) < 1 := by
  have h : 0<M+R/256 := by linarith [(abs_le.mp r).1]
  exact ⟨div_pos (by linarith) h,(div_lt_iff₀ h).mpr (by linarith [(abs_le.mp r).1])⟩

theorem unstable (A B : ℝ) (ha : 0<A) (hb : B≠0) :
    A*(-B/(2*A))^2 + B*(-B/(2*A)) < 0 := by
  field_simp
  nlinarith [sq_pos_of_ne_zero hb]

end SoundMargin
#print axioms SoundMargin.absorb_mixed
#print axioms SoundMargin.unforced_lower
#print axioms SoundMargin.control
#print axioms SoundMargin.endpoint
#print axioms SoundMargin.unstable
