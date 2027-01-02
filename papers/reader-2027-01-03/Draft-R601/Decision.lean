import Mathlib
namespace FiniteRoom

theorem rowOdd (x c k : ℝ) (hc : x ≤ c) (hk : 0 ≤ k) :
    0 ≤ 0 - k*(x-c) := by nlinarith

theorem rowEven (x c k : ℝ) (hx : |x| ≤ 1) (hc : |c| ≤ 1)
    (hk : 0 ≤ k) (hk' : k ≤ 1) : 0 ≤ 2 - k*(x+c) := by
  rw [abs_le] at hx hc
  nlinarith

theorem rowControl (x c k : ℝ) (hx : |x| ≤ 1) (hc : |c| ≤ 1)
    (hk : 0 ≤ k) (hk' : 2*k ≤ 1) : |k*(x+c)| ≤ 2 - k*(x+c) := by
  rw [abs_le] at hx hc ⊢
  constructor <;> nlinarith

theorem quotient (P C p e f q : ℂ) (hp : P=p+e)
    (hc : p=q*(C-f)) : P-q*C=e-q*f := by
  rw [hp,hc]
  ring

theorem disk (a b : ℝ) (h : a^2+b^2 ≤ 1) :
    b^2 ≤ 2*(1+a) := by nlinarith [sq_nonneg (1+a)]

theorem productLower (a r s l u q : ℝ)
    (eq : q*l=r) (h : q ≠ 0) :
    (a-r+u)*(s-l)-2*r*u/q = (a-r)*(s-l)+(s-3*l)*u := by
  rw [← eq]
  field_simp
  ring

theorem decision (a r s l u : ℝ) (ha : r<a) (hs : 3*l<s)
    (hl : 0 ≤ l) (hu : 0 ≤ u) :
    0 < (a-r)*(s-l)+(s-3*l)*u := by
  exact add_pos_of_pos_of_nonneg (mul_pos (by linarith) (by linarith))
    (mul_nonneg (by linarith) hu)

theorem kernel (x y : ℝ) (h : (1-x)^2+y^2 ≤ 1) :
    x^2+y^2 ≤ 2*x := by nlinarith

theorem average (x y a b : ℝ) (h : a+b ≠ 0) :
    y-(x+y)/(a+b)*b = (x+y)/(a+b)*a-x := by
  field_simp
  ring

theorem three (p a b c x : ℝ) :
    (150*(p+a*x+b*x^2+c*x^3) -25*(p+a*(9*x)+b*(9*x)^2+c*(9*x)^3)
      +3*(p+a*(25*x)+b*(25*x)^2+c*(25*x)^3))/128 = p+225*c*x^3 := by ring

theorem periodicIndex (n : ℤ) : (500 ∣ 248*n) ↔ (125 ∣ n) := by omega

end FiniteRoom
#print axioms FiniteRoom.rowOdd
#print axioms FiniteRoom.rowEven
#print axioms FiniteRoom.rowControl
#print axioms FiniteRoom.quotient
#print axioms FiniteRoom.disk
#print axioms FiniteRoom.productLower
#print axioms FiniteRoom.decision
#print axioms FiniteRoom.kernel
#print axioms FiniteRoom.average
#print axioms FiniteRoom.three
#print axioms FiniteRoom.periodicIndex
