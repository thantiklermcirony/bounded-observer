import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
namespace Pairing

theorem transpose (a b c d x y : ℝ) (det : a*d-b*c ≠ 0) :
    let g := (d*x-c*y)/(a*d-b*c)
    let h := (a*y-b*x)/(a*d-b*c)
    a*g+c*h=x ∧ b*g+d*h=y := by
  dsimp
  constructor <;> rw [← mul_div_assoc, ← mul_div_assoc, ← add_div, div_eq_iff det] <;> ring

theorem stable (v e x : ℝ) (hv : 6 ≤ v) (he : |e| ≤ 1/2) (hx : |x| ≤ 73/100) :
    |x/(v+e)| ≤ 73/550 := by
  have h : 11/2 ≤ v+e := by linarith [(abs_le.mp he).1]
  rw [abs_div,abs_of_pos (show 0 < v+e by linarith), div_le_iff₀ (by linarith)]
  linarith

theorem margin (a d : ℝ) (ha : 0 ≤ a)
    (f : d ≤ 2*(123/100)*(83/100)*(73/100)*(2/11)^2*a) :
    d ≤ a/20 := by linarith

theorem joint (x y p q : ℝ) (h : 1 ≤ 2*x*y) (e : 1 ≤ 2*p*q) :
    1 ≤ (x^2+p^2)*(y^2+q^2) := by
  have hh : 1 ≤ x*y+p*q := by linarith
  have ht : (1:ℝ) ≤ (x*y+p*q)^2 := by nlinarith
  nlinarith [sq_nonneg (x*q-p*y)]

theorem meter (s d t b x y u v : ℝ) (hd : d ≠ 0)
    (h : s*x^2=d) (hx : 0 < x) :
    t*(x*u) + b*y - d*(v/x+t/d*(x*u)+b/d*y) = -s*x*v := by
  field_simp
  linear_combination v*h

theorem balance (s d x : ℝ) (h : s*x^2=d) :
    (s*x)^2=s*d := by rw [← h]; ring

#print axioms transpose
#print axioms stable
#print axioms margin
#print axioms joint
#print axioms meter
#print axioms balance
end Pairing
