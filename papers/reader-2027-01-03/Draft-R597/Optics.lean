import Mathlib

namespace Optics
noncomputable section
def c (r : ℝ) := 9/8 + 4/27*(r-1)
def d (r : ℝ) := -(3/4)*c r + 27/32
def u (r p : ℝ) := (10 + 2*(45/64) + r + p)/6 - 799/384
def rate (r p b : ℝ) := 3/4*(2*(9/4+c r)*c r-16-
    (5+45/64+(r-p)/2)/3)+2/3*b
def score (x y z : ℝ) := z+4017/512+(27/4)*x-8/3*x^2-3/4*y

theorem initial (r : ℝ) :
    (9/8)^2-(3/4)^2+2*(9/8)*c r=(8+45/64+r)/3 := by unfold c; ring

theorem recoverEnergy (r : ℝ) : 1-9*d r=r := by unfold d c; ring

theorem recoverPressure (r p : ℝ) : 5/64+6*u r p=p-9*d r := by
  unfold d c u
  ring

theorem recoverBias (r p b : ℝ) :
    score (d r) (u r p) (rate r p b)=2/3*b := by
  unfold score d rate c u
  ring

theorem equation (r p y a : ℝ)
    (hr : r=y*(999/1024+a*(y-3/8)^2)) (hp : p=2*a*y^2*(y-3/8)) :
    2*(999/1024)*y^2+(p-2*r)*y-p*(3/8)=0 := by rw [hr,hp]; ring

theorem uniqueness (a b m p r : ℝ) (ha : 0 < a) (hb : 0 < b) (hm : 0 < m)
    (hp : 0 ≤ p) (h₁ : 2*m*a^2+(p-2*r)*a-p*(3/8)=0)
    (h₂ : 2*m*b^2+(p-2*r)*b-p*(3/8)=0) : a=b := by
  have pos : 0 < 2*m*a*b+p*(3/8) := by positivity
  apply sub_eq_zero.mp
  apply (mul_eq_zero.mp (show (a-b)*(2*m*a*b+p*(3/8))=0 by
    linear_combination b*h₁-a*h₂)).resolve_right pos.ne'

theorem changes (x y z i j k : ℝ) :
    score (x+i) (y+j) (z+k)-score x y z =
      k+27/4*i-8/3*(2*x+i)*i-3/4*j := by unfold score; ring

theorem stability (x y z i j k : ℝ) (hx : |x| ≤ 1/8)
    (hi : |i| ≤ 1/200) (hj : |j| ≤ 1/200) (hk : |k| ≤ 1/200) :
    |score (x+i) (y+j) (z+k)-score x y z| < 1/18 := by
  have h : |2*x+i| ≤ 1/4+1/200 := by
    refine le_trans (abs_add_le _ _) ?_
    rw [abs_mul, abs_of_pos (by norm_num : (0:ℝ)<2)]
    linarith
  rw [changes]
  calc
    _ ≤ |k| + |27/4*i| + |8/3*(2*x+i)*i| + |3/4*j| := by
      apply le_trans (abs_sub _ _)
      exact add_le_add (le_trans (abs_sub _ _) (add_le_add (abs_add_le _ _) (le_refl _))) (le_refl _)
    _ < _ := by
      simp only [abs_mul,abs_of_pos (by norm_num : (0:ℝ)<27/4),abs_of_pos (by norm_num : (0:ℝ)<8/3),
        abs_of_pos (by norm_num : (0:ℝ)<3/4)]
      have w := mul_le_mul h hi (abs_nonneg _) (by norm_num)
      linarith

theorem compensated :
    (69/64:ℝ)*(-25/69)+25/64=0 ∧
    (9/32:ℝ)*(-25/69)+5/4=845/736 ∧
    (1/3:ℝ)*(3/4)*(845/736)/2=845/5888 := by norm_num

end
end Optics

#print axioms Optics.initial
#print axioms Optics.recoverEnergy
#print axioms Optics.recoverPressure
#print axioms Optics.recoverBias
#print axioms Optics.equation
#print axioms Optics.uniqueness
#print axioms Optics.changes
#print axioms Optics.stability
#print axioms Optics.compensated
