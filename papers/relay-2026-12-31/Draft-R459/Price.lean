import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Price459

open Finset Real

noncomputable def phi (x : ℝ) := x * log x

theorem tangent (x y : ℝ) (hx : 0 < x) (hy : 0 < y) :
    (1 + log y) * (x-y) ≤ phi x - phi y := by
  have h := Real.log_le_sub_one_of_pos (div_pos hy hx)
  rw [Real.log_div hy.ne' hx.ne'] at h
  have t : (log y - log x + 1) * x ≤ y := by
    apply (le_div_iff₀ hx).mp
    linarith
  unfold phi
  linarith

theorem chord (a x b : ℝ) (ha : 0 < a) (h : a ≤ x) (k : x ≤ b) :
    (b-a) * phi x ≤ (b-x) * phi a + (x-a) * phi b := by
  have t := mul_le_mul_of_nonneg_left (tangent a x ha (by linarith)) (sub_nonneg.mpr k)
  have u := mul_le_mul_of_nonneg_left (tangent b x (by linarith) (by linarith)) (sub_nonneg.mpr h)
  linarith

theorem spread (a x y b : ℝ) (ha : 0 < a) (hx : a ≤ x) (hy : a ≤ y)
    (eq : x+y=a+b) : phi x + phi y ≤ phi a + phi b := by
  by_cases ab : a = b
  · rw [show x = a by linarith, show y = b by linarith]
  have hab : a < b := lt_of_le_of_ne (by linarith) ab
  apply (mul_le_mul_iff_right₀ (show 0 < b-a by linarith)).mp
  have c := chord a x b ha hx (by linarith)
  have d := chord a y b ha hy (by linarith)
  have e : (x+y) * (phi a-phi b) = (a+b) * (phi a-phi b) := by rw [eq]
  linarith

theorem endpoint (x a t : ℝ) (ht : 0 ≤ t) (ha : t < a) (hx : a ≤ x) :
    phi a - phi (a-t) ≤ phi x - phi (x-t) := by
  linarith [spread (a-t) a (x-t) x (by linarith) (by linarith)
    (by linarith) (by ring)]

theorem interior (x b t : ℝ) (ht : 0 ≤ t) (hx : 0 < x) (hb : x ≤ b) :
    phi b - phi (b+t) ≤ phi x - phi (x+t) := by
  linarith [spread x b (x+t) (b+t) hx hb (by linarith) (by ring)]

noncomputable def cost (p q : ℝ) := p * (log p - log q)

theorem gibbsCell (p q : ℝ) (hp : 0 < p) (hq : 0 < q) :
    p-q ≤ cost p q := by
  unfold cost
  have e := tangent p q hp hq
  unfold phi at e
  linarith

theorem logRatio (u v w z : ℝ)
    (hu : 0 < u) (hv : 0 < v) (hw : 0 < w) (hz : 0 < z)
    (ratio : 9*(u*v) ≤ w*z) :
    log 9 ≤ log w + log z - log u - log v := by
  have h := Real.log_le_log (by positivity : 0 < 9*(u*v)) ratio
  rw [Real.log_mul (by norm_num) (by positivity), Real.log_mul hu.ne' hv.ne',
    Real.log_mul hw.ne' hz.ne'] at h
  linarith

theorem multiplicity {ι : Type} (s : Finset ι) (n : ι → ℕ)
    (room : 2 * (s.card + 2) ≤ 2 + ∑ i ∈ s, n i) :
    ∃ i ∈ s, 3 ≤ n i := by
  by_contra! h
  have aux : ∑ i ∈ s, n i ≤ ∑ _i ∈ s, 2 :=
    sum_le_sum (fun i hi => Nat.le_of_lt_succ (h i hi))
  rw [sum_const, smul_eq_mul] at aux
  omega

-- Three distinct configurations with equal pair products suffice.
theorem triple (a b c x y z d : ℝ) (ax : a*x=d) (by' : b*y=d) (cz : c*z=d)
    (u : 0 ≤ a*y+b*x) (v : 0 ≤ a*z+c*x) (w : 0 ≤ b*z+c*y) :
    9*d ≤ (a+b+c)*(x+y+z) := by
  have pair (p q : ℝ) (e : p*q=d*d) (h : 0 ≤ p+q) : 2*d ≤ p+q := by
    nlinarith [sq_nonneg (p-q)]
  have j := pair (a*y) (b*x) (by rw [show a*y*(b*x) = a*x*(b*y) by ring, ax, by']) u
  have k := pair (a*z) (c*x) (by rw [show a*z*(c*x) = a*x*(c*z) by ring, ax, cz]) v
  have l := pair (b*z) (c*y) (by rw [show b*z*(c*y) = b*y*(c*z) by ring, by', cz]) w
  linarith

theorem change (p q t : ℝ) :
    cost p q = cost (p+t) q + phi p - phi (p+t) + t * log q := by
  unfold cost phi
  ring

theorem deltas (t p r x y u v w z : ℝ) :
    cost p u + cost r v + cost x w + cost y z =
    cost (p-t) u + cost (r-t) v + cost (x+t) w + cost (y+t) z +
    (phi p - phi (p-t)) + (phi r - phi (r-t)) +
    (phi x - phi (x+t)) + (phi y - phi (y+t)) +
    t*(log w+log z-log u-log v) := by
  unfold cost phi
  ring

theorem fourBin {ι : Type} (s : Finset ι) (P Q : ι → ℝ)
    (hP : ∀ i ∈ s, 0 < P i) (hQ : ∀ i ∈ s, 0 < Q i)
    (p r x y u v w z a b t : ℝ)
    (hu : 0 < u) (hv : 0 < v) (hw : 0 < w) (hz : 0 < z)
    (hp : a ≤ p) (hr : a ≤ r) (hx : x ≤ b) (hy : y ≤ b)
    (px : 0 < x) (py : 0 < y) (ht : 0 ≤ t) (ha : t < a)
    (ratio : 9*(u*v) ≤ w*z)
    (mass : p+r+x+y+(∑ i ∈ s, P i) = u+v+w+z+(∑ i ∈ s, Q i)) :
    2*(phi a - phi (a-t) + phi b - phi (b+t)) + t*log 9 ≤
      cost p u + cost r v + cost x w + cost y z + ∑ i ∈ s, cost (P i) (Q i) := by
  have g := sum_le_sum (s := s) (fun i hi => gibbsCell (P i) (Q i) (hP i hi) (hQ i hi))
  rw [sum_sub_distrib] at g
  have e := mul_le_mul_of_nonneg_left (logRatio u v w z hu hv hw hz ratio) ht
  have u₁ := gibbsCell (p-t) u (by linarith) hu
  have u₂ := gibbsCell (r-t) v (by linarith) hv
  have u₃ := gibbsCell (x+t) w (by linarith) hw
  have u₄ := gibbsCell (y+t) z (by linarith) hz
  rw [deltas t p r x y u v w z]
  linarith only [e,g,u₁,u₂,u₃,u₄,mass, endpoint p a t ht ha hp, endpoint r a t ht ha hr,
    interior x b t ht px hx, interior y b t ht py hy]

-- The lower bound is attained by endpoints carrying a and interior bins carrying b.
theorem attained (a b t : ℝ) (ha : t < a) (split : b+t=3*(a-t)) :
    2*(phi a - phi (a-t) + phi b - phi (b+t)) + t*log 9 =
    2*(cost a (a-t) + cost b (b+t)) := by
  have pos : 0 < a-t := by linarith
  have e : log (b+t) = log 3 + log (a-t) := by
    rw [split, Real.log_mul (by norm_num) pos.ne']
  have h : log 9 = log 3 + log 3 := by
    rw [← Real.log_mul (by norm_num : (3:ℝ) ≠ 0) (by norm_num : (3:ℝ) ≠ 0)]
    norm_num
  unfold cost phi
  rw [h,e]
  ring

theorem complementPair (a b c x y z Q R d : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z)
    (ax : a*x=d) (by' : b*y=d) (cz : c*z=d)
    (left : a+b+c ≤ Q) (right : x+y+z ≤ R) :
    9*d ≤ Q*R := by
  have h := triple a b c x y z d ax by' cz (by positivity) (by positivity) (by positivity)
  exact h.trans (mul_le_mul left right (by positivity) (by linarith))

noncomputable def price (u e : ℝ) :=
  2*u*((1-e)*log (2*(1-e)) + (1+e)*log (2*(1+e)/3))

theorem closedForm (u e : ℝ) (hu : 0 < u) (he : 0 ≤ e) (half : e ≤ 1/2) :
    2*(cost ((1-e)*u) (u/2) + cost ((1+e)*u) (3*u/2)) = price u e := by
  have m : 0 < (1-e)*u := mul_pos (by linarith) hu
  have p : 0 < (1+e)*u := by positivity
  have l : log ((1-e)*u) - log (u/2) = log (2*(1-e)) := by
    rw [← Real.log_div m.ne' (by positivity)]
    congr 1
    field_simp
  have r : log ((1+e)*u) - log (3*u/2) = log (2*(1+e)/3) := by
    rw [← Real.log_div p.ne' (by positivity)]
    congr 1
    field_simp
  unfold cost price
  rw [l,r]
  ring

-- u = 1/N. Four specified probabilities, plus any finite remainder.
theorem gridBound {ι : Type} (s : Finset ι) (P Q : ι → ℝ)
    (hP : ∀ i ∈ s, 0 < P i) (hQ : ∀ i ∈ s, 0 < Q i)
    (p r x y u v w z h e : ℝ)
    (hu : 0 < u) (hv : 0 < v) (hw : 0 < w) (hz : 0 < z)
    (hh : 0 < h) (he : 0 ≤ e) (half : e ≤ 1/2)
    (hp : (1-e)*h ≤ p) (hr : (1-e)*h ≤ r)
    (hx : x ≤ (1+e)*h) (hy : y ≤ (1+e)*h) (px : 0 < x) (py : 0 < y)
    (ratio : 9*(u*v) ≤ w*z)
    (mass : p+r+x+y+(∑ i ∈ s, P i) = u+v+w+z+(∑ i ∈ s, Q i)) :
    price h e ≤ cost p u + cost r v + cost x w + cost y z + ∑ i ∈ s, cost (P i) (Q i) := by
  let t := (1/2-e)*h
  have ht : 0 ≤ t := mul_nonneg (by linarith) hh.le
  have ha : t < (1-e)*h := by unfold t; nlinarith
  have l : (1-e)*h-t=h/2 := by unfold t; ring
  have k : (1+e)*h+t=3*h/2 := by unfold t; ring
  have c := fourBin s P Q hP hQ p r x y u v w z _ _ t hu hv hw hz hp hr hx hy px py ht ha ratio mass
  rw [attained _ _ t ha (by rw [l,k]; ring), l,k,closedForm h e hh he half] at c
  exact c


theorem spectatorPolynomial (x : ℝ) :
    2 * (x^4-2*x^2-2) - (x^2+2*x-2)^2 = x^4-4*x^3-4*x^2+8*x-8 := by
  ring

theorem twoMatches (S T : ℝ) (h : 0 < S) (eq : 2*T=S^2) :
    (2/S)*S=2 ∧ (2/S)^2*T=2 := by
  constructor
  · exact div_mul_cancel₀ 2 h.ne'
  · field_simp
    linarith

theorem thirdMismatch {ι : Type} (s : Finset ι) (w : ι → ℝ)
    (pos : ∀ i ∈ s, 0 < w i) (diff : ∃ i ∈ s, w i ≠ 1)
    (A : ∑ i ∈ s, w i = 2) (B : ∑ i ∈ s, (w i)^2 = 2) :
    2 < ∑ i ∈ s, (w i)^3 := by
  have h : 0 < ∑ i ∈ s, w i * (w i - 1)^2 := by
    apply Finset.sum_pos'
    · exact fun i hi => mul_nonneg (pos i hi).le (sq_nonneg _)
    · obtain ⟨i,hi,hd⟩ := diff
      exact ⟨i,hi,mul_pos (pos i hi) (sq_pos_of_ne_zero (sub_ne_zero.mpr hd))⟩
  have e : ∀ i, w i * (w i - 1)^2 = (w i)^3 - 2 * (w i)^2 + w i := by
    intro i
    ring
  simp_rw [e, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, A, B] at h
  linarith

theorem robustBox (a b c d : ℝ) (ha : 23 ≤ a) (hb : 23 ≤ b)
    (hc' : c ≤ 27) (hd : 0 ≤ d) (hd' : d ≤ 27) :
    3 * c * d^2 < 5 * a * b^2 := by
  have l : (23:ℝ) * 23^2 ≤ a * b^2 :=
    mul_le_mul ha (by nlinarith) (by norm_num) (by linarith)
  have u : c * d^2 ≤ (27:ℝ) * 27^2 :=
    mul_le_mul hc' (by nlinarith) (sq_nonneg _) (by norm_num)
  linarith

end Price459

#print axioms Price459.tangent
#print axioms Price459.chord
#print axioms Price459.spread
#print axioms Price459.endpoint
#print axioms Price459.interior
#print axioms Price459.gibbsCell
#print axioms Price459.logRatio
#print axioms Price459.multiplicity
#print axioms Price459.triple
#print axioms Price459.change
#print axioms Price459.deltas
#print axioms Price459.fourBin
#print axioms Price459.attained
#print axioms Price459.complementPair
#print axioms Price459.closedForm
#print axioms Price459.gridBound
#print axioms Price459.spectatorPolynomial
#print axioms Price459.twoMatches
#print axioms Price459.thirdMismatch
#print axioms Price459.robustBox
