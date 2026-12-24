import Mathlib

namespace Inside92.Ward

-- Local boost tests on the Hessian of the density.
theorem enthalpy (y b J P G R S : ℝ)
    (time : J + b*S = y*G) (rod : P + y*S = -b*R) :
    y*J - b*P = y^2*G + b^2*R := by
  linear_combination y * time - b * rod

-- d is the derivative of log y with respect to log b, divided by three.
theorem current (y b J K G S U M d : ℝ)
    (boost : J + b*S = y*G) (law : 3*d*y*K + 3*b*U = 3*J)
    (mix : M = U+S) :
    b*M = y*(G-d*K) := by
  linear_combination boost + law / 3 + b * mix

-- Geometry-free common-speed result, including nonzero mixing as a residual.
theorem equalSpeeds (x z m c : ℝ) (hc : 0 < c) (h : 0 < x)
    (hs : 2*c^2 = x + z + m^2) (hp : c^4 = x*z) :
    x = c^2 ∧ z = c^2 ∧ m = 0 := by
  have hx : x ≠ 0 := by
      intro h0
      rw [h0, zero_mul] at hp
      exact (by positivity : 0 < c^4).ne hp.symm
  have a : (x-c^2)^2 + x*m^2 = 0 := by
      linear_combination -x * hs + hp
  have hxx : x = c^2 := by nlinarith [mul_nonneg h.le (sq_nonneg m)]
  have hm : m = 0 := by
      have hh : x*m^2 = 0 := by
        rw [hxx, sub_self] at a
        simpa [hxx] using a
      exact sq_eq_zero_iff.mp ((mul_eq_zero.mp hh).resolve_left hx)
  exact ⟨hxx, by nlinarith, hm⟩


theorem clockSlip (y b G K d c : ℝ) (hy : 0 < y) (hK : 0 < K)
    (law : b*0 = y*(G-d*K)) (speeds : G = K*c^2) :
    1 - 3*d = 1 - 3*c^2 := by
  have h : G-d*K = 0 :=
    (mul_eq_zero.mp (by simpa using law.symm : y*(G-d*K) = 0)).resolve_left hy.ne'
  have r : K * (c^2 - d) = 0 := by linarith
  linarith [(mul_eq_zero.mp r).resolve_left hK.ne']

theorem pressure (y b J P K G M S U L T V d dp : ℝ)
    (boost : J + b*S = y*G)
    (mix : M = U+S) (law : b*M = y*(G-d*K))
    (rot : b*V = -b*L + 2*b*T + P)
    (deriv : dp = 3*d*y*(J-b*U) + 2*b*P + b^2*(L-2*V)) :
    dp = 3*d^2*y^2*K + b^2*(3*L-4*T) := by
  linear_combination deriv + 3*d*y*boost + 3*d*y*b*mix - 3*d*y*law - 2*b*rot

end Inside92.Ward
open Inside92.Ward
#print axioms enthalpy
#print axioms current
#print axioms equalSpeeds
#print axioms clockSlip
#print axioms pressure
