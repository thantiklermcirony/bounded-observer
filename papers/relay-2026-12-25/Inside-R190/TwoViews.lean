import InsideKernel.Law
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases

namespace TwoViews
set_option maxHeartbeats 1600000
open InsideKernel.Reconstruction


open Polynomial

theorem rationalSample {n : ℕ} (A B C₁ D : Polynomial ℂ)
    (hA : A.natDegree ≤ n) (hB : B.natDegree ≤ n)
    (hC : C₁.natDegree ≤ n) (hD : D.natDegree ≤ n)
    (s : Fin (2*n+1) → ℂ) (inj : Function.Injective s)
    (agree : ∀ i, A.eval (s i)*D.eval (s i) = C₁.eval (s i)*B.eval (s i)) :
    A*D = C₁*B := by
  apply sub_eq_zero.mp
  apply eq_zero_of_natDegree_lt_card_of_eval_eq_zero _ inj
  · intro i
    simp only [eval_sub, eval_mul]
    exact sub_eq_zero.mpr (agree i)
  · rw [Fintype.card_fin]
    have h1 := natDegree_mul_le (p := A) (q := D)
    have h2 := natDegree_mul_le (p := C₁) (q := B)
    exact lt_of_le_of_lt (natDegree_sub_le _ _) (by omega)

/-- The original law supplies the integer n. The rational degree assumption
    tying the physical port to that same n is explicit in the conclusion. -/
theorem lawAndReadings {M : Type*} [Monoid M] [StarMul M] (W : M → ℂ) (law : Law W) :
    ∃ (n : ℕ) (Q : QuantumWeb M n), W 1 = ↑n ∧
      (∀ g, (Q.act g).trace = W g) ∧
      ∀ A B C₁ D : Polynomial ℂ,
       A.natDegree ≤ n → B.natDegree ≤ n → C₁.natDegree ≤ n → D.natDegree ≤ n →
       ∀ s : Fin (2*n+1) → ℂ, Function.Injective s →
        (∀ i, A.eval (s i)*D.eval (s i) = C₁.eval (s i)*B.eval (s i)) →
        A*D = C₁*B := by
  obtain ⟨n,Q,h⟩ := (one_law_iff_quantum W).mp law
  refine ⟨n,Q,?_,h,?_⟩
  · rw [← h, map_one, Matrix.trace_one, Fintype.card_fin]
  · intro A B C₁ D hA hB hC hD s inj hagree
    exact rationalSample A B C₁ D hA hB hC hD s inj hagree

/-- Normalization of the common leading coefficient removes the two unrelated offsets. -/
theorem intersect {R : Type*} [CommRing R] [IsDomain R] {p q a b x y : R}
    (h1 : p-q=x*a) (h2 : p-q=y*b) (lead : x=y) (hne : a ≠ b) :
    p=q := by
  have hz : x*(a-b)=0 := by rw [mul_sub, ← h1, lead, ← h2, sub_self]
  have hzero := (mul_eq_zero.mp hz).resolve_right (sub_ne_zero.mpr hne)
  exact sub_eq_zero.mp (by rw [h1,hzero,zero_mul])

theorem polynomialIntersection {n : ℕ} {p q a b : Polynomial ℂ} {x y : ℂ}
    (ha : a.coeff n=1) (hb : b.coeff n=1)
    (h1 : p-q=C x*a) (h2 : p-q=C y*b) (hne : a ≠ b) :
    p=q := by
  apply intersect h1 h2 _ hne
  have h := congrArg (fun f : Polynomial ℂ => f.coeff n) (h1.symm.trans h2)
  simp only [coeff_C_mul,ha,hb,mul_one] at h
  exact congrArg C h

theorem twoRoots {d b u v : ℝ} (h : (u-d)*(v-d) = -b) :
    d^2+b=d*(u+v)-u*v := by nlinarith

theorem pairedRoots {d b u v r s : ℝ}
    (h1 : (u-d)*(v-d) = -b) (h2 : (r-d)*(s-d) = -b)
    (hn : u+v ≠ r+s) :
    d=(u*v-r*s)/(u+v-(r+s)) := by
  rw [eq_div_iff (sub_ne_zero.mpr hn)]
  nlinarith

theorem translatedPair {T d e b c p : ℝ}
    (h1 : p=(T-d)*d-b) (h2 : p=(T-e)*e-c) (hn : d ≠ e) :
    T=d+e+(b-c)/(d-e) := by
  rw [add_comm (d+e), ← sub_eq_iff_eq_add,eq_div_iff (sub_ne_zero.mpr hn)]
  nlinarith

open Finset

theorem oppositeOrder {ι : Type*} [Fintype ι] (w u v : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (h : ∀ i j, (u i-u j)*(v i-v j) ≤ 0) :
    (∑ i, w i)*(∑ i, w i*u i*v i) ≤ (∑ i, w i*u i)*(∑ i, w i*v i) := by
  have H : (∑ i, w i)*(∑ i, w i*u i*v i) +
      (∑ i, w i*u i*v i)*(∑ i, w i) ≤
      (∑ i, w i*u i)*(∑ i, w i*v i)+(∑ i, w i*v i)*(∑ i, w i*u i) := by
    simp only [sum_mul_sum, ← sum_add_distrib]
    apply sum_le_sum
    intro i _
    apply sum_le_sum
    intro j _
    nlinarith [mul_nonpos_of_nonneg_of_nonpos (mul_nonneg (hw i) (hw j)) (h i j)]
  linarith

theorem pairFactor (a b c d x y : ℝ) :
    ((c-x)*(a-y)-(c-y)*(a-x))*((b-x)*(d-y)-(b-y)*(d-x)) =
    -(c-a)*(d-b)*(x-y)^2 := by ring

theorem pairSign {a b c d x y : ℝ} (hac : a < c) (hbd : b < d)
    (hx : 0 < (a-x)*(d-x)) (hy : 0 < (a-y)*(d-y)) :
    ((c-x)/(a-x)-(c-y)/(a-y))*((b-x)/(d-x)-(b-y)/(d-y)) ≤ 0 := by
  have h1 : a-x ≠ 0 := left_ne_zero_of_mul (ne_of_gt hx)
  have h2 : d-x ≠ 0 := right_ne_zero_of_mul (ne_of_gt hx)
  have h3 : a-y ≠ 0 := left_ne_zero_of_mul (ne_of_gt hy)
  have h4 : d-y ≠ 0 := right_ne_zero_of_mul (ne_of_gt hy)
  rw [div_sub_div _ _ h1 h3, div_sub_div _ _ h2 h4, div_mul_div_comm, mul_comm (a-x) (c-y),mul_comm (d-x) (b-y), pairFactor]
  have hn : 0 < (a-x)*(a-y)*((d-x)*(d-y)) := by
    convert mul_pos hx hy using 1
    ring
  exact div_nonpos_of_nonpos_of_nonneg
    (mul_nonpos_of_nonpos_of_nonneg
     (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr (sub_nonneg.mpr hac.le))
       (sub_nonneg.mpr hbd.le)) (sq_nonneg _)) hn.le

theorem linearFractional {A B C D x y : ℂ} (hx : C*x+D ≠ 0) (hy : C*y+D ≠ 0) :
    (A*x+B)/(C*x+D)-(A*y+B)/(C*y+D) =
    (A*D-B*C)*(x-y)/((C*x+D)*(C*y+D)) := by
  rw [div_sub_div _ _ hx hy]
  congr 1
  ring

theorem robustFour {p q r s : ℝ} (hq : 0 ≤ q)
    (p1 : p ≤ 52/100) (q1 : q ≤ 86/100)
    (r1 : 177/100 ≤ r) (s1 : 140/100 ≤ s) :
    3*p*q < r*s := by
  nlinarith [mul_le_mul p1 q1 hq (by norm_num),mul_le_mul r1 s1 (by norm_num)
    (show 0 ≤ r by linarith)]

theorem twoModeClock :
    (325/68:ℝ)+25/17=25/4 ∧
    (325/68:ℝ)*(25/17)-(15/17)^2=25/4 ∧
    (325/68:ℝ)>15/4 := by norm_num

theorem releaseGap {a z : ℝ} (ha : 955/1000 ≤ a)
    (h : a ≤ ((99/101)*z+21/10000)^2 / (1-1/1000000)^2)
    (hz : 0 ≤ z) : 989/1000 < z^2 := by
  rw [le_div_iff₀ (by norm_num : (0:ℝ)<(1-1/1000000)^2)] at h
  have h1 : 9945/10000 < z := by
    by_contra! hb
    nlinarith [mul_le_mul_of_nonneg_right ha (sq_nonneg (1-1/1000000))]
  nlinarith

/- Seven of the fifteen calibrated means suffice here. G11=1, G22=u, G12=v+i*w. -/
theorem measuredMetric0 {a b c d u v w : ℝ}
    (h0 : a=25/8)
    (h1 : a+b-2*d=(35/8)*(1+u-2*w))
    (h2 : a+4*b-4*d=(365/88)*(1+4*u-4*w))
    (h3 : a+9*b-6*d=(161/40)*(1+9*u-6*w))
    (h4 : a+16*b-8*d=(95/24)*(1+16*u-8*w))
    (h5 : a+b+2*c=(205/56)*(1+u+2*v))
    (h6 : a+2*b+2*c-2*d=(95/24)*(1+2*u+2*v-2*w)) :
    u=3 ∧ v=3/2 ∧ w=1/2 ∧ a=25/8 ∧ b=45/4 ∧ c=45/8 ∧ d=5/8 := by
  refine ⟨?_,?_,?_,h0,?_,?_,?_⟩ <;> linarith

/- Seven of the fifteen calibrated means suffice here. G11=1, G22=u, G12=v+i*w. -/
theorem measuredMetric1 {a b c d u v w : ℝ}
    (h0 : a=2425/1352)
    (h1 : a+b-2*d=(4215/1352)*(1+u-2*w))
    (h2 : a+4*b-4*d=(44585/14872)*(1+4*u-4*w))
    (h3 : a+9*b-6*d=(19649/6760)*(1+9*u-6*w))
    (h4 : a+16*b-8*d=(11575/4056)*(1+16*u-8*w))
    (h5 : a+b+2*c=(22345/9464)*(1+u+2*v))
    (h6 : a+2*b+2*c-2*d=(835/312)*(1+2*u+2*v-2*w)) :
    u=3 ∧ v=3/2 ∧ w=1/2 ∧ a=2425/1352 ∧ b=2715/338 ∧ c=2265/676 ∧ d=40/169 := by
  refine ⟨?_,?_,?_,h0,?_,?_,?_⟩ <;> linarith

theorem orderedContrast :
    (12:ℝ)^2+5^2=13^2 ∧ 119^2+120^2=(169:ℝ)^2 ∧
    (119/169-120/169:ℝ)^2/2=1/57122 ∧
    (119/169+120/169:ℝ)^2/2=57121/57122 := by norm_num

theorem releaseMass {s r R : ℝ}
    (hs : 989/1000 < s)
    (h : 10*s-9-25/4096 ≤ 2/3+(6-2/3-3)*r)
    (tail : r-(1+1/4096)^2/64 ≤ R) :
    (278/1000)^2 < R := by linarith

theorem charge {a t : ℝ} (ht : 278/1000 ≤ t)
    (h : 98/100*t-6/1000 ≤ (1+1/1000000)*a) :
    7/100 < a^2 := by
  have hp : 266/1000 < a := by linarith
  nlinarith

theorem releaseHigh {s r R : ℝ} (hs : 99998/100000 < s)
    (h : 10*s-9-25/4096 ≤ 9/10+(40/9-9/10-3)*r)
    (tail : r-(1+1/4096)^2/64 ≤ R) :
    (39/100)^2 < R := by linarith

theorem chargeHigh {a t : ℝ} (ht : 39/100 ≤ t)
    (h : 98/100*t-6/1000 ≤ (1+1/1000000)*a) :
    14/100 < a^2 := by
  have hp : 376/1000 < a := by linarith
  nlinarith

/-- A port with two complete sets of crossings. The same leading monomial of
    degree n+1 has already been removed from both candidate clock polynomials. -/
structure PortFit (n : ℕ) (xs ys : Fin (n+1) → ℂ) (p : Polynomial ℂ) where
  dir : Polynomial ℂ
  u : ℂ
  v : ℂ
  different : u ≠ v
  lead : dir.coeff n = 1
  size : dir.natDegree ≤ n
  first : ∀ i, (p-C u*dir).eval (xs i) = -(xs i)^(n+1)
  second : ∀ i, (p-C v*dir).eval (ys i) = -(ys i)^(n+1)

theorem equalLevel {n : ℕ} {f g : Polynomial ℂ} (hf : f.natDegree ≤ n)
    (hg : g.natDegree ≤ n) (x : Fin (n+1) → ℂ) (inj : Function.Injective x)
    (h : ∀ i, f.eval (x i)=g.eval (x i)) : f=g := by
  apply sub_eq_zero.mp
  apply eq_zero_of_natDegree_lt_card_of_eval_eq_zero _ inj
  · intro i
    rw [eval_sub,h,sub_self]
  · rw [Fintype.card_fin]
    exact lt_of_le_of_lt (natDegree_sub_le _ _) (by omega)

theorem smallPencil {n : ℕ} {f g : Polynomial ℂ} (hf : f.natDegree ≤ n)
    (hg : g.natDegree ≤ n) (a : ℂ) : (f-C a*g).natDegree ≤ n := by
  apply le_trans (natDegree_sub_le _ _)
  exact max_le hf (le_trans (natDegree_C_mul_le _ _) hg)

theorem onePort {n : ℕ} {x y : Fin (n+1) → ℂ} {p q : Polynomial ℂ}
    (ix : Function.Injective x) (iy : Function.Injective y)
    (hp : p.natDegree ≤ n) (hq : q.natDegree ≤ n)
    (a : PortFit n x y p) (b : PortFit n x y q) :
    a.dir = b.dir ∧ p-q = C (a.u-b.u)*a.dir := by
  have h := equalLevel (smallPencil hp a.size a.u) (smallPencil hq b.size b.u) x ix
    (fun i => (a.first i).trans (b.first i).symm)
  have g := equalLevel (smallPencil hp a.size a.v) (smallPencil hq b.size b.v) y iy
    (fun i => (a.second i).trans (b.second i).symm)
  have rel : C (a.u-a.v)*a.dir=C (b.u-b.v)*b.dir := by
    simp only [map_sub]
    linear_combination g-h
  have same := congrArg (fun f : Polynomial ℂ => f.coeff n) rel
  simp only [coeff_C_mul,a.lead,b.lead,mul_one] at same
  rw [← same] at rel
  have hn : C (a.u-a.v) ≠ (0 : Polynomial ℂ) :=
    C_ne_zero.mpr (sub_ne_zero.mpr a.different)
  have he := mul_left_cancel₀ hn rel
  refine ⟨he,?_⟩
  rw [← he] at h
  rw [map_sub]
  linear_combination h

theorem twoObservers {n : ℕ} {x y z w : Fin (n+1) → ℂ} {p q : Polynomial ℂ}
    (ix : Function.Injective x) (iy : Function.Injective y)
    (iz : Function.Injective z) (iw : Function.Injective w)
    (hp : p.natDegree ≤ n) (hq : q.natDegree ≤ n)
    (a : PortFit n x y p) (b : PortFit n x y q)
    (c : PortFit n z w p) (d : PortFit n z w q)
    (distinct : a.dir ≠ c.dir) : p=q := by
  exact polynomialIntersection a.lead c.lead (onePort ix iy hp hq a b).2
    (onePort iz iw hp hq c d).2 distinct

end TwoViews

#print axioms TwoViews.rationalSample
#print axioms TwoViews.lawAndReadings
#print axioms TwoViews.intersect
#print axioms TwoViews.polynomialIntersection
#print axioms TwoViews.twoRoots
#print axioms TwoViews.pairedRoots
#print axioms TwoViews.translatedPair
#print axioms TwoViews.oppositeOrder
#print axioms TwoViews.pairFactor
#print axioms TwoViews.pairSign
#print axioms TwoViews.linearFractional
#print axioms TwoViews.robustFour
#print axioms TwoViews.twoModeClock
#print axioms TwoViews.releaseGap
#print axioms TwoViews.measuredMetric0
#print axioms TwoViews.measuredMetric1
#print axioms TwoViews.orderedContrast
#print axioms TwoViews.releaseMass
#print axioms TwoViews.charge
#print axioms TwoViews.releaseHigh
#print axioms TwoViews.chargeHigh
#print axioms TwoViews.equalLevel
#print axioms TwoViews.smallPencil
#print axioms TwoViews.onePort
#print axioms TwoViews.twoObservers
