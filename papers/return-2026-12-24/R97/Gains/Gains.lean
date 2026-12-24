import Mathlib
namespace BO97.Gains

/-- f is the normalized G strength. u and v are the normalized decrements. -/
noncomputable def remainder (A B f u v : ℝ) := f-((12*A-1/3)*u+54*B*v)

theorem reconstruct {A B S O T X f u v : ℝ} (hs : 0 < S)
    (ht : 24*T=S*A*u) (hx : 16*X=S*B*v)
    (hg : S*f=O+288*(T+3*X)-S*u/3) :
    remainder A B f u v=O/S := by
  apply (eq_div_iff hs.ne').mpr
  unfold remainder
  linear_combination hg + 12*ht + 54*hx

theorem margin (f u v : ℝ) :
    remainder (2/9) (2/3) f u v - remainder 1 1 f u v = 28/3*u+18*v := by
  unfold remainder
  ring

theorem distinct {f u v : ℝ} (hu : 0 < u) (hv : 0 < v) :
    remainder 1 1 f u v < remainder (2/9) (2/3) f u v := by
  apply sub_pos.mp
  rw [margin]
  positivity

theorem separate {f u v : ℝ} (hf : 0 < f) (hu : 0 < u) (hv : 0 < v)
    {D : ℝ → ℝ} (hd : Function.Injective D) :
    D (remainder 1 1 f u v/f) ≠ D (remainder (2/9) (2/3) f u v/f) := by
  exact hd.ne (ne_of_lt (div_lt_div_of_pos_right (distinct hu hv) hf))

theorem scale {S O C : ℝ} (hc : 0 < C) (h : S*C=O) :
    S=O/C := (eq_div_iff hc.ne').mpr h

#print axioms reconstruct
#print axioms margin
#print axioms distinct
#print axioms separate
#print axioms scale
end BO97.Gains
