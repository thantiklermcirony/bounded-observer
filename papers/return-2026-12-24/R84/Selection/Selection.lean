import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Selection
noncomputable section

theorem balance {d e f : ℝ}
    (first : 6*d + 2*e = 4*d + 2*e + 2*f) : f = d := by linarith

theorem other_row {x y : ℝ} (second : 4*x^2 = 8*y^2) (hx : x = 0) : y = 0 := by
  have h : y^2 = 0 := by rw [hx] at second; nlinarith
  exact sq_eq_zero_iff.mp h

theorem strict_top {d e x : ℝ} (hd : 0 < d) (he : 0 ≤ e) (hx : x^2 ≤ d^2) :
    0 < (4*d+2*e)*(6*d)-12*x^2 := by
  nlinarith [mul_nonneg hd.le he]

theorem split_price {p q t : ℝ} (hp : 1 ≤ p) (hq : p+t ≤ q) (ht : 0 ≤ t) :
    2*t+t^2 ≤ (q^2-1/4)-(p^2-1/4) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hp) ht,
    mul_nonneg (sub_nonneg.mpr hq) (show 0 ≤ q+(p+t) by linarith)]

theorem mixed_zero_cost {p q m : ℝ} (hp : 1 ≤ p) (hq : p+2 ≤ q)
    (h : (p^2-1/4)+(q^2-1/4)=2*m) : 19/4 ≤ m := by
  nlinarith [split_price hp hq (by norm_num),sq_nonneg (p-1)]

theorem phase_product {p q m g t : ℝ}
    (hp : p^2=m+1/4-g) (hq : q^2=m+1/4+g) :
    ((q-p)^2-t^2)*((q+p)^2-t^2) = 4*g^2-4*t^2*(m+1/4)+t^4 := by
  have h : ((q-p)^2-t^2)*((q+p)^2-t^2) =
      (q^2-p^2)^2-2*t^2*(q^2+p^2)+t^4 := by ring
  rw [h,hp,hq]
  ring

theorem gap_cost {p q m g t : ℝ} (h1 : 1 ≤ p) (ht : 0 ≤ t) (hgap : p+t ≤ q)
    (hp : p^2=m+1/4-g) (hq : q^2=m+1/4+g) :
    4*t^2*(m+1/4)-t^4 ≤ 4*g^2 := by
  have h : 0 ≤ ((q-p)^2-t^2)*((q+p)^2-t^2) := by
    apply mul_nonneg
    · nlinarith [mul_nonneg (show 0 ≤ q-p-t by linarith) (show 0 ≤ q-p+t by linarith)]
    · nlinarith [mul_nonneg (show 0 ≤ q+p-t by linarith) (show 0 ≤ q+p+t by linarith)]
  rw [phase_product hp hq] at h
  linarith

theorem bare_bound {d e z p q g : ℝ} (hd : 0 < d) (he : 0 ≤ e) (hz : z^2 ≤ d^2)
    (hg : g^2 = 8*z^2) (h1 : 1 ≤ p) (hgap : p+1 ≤ q)
    (hp : p^2=6*d+2*e+1/4-g) (hq : q^2=6*d+2*e+1/4+g) :
    15/2 ≤ 2*(5*d+e) ∧ (2*(5*d+e)=15/2 → e=0 ∧ d=3/4 ∧ z^2=d^2) := by
  have h := gap_cost h1 (by norm_num) hgap hp hq
  have low : 3/4 ≤ d := by
    by_contra! hn
    nlinarith [mul_pos hd (sub_pos.mpr hn)]
  refine ⟨by linarith,fun eq => ?_⟩
  have eqd : d = 3/4 := by linarith
  refine ⟨by linarith,eqd,?_⟩
  nlinarith [congrArg (fun a : ℝ => a^2) eqd]

theorem phase_lock_cost {d e p q : ℝ} (he : 0 ≤ e) (h1 : 1 ≤ p)
    (hgap : p+2 ≤ q) (hp : 4*d+2*e+1/4 ≤ p^2)
    (hq : q^2 = 10*d+2*e+1/4) :
    3 ≤ d ∧ 30 ≤ 2*(5*d+e) ∧
    (2*(5*d+e)=30 → d=3 ∧ e=0 ∧ p=7/2 ∧ q=11/2) := by
  have sq : (p+2)^2 ≤ q^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hgap) (show 0 ≤ q+(p+2) by linarith)]
  have upper : p ≤ 3*d/2-1 := by linarith
  have poly : 0 ≤ (9*d-1)*(d-3) := by
    nlinarith [mul_nonneg (sub_nonneg.mpr upper) (show 0 ≤ (3*d/2-1)+p by linarith)]
  have low : 3 ≤ d := by
    by_contra! lt
    exact (not_lt_of_ge poly) (mul_neg_of_pos_of_neg (by linarith) (by linarith))
  refine ⟨low,by linarith,fun eq => ?_⟩
  have de : d=3 := by linarith
  have ee : e=0 := by linarith
  exact ⟨de,ee,by nlinarith,by nlinarith⟩

theorem lock_shape {p q g z : ℝ}
    (h1 : 1 ≤ p) (hgap : q=p+1 ∨ p+3 ≤ q)
    (hp : p^2=(18:ℝ)+1/4-g) (hq : q^2=(18:ℝ)+1/4+g)
    (hg : g^2=8*z^2) (hz : z^2 ≤ 9) :
    z=3/2 ∨ z= -3/2 := by
  rcases hgap with eq|gt
  · have h := phase_product (t:=1) hp hq
    rw [show q-p=1 by linarith] at h
    have pr : (z-3/2)*(z+3/2)=0 := by nlinarith
    rcases mul_eq_zero.mp pr with a|a
    · left; linarith
    · right; linarith
  · have h := gap_cost h1 (by norm_num) gt hp hq
    exfalso
    linarith

end
end Selection

#print axioms Selection.balance
#print axioms Selection.other_row
#print axioms Selection.strict_top
#print axioms Selection.split_price
#print axioms Selection.mixed_zero_cost
#print axioms Selection.phase_product
#print axioms Selection.gap_cost
#print axioms Selection.bare_bound
#print axioms Selection.phase_lock_cost
#print axioms Selection.lock_shape
