import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

namespace Feedback

theorem freeUntil {E : Type} (A H : E → E) (x : E) (k : ℕ)
    (agree : ∀ j, j < k → H (A^[j] x) = A (A^[j] x)) :
    H^[k] x = A^[k] x := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [Function.iterate_succ_apply',Function.iterate_succ_apply' A,
      ih (fun j h => agree j (Nat.lt_succ_of_lt h)), agree k (Nat.lt_succ_self k)]

theorem equalMoment {E : Type} (H U : E → E) (q : E → ℝ) (x y : E)
    (iso : ∀ z, q (U z)=q z) (com : ∀ z, H (U z) = U (H z))
    (move : U x = y) (k : ℕ) : q (H^[k] y) = q (H^[k] x) := by
  have t : H^[k] y = U (H^[k] x) := by
    induction k with
    | zero => exact move.symm
    | succ k ih =>
      rw [Function.iterate_succ_apply',Function.iterate_succ_apply' H k x,ih,com]
  rw [t,iso]

theorem noTransfer {E : Type} [Add E] (A H U : E → E) (q : E → ℝ)
    (x y w : E) (k : ℕ)
    (iso : ∀ z, q (U z)=q z) (com : ∀ z, H (U z) = U (H z))
    (start : ∀ j, j < k+1 → H (A^[j] x) = A (A^[j] x))
    (finish : ∀ j, j < k → H (A^[j] y) = A (A^[j] y))
    (defect : H (A^[k] y) = A (A^[k] y) + w)
    (orth : q (A (A^[k] y) + w) = q (A (A^[k] y)) + q w)
    (symm : q (A^[k+1] x) = q (A^[k+1] y)) (pos : 0 < q w) : U x ≠ y := by
  intro h
  have e := equalMoment H U q x y iso com h (k+1)
  rw [freeUntil A H x _ start,symm,Function.iterate_succ_apply',
      freeUntil A H y _ finish,defect,orth,Function.iterate_succ_apply'] at e
  exact (ne_of_gt (lt_add_of_pos_right _ pos)) e

theorem momentFloor (a b k : ℝ) (kpos : 0 < k) (d : b-a=k) (e r : ℝ)
    (ineq : b-a ≤ 2*e*r) : k ≤ 2*e*r ∧ 0 < e*r := by
  constructor <;> linarith

theorem earlyDistance (j t : ℝ) (hh : j^2 ≤ 16^2) (h : 20 ≤ t) :
    36 ≤ ((t+j)/2)*((t-j)/2) := by nlinarith

theorem pairedObstruction (u v g : ℝ) (hu : 0 < u) (hv : 0 < v) (hg : 0 < g) :
    0 < 2*(4*u)^2*g^2*v^2 := by
  exact mul_pos (mul_pos (mul_pos (by norm_num) (pow_pos (mul_pos (by norm_num) hu) _))
    (pow_pos hg _)) (pow_pos hv _)

theorem localizedDefect (a b left mid right : ℝ) (sum : left+mid+right=0)
    (eqn : a=left-mid+right) (cell : b=mid) : a= -2*b := by linarith

theorem overallLoss (eps p q wrong : ℝ) (hp' : p ≤ 1)
    (unready : 1-p ≤ eps^2) (hq : 0 ≤ q) (hw : wrong ≤ 1-p+p*q) :
    wrong ≤ eps^2+q := by nlinarith [mul_nonneg (sub_nonneg.mpr hp') hq]

theorem numericRisk (err : ℝ) (h : 0 ≤ err) (ht : err ≤ 4*58000/100000000) :
    err^2+2/1000000000000000000 < 54/10000000 := by nlinarith

theorem elapsedTime (B v m g T pi : ℝ) (clk : m*g=B/2-5*v/4)
    (a : 2*g*T=pi) (hb : B=1/1024) (hv : v=1/100000000)
    (hm : m=18) (hp : pi ≤ 22/7) : T < 58000 := by
  rw [hb,hv,hm] at clk
  have he : g=(1/1024/2-5*(1/100000000)/4)/18 := by linarith
  rw [he] at a
  linarith

#print axioms freeUntil
#print axioms equalMoment
#print axioms noTransfer
#print axioms momentFloor
#print axioms earlyDistance
#print axioms pairedObstruction
#print axioms localizedDefect
#print axioms overallLoss
#print axioms numericRisk
#print axioms elapsedTime
end Feedback
