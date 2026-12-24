import Mathlib

namespace BO98.Scale
open Matrix
variable {n m k : ℕ}

/-- No calibrated preparation or readout is used once H and the inserted tables are known. -/
theorem solve {H V U : Matrix (Fin n) (Fin n) ℝ} (h : IsUnit H)
    (he : H * V = H * U) : V=U := h.mul_right_inj.mp he

theorem stack {O : Matrix (Fin m) (Fin n) ℝ} {D : Matrix (Fin n) (Fin m) ℝ}
    (h : D*O=1) (A : Matrix (Fin n) (Fin k) ℝ) :
    D*(O*A)=A := by rw [← Matrix.mul_assoc,h,Matrix.one_mul]

theorem metric {d left cross scale : ℝ}
    (hm : left < d) (hp : 0 < scale) (h : left + cross/scale = d) :
    scale=cross/(d-left) := by
  have hh := (div_eq_iff hp.ne').mp (show cross/scale=d-left by linarith)
  exact (eq_div_iff (by linarith : d-left ≠ 0)).mpr (by linarith)

theorem dualScale {l a b t : ℝ} (hb : b ≠ 0) (ht : t ≠ 0)
    (h : l=a+b) (h' : l/t^2=a/t^2+b/t^4) :
    t=1 ∨ t= -1 := by
  have he : b*(t-1)*(t+1)=0 := by
    field_simp at h'
    rw [h] at h'
    linarith
  rcases mul_eq_zero.mp he with x|y
  · exact .inl (sub_eq_zero.mp ((mul_eq_zero.mp x).resolve_left hb))
  · exact .inr (by linarith)

theorem contrast {a b f p : ℝ} :
    (f*(p*a+(1-p)*b)-f*b)=f*(a-b)*p := by ring

theorem adder {a b c p q r : ℝ} (hn : p+q+r=1)
    (hd : 0 < (a-b)^2+(b-c)^2+(c-a)^2) :
    (2*(a*(p*a+q*b+r*c)+b*(p*b+q*c+r*a)+c*(p*c+q*a+r*b))-2*(a*b+b*c+c*a)) /
    ((a-b)^2+(b-c)^2+(c-a)^2)=p := by
  apply (div_eq_iff hd.ne').mpr
  linear_combination (2*(a*b+b*c+c*a))*hn

#print axioms solve
#print axioms stack
#print axioms metric
#print axioms dualScale
#print axioms contrast
#print axioms adder
end BO98.Scale
