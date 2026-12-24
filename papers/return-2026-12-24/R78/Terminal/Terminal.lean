import Mathlib.Basic.Real.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace Terminal

-- A single interior sector. Ordered by the input whose target mass is higher.
theorem twoCaps (x y z w : ℝ) :
    (x*z+y*w)^2+(x*w-y*z)^2=(x^2+y^2)*(z^2+w^2) ∧
    (x*z+y*w)^2+(x*y-z*w)^2=(x^2+w^2)*(y^2+z^2) := by
  constructor <;> ring

theorem circle (x y z w : ℝ) :
    (x*z+y*w)^2 + ((x^2+w^2-y^2-z^2)/2)^2 ≤
      ((x^2+y^2+z^2+w^2)/2)^2 := by
  linarith [sq_nonneg (x*y-z*w), (twoCaps x y z w).2]

theorem flatSupport (R d m t s : ℝ) (radius : R^2+d^2≤m^2)
    (norm : s^2=1+t^2) (positive : 0≤s*m) : R+t*d≤s*m := by
  have a : (R+t*d)^2+(d-t*R)^2=(1+t^2)*(R^2+d^2) := by ring
  have b := mul_le_mul_of_nonneg_left radius (show 0≤1+t^2 by positivity)
  rw [←norm,←mul_pow] at b
  rw [←norm] at a
  nlinarith [sq_nonneg (d-t*R)]

-- Twice the proposed cell bound, minus twice its objective.
noncomputable def slack (r t x y z w : ℝ) :=
    (r+t)*(x^2+y^2)+(1/r-t)*(z^2+w^2)
    -2*(x*z+y*w)-t*(x^2+w^2-y^2-z^2)

theorem squares (r t x y z w : ℝ) (nr : r≠0) :
    (r+2*t)*r*slack r t x y z w =
    (r+2*t)*(z-r*x)^2 + r*((r+2*t)*y-w)^2 + 2*t*(1-r*(r+2*t))*w^2 := by
  unfold slack
  have a : 1/r*r=1 := div_mul_cancel₀ 1 nr
  linear_combination (r+2*t)*(z^2+w^2)*a

theorem steepSupport (r t x y z w : ℝ) (hr : 0<r) (ht : 0≤t)
    (step : r*(r+2*t)≤1) : 0 ≤ slack r t x y z w := by
  have hc : 0<r+2*t := by positivity
  apply nonneg_of_mul_nonneg_right _ (mul_pos hc hr)
  rw [squares _ _ _ _ _ _ hr.ne']
  have k := sub_nonneg.mpr step
  positivity

theorem steepOnly (r t x y z w : ℝ) (hr : 0<r) (ht : 0<t)
    (step : r*(r+2*t)<1) (opt : slack r t x y z w=0) :
    z=r*x ∧ w=0 ∧ y=0 := by
  have hc : 0<r+2*t := by positivity
  have eq := squares r t x y z w hr.ne'
  rw [opt,mul_zero] at eq
  have p := mul_nonneg hc.le (sq_nonneg (z-r*x))
  have q := mul_nonneg hr.le (sq_nonneg ((r+2*t)*y-w))
  have hp := mul_pos (show 0<2*t by positivity) (sub_pos.mpr step)
  have hz : 0=2*t*(1-r*(r+2*t))*w^2 := by
    linarith [mul_nonneg hp.le (sq_nonneg w)]
  have zero : w=0 := sq_eq_zero_iff.mp ((mul_eq_zero.mp hz.symm).resolve_left hp.ne')
  have first : (r+2*t)*(z-r*x)^2=0 := by linarith
  have second : r*((r+2*t)*y-w)^2=0 := by linarith
  have pure := sq_eq_zero_iff.mp ((mul_eq_zero.mp second).resolve_left hr.ne')
  rw [zero,sub_zero] at pure
  exact ⟨sub_eq_zero.mp (sq_eq_zero_iff.mp ((mul_eq_zero.mp first).resolve_left hc.ne')),
    zero,(mul_eq_zero.mp pure).resolve_left hc.ne'⟩

theorem ratioStep (p q r mu : ℝ) (pr : 0<q) (rr : 0<r) (up : p<q)
    (f : q*(2*mu-p)=1) (g : r*(2*mu-q)=1) : q<r := by
  have h : 0<2*mu-q := by
    by_contra! hn
    linarith [mul_nonpos_of_nonneg_of_nonpos rr.le hn]
  apply lt_of_mul_lt_mul_right _ h.le
  nlinarith

theorem evenSteep (a r mu t : ℝ) (pr : 0<r) (up : a<r)
    (row : r*(2*mu-a)=1) (middle : mu=t+r) : r*(r+2*t)<1 := by
  rw [middle] at row
  nlinarith

theorem oddSteep (a r mu t s : ℝ) (pr : 0<r) (up : a<r) (ps : 0<s+t)
    (row : r*(2*mu-a)=1) (middle : 2*mu=t+s+r) (unit : s^2=1+t^2) :
    r*(r+2*t)<1 := by
  rw [middle] at row
  have low : r*(s+t)<1 := by nlinarith
  have m : r<s-t := by
    apply lt_of_mul_lt_mul_right _ ps.le
    nlinarith
  nlinarith

theorem earlierSteep (a r t : ℝ) (ha : 0≤a) (ht : 0≤t) (up : a≤r)
    (steep : r*(r+2*t)<1) : a*(a+2*t)<1 := by
  exact lt_of_le_of_lt (mul_le_mul up (by linarith) (by positivity) (by linarith)) steep

-- The node costs telescope after pairing the inward and outward prices.
theorem chainBound (b h : ℕ → ℝ) (N : ℕ)
    (step : ∀ i<N, b i ≤ h (i+1)-h i) :
    (∑ i ∈ Finset.range N, b i) ≤ h N-h 0 := by
  induction N with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    linarith [ih (fun i hi => step i (by omega)),step n (by omega)]

theorem oddMixture (l r a b : ℝ) (mass : l^2+r^2=1) (share : a^2+b^2=1) :
    l*a+r*b≤1 := by
  have eq : (l*a+r*b)^2+(l*b-r*a)^2=(l^2+r^2)*(a^2+b^2) := by ring
  rw [mass,share] at eq
  nlinarith [sq_nonneg (l*b-r*a)]

theorem oddShort (a b r : ℝ) (ha : 0<a) (hb : 0<b) (hr : 0<r)
    (lt : a<1) (unit : a^2+b^2=1) (rec : r*(a+b*r)=b) : r<b := by
  have eq : (b-r)*(a+b^2+b*r)=a*b*(1-a) := by
    linear_combination b*unit-rec
  have pos : 0<a*b*(1-a) := mul_pos (mul_pos ha hb) (by linarith)
  have z : 0<a+b^2+b*r := by positivity
  nlinarith [show 0<(b-r)*(a+b^2+b*r) by linarith]

theorem oddEarlier (a b r h q : ℝ) (ha : a<1) (hb : 0<b) (lt : b<1)
    (rs : r<1) (hq : 0<q) (qh : q≤h)
    (start : q*(a+b*r)=b) : b/2<h := by
  have s : a+b*r<2 := by nlinarith
  nlinarith

theorem oddLong (a b r h : ℝ) (ha : 1/2<a) (lt : a<1) (hb : 0<b)
    (hr : 0<r) (hh : b/2<h) (rec : r*(a+b*(r-h))=b) :
    0 < r^2*h+(1-a)*(r-b) := by
  have bound : 0<h-(1-a)*b := by nlinarith
  have hpos : 0<h := by linarith
  have apro : 0<1-a := by linarith
  have eq : r^2*h+(1-a)*(r-b)=r^2*(h-(1-a)*b)+(1-a)^2*r+(1-a)*b*r*h := by
    linear_combination (1-a)*rec
  rw [eq]
  positivity

-- Sharp three-level upper bounds. k represents sqrt(2).
theorem threeIdentity (x y z k : ℝ) (mass : x^2+y^2+z^2=1) (rt : k^2=2) :
    (x-z)^2+(x+z-k*y)^2=2-2*k*y*(x+z) := by
  linear_combination 2*mass+y^2*rt

theorem threeNear (x y z k e r : ℝ) (mass : x^2+y^2+z^2=1) (rt : k^2=2)
    (kp : 0<k) (bound : r≤y*(x+z)) (score : k*(1/2-e)≤r) :
    (x-z)^2+(x+z-k*y)^2≤4*e := by
  rw [threeIdentity _ _ _ _ mass rt]
  have s := mul_le_mul_of_nonneg_left (le_trans score bound) kp.le
  have subeq : k*(k*(1/2-e))=1-2*e := by rw [←mul_assoc,←sq,rt];ring
  linarith

theorem threeNorms (x y z k : ℝ) (mass : x^2+y^2+z^2=1) (rt : k^2=2)
    (zero : (x-z)^2+(x+z-k*y)^2≤0) :
    x^2=1/4 ∧ y^2=1/2 ∧ z^2=1/4 := by
  have l : x-z=0 := sq_eq_zero_iff.mp (by nlinarith [sq_nonneg (x+z-k*y),sq_nonneg (x-z)])
  have h : x+z-k*y=0 := sq_eq_zero_iff.mp (by nlinarith [sq_nonneg (x+z-k*y),sq_nonneg (x-z)])
  rw [sub_eq_zero.mp l] at mass h ⊢
  have eq := congrArg (fun u : ℝ => u^2) (sub_eq_zero.mp h)
  rw [mul_pow,rt] at eq
  constructor <;> [skip;constructor] <;> linarith

theorem equalScores (a b : ℝ) (sa : 1/2≤a) (sb : 1/2≤b)
    (cap : a^2+b^2≤1/2) : a=1/2 ∧ b=1/2 := by
  constructor <;> nlinarith

theorem ratioCap (a b m : ℝ) (ma : m≤a) (mb : m≤b) (mp : 0<m)
    (cap : a^2+b^2≤1/2) : m^2+b^2≤1/2 ∧ m^2+a^2≤1/2 := by
  constructor <;> nlinarith

theorem balancedUpper (r v t k c mu : ℝ) (ht : 0≤t) (kpos : 0<k+t)
    (floor : k*c≤r) (keep : c≤v) (support : r+t*v≤mu) : c≤mu/(k+t) := by
  apply (le_div_iff₀ kpos).mpr
  nlinarith

-- Symmetric primal upper bound using an independently certified positive matrix.
theorem dualBound (R W v a b c q mu : ℝ) (pa : 0≤a) (pb : 0≤b) (pc : 0≤c)
    (pq : 0≤q) (cost : 1≤(a+b)*Real.sqrt 2+c)
    (r : Real.sqrt 2*q≤R) (w : Real.sqrt 2*q≤W) (k : q≤v)
    (penalty : a*R+b*W+c*v<mu) : q<mu := by
  have hr := mul_le_mul_of_nonneg_left r pa
  have hw := mul_le_mul_of_nonneg_left w pb
  have hv := mul_le_mul_of_nonneg_left k pc
  have hq := mul_le_mul_of_nonneg_right cost pq
  linarith

theorem sideBound (p g r : ℕ → ℝ) (m : ℕ) (mu t : ℝ)
    (zero : r 0=0)
    (step : ∀ i<m, 2*g i ≤ (r (i+1)+t)*p (i+1)+(2*mu-r i-t)*p i) :
    t*p 0+2*(∑ i ∈ Finset.range m, g i) ≤
    2*mu*(∑ i ∈ Finset.range m, p i)+(r m+t)*p m := by
  have h := chainBound (fun i => 2*g i-2*mu*p i)
    (fun i => (r i+t)*p i) m (by
      intro i hi
      linarith [step i hi])
  rw [Finset.sum_sub_distrib, ←Finset.mul_sum, ←Finset.mul_sum, zero] at h
  linarith

theorem evenJoin (left right l r p rho t mu : ℝ)
    (ls : left≤2*mu*l+(rho+t)*p) (rs : right≤2*mu*r+(rho+t)*p)
    (center : mu=t+rho) (mass : l+r+p=1) : left+right≤2*mu := by
  rw [center] at ls rs ⊢
  linarith [congrArg (fun z : ℝ => 2*(t+rho)*z) mass]

theorem oddJoin (left right mid l r p q rho t s mu : ℝ)
    (ls : left≤2*mu*l+(rho+t)*p) (rs : right≤2*mu*r+(rho+t)*q)
    (flat : mid≤s*(p+q)) (center : 2*mu=t+s+rho)
    (mass : l+r+p+q=1) : left+right+mid≤2*mu := by
  rw [center] at ls rs ⊢
  linarith [congrArg (fun z : ℝ => (t+s+rho)*z) mass]

theorem threeKeep (v m r : ℝ) (keep : 1/2≤v)
    (lower : 2*m^2≤r^2) (curve : r^2≤2*v*(1-v)) :
    0≤2*v-1 ∧ (2*v-1)^2≤1-4*m^2 := by
  constructor <;> linarith

-- Displacement of the probability profile under reversal and a one-step shift.
theorem momentBudget (e f v N d : ℝ) (hv : 0≤v)
    (moment : (1+v)*e+(1-v)*f=1-v)
    (read : e+f≤N*d) (write : e-f≤N*d) :
    1-v≤(1+v)*N*d := by
  linarith [mul_le_mul_of_nonneg_left write hv]

theorem overlapGap (q v N d : ℝ) (hq : 1/2≤q) (hv : q≤v)
    (hN : 0<N) (hd : 0≤d)
    (budget : 1-v≤(1+v)*N*d)
    (cap : 2*q^2+(1-v^2)*d^2≤1-v^2) (joint : 2*q^2+v^2≤1) :
    1/98 ≤ N^2*(1-3*q^2) := by
  have vhigh : v≤3/4 := by nlinarith
  have k : 1/2≤1-v^2 := by nlinarith
  have prod : 1/7≤N*d := by
    linarith [mul_le_mul_of_nonneg_right vhigh (show 0≤N*d by positivity)]
  have base : 1/2*d^2≤1-3*q^2 := by
    nlinarith [mul_le_mul_of_nonneg_right k (sq_nonneg d)]
  have low : (1/7 : ℝ)^2 ≤ (N*d)^2 := by nlinarith
  rw [mul_pow] at low
  linarith [mul_le_mul_of_nonneg_left base (sq_nonneg N)]

-- Two positive continued-fraction recurrences compared at mu and s.
theorem ratioDrift (a b c d mu s g E : ℝ)
    (ha : 0<a) (hb : 0<b) (bound : a*b≤g^2)
    (left : a*(2*mu-c)=1) (right : b*(2*s-d)=1)
    (step : c-d≤E) (order : mu≤s) (ep : 0≤E)
    (limit : g^2*(E+2*(s-mu))=E) : a-b≤E := by
  have eq : a-b=a*b*(c-d+2*(s-mu)) := by
    linear_combination b*left-a*right
  rw [eq]
  exact le_trans (mul_le_mul_of_nonneg_left
    (add_le_add_left step (2*(s-mu))) (mul_pos ha hb).le)
    (le_trans (mul_le_mul_of_nonneg_right bound (by linarith)) limit.le)

#print axioms twoCaps
#print axioms circle
#print axioms flatSupport
#print axioms squares
#print axioms steepSupport
#print axioms steepOnly
#print axioms ratioStep
#print axioms evenSteep
#print axioms oddSteep
#print axioms earlierSteep
#print axioms chainBound
#print axioms oddMixture
#print axioms oddShort
#print axioms oddEarlier
#print axioms oddLong
#print axioms threeIdentity
#print axioms threeNear
#print axioms threeNorms
#print axioms equalScores
#print axioms ratioCap
#print axioms balancedUpper
#print axioms dualBound
#print axioms sideBound
#print axioms evenJoin
#print axioms oddJoin
#print axioms threeKeep
#print axioms momentBudget
#print axioms overlapGap
#print axioms ratioDrift
end Terminal
