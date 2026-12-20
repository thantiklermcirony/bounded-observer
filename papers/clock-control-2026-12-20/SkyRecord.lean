import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/- Time derivatives at a pause are ordinary derivatives, with no factorial division.
The differential equations and their chain rules are inputs to the jet argument.
The sampling arguments below use derivatives of real functions. -/
namespace SkyRecord
open Set

theorem spatial_shift (a h k : ℝ) :
    a^4 * h^2 + k*a^2 = a^2 * ((a*h)^2 + k) := by ring

theorem secant_identity (h d : ℝ) (k : ℝ) :
    h^2 + k + d/2 = 6*(d + 2*(h^2 + k))/12 := by ring

theorem sign_margin (u v m a b e : ℝ) (hu : |u-a| ≤ e) (hv : |v-b| ≤ e)
    (gap : b-a > 2*e+m) : v-u > m := by
  linarith [(abs_le.mp hu).2, (abs_le.mp hv).1]

/-- A sampled peak of a continuous function supplies a stationary point.
For the interpretation the function is also differentiable there. -/
theorem sampled_peak (f : ℝ → ℝ) {a b c : ℝ} (hab : a < b) (hbc : b < c)
    (hc : ContinuousOn f (Icc a c)) (l : f a < f b) (r : f c < f b) :
    ∃ t ∈ Ioo a c, deriv f t = 0 := by
  rcases le_total (f a) (f c) with h | h
  · obtain ⟨x, hx, he⟩ := intermediate_value_Icc hab.le
      (hc.mono (Icc_subset_Icc_right hbc.le)) (show f c ∈ Icc (f a) (f b) from ⟨h,r.le⟩)
    obtain ⟨t, ht, hz⟩ := exists_deriv_eq_zero (lt_of_le_of_lt hx.2 hbc)
      (hc.mono (Icc_subset_Icc_left hx.1)) he
    exact ⟨t, ⟨lt_of_le_of_lt hx.1 ht.1, ht.2⟩, hz⟩
  · obtain ⟨x, hx, he⟩ := intermediate_value_Icc' hbc.le
      (hc.mono (Icc_subset_Icc_left hab.le)) (show f a ∈ Icc (f c) (f b) from ⟨h,l.le⟩)
    obtain ⟨t, ht, hz⟩ := exists_deriv_eq_zero (lt_of_lt_of_le hab hx.1)
      (hc.mono (Icc_subset_Icc_right hx.2)) he.symm
    exact ⟨t, ⟨ht.1, lt_of_lt_of_le ht.2 hx.2⟩, hz⟩

theorem four_readings (X : ℝ → ℝ) {a b c d : ℝ} (ab : a < b) (bc : b < c) (cd : c < d)
    (smooth : Differentiable ℝ X) (ct : Continuous (deriv X))
    (l : (X b - X a)/(b-a) < (X c - X b)/(c-b))
    (r : (X d - X c)/(d-c) < (X c - X b)/(c-b)) :
    ∃ t ∈ Ioo a d, deriv (deriv X) t = 0 := by
  obtain ⟨i, hi, ei⟩ := exists_deriv_eq_slope X ab smooth.continuous.continuousOn
    smooth.differentiableOn
  obtain ⟨j, hj, ej⟩ := exists_deriv_eq_slope X bc smooth.continuous.continuousOn
    smooth.differentiableOn
  obtain ⟨k, hk, ek⟩ := exists_deriv_eq_slope X cd smooth.continuous.continuousOn
    smooth.differentiableOn
  obtain ⟨t,ht,hz⟩ := sampled_peak (deriv X) (hi.2.trans hj.1) (hj.2.trans hk.1)
    ct.continuousOn (by rwa [ei,ej]) (by rwa [ek,ej])
  exact ⟨t, ⟨hi.1.trans ht.1, ht.2.trans hk.2⟩, hz⟩

/-- h is expansion, d is H' minus spatial curvature, l is -S'/S.
u = F/S, b = f''/S and c = f'''/S at zero curvature velocity.
p and q contain only geometry and the known shape of the load S. -/
structure Jet (h d l r s v w p q u b c : ℝ) : Prop where
  second : r*b = -2*d*u-1
  third : s*b = 6*h*d*u+l-h
  fourth : d = 0 → 3*(b*v+3*c*r^2) = p-r*u
  fifth : d = 0 → 3*(b*w+10*c*r*s-h*(b*v+3*c*r^2)) = q-(s-4*h*r)*u

section
variable {h d l r s v w p q u b c y e g : ℝ}

theorem low_relation (A : Jet h d l r s v w p q u b c) :
    (6*h*r+2*s)*d*u + ((l-h)*r+s) = 0 := by
  linear_combination s * A.second - r * A.third

theorem no_double_zero (A : Jet h d l r s v w p q u b c)
    (neq : l ≠ 4*h) (hr : r = 0) : s ≠ 0 := by
  intro hs
  have f := A.second
  have j := A.third
  rw [hr, zero_mul] at f
  rw [hs, zero_mul] at j
  apply neq
  linear_combination -j - 3*h*f

theorem regular_coefficient (A : Jet h d l r s v w p q u b c)
    (neq : l ≠ 4*h) : 6*h*r+2*s ≠ 0 := by
  intro he
  have k := low_relation A
  rw [he,zero_mul,zero_mul,zero_add] at k
  have hp : (l-4*h)*r = 0 := by linear_combination k - he / 2
  have hr := (mul_eq_zero.mp hp).resolve_left (sub_ne_zero.mpr neq)
  exact no_double_zero A neq hr (by rw [hr] at he; linarith)

theorem regular_unique (A : Jet h d l r s v w p q u b c)
    (B : Jet h d l r s v w p q y e g) (neq : l ≠ 4*h) (hd : d ≠ 0) :
    u = y := by
  apply mul_left_cancel₀ (mul_ne_zero (regular_coefficient A neq) hd)
  exact add_right_cancel ((low_relation A).trans (low_relation B).symm)

theorem exceptional_relation (A : Jet h d l r s v w p q u b c) (hd : d = 0) :
    s = (h-l)*r := by
  have k := low_relation A
  rw [hd] at k
  linarith

theorem exceptional_high (A : Jet h d l r s v w p q u b c)
    (B : Jet h d l r s v w p q y b g) (hd : d = 0) :
    r*(7*s+9*h*r)*(u-y) = 0 := by
  linear_combination (10*s - 3*h*r) * (A.fourth hd) -
    (10*s - 3*h*r) * (B.fourth hd) - 3*r * (A.fifth hd) + 3*r * (B.fifth hd)

theorem exceptional_unique (A : Jet h d l r s v w p q u b c)
    (B : Jet h d l r s v w p q y e g) (neq : 7*l ≠ 16*h) (hd : d = 0) :
    u = y := by
  have hr : r ≠ 0 := by
    intro he
    have z := A.second
    rw [he,hd] at z
    linarith
  have be : b = e := by
    apply mul_left_cancel₀ hr
    rw [A.second, B.second, hd]
    ring
  subst e
  have hn : 7*s+9*h*r ≠ 0 := by
    rw [exceptional_relation A hd, show 7*((h-l)*r)+9*h*r = (16*h-7*l)*r by ring]
    exact mul_ne_zero (sub_ne_zero.mpr (Ne.symm neq)) hr
  exact sub_eq_zero.mp ((mul_eq_zero.mp (exceptional_high A B hd)).resolve_left
    (mul_ne_zero hr hn))

theorem pause_unique (A : Jet h d l r s v w p q u b c)
    (B : Jet h d l r s v w p q y e g) (lo : 7*l ≠ 16*h) (hi : l ≠ 4*h) :
    u = y := by
  by_cases hd : d = 0
  · exact exceptional_unique A B lo hd
  · exact regular_unique A B hi hd

theorem dust_unique (A : Jet h d (3*h) r s v w p q u b c)
    (B : Jet h d (3*h) r s v w p q y e g) (expands : 0 < h) : u = y :=
  pause_unique A B (by linarith) (by linarith)
end

/-- Two Rolle steps for the positive-factor form of a one-load equation.
Y is the rescaled difference, Z its flux. -/
theorem three_samples {Y Z P W : ℝ → ℝ} {a b c k : ℝ} (ab : a < b) (bc : b < c)
    (cy : ContinuousOn Y (Icc a c)) (cz : ContinuousOn Z (Icc a c))
    (dy : ∀ t ∈ Ioo a c, HasDerivAt Y (Z t / P t) t)
    (dz : ∀ t ∈ Ioo a c, HasDerivAt Z (W t*k) t)
    (pos : ∀ t ∈ Ioo a c, P t ≠ 0 ∧ W t ≠ 0)
    (ya : Y a = 0) (yb : Y b = 0) (yc : Y c = 0) : k = 0 := by
  obtain ⟨i,hi,ei⟩ := exists_hasDerivAt_eq_zero (f' := fun x => Z x / P x) ab
    (cy.mono (Icc_subset_Icc_right bc.le)) (ya.trans yb.symm)
    (fun t ht => dy t ⟨ht.1,ht.2.trans bc⟩)
  obtain ⟨j,hj,ej⟩ := exists_hasDerivAt_eq_zero (f' := fun x => Z x / P x) bc
    (cy.mono (Icc_subset_Icc_left ab.le)) (yb.trans yc.symm)
    (fun t ht => dy t ⟨ab.trans ht.1,ht.2⟩)
  have mi : i ∈ Ioo a c := ⟨hi.1,hi.2.trans bc⟩
  have mj : j ∈ Ioo a c := ⟨ab.trans hj.1,hj.2⟩
  have h := hi.2.trans hj.1
  have zi := (div_eq_zero_iff.mp ei).resolve_right (pos i mi).1
  have zj := (div_eq_zero_iff.mp ej).resolve_right (pos j mj).1
  obtain ⟨t,ht,zt⟩ := exists_hasDerivAt_eq_zero (f' := fun x => W x * k) h
    (cz.mono (Icc_subset_Icc mi.1.le mj.2.le)) (zi.trans zj.symm)
    (fun x hx => dz x ⟨mi.1.trans hx.1,hx.2.trans mj.2⟩)
  exact (mul_eq_zero.mp zt).resolve_left (pos t ⟨mi.1.trans ht.1,ht.2.trans mj.2⟩).2

end SkyRecord
