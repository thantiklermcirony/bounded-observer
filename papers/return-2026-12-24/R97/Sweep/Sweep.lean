import Mathlib

namespace BO97.Sweep

/-- A,B,C are first divided differences. D,E and T are second and third. -/
theorem defect (a b c A B C D E T : ℝ)
    (hD : B-A=(a+b)*D) (hE : C-B=(b+c)*E) (hT : E-D=(a+b+c)*T) :
    A*C-(B-a*D)*(B+c*E)=b*(a+b+c)*(B*T-D*E) := by
  rw [show A=B-(a+b)*D by linarith, show C=B+(b+c)*E by linarith]
  linear_combination b*B*hT

theorem recursion {a b c A B C D E T : ℝ}
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hn : B ≠ 0)
    (hD : B-A=(a+b)*D) (hE : C-B=(b+c)*E) (hT : E-D=(a+b+c)*T)
    (he : A*C=(B-a*D)*(B+c*E)) : T=D*E/B := by
  have h := defect a b c A B C D E T hD hE hT
  rw [he,sub_self] at h
  have h1 := (mul_eq_zero.mp h.symm).resolve_left (by positivity)
  exact (eq_div_iff hn).mpr (by linarith)

theorem rational (a b c d u : ℝ)
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d)
    (hu : 0 ≤ u) (hne : a ≠ d) :
    ((-u^2/((1+b*u)*(1+c*u)*(1+d*u))) -
     (-u^2/((1+a*u)*(1+b*u)*(1+c*u))))/(d-a)
     = u^3/((1+a*u)*(1+b*u)*(1+c*u)*(1+d*u)) := by
  have h : d-a ≠ 0 := sub_ne_zero.mpr hne.symm
  field_simp
  ring

theorem shell {s z d : ℝ} (hs : 0 < s) (hz : 0 < z) (hd : 0 ≤ d)
    (lo : 1 ≤ s*z) (hi : s*z ≤ 2) :
    z/(1+2*d)^4 ≤ s^2*z^3/(1+d*(s*z))^4 := by
  have l : z ≤ s^2*z^3 := by
    calc z = 1^2*z := by ring
         _ ≤ (s*z)^2*z := by gcongr
         _ = _ := by ring
  rw [mul_comm (2 : ℝ) d]
  gcongr

#print axioms defect
#print axioms recursion
#print axioms rational
#print axioms shell
end BO97.Sweep
