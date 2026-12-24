import Compare

namespace BO97.Mask
open BO96.Compare

/-- Equality of two fractional responses at t after clearing the two denominators. -/
def agree (a b c d A B C D t : ℝ) : Prop :=
  (a*t+b)*(C*t+D)=(A*t+B)*(c*t+d)

theorem clear {a b c d A B C D t : ℝ} (hx : c*t+d ≠ 0) (hy : C*t+D ≠ 0) :
    BO96.Compare.read a b c d t=BO96.Compare.read A B C D t ↔ agree a b c d A B C D t :=
  div_eq_div_iff hx hy

theorem three {a b c d A B C D : ℝ}
    (h₁ : agree a b c d A B C D 1)
    (h₂ : agree a b c d A B C D (5/11))
    (h₃ : agree a b c d A B C D (1/11))
    (t : ℝ) : agree a b c d A B C D t := by
  unfold agree at *
  linear_combination ((11*t-5)*(11*t-1)/60)*h₁ -
    ((11*t-11)*(11*t-1)/24)*h₂ + ((11*t-11)*(11*t-5)/40)*h₃

theorem recover {a b c d x y : ℝ} (h : a*d-b*c ≠ 0)
    (hx : c*x+d ≠ 0) (hy : c*y+d ≠ 0)
    (he : BO96.Compare.read a b c d x=BO96.Compare.read a b c d y) : x=y := by
  have hh := diff (a:=a) (b:=b) hx hy
  rw [he,sub_self] at hh
  have hn : (c*x+d)*(c*y+d) ≠ 0 := mul_ne_zero hx hy
  have k := (div_eq_iff hn).mp hh.symm
  rw [zero_mul] at k
  exact sub_eq_zero.mp ((mul_eq_zero.mp k).resolve_left h)

theorem mask {o x n : ℝ} (m : ℝ) (hn : 0 < n) (hx : 0 < x) :
    (m*o)/(n*x)=(o/x)*(m/n) := by field_simp

theorem shift {o x a : ℝ} (ho : 0 < o) (hx : 0 < x) (_ha : 0 < x-a) :
    1-1/((o/(x-a))/(o/x))=a/x := by
  field_simp
  ring

theorem sign {a b c d : ℝ} (h : a*d-b*c ≠ 0)
    (hx : c*(1/2)+d ≠ 0) (hy : c*(7/16)+d ≠ 0) :
    BO96.Compare.read a b c d (1/2) ≠ BO96.Compare.read a b c d (7/16) := by
  intro e
  have bad := recover h hx hy e
  norm_num at bad

#print axioms clear
#print axioms three
#print axioms recover
#print axioms mask
#print axioms shift
#print axioms sign
end BO97.Mask
