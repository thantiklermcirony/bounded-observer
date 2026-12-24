import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/- R122. Consequences of the relay rate bounds, monotonicity of the
marginal integrand, global maximum from the derivative relation,
and tolerance after a normalized average of writing rates.
The action, quadratures and physical assumptions are in the notes. -/
namespace Relay
open Real Set

theorem carrier_width (g k a b : ℝ) (hg : 0 < g) (hk : 0 < k)
    (ha : 2*g*a = π) (hb : 2*k*g*b = π) : b = a/k := by
  apply (eq_div_iff hk.ne').mpr
  apply mul_left_cancel₀ (show 2*g ≠ 0 by positivity)
  nlinarith only [ha,hb]

theorem earliest_reply (a b d A B f r i j t : ℝ)
    (hA : a ≤ A) (hB : a ≤ B) (hf : b ≤ f) (hr : b ≤ r)
    (hi : A ≤ i) (hj : i+f+2*(d+B) ≤ j) (ht : j+r+A ≤ t) :
    2*d+4*a+2*b ≤ t := by linarith

theorem equality_schedule (a b d : ℝ) :
    let j := a+b+2*(d+a)
    let store := d+2*a+b
    j-(d+a) = store ∧ j+b+a = 2*store := by
  dsimp
  constructor <;> ring

theorem full_reach (a d L r : ℝ) :
    2*d+4*a+2*(6*a/r)<L ↔ d < (L-4*a-12*a/r)/2 := by
  have w : 12*a/r=2*(6*a/r) := by ring
  rw [w]
  constructor <;> intro h <;> linarith

theorem storage_only (d a b L : ℝ) (lo : d+2*a+b < L) (hi : L ≤ 2*d) :
    d+2*a+b < L ∧ ∀ out back : ℝ, d ≤ out → d ≤ back → L ≤ out+back := by
  refine ⟨lo, ?_⟩
  intro out back h1 h2
  linarith

theorem smooth_slack (d a b A B ε L : ℝ)
    (ha : A ≤ (1+ε)*a) (hb : B ≤ (1+ε)*b)
    (room : 2*d+4*a+2*b+ε*(4*a+2*b)<L) :
    2*d+4*A+2*B<L := by linarith

/- A=1+m*s^3 and B=s^4.  The normalized expression avoids a derivative
of a fractional power at zero. -/
theorem marginal_form (A B r : ℝ) (a : 0 < A) (b : 0 < B) (c : 0 < r) :
    r^2*B/(2*(√(A+r*B))^3) = (B/2)*(r/(A+r*B))^2*√(A+r*B) := by
  have p : 0 < A+r*B := by positivity
  have q : 0 < √(A+r*B) := by positivity
  have e := Real.sq_sqrt p.le
  field_simp
  nlinarith only [congrArg (fun x : ℝ => x^2) e]

theorem marginal_increases (A B r t : ℝ) (a : 0 < A) (b : 0 < B)
    (c : 0 < r) (h : r < t) :
    r^2*B/(2*(√(A+r*B))^3) < t^2*B/(2*(√(A+t*B))^3) := by
  have pt := lt_trans c h
  rw [marginal_form A B r a b c, marginal_form A B t a b pt]
  have m : r/(A+r*B) < t/(A+t*B) := by
    apply (div_lt_div_iff₀ (by positivity) (by positivity)).mpr
    nlinarith [mul_lt_mul_of_pos_right h a]
  have n : √(A+r*B) < √(A+t*B) :=
    Real.sqrt_lt_sqrt (by positivity) (by nlinarith)
  have j : (r/(A+r*B))^2 < (t/(A+t*B))^2 := by
    have s : 0 < r/(A+r*B) := by positivity
    nlinarith
  exact mul_lt_mul_of_pos_of_nonneg' (mul_lt_mul_of_pos_left j (by positivity : 0<B/2)) n.le
    (by positivity) (by positivity)

noncomputable def radiative (m r s : ℝ) :=
  r^2*s^4 / (2*(√(1+m*s^3+r*s^4))^3)

noncomputable def marginal (m r : ℝ) := ∫ s in (0:ℝ)..1, radiative m r s

theorem marginal_strict (m : ℝ) (hm : 0 ≤ m) :
    StrictMonoOn (marginal m) (Ioi 0) := by
  have cc : ∀ r ∈ Ioi (0:ℝ), ContinuousOn (radiative m r) (Icc 0 1) := by
    intro r hr
    change 0 < r at hr
    have top : Continuous (fun s : ℝ => r^2*s^4) := by fun_prop
    have bot : Continuous (fun s : ℝ => 2*(√(1+m*s^3+r*s^4))^3) := by fun_prop
    exact top.continuousOn.div bot.continuousOn fun s hs => by
      have hs0 : 0 ≤ s := hs.1
      change 2*(√(1+m*s^3+r*s^4))^3 ≠ 0
      positivity
  intro r hr t ht h
  have inc : ∀ s ∈ Ioc (0:ℝ) 1, radiative m r s < radiative m t s := by
    intro s hs
    have w : 0 < s := hs.1
    exact marginal_increases (1+m*s^3) (s^4) r t (by positivity) (by positivity) hr h
  exact intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt
    (show (0:ℝ)<1 by norm_num) (cc r hr) (cc t ht) (fun s hs => (inc s hs).le)
    ⟨1,⟨zero_le_one,le_rfl⟩,inc 1 ⟨zero_lt_one,le_rfl⟩⟩

theorem best_density (D P : ℝ → ℝ) (a q : ℝ) (hq : 0 < q)
    (cont : ContinuousOn D (Ioi 0))
    (incr : StrictMonoOn P (Ioi 0)) (balance : P q = 12*a)
    (slope : ∀ x : ℝ, 0<x → 2*x^2*deriv D x = 12*a-P x) :
    ∀ x : ℝ, 0 < x → x ≠ q → D x < D q := by
  intro x hx h
  rcases lt_or_gt_of_ne h with k|k
  · have inc : StrictMonoOn D (Icc x q) := by
      apply strictMonoOn_of_deriv_pos (convex_Icc x q)
        (cont.mono (fun y hy => lt_of_lt_of_le hx hy.1))
      rw [interior_Icc]
      intro y hy
      have p : 0 < y := hx.trans hy.1
      have b := incr (show y ∈ Ioi (0:ℝ) from p) hq hy.2
      have w : 0 < 2*y^2*deriv D y := by rw [slope y p, ← balance]; exact sub_pos.mpr b
      exact pos_of_mul_pos_right w (by positivity)
    exact inc ⟨le_rfl,k.le⟩ ⟨k.le,le_rfl⟩ k
  · have dec : StrictAntiOn D (Icc q x) := by
      apply strictAntiOn_of_deriv_neg (convex_Icc q x)
        (cont.mono (fun y hy => lt_of_lt_of_le hq hy.1))
      rw [interior_Icc]
      intro y hy
      have p : 0 < y := hq.trans hy.1
      have b := incr hq (show y ∈ Ioi (0:ℝ) from p) hy.1
      have w : 2*y^2*deriv D y < 0 := by rw [slope y p, ← balance]; exact sub_neg.mpr b
      by_contra bad
      exact (not_lt.mpr (mul_nonneg (by positivity) (le_of_not_gt bad))) w
    exact dec ⟨le_rfl,k.le⟩ ⟨k.le,le_rfl⟩ k

theorem bracketed_optimum (D : ℝ → ℝ) (m a lo hi : ℝ)
    (hm : 0 ≤ m) (hl : 0 < lo) (order : lo < hi)
    (left : marginal m lo < 12*a) (right : 12*a < marginal m hi)
    (cont : ContinuousOn D (Ioi 0)) (mp : ContinuousOn (marginal m) (Icc lo hi))
    (slope : ∀ x : ℝ, 0<x → 2*x^2*deriv D x = 12*a-marginal m x) :
    ∃ q ∈ Ioo lo hi, marginal m q = 12*a ∧ ∀ x : ℝ, 0 < x → x ≠ q → D x < D q := by
  obtain ⟨q,hq,b⟩ := intermediate_value_Icc order.le mp
    (show 12*a ∈ Icc (marginal m lo) (marginal m hi) from ⟨left.le,right.le⟩)
  have lq : lo < q := lt_of_le_of_ne hq.1 (by
    intro h
    rw [h,b] at left
    exact lt_irrefl _ left)
  have qh : q < hi := lt_of_le_of_ne hq.2 (by
    intro h
    rw [← h,b] at right
    exact lt_irrefl _ right)
  exact ⟨q,⟨lq,qh⟩,b,best_density D _ a q (hl.trans lq) cont (marginal_strict m hm) b slope⟩

theorem angular_factor (e p : ℝ) (he : |e| ≤ 3/100) (hp : |p| ≤ 1/100) :
    1999/2000 ≤ cos e * cos p ∧ cos e * cos p ≤ 1 := by
  have he' := abs_le.mp he
  have hp' := abs_le.mp hp
  have l : 19991/20000 ≤ cos e := by
    nlinarith [Real.one_sub_sq_div_two_le_cos (x := e)]
  have k : 19999/20000 ≤ cos p := by
    nlinarith [Real.one_sub_sq_div_two_le_cos (x := p)]
  have u := cos_le_one e
  have v := cos_le_one p
  constructor
  · nlinarith [mul_le_mul l k (by norm_num) (by linarith)]
  · nlinarith [mul_le_mul u v (by linarith) (by norm_num)]

theorem convex_rate {ι : Type} (I : Finset ι) (w e p : ι → ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i) (h : ∑ i ∈ I, w i = 1)
    (he : ∀ i ∈ I, |e i| ≤ 3/100) (hp : ∀ i ∈ I, |p i| ≤ 1/100) :
    1999/2000 ≤ ∑ i ∈ I, w i * (cos (e i)*cos (p i)) ∧
    ∑ i ∈ I, w i * (cos (e i)*cos (p i)) ≤ 1 := by
  constructor
  · calc
      _ = ∑ i ∈ I, w i * (1999/2000) := by rw [← Finset.sum_mul, h, one_mul]
      _ ≤ _ := Finset.sum_le_sum fun i hi =>
        mul_le_mul_of_nonneg_left (angular_factor _ _ (he i hi) (hp i hi)).1 (hw i hi)
  · calc
      _ ≤ ∑ i ∈ I, w i * 1 := Finset.sum_le_sum fun i hi =>
        mul_le_mul_of_nonneg_left (angular_factor _ _ (he i hi) (hp i hi)).2 (hw i hi)
      _ = 1 := by simpa using h

theorem integrated_rate (x y : ℝ) (h : x ≤ y) (w e p : ℝ → ℝ)
    (hw : IntervalIntegrable w MeasureTheory.volume x y)
    (hc : IntervalIntegrable (fun t => w t * (cos (e t)*cos (p t))) MeasureTheory.volume x y)
    (mass : (∫ t in x..y, w t) = 1) (nn : ∀ t ∈ Icc x y, 0 ≤ w t)
    (he : ∀ t ∈ Icc x y, |e t| ≤ 3/100) (hp : ∀ t ∈ Icc x y, |p t| ≤ 1/100) :
    1999/2000 ≤ (∫ t in x..y, w t * (cos (e t)*cos (p t))) ∧
    (∫ t in x..y, w t * (cos (e t)*cos (p t))) ≤ 1 := by
  constructor
  · calc
      _ = ∫ t in x..y, w t * (1999/2000) := by
        rw [intervalIntegral.integral_mul_const, mass, one_mul]
      _ ≤ _ := intervalIntegral.integral_mono_on h (hw.mul_const _) hc fun i hi =>
        mul_le_mul_of_nonneg_left (angular_factor _ _ (he i hi) (hp i hi)).1 (nn i hi)
  · calc
      _ ≤ ∫ t in x..y, w t := intervalIntegral.integral_mono_on h hc hw fun i hi =>
        mul_le_of_le_one_right (nn i hi) (angular_factor _ _ (he i hi) (hp i hi)).2
      _ = 1 := mass

theorem tolerance (initial area rate : ℝ)
    (i : |initial| ≤ 1/100) (a : |area-1| ≤ 1/100)
    (l : 1999/2000 ≤ rate) (u : rate ≤ 1) :
    |initial + π/2*area*rate - π/2| < 3/100 := by
  have hi := abs_le.mp i
  have ha := abs_le.mp a
  have m : 1979/2000 ≤ area*rate := by
    nlinarith [mul_le_mul (show 99/100 ≤ area by linarith) l (by norm_num) (by linarith)]
  have n : area*rate ≤ 101/100 := by
    nlinarith [mul_le_mul_of_nonneg_left u (show 0 ≤ area by linarith)]
  have low := mul_le_mul_of_nonneg_left m Real.pi_pos.le
  have high := mul_le_mul_of_nonneg_left n Real.pi_pos.le
  apply abs_lt.mpr
  constructor <;> linarith [Real.pi_lt_d2]

theorem any_writes (e : ℕ → ℝ) (init : |e 0| ≤ 1/100)
    (step : ∀ n : ℕ, |e n| ≤ 3/100 → ∃ initial area rate : ℝ,
      |initial| ≤ 1/100 ∧ |area-1| ≤ 1/100 ∧
      1999/2000 ≤ rate ∧ rate ≤ 1 ∧
      e (n+1) = initial + π/2*area*rate - π/2) :
    ∀ n : ℕ, |e n| < 3/100 := by
  intro n
  induction n with
  | zero => linarith
  | succ n ih =>
    obtain ⟨i,a,r,h1,h2,h3,h4,h5⟩ := step n ih.le
    rw [h5]
    exact tolerance i a r h1 h2 h3 h4

#print axioms carrier_width
#print axioms earliest_reply
#print axioms equality_schedule
#print axioms full_reach
#print axioms storage_only
#print axioms smooth_slack
#print axioms marginal_form
#print axioms marginal_increases
#print axioms marginal_strict
#print axioms best_density
#print axioms bracketed_optimum
#print axioms angular_factor
#print axioms convex_rate
#print axioms integrated_rate
#print axioms tolerance
#print axioms any_writes
end Relay
