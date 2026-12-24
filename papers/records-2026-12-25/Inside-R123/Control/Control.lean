import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.Convex.Deriv
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

/- R123. The normalized pointwise clamped envelope and algebraic steps.
   The gravitational reduction, spin operations and asymptotic
   optimization are written arguments in the companion papers. -/
namespace Control
open Set
noncomputable section

def cap (x : ℝ) : ℝ :=
  if x ≤ 1/4 then x^2/2 else if x ≤ 3/4 then 1/16-(x-1/2)^2/2 else (1-x)^2/2

theorem parabola (M x : ℝ) :
    HasDerivAt (fun y => M*y^2/2) (M*x) x := by
  convert (((hasDerivAt_id' x).pow 2).const_mul M).div_const 2 using 1
  ring

theorem semi (f p q : ℝ → ℝ) (M : ℝ)
    (df : ∀ x, HasDerivAt f (p x) x)
    (dp : ∀ x, HasDerivAt p (q x) x)
    (b : ∀ x ∈ Icc (0:ℝ) 1, |q x| ≤ M) :
    ConvexOn ℝ (Icc (0:ℝ) 1) (fun x => M*x^2/2+f x) := by
  apply convexOn_of_hasDerivWithinAt2_nonneg (convex_Icc _ _)
      (f' := fun x => M*x+p x) (f'' := fun x => M+q x)
  · exact fun x _ => ((parabola M x).add (df x)).continuousAt.continuousWithinAt
  · exact fun x _ => ((parabola M x).add (df x)).hasDerivWithinAt
  · intro x _
    have hh : HasDerivAt (fun y => M*y) M x := by
      simpa using (hasDerivAt_id' x).const_mul M
    exact (hh.add (dp x)).hasDerivWithinAt
  · intro x hx
    linarith [(abs_le.mp (b x (interior_subset hx))).1]

theorem clamped_upper (f p q : ℝ → ℝ) (M : ℝ)
    (df : ∀ x, HasDerivAt f (p x) x)
    (dp : ∀ x, HasDerivAt p (q x) x)
    (b : ∀ x ∈ Icc (0:ℝ) 1, |q x| ≤ M)
    (a : f 0 = 0) (c : f 1 = 0) (d : p 0 = 0) (e : p 1 = 0)
    (x : ℝ) (hx : x ∈ Icc (0:ℝ) 1) :
    f x ≤ M * cap x := by
  have low := semi f p q M df dp b
  have high := semi (fun t => -f t) (fun t => -p t) (fun t => -q t) M
    (fun t => (df t).neg) (fun t => (dp t).neg) (by simpa using b)
  have ds (t : ℝ) :
      HasDerivAt (fun y => M*y^2/2 + -f y) (M*t + -p t) t :=
    (parabola M t).add (df t).neg
  have left (t : ℝ) (ht : t ∈ Icc (0:ℝ) 1) : f t ≤ M*t^2/2 := by
    rcases ht.1.eq_or_lt with z|z
    · rw [← z,a]; simp
    have v := high.le_slope_of_hasDerivAt (by simp) ht z (ds 0)
    rw [slope_def_field,le_div_iff₀ (by linarith : 0 < t-0),a,d] at v
    linarith
  have right (t : ℝ) (ht : t ∈ Icc (0:ℝ) 1) : f t ≤ M*(1-t)^2/2 := by
    rcases ht.2.eq_or_lt with z|z
    · rw [z,c]; simp
    have v := high.slope_le_of_hasDerivAt ht (by simp) z (ds 1)
    rw [slope_def_field,div_le_iff₀ (by linarith : 0 < 1-t),c,e] at v
    linarith
  unfold cap
  split
  · linarith [left x hx]
  · rename_i h
    split
    · rename_i k
      have u : 0 ≤ 3/2-2*x := by linarith
      have v : 0 ≤ 2*x-1/2 := by linarith
      have hq : (1:ℝ)/4 ∈ Icc (0:ℝ) 1 := by constructor <;> norm_num
      have hr : (3:ℝ)/4 ∈ Icc (0:ℝ) 1 := by constructor <;> norm_num
      have hm := low.2 hq hr u v (by ring)
      simp only [smul_eq_mul] at hm
      rw [show (3/2-2*x)*(1/4)+(2*x-1/2)*(3/4)=x by ring] at hm
      linarith only [hm, mul_le_mul_of_nonneg_left (left _ hq) u,
        mul_le_mul_of_nonneg_left (right _ hr) v]
    · linarith [right x hx]

theorem clamped (f p q : ℝ → ℝ) (M : ℝ)
    (df : ∀ x, HasDerivAt f (p x) x)
    (dp : ∀ x, HasDerivAt p (q x) x)
    (b : ∀ x ∈ Icc (0:ℝ) 1, |q x| ≤ M)
    (a : f 0 = 0) (c : f 1 = 0) (d : p 0 = 0) (e : p 1 = 0)
    (x : ℝ) (hx : x ∈ Icc (0:ℝ) 1) :
    |f x| ≤ M * cap x := by
  have lo := clamped_upper (fun t => -f t) (fun t => -p t) (fun t => -q t) M
    (fun t => (df t).neg) (fun t => (dp t).neg) (by simpa using b)
    (by simp [a]) (by simp [c]) (by simp [d]) (by simp [e]) x hx
  exact abs_le.mpr ⟨by linarith, clamped_upper f p q M df dp b a c d e x hx⟩

open MeasureTheory
theorem part_bound (f g G : ℝ → ℝ) (M a b : ℝ) (ab : a ≤ b)
    (cf : Continuous f) (cg : Continuous g)
    (dg : ∀ x, HasDerivAt G (g x ^ 2) x)
    (le : ∀ x ∈ Icc a b, |f x| ≤ M * g x) :
    (∫ x in a..b, f x ^ 2) ≤ M^2*(G b-G a) := by
  have hg := (cg.pow 2).intervalIntegrable a b (μ:=volume)
  rw [← intervalIntegral.integral_eq_sub_of_hasDerivAt (f:=G)
      (fun x _ => dg x) hg, ← intervalIntegral.integral_const_mul]
  apply intervalIntegral.integral_mono_on ab ((cf.pow 2).intervalIntegrable a b)
    ((continuous_const.mul (cg.pow 2)).intervalIntegrable a b)
  intro x hx
  have w := pow_le_pow_left₀ (abs_nonneg _) (le x hx) 2
  rwa [sq_abs,mul_pow] at w

theorem sharp_L2 (f p q : ℝ → ℝ) (M : ℝ)
    (df : ∀ x, HasDerivAt f (p x) x)
    (dp : ∀ x, HasDerivAt p (q x) x)
    (b : ∀ x ∈ Icc (0:ℝ) 1, |q x| ≤ M)
    (a : f 0 = 0) (c : f 1 = 0) (d : p 0 = 0) (e : p 1 = 0) :
    (∫ x in (0:ℝ)..1, f x ^ 2) ≤ M^2*23/15360 := by
  have hc : Continuous f := continuous_iff_continuousAt.mpr (fun x => (df x).continuousAt)
  have hi (s t : ℝ) : IntervalIntegrable (fun x => f x^2) volume s t := (hc.pow 2).intervalIntegrable s t (μ:=volume)
  have v := clamped f p q M df dp b a c d e
  have l := part_bound f (fun x => x^2/2) (fun x => x^5/20) M 0 (1/4)
      (by norm_num) hc (by fun_prop) (by
        intro x
        convert ((hasDerivAt_id' x).pow 5).div_const 20 using 1
        ring) (by
        intro x hx
        simpa only [cap,ite_eq_left hx.2] using v x ⟨hx.1, by linarith [hx.2]⟩)
  have r := part_bound f (fun x => (1-x)^2/2) (fun x => -(1-x)^5/20) M (3/4) 1
      (by norm_num) hc (by fun_prop) (by
        intro x
        convert ((((hasDerivAt_id' x).const_sub 1).pow 5).neg.div_const 20) using 1
        ring) (by
        intro x hx
        have eq : cap x = (1-x)^2/2 := by
          unfold cap
          split
          · linarith [hx.1]
          split
          · rw [show x=3/4 by linarith [hx.1]]; norm_num
          · rfl
        rw [← eq]
        exact v x ⟨by linarith [hx.1],hx.2⟩)
  have mid := part_bound f (fun x => 1/16-(x-1/2)^2/2)
      (fun x => (x-1/2)^5/20-(x-1/2)^3/48+(x-1/2)/256) M (1/4) (3/4)
      (by norm_num) hc (by fun_prop) (by
        intro x
        have z := (hasDerivAt_id' x).sub_const (1/2)
        convert (((z.pow 5).div_const 20).sub ((z.pow 3).div_const 48)).add
          (z.div_const 256) using 1
        ring) (by
        intro x hx
        have eq : cap x = 1/16-(x-1/2)^2/2 := by
          unfold cap
          split
          · rw [show x=1/4 by linarith [hx.1]]; norm_num
          · rw [ite_eq_left hx.2]
        rw [← eq]
        exact v x ⟨by linarith [hx.1],by linarith [hx.2]⟩)
  rw [← intervalIntegral.integral_add_adjacent_intervals (hi 0 (3/4)) (hi _ 1),
      ← intervalIntegral.integral_add_adjacent_intervals (hi 0 (1/4)) (hi _ (3/4))]
  linarith only [l,r,mid]

theorem pressure_margin (v a b : ℝ) (hw : |v| ≤ 7/1000) (ha : |a| ≤ 43/1000)
    (hb : |b| ≤ 42/100) :
    0 < (1+v)/2-a ∧ (1+v)/2-a < 1+v ∧
    0 < 3*(1+v)/4-2*a+b ∧ 3*(1+v)/4-2*a+b < 3*(1+v)/2-a := by
  rcases abs_le.mp hw with ⟨_,_⟩
  rcases abs_le.mp ha with ⟨_,_⟩
  rcases abs_le.mp hb with ⟨_,_⟩
  exact ⟨by linarith,by linarith,by linarith,by linarith⟩

theorem mixed_pressure (q c f p d : ℝ) (lo : 1 ≤ q) (hi : q ≤ 2)
    (a : 0 ≤ c) (b : c ≤ 1)
    (h : |q*c*f + (1-2*q)*p + d| ≤ q*c)
    (j : |q*(1-c)*f + (2*q-2)*p - d| ≤ q*(1-c)) :
    |d| ≤ 1 + |f| + 3*|p| := by
  have aux (u v w : ℝ) (z : |u*f+v*p+w| ≤ u) (r : 0 ≤ u) (s : u ≤ 1)
      (l : |v| ≤ 3) : |w| ≤ 1 + |f| + 3*|p| := by
    have t := abs_sub (u*f+v*p+w) (u*f+v*p)
    rw [add_sub_cancel_left] at t
    have y := abs_add_le (u*f) (v*p)
    rw [abs_mul, abs_of_nonneg r, abs_mul] at y
    linarith [mul_le_mul_of_nonneg_right s (abs_nonneg f),
      mul_le_mul_of_nonneg_right l (abs_nonneg p)]
  by_cases e : q*c ≤ 1
  · exact aux _ _ _ h (mul_nonneg (by linarith) a) e
      (abs_le.mpr ⟨by linarith,by linarith⟩)
  · have u := aux (q*(1-c)) (2*q-2) (-d) (by simpa only [sub_eq_add_neg] using j)
      (mul_nonneg (by linarith) (by linarith)) (by nlinarith)
      (abs_le.mpr ⟨by linarith,by linarith⟩)
    rwa [abs_neg] at u

theorem paired_roots (h v : ℝ) (hh : v^2=2-h^2) :
    (1-h^2+h*v)^2 = 1+2*(1-h^2)*h*v ∧
    (1-h^2-h*v)^2 = 1-2*(1-h^2)*h*v := by
  constructor <;> linear_combination h^2*hh

theorem response (x y : ℝ) (a : x^2+y^2=2) :
    (2-x-y)*(2+x+y)*(1+x*y)=2*(1-x^2*y^2) := by
  linear_combination -(1+x*y)*a

theorem aggregate (N w h b πc : ℝ) (hp : 16*N*w*h^2*b=πc) :
    4*N*w*h^2*b = πc/4 := by linarith

theorem phase_bound (m r q t : ℝ) (hq : 0 ≤ q)
    (a : m ≤ q*r) (b : r ≤ 23*t^5/15360) :
    m ≤ q*23*t^5/15360 := by
  linarith [mul_le_mul_of_nonneg_left b hq]

theorem leading_constant : (23:ℝ)/15360/16 = 23/245760 := by norm_num

#print axioms parabola
#print axioms semi
#print axioms clamped_upper
#print axioms clamped
#print axioms part_bound
#print axioms sharp_L2
#print axioms pressure_margin
#print axioms mixed_pressure
#print axioms paired_roots
#print axioms response
#print axioms aggregate
#print axioms phase_bound
#print axioms leading_constant
end
end Control

