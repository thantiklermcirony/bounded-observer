import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-!
Consequences of the Ricci block for a unit Killing field.
All geometric and spectral premises are explained in the text.
-/
namespace ReadMedian

theorem char_factor (a b x y t : ℝ) :
    (t-a) * ((t-a)*(t-b)-y*y) - x*x*(t-a) =
    (t-a)*((t-a)*(t-b)-(x^2+y^2)) := by ring

theorem bracket {l h a x y : ℝ} (e : l ≤ h)
    (root : (a-l)*(a-h) = -(x^2+y^2)) : l ≤ a ∧ a ≤ h := by
  have hn : (a-l)*(a-h) ≤ 0 := by nlinarith [sq_nonneg x, sq_nonneg y]
  constructor
  · by_contra! hb
    have hp := mul_pos_of_neg_of_neg (sub_neg.mpr hb) (sub_neg.mpr (lt_of_lt_of_le hb e))
    exact (not_lt.mpr hn) hp
  · by_contra! hb
    have hp := mul_pos (sub_pos.mpr (lt_of_le_of_lt e hb)) (sub_pos.mpr hb)
    exact (not_lt.mpr hn) hp

theorem recover {l h a b k t : ℝ}
    (ha : a = k-2*t^2) (hb : b = 2*t^2) (hs : l+h = a+b) :
    l+h = k ∧ l+h-a = 2*t^2 ∧ 0 ≤ l+h-a := by
  refine ⟨?_,?_,?_⟩ <;> nlinarith [sq_nonneg t]

theorem derivative {l h a t x y : ℝ}
    (ha : l+h-a=2*t^2) (hd : (a-l)*(h-a)=x^2+y^2) :
    (4*t*x)^2+(4*t*y)^2 = 8*(l+h-a)*(a-l)*(h-a) := by
  rw [ha]
  calc
    _ = 8*(2*t^2)*(x^2+y^2) := by ring
    _ = _ := by rw [← hd]; ring

theorem candidates {l a h p q x z : ℝ}
    (hp : p^2 = a-l) (hq : q^2 = h-a)
    (hz : (l-a)*x^2+(h-a)*z^2=0) : q*z=p*x ∨ q*z= -(p*x) := by
  have ht : (q*z-p*x)*(q*z+p*x)=0 := by
    rw [show (q*z-p*x)*(q*z+p*x) = q^2*z^2-p^2*x^2 by ring, hq,hp]
    linarith
  rcases mul_eq_zero.mp ht with H|H
  · exact Or.inl (sub_eq_zero.mp H)
  · exact Or.inr (by linarith)

theorem no_negative_spaceform {k t : ℝ}
    (h : 2*k + 2*k - 2*k = 2*t^2) : 0 ≤ k := by nlinarith [sq_nonneg t]

theorem error {l h x y d : ℝ} (hl : |x-l| ≤ d) (hh : |y-h| ≤ d) :
    |(x+y)-(l+h)| ≤ 2*d := by
  rw [abs_le]
  rcases abs_le.mp hl with ⟨hl1, hl2⟩
  rcases abs_le.mp hh with ⟨hh1, hh2⟩
  constructor <;> linarith

theorem double_axis {t s D : ℝ}
    (h : t^2=s^2) (hd : D ≠ 0) (hv : (t+s)*D=0) :
    t = -s ∧ t^2=s^2 := by
  have hm := (mul_eq_zero.mp hv).resolve_right hd
  exact ⟨by linarith,h⟩

end ReadMedian
#print axioms ReadMedian.char_factor
#print axioms ReadMedian.bracket
#print axioms ReadMedian.recover
#print axioms ReadMedian.derivative
#print axioms ReadMedian.candidates
#print axioms ReadMedian.no_negative_spaceform
#print axioms ReadMedian.error
#print axioms ReadMedian.double_axis
