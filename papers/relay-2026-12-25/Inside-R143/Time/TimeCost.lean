import Mathlib.MeasureTheory.Integral.IntervalIntegral.IntegrationByParts
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FunProp

namespace TimeCost
noncomputable section
open MeasureTheory

/-- The simplex factor for a path with n successive transfers. -/
def path (n : ℕ) (t : ℝ) : ℝ := t ^ n / n.factorial

theorem step (n : ℕ) (x : ℝ) : HasDerivAt (path (n+1)) (path n x) x := by
  unfold path
  convert ((hasDerivAt_id' x).pow (n+1)).div_const (((n+1).factorial : ℕ) : ℝ) using 1
  simp only [Nat.factorial_succ, Nat.cast_mul, Nat.cast_add, Nat.cast_one,
    Nat.add_sub_cancel, mul_one]
  have hp : (n:ℝ)+1 ≠ 0 := by positivity
  field_simp

theorem cont (n : ℕ) : Continuous (path n) := by
  unfold path
  fun_prop

theorem zero (n : ℕ) : path (n+1) 0 = 0 := by
  simp [path]

/-- Iterating a cut inequality costs one time integral per layer. -/
theorem leg (a : ℕ → ℝ → ℝ) (T J : ℝ) (hJ : 0 ≤ J)
    (base : ∀ t ∈ Set.Icc (0:ℝ) T, a 0 t ≤ 1)
    (hi : ∀ n, ∀ t ∈ Set.Icc (0:ℝ) T, IntervalIntegrable (a n) volume 0 t)
    (cut : ∀ n, ∀ t ∈ Set.Icc (0:ℝ) T, a (n+1) t ≤ J * ∫ s in (0:ℝ)..t, a n s)
    (d : ℕ) (t : ℝ) (ht : t ∈ Set.Icc (0:ℝ) T) :
    a d t ≤ J^d * path d t := by
  induction d generalizing t with
  | zero => simpa [path] using base t ht
  | succ n ih =>
    refine (cut n t ht).trans ?_
    have e := intervalIntegral.integral_eq_sub_of_hasDerivAt
      (fun x _ => step n x) ((cont n).intervalIntegrable 0 t)
    rw [zero, sub_zero] at e
    have b := intervalIntegral.integral_mono_on (g := fun s => J^n * path n s) ht.1 (hi n t ht)
      ((continuous_const.mul (cont n) : Continuous (fun s => J^n * path n s)).intervalIntegrable 0 t)
      (fun s hs => ih s ⟨hs.1, hs.2.trans ht.2⟩)
    rw [intervalIntegral.integral_const_mul, e] at b
    rw [pow_succ', mul_assoc]
    exact mul_le_mul_of_nonneg_left b hJ

/-- Each integration moves one transfer from the return leg to the outward leg. -/
theorem twoLegs (T : ℝ) (m n : ℕ) :
    (∫ s in (0:ℝ)..T, path n (T-s) * path m s) = path (m+n+1) T := by
  induction n generalizing m with
  | zero =>
    have e := intervalIntegral.integral_eq_sub_of_hasDerivAt
      (fun x _ => step m x) ((cont m).intervalIntegrable 0 T)
    rw [zero, sub_zero] at e
    simpa [show path 0 = (fun _ => 1) by ext x; simp [path]] using e
  | succ n ih =>
    have r : ∀ x : ℝ, HasDerivAt (fun s => path (n+1) (T-s)) (-path n (T-x)) x := by
      intro x
      simpa only [Function.comp_def, mul_neg, mul_one] using
        (step n (T-x)).comp x ((hasDerivAt_id' x).const_sub T)
    have eq := intervalIntegral.integral_mul_deriv_eq_deriv_mul
      (u' := fun x => -path n (T-x)) (v' := path m)
      (fun x _ => r x) (fun x _ => step m x)
      (((cont n).comp (continuous_const.sub continuous_id')).neg.intervalIntegrable 0 T)
      ((cont m).intervalIntegrable 0 T)
    simp only [sub_self, zero, zero_mul, mul_zero, sub_zero, neg_mul,
      intervalIntegral.integral_neg, zero_sub, neg_neg] at eq
    rw [eq, ih, show m+1+n=m+n.succ by omega]

/-- A derivative given by a controlled time integral bounds the full change. -/
theorem twoWay (d : ℕ) (T J D : ℝ) (hT : 0 ≤ T)
    (p : ℝ → ℝ) (f : ℝ → ℝ → ℝ)
    (hd : ∀ l ∈ Set.Icc (0:ℝ) 1, HasDerivAt p (∫ s in (0:ℝ)..T, f l s) l)
    (hi : ∀ l ∈ Set.Ico (0:ℝ) 1, IntervalIntegrable (f l) volume 0 T)
    (hf : ∀ l ∈ Set.Ico (0:ℝ) 1, ∀ s ∈ Set.Icc 0 T,
      |f l s| ≤ 2 * D * (J^d * path d s) * (J^d * path d (T-s))) :
    |p 1 - p 0| ≤ 2 * D * J^(2*d) * T^(2*d+1) / (2*d+1).factorial := by
  rw [← Real.norm_eq_abs]
  apply norm_image_sub_le_of_norm_deriv_le_segment_01'
    (f' := fun l => ∫ s in (0:ℝ)..T, f l s)
    (fun l hl => (hd l hl).hasDerivWithinAt)
  intro l hl
  refine (intervalIntegral.norm_integral_le_integral_norm hT).trans ?_
  let c := 2 * D * J^(2*d)
  have hg : Continuous (fun s => c * (path d (T-s) * path d s)) :=
    continuous_const.mul (((cont d).comp (continuous_const.sub continuous_id')).mul (cont d))
  refine (intervalIntegral.integral_mono_on hT (hi l hl).norm
    (hg.intervalIntegrable 0 T) ?_).trans_eq ?_
  · intro s hs
    rw [Real.norm_eq_abs]
    refine (hf l hl s hs).trans_eq ?_
    dsimp [c]
    rw [two_mul d, pow_add]
    ring
  · rw [intervalIntegral.integral_const_mul, twoLegs, ← two_mul]
    unfold c path
    ring

end
end TimeCost

#print axioms TimeCost.step
#print axioms TimeCost.cont
#print axioms TimeCost.zero
#print axioms TimeCost.leg
#print axioms TimeCost.twoLegs
#print axioms TimeCost.twoWay
