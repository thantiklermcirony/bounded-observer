import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Continuity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/- Which question will be asked? Selected proofs. No assumption
that an arbitrary continuous score is a laboratory measurement. -/
namespace Question

theorem opposite_values (f : ℝ → ℝ) (hf : Continuous f)
    (he : f (-1) = -f 1) : ∃ t ∈ Set.Icc (-1 : ℝ) 1, f t = 0 := by
  by_cases h : f 1 ≥ 0
  · exact intermediate_value_Icc (by norm_num : (-1:ℝ) ≤ 1) hf.continuousOn
      (show (0:ℝ) ∈ Set.Icc (f (-1)) (f 1) from ⟨by linarith,h⟩)
  · exact intermediate_value_Icc' (by norm_num : (-1:ℝ) ≤ 1) hf.continuousOn
      (show (0:ℝ) ∈ Set.Icc (f 1) (f (-1)) from ⟨by linarith,by linarith⟩)

theorem path_circle (t : ℝ) :
    ((1-t^2)/(1+t^2))^2+(2*t/(1+t^2))^2=1 := by
  have h : 0 < 1+t^2 := by positivity
  field_simp
  ring

theorem collision (f : ℝ → ℝ → ℝ) (hf : Continuous (fun z : ℝ × ℝ => f z.1 z.2)) :
    ∃ x y : ℝ, x^2+y^2=1 ∧ f x y = f (-x) (-y) := by
  let x := fun t : ℝ => (1-t^2)/(1+t^2)
  let y := fun t : ℝ => 2*t/(1+t^2)
  have hx : Continuous x := by
    exact (continuous_const.sub (continuous_id'.pow 2)).div
      (continuous_const.add (continuous_id'.pow 2)) (fun t => by change (1:ℝ)+t^2 ≠ 0; positivity)
  have hy : Continuous y := by
    exact (continuous_const.mul continuous_id').div
      (continuous_const.add (continuous_id'.pow 2)) (fun t => by change (1:ℝ)+t^2 ≠ 0; positivity)
  let d := fun t : ℝ => f (x t) (y t) - f (-x t) (-y t)
  have hd : Continuous d :=
    (hf.comp (hx.prodMk hy)).sub (hf.comp (hx.neg.prodMk hy.neg))
  have he : d (-1) = -d 1 := by norm_num [d,x,y]
  obtain ⟨t,_,ht⟩ := opposite_values d hd he
  exact ⟨x t,y t,path_circle t,sub_eq_zero.mp ht⟩

theorem pair_bound (p d f e : ℝ)
    (h1 : |p+d-f| ≤ e) (h2 : |p-d-f| ≤ e) : |d| ≤ e := by
  obtain ⟨a,b⟩ := abs_le.mp h1
  obtain ⟨c,g⟩ := abs_le.mp h2
  exact abs_le.mpr ⟨by linarith,by linarith⟩

theorem response_identity (x y : ℝ) :
    61750*(-5*x-40*y)^2 - 5525*(-170*x+200*y)^2 +
    7150*(175*x-160*y)^2 = 7800^2*(x^2+y^2) := by ring

theorem two_directions (x y m : ℝ) (h : x^2+y^2=1)
    (hl : |-5*x-40*y| ≤ m) (hr : |175*x-160*y| ≤ m) :
    780^2 ≤ 689*m^2 := by
  have sq (v : ℝ) (a : |v| ≤ m) : v^2 ≤ m^2 := by
    have k := pow_le_pow_left₀ (abs_nonneg v) a 2
    simpa using k
  have iden := response_identity x y
  rw [h] at iden
  linarith [sq _ hl,sq _ hr,sq_nonneg (-170*x+200*y)]

theorem optimal_residual (x y : ℝ) (h : x^2+y^2 ≤ 1) :
    (200*x+170*y)^2 ≤ 68900 := by
  nlinarith [sq_nonneg (-170*x+200*y)]

theorem order_gap (x y a b e : ℝ)
    (hx : |x-a| ≤ e) (hy : |y-b| ≤ e)
    (h : 2*e < y-x) : a < b := by
  linarith [(abs_le.mp hx).1,(abs_le.mp hy).2]

theorem monotone_cannot_reverse (f : ℝ → ℝ) (hf : Monotone f)
    (x y : ℝ) (h : x ≤ y) (bad : f y < f x) : False :=
  (not_lt_of_ge (hf h)) bad

end Question
