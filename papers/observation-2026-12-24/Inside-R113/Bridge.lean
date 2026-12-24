import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Topology.MetricSpace.Lipschitz
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Choose

/- R113. The analytic and interval inputs are explicit in the statements. -/
open Set
open scoped NNReal
namespace BO113

theorem split_rate (f g n : ℝ) :
    n*(g/4)+n*(f-g/4)=n*f := by ring

theorem joint_read (f g : ℝ) : (g/4+(f-g/4),4*(g/4)) = (f,g) := by
  apply Prod.ext
  · change g/4+(f-g/4)=f
    ring
  · change 4*(g/4)=g
    ring

theorem intersection (a b c d : ℝ) (f g p q : ℝ → ℝ)
    (hab : a ≤ b) (hcd : c ≤ d)
    (hf : ContinuousOn f (Icc a b)) (hg : ContinuousOn g (Icc a b))
    (hp : ContinuousOn p (Icc c d))
    (left : ∀ x ∈ Icc a b, f x ≤ p c)
    (right : ∀ x ∈ Icc a b, p d ≤ f x)
    (span : ∀ y ∈ Icc c d, q y ∈ Icc (g b) (g a))
    (bound : ∀ x ∈ Icc a b, ∀ z ∈ Icc a b, ∀ y ∈ Icc c d, ∀ w ∈ Icc c d,
      g x = q y → g z = q w → |x-z| ≤ 1000000 * |y-w|) :
    ∃ x ∈ Icc a b, ∃ y ∈ Icc c d, f x = p y ∧ g x = q y := by
  have existsRoot : ∀ y ∈ Icc c d, ∃ x ∈ Icc a b, g x = q y := by
    intro y hy
    exact intermediate_value_Icc' hab hg (span y hy)
  choose! r h1 h2 using existsRoot
  have lip : LipschitzOnWith (1000000 : ℝ≥0) r (Icc c d) := by
    rw [lipschitzOnWith_iff_dist_le_mul]
    intro y hy w hw
    rw [Real.dist_eq, Real.dist_eq]
    norm_num
    exact bound _ (h1 y hy) _ (h1 w hw) _ hy _ hw (h2 y hy) (h2 w hw)
  have cont : ContinuousOn (fun y => f (r y) - p y) (Icc c d) :=
    (hf.comp lip.continuousOn h1).sub hp
  have le : (0:ℝ) ∈ Icc (f (r c) - p c) (f (r d) - p d) :=
    ⟨sub_nonpos.mpr (left _ (h1 c ⟨le_rfl,hcd⟩)),
      sub_nonneg.mpr (right _ (h1 d ⟨hcd,le_rfl⟩))⟩
  obtain ⟨y,hy,eq⟩ := intermediate_value_Icc hcd cont le
  exact ⟨r y,h1 y hy,y,hy,sub_eq_zero.mp eq,h2 y hy⟩

theorem bracket_bound (x z y w g h p q : ℝ)
    (a : |x-z| / 5000000 ≤ |g-h|) (b : |p-q| ≤ |y-w| / 5)
    (l : g = p) (r : h = q) :
    |x-z| ≤ 1000000 * |y-w| := by
  rw [l,r] at a
  linarith

theorem distinct_third (A B u v : ℝ)
    (gap : 7/10000000000 < B-A)
    (h : |u-A/4| ≤ 1/160000000000) (k : |v-B/4| ≤ 1/160000000000) :
    u < v := by
  linarith [(abs_le.mp h).2,(abs_le.mp k).1]

theorem decay (r : ℕ → ℝ) (q b : ℝ) (hq : 0 ≤ q) (hu : q < 1) (hb : 0 ≤ b)
    (start : r 0 ≤ 50) (step : ∀ k, r (k+1) ≤ q*r k + b) (n : ℕ) :
    r n ≤ 50*q^n + b/(1-q) := by
  have hq' := sub_pos.mpr hu
  induction n with
  | zero =>
    rw [pow_zero, mul_one]
    exact le_add_of_le_of_nonneg start (div_nonneg hb hq'.le)
  | succ n ih =>
    have id : q*(b/(1-q))+b=b/(1-q) := by
      have v := div_mul_cancel₀ b (ne_of_gt hq')
      linarith
    rw [pow_succ]
    linarith [step n, mul_le_mul_of_nonneg_left ih hq]

theorem two_steps (r : ℕ → ℝ) (start : r 0 ≤ 50)
    (step : ∀ k, r (k+1) ≤ 24/100*r k + 17/10000) :
    r 12 < 23/10000 := by
  apply lt_of_le_of_lt (decay r _ _ (by norm_num : (0:ℝ) ≤ 24/100)
    (by norm_num) (by norm_num : (0:ℝ) ≤ 17/10000) start step 12)
  norm_num

theorem three_steps (r : ℕ → ℝ) (start : r 0 ≤ 50)
    (step : ∀ k, r (k+1) ≤ 32/100*r k + 25/10000) :
    r 12 < 38/10000 := by
  apply lt_of_le_of_lt (decay r _ _ (by norm_num : (0:ℝ) ≤ 32/100)
    (by norm_num) (by norm_num : (0:ℝ) ≤ 25/10000) start step 12)
  norm_num


section Reader
variable {X : Type*} [MetricSpace X]

theorem exact_identification (f : X → X) (S : Set X) (q : ℝ) (hq : q < 1)
    (shrink : ∀ x ∈ S, ∀ y ∈ S, dist (f x) (f y) ≤ q*dist x y)
    (x y : X) (hx : x ∈ S) (hy : y ∈ S)
    (px : f x = x) (py : f y = y) : x=y := by
  have eq := shrink x hx y hy
  rw [px,py] at eq
  by_contra h
  exact (not_lt_of_ge eq) (by simpa using mul_lt_mul_of_pos_right hq (dist_pos.mpr h))

theorem decoder_from_records (f g : X → X) (S : Set X) (truth : X)
    (ht : truth ∈ S) (fixed : f truth = truth)
    (shrink : ∀ x ∈ S, ∀ y ∈ S, dist (f x) (f y) ≤ (32/100)*dist x y)
    (err : ∀ x ∈ S, dist (g x) (f x) ≤ 25/10000)
    (path : ℕ → X) (inside : ∀ n, path n ∈ S)
    (start : dist (path 0) truth ≤ 50)
    (update : ∀ n, path (n+1) = g (path n)) :
    dist (path 12) truth < 38/10000 := by
  apply three_steps (fun n => dist (path n) truth) start
  intro k
  have z := shrink (path k) (inside k) truth ht
  rw [fixed] at z
  rw [update]
  exact le_trans (dist_triangle _ (f (path k)) _) (by linarith [err _ (inside k)])

end Reader

theorem interpolation_sum (t : ℝ) :
    t*(t-1)/2 + (1-t*t) + t*(t+1)/2 = 1 := by ring

theorem summed_weights (t : ℝ) (ht : |t| ≤ 1) :
    |t*(t-1)/2|+|1-t*t|+|t*(t+1)/2| ≤ 5/4 := by
  obtain ⟨hl,hu⟩ := abs_le.mp ht
  have k : 0 ≤ 1-t*t := by nlinarith
  rw [abs_of_nonneg k]
  rcases le_total t 0 with l|l
  · rw [abs_of_nonneg (show 0 ≤ t*(t-1)/2 by nlinarith),
        abs_of_nonpos (show t*(t+1)/2 ≤ 0 by nlinarith)]
    nlinarith [sq_nonneg (t+1/2)]
  · rw [abs_of_nonpos (show t*(t-1)/2 ≤ 0 by nlinarith),
        abs_of_nonneg (show 0 ≤ t*(t+1)/2 by nlinarith)]
    nlinarith [sq_nonneg (t-1/2)]

theorem cubic_factor (t : ℝ) : 4/27 - (t*(1-t*t))^2 =
    (t^2-1/3)^2 * (4/3-t^2) := by ring

theorem cubic_error (t : ℝ) (ht : |t| ≤ 1) : |t*(1-t*t)| ≤ 2/5 := by
  obtain ⟨hl,hu⟩ := abs_le.mp ht
  have k : 0 ≤ 4/3-t^2 := by nlinarith
  have h : 0 ≤ 4/27 - (t*(1-t*t))^2 := by
    rw [cubic_factor]
    exact mul_nonneg (sq_nonneg _) k
  rw [abs_le]
  constructor <;> nlinarith [sq_nonneg (t*(1-t*t)+2/5), sq_nonneg (t*(1-t*t)-2/5)]

end BO113

#print axioms BO113.split_rate
#print axioms BO113.joint_read
#print axioms BO113.intersection
#print axioms BO113.bracket_bound
#print axioms BO113.distinct_third
#print axioms BO113.decay
#print axioms BO113.two_steps
#print axioms BO113.three_steps
#print axioms BO113.exact_identification
#print axioms BO113.decoder_from_records
#print axioms BO113.interpolation_sum
#print axioms BO113.summed_weights
#print axioms BO113.cubic_factor
#print axioms BO113.cubic_error
