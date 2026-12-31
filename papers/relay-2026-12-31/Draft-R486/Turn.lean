import Mathlib.Algebra.Star.Basic
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Abel

namespace Turn486

variable {R : Type} [Ring R] [StarRing R]

theorem plane (V W X Y : R) (ha : V = X * W) (hb : V * V = Y * (W * W))
    (square : X * X = Y) (invX : star X * X = 1) (invW : W * star W = 1) :
    W * X = X * W := by
  have middle : X * (W * X * W) = X * (X * W * W) := by
    rw [← square,ha] at hb
    simpa only [mul_assoc] using hb
  have eq := congrArg (fun t => star X * t * star W) middle
  rw [← mul_assoc (star X) X,← mul_assoc (star X) X,invX,one_mul,one_mul,
    mul_assoc _ W (star W),mul_assoc _ W (star W),invW,mul_one,mul_one] at eq
  exact eq

theorem skew (C S J : R) (hc : star C = C) (hs : star S = S)
    (central : ∀ a, C*a=a*C) (unit : star J * J = 1) (norm : C*C+S*S=1)
    (sq : star (C+J*S)*(C+J*S)=1)
    (cancel : ∀ a, a*(C*S)=0 → a=0) (scalar : ∀ a, S*a=a*S) :
    star J = -J ∧ J*J = -1 := by
  rw [star_add,star_mul,hc,hs,add_mul,mul_add,mul_add] at sq
  have r : S * star J * (J * S) = S * S := by
    rw [mul_assoc,← mul_assoc (star J),unit,one_mul]
  rw [r,central (J*S),scalar (star J),mul_assoc J S C,scalar C,mul_assoc (star J) S C,
      scalar C] at sq
  have z : star J + J = 0 := by
    apply cancel
    rw [add_mul]
    have e : C*C+J*(C*S)+(star J*(C*S)+S*S) =
        C*C+S*S+(star J*(C*S)+J*(C*S)) := by abel
    rw [e,norm] at sq
    exact add_left_cancel (sq.trans (add_zero (1:R)).symm)
  have eq := eq_neg_of_add_eq_zero_left z
  rw [eq,neg_mul] at unit
  exact ⟨eq,neg_eq_iff_eq_neg.mp unit⟩

omit [StarRing R] in
theorem axis (J W C S : R) (cw : W*C=C*W) (sw : W*S=S*W)
    (cancel : ∀ a b, a*S=b*S → a=b)
    (plane : W*(C+J*S)=(C+J*S)*W) : W*J=J*W := by
  rw [mul_add,add_mul,cw,← mul_assoc W J S,mul_assoc J S W,← sw,← mul_assoc J W S] at plane
  exact cancel _ _ (add_left_cancel plane)

omit [StarRing R] in
theorem next (V W J C S X Y : R) (v : V=(C+J*S)*W)
    (wj : W*J=J*W) (wx : W*X=X*W) (wy : W*Y=Y*W)
    (cj : C*J=J*C) (sj : S*J=J*S) (jj : J*J = -1) :
    V*(X+J*Y) = ((C*X-S*Y)+J*(S*X+C*Y))*W := by
  rw [v,mul_assoc,mul_add,wx,← mul_assoc W J,wj,mul_assoc J W,wy,← mul_assoc J Y,
      ← add_mul]
  have eq : (C+J*S)*(X+J*Y) = C*X-S*Y+J*(S*X+C*Y) := by
    rw [add_mul,mul_add,mul_add,← mul_assoc C J,cj,mul_assoc J C,
        mul_assoc J S X,mul_assoc J S,← mul_assoc S J,sj,mul_assoc J S,← mul_assoc J J,
        jj,neg_one_mul,mul_add]
    abel
  rw [← mul_assoc,eq]

end Turn486

#print axioms Turn486.plane
#print axioms Turn486.skew
#print axioms Turn486.axis
#print axioms Turn486.next
