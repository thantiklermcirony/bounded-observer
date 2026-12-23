import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Complex.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace FrozenSpectrum

theorem eliminateMomentum (E A B m n k : ℝ)
    (hE : E=A+B) (hA : A^2=m^2+k^2) (hB : B^2=n^2+k^2) :
    (E^2-(m+n)^2)*(E^2-(m-n)^2)=4*E^2*k^2 := by
  rw [hE]
  linear_combination (A^2 + 4*A*B + 3*B^2 - m^2 + n^2)*hA +
    (B^2 + 4*A*B + 3*A^2 + m^2 - n^2)*hB

theorem shellRatio (E S D F p q c : ℝ)
    (h : 0 < E) (hc : 0 < c)
    (hp : (E^2-S^2)*(E^2-D^2)=4*E^2*(c*p)^2)
    (hq : (E^2-S^2)*(E^2-F^2)=4*E^2*(c*q)^2) :
    p^2*(E^2-F^2)=q^2*(E^2-D^2) := by
  have u : 0 < 4*E^2*c^2 := mul_pos (mul_pos (by norm_num) (pow_pos h 2)) (pow_pos hc 2)
  apply mul_left_cancel₀ u.ne'
  linear_combination -(E^2-F^2)*hp+(E^2-D^2)*hq

theorem resonanceEnergy (E P d n m : ℝ) (h : n^2≠m^2)
    (he : n^2*(E^2-(P+2*d)^2)=m^2*(E^2-(P-2*d)^2)) :
    E^2=(P+2*d)^2+8*P*d*m^2/(n^2-m^2) := by
  have hn : n^2-m^2 ≠ 0 := sub_ne_zero.mpr h
  field_simp
  linear_combination he

theorem shellOffset (E S P d k l : ℝ)
    (hk : (E^2-S^2)*(E^2-(P-2*d)^2)=4*E^2*k^2)
    (hl : (E^2-S^2)*(E^2-(P+2*d)^2)=4*E^2*l^2) :
    E^2*(k-l)*(k+l) = 2*P*d*(E^2-S^2) := by
  linear_combination -hk/4+hl/4

theorem sharpSquare (t u v : ℝ) :
    (t^2+u^2)*(t^2+v^2)-(u+v)^2*t^2=(t^2-u*v)^2 := by ring

theorem boundOffset (s p d t x y E b : ℝ)
    (hs : 0 < s) (hp : 0 < p) (hd : 0 < d) (ht : 0 < t)
    (hb : 0 < b) (hE : 0 < E) (hx : x ≥ y) (hy : 0 ≤ y)
    (h1 : E^2=t^2+s^2) (h2 : y^2=t^2+b^2) :
    4*p*d*t/(E*(x+y)) ≤ 2*p*d/(s+b) := by
  have hy' : 0<y := by nlinarith
  have hq : ((s+b)*t)^2 ≤ (E*y)^2 := by
    rw [mul_pow E y, h1,h2]
    nlinarith [sharpSquare t s b, sq_nonneg (t^2-s*b)]
  have hr : (s+b)*t ≤ E*y := by nlinarith [mul_pos hE hy']
  have hu : 2*((s+b)*t) ≤ E*(x+y) := by nlinarith
  have hsum : 0 < x+y := by linarith
  apply (div_le_div_iff₀ (mul_pos hE hsum) (add_pos hs hb)).mpr
  nlinarith [mul_le_mul_of_nonneg_left hu (mul_pos (show 0 < 2*p by linarith) hd).le]

theorem noLongitudinalMatch (e f n m pitch : ℝ) (h1 : 0 < e-f)
    (h2 : e-f < 2) (h3 : e-f=(n-m)*pitch) (h4 : 6 < pitch)
    (step : m<n → 1≤n-m) : False := by
  have hn : m<n := by
    by_contra! hc
    nlinarith
  nlinarith [step hn]

theorem secant (x y a b : ℝ) :
    (x-y)*(x^2-a*x+1)*(y^2-a*y+1) +
      b*(x^2*(y^2-a*y+1)-y^2*(x^2-a*x+1)) =
    (x-y)*((x^2-a*x+1)*(y^2-a*y+1)+b*(x+y-a*x*y)) := by ring

theorem convexNumerator (t a : ℝ) (ht : 1<t) (ha : 3<a) :
    0 < a*t^3-3*t^2+1 := by
  have hu : 0 < a*t-3 := by nlinarith
  nlinarith [mul_pos hu (sq_pos_of_pos (show 0<t by linarith))]

theorem forbidCross (a b : ℝ) (z : ℂ) (h : a≠b)
    (comm : (a:ℂ)*z=(b:ℂ)*z) : z=0 := by
  have u : ((a:ℂ)-(b:ℂ))*z = 0 := by rw [sub_mul,comm,sub_self]
  exact (mul_eq_zero.mp u).resolve_left (sub_ne_zero.mpr (by exact_mod_cast h))

theorem contrastBudget (T s eps norm radius : ℝ) (hs : 0<2*s-radius)
    (bound : 2*s*norm ≤ T*eps+radius*norm) :
    2*norm ≤ 2*T*eps/(2*s-radius) := by
  apply (le_div_iff₀ hs).mpr
  nlinarith

open Finset

theorem referenceBand (e a b w : ℝ) (ha : 0 ≤ a) (hb : b ≤ w) (h : w < e) :
    b ≠ a+e := by linarith

theorem edgeBound (u v x y : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    2*(u*x)*(v*y) ≤ u*v*x^2 + u*v*y^2 := by
  nlinarith [mul_nonneg (mul_nonneg hu hv) (sq_nonneg (x-y))]

theorem referenceBound (r x : ℕ → ℝ) (c : ℝ) (h : ∀ i, 0 ≤ r i) (n : ℕ)
    (wave : ∀ i < n, r i + r (i+2) = 2*c*r (i+1)) :
    2*(∑ i ∈ range n, (r (i+1)*x (i+1))*(r (i+2)*x (i+2))) ≤
    2*c*(∑ i ∈ range n, (r (i+1)*x (i+1))^2) + r n * r (n+1) * x (n+1)^2 := by
  induction n with
  | zero =>
    simp only [range_zero, sum_empty, mul_zero, zero_add]
    exact mul_nonneg (mul_nonneg (h _) (h _)) (sq_nonneg _)
  | succ n ih =>
    rw [sum_range_succ, sum_range_succ]
    have hi := ih (fun i hlt => wave i (Nat.lt_succ_of_lt hlt))
    have hpair := edgeBound _ _ (x (n+1)) (x (n+2)) (h (n+1)) (h (n+2))
    have ha := congrArg (fun t => t*r (n+1)*x (n+1)^2) (wave n (Nat.lt_succ_self _))
    linarith only [hi,hpair,ha]

theorem referenceOptimum (r x : ℕ → ℝ) (c : ℝ) (h : ∀ i, 0 ≤ r i) (n : ℕ)
    (right : r (n+1) = 0)
    (wave : ∀ i < n, r i + r (i+2) = 2*c*r (i+1))
    (unit : (∑ i ∈ range n, (r (i+1)*x (i+1))^2) = 1) :
    (∑ i ∈ range n, (r (i+1)*x (i+1))*(r (i+2)*x (i+2))) ≤ c := by
  have hb := referenceBound r x c h n wave
  rw [right, unit] at hb
  linarith

end FrozenSpectrum

#print axioms FrozenSpectrum.eliminateMomentum
#print axioms FrozenSpectrum.shellRatio
#print axioms FrozenSpectrum.resonanceEnergy
#print axioms FrozenSpectrum.shellOffset
#print axioms FrozenSpectrum.sharpSquare
#print axioms FrozenSpectrum.boundOffset
#print axioms FrozenSpectrum.noLongitudinalMatch
#print axioms FrozenSpectrum.secant
#print axioms FrozenSpectrum.convexNumerator
#print axioms FrozenSpectrum.forbidCross
#print axioms FrozenSpectrum.contrastBudget
#print axioms FrozenSpectrum.referenceBand
#print axioms FrozenSpectrum.edgeBound
#print axioms FrozenSpectrum.referenceBound
#print axioms FrozenSpectrum.referenceOptimum
