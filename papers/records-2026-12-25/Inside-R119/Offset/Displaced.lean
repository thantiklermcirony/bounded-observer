import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination

/- Sector arithmetic for the equal-prior two-copy experiment, M=2, H=1.
   A=sqrt(2) x0 x1, B=sqrt(2) x1 x2, the two adjacent clock terms.
   The reduction from a quantum effect to real unit disks is a written proof. -/
namespace Displaced
noncomputable def risk (A B u v w z : ℝ) := (2-A*(u+v)-B*(w+z))/4

theorem edges (x y z s : ℝ) (h : x^2+y^2+z^2=1) (hs : s^2=2) :
    (s*x*y)^2+(s*y*z)^2 ≤ 1/2 := by
  have he : (s*x*y)^2+(s*y*z)^2 = 2*y^2*(1-y^2) := by
    calc
      _ = s^2*y^2*(x^2+z^2) := by ring
      _ = _ := by rw [hs,show x^2+z^2=1-y^2 by linarith]
  rw [he]
  nlinarith [sq_nonneg (2*y^2-1)]

theorem disk (A B x y : ℝ) (h : x^2+y^2≤1) :
    (A*x+B*y)^2 ≤ A^2+B^2 := by
  nlinarith only [mul_le_mul_of_nonneg_left h (add_nonneg (sq_nonneg A) (sq_nonneg B)),
    sq_nonneg (A*y-B*x)]

theorem mean_bound (A B u x y z w v r : ℝ) (hr : 0<r) (hr2 : r^2=5)
    (he : A^2+B^2≤1/2) (hu : u^2≤1) (hv : v^2≤1)
    (h1 : x^2+y^2≤1) (h2 : z^2+w^2≤1) :
    (3-r)/8 ≤ (risk A B u x y z + risk A B y z w v)/2 := by
  have ht : (A+B)^2 ≤ 1 := by nlinarith [sq_nonneg (A-B)]
  have he1 : (A*u+B*v)^2 ≤ 1 := by
    have hm := mul_le_mul_of_nonneg_left (add_le_add hu hv)
      (add_nonneg (sq_nonneg A) (sq_nonneg B))
    nlinarith only [he,hm,sq_nonneg (A*v-B*u)]
  have he2 : A*u+B*v ≤ 1 := by nlinarith only [he1]
  have hm1 : (A*x+(A+B)*y+((A+B)*z+B*w))^2 ≤ 5 := by
    nlinarith only [disk A (A+B) x y h1,disk (A+B) B z w h2,he,ht,
       sq_nonneg ((A*x+(A+B)*y)-((A+B)*z+B*w))]
  have hm2 : A*x+(A+B)*y+((A+B)*z+B*w) ≤ r := by
    nlinarith only [hr,hr2,hm1]
  unfold risk
  linarith only [he2,hm2]

theorem one_must_pay (A B u x y z w v r : ℝ) (hr : 0<r) (hr2 : r^2=5)
    (he : A^2+B^2≤1/2) (hu : u^2≤1) (hv : v^2≤1)
    (h1 : x^2+y^2≤1) (h2 : z^2+w^2≤1) :
    (3-r)/8 ≤ max (risk A B u x y z) (risk A B y z w v) := by
  have ha := mean_bound A B u x y z w v r hr hr2 he hu hv h1 h2
  linarith only [ha, le_max_left (risk A B u x y z) (risk A B y z w v),
    le_max_right (risk A B u x y z) (risk A B y z w v)]

theorem equalizer (s r : ℝ) (hs : s^2=2) (hr : r^2=5) :
    (1/2 : ℝ)^2+(s/2)^2+(1/2)^2=1 ∧
    s*(1/2)*(s/2)=1/2 ∧ s*(s/2)*(1/2)=1/2 ∧
    (r/5)^2+(2*r/5)^2=1 ∧ (2*r/5)^2+(r/5)^2=1 ∧
    risk (1/2) (1/2) 1 (r/5) (2*r/5) (2*r/5)=(3-r)/8 ∧
    risk (1/2) (1/2) (2*r/5) (2*r/5) (r/5) 1=(3-r)/8 := by
  unfold risk
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;> nlinarith

theorem reader_cancels (x y a b t : ℝ) :
    y*(a-x*t)-x*(b-y*t) = y*a-x*b := by ring

theorem telescope (R : ℕ → ℝ) (c : ℝ)
    (h : ∀ k : ℕ, R (2*k) - R (2*k+2) ≤ c) (t : ℕ) :
    R 0 - R (2*t) ≤ t*c := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [Nat.cast_succ, Nat.mul_succ]
    linarith [h t]

theorem cost (R c e t : ℝ) (hr : R ≤ 1)
    (hc : 1-R ≤ t*c) (he : c^2 ≤ 16*e) :
    (1-R)^2 ≤ 16*t^2*e := by
  have hd : (1-R)^2 ≤ (t*c)^2 := by nlinarith
  nlinarith only [hd,mul_le_mul_of_nonneg_left he (sq_nonneg t)]

theorem projective_return (p : ℝ) : 1-p^2 ≤ 2*(1-p) := by
  nlinarith [sq_nonneg (1-p)]

end Displaced
#print axioms Displaced.edges
#print axioms Displaced.disk
#print axioms Displaced.mean_bound
#print axioms Displaced.one_must_pay
#print axioms Displaced.equalizer
#print axioms Displaced.reader_cancels
#print axioms Displaced.telescope
#print axioms Displaced.cost
#print axioms Displaced.projective_return
