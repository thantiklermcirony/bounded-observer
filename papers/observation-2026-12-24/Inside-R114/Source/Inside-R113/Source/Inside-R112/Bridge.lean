import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/- R112. The field reduction and the interval certificates are separate inputs. -/
open Set
namespace BO112

theorem momentum (V H : ℝ → ℝ) (t θ f : ℝ)
    (dv : HasDerivAt V (θ * V t) t)
    (dh : HasDerivAt H (f - θ * H t) t) :
    HasDerivAt (fun s => V s * H s) (V t * f) t := by
  have h := dv.mul dh
  convert h using 1
  ring

theorem calibrated_ratio (a F P W η : ℝ)
    (ha : a ≠ 0) (hf : F ≠ 0) (hp : P ≠ 0) (hw : W ≠ 0) :
    a^2 * F / P^2 * ((η * W * P^2 / a^2) / (F * W)) = η := by
  field_simp

theorem affine_panel (A B R J C : ℝ) (hr : R ≠ 0)
    (h : C = A * R + B * J) : C / R = A + B * (J / R) := by
  rw [h]
  field_simp

theorem same_secants (A B t u v w : ℝ) (h : u-t ≠ 0) (j : w-v ≠ 0) :
    ((A+B*u)-(A+B*t))/(u-t) - ((A+B*w)-(A+B*v))/(w-v) = 0 := by
  field_simp
  ring

theorem ruler_bound (g dg : ℝ → ℝ) (x y : ℝ)
    (hx : 0 ≤ x) (hy : y ≤ 12) (hxy : x < y)
    (hd : ∀ t ∈ Icc (0:ℝ) 12, HasDerivAt g (dg t) t)
    (box : ∀ t ∈ Icc (0:ℝ) 12, 1/2000000 ≤ dg t ∧ dg t ≤ 21/25000000) :
    (y-x)/2000000 ≤ g y - g x ∧ g y - g x ≤ 21*(y-x)/25000000 := by
  have incl : Icc x y ⊆ Icc (0:ℝ) 12 := Icc_subset_Icc hx hy
  have hc : ContinuousOn g (Icc x y) := fun t ht =>
    (hd t (incl ht)).continuousAt.continuousWithinAt
  obtain ⟨t, ht, eq⟩ := exists_hasDerivAt_eq_slope g dg hxy hc
    (fun t ht => hd t (incl (Ioo_subset_Icc_self ht)))
  have b := box t (incl (Ioo_subset_Icc_self ht))
  rw [eq] at b
  have p := sub_pos.mpr hxy
  constructor
  · linarith [(le_div_iff₀ p).mp b.1]
  · linarith [(div_le_iff₀ p).mp b.2]

theorem same_report (x y A B z : ℝ) (law : (y-x)/2000000 ≤ B-A)
    (h : |z-A| ≤ 1/100000000) (k : |z-B| ≤ 1/100000000) :
    y-x ≤ 1/25 := by
  linarith [(abs_le.mp h).1, (abs_le.mp h).2, (abs_le.mp k).1, (abs_le.mp k).2]

theorem read_low (x e : ℝ) (h : 112/10000 ≤ x) (k : |e| ≤ 4/10000) :
    5/10000 ≤ x+e-103/10000 := by
  linarith [(abs_le.mp k).1]

theorem read_high (x e : ℝ) (h : x ≤ 94/10000) (k : |e| ≤ 4/10000) :
    5/10000 ≤ 103/10000-(x+e) := by
  linarith [(abs_le.mp k).2]

theorem segment (f df : ℝ → ℝ) (x y l u : ℝ)
    (hd : ∀ t ∈ Icc (0:ℝ) 1, HasDerivAt f (df t) t)
    (lo : ∀ t ∈ Icc (0:ℝ) 1, l ≤ df t)
    (hi : ∀ t ∈ Icc (0:ℝ) 1, df t ≤ u)
    (hx : f 0 = x) (hy : f 1 = y) :
    l ≤ y-x ∧ y-x ≤ u := by
  have hc : ContinuousOn f (Icc (0:ℝ) 1) :=
    fun t ht => (hd t ht).continuousAt.continuousWithinAt
  obtain ⟨t, ht, eq⟩ := exists_hasDerivAt_eq_slope f df (show (0:ℝ) < 1 by norm_num) hc
    (fun s hs => hd s (Ioo_subset_Icc_self hs))
  rw [hx, hy, sub_zero, div_one] at eq
  rw [← eq]
  exact ⟨lo t (Ioo_subset_Icc_self ht), hi t (Ioo_subset_Icc_self ht)⟩

/- The coefficients can be different secants for each measurement. -/
theorem two_times (d s A B C D X Y e : ℝ)
    (hd : 0 ≤ d) (he : 0 ≤ e)
    (a : A ≤ 53/1000000000) (b : 97/1000 ≤ B)
    (c : 51/100000000 ≤ C) (h : 224/1000 ≤ D) (j : D ≤ 226/1000)
    (hx : X = A*d+B*s) (hy : Y = C*d+D*s) (ex : -e ≤ X) (ey : Y ≤ e) :
    385/1000000000*d ≤ 167/50*e := by
  rcases le_total 0 s with hs | hs
  · have pos := mul_nonneg (show 0 ≤ D by linarith) hs
    linarith [mul_le_mul_of_nonneg_right c hd]
  · have k : D ≤ 117/50*B := by linarith
    have m := mul_le_mul_of_nonpos_right k hs
    linarith [mul_le_mul_of_nonneg_right a hd, mul_le_mul_of_nonneg_right c hd]

theorem exact_recovery (d s A B : ℝ)
    (hd : 0 ≤ d) (h : 385/1000000000*d ≤ 167/50*0)
    (hb : 97/1000 ≤ B) (eq : 0 = A*d+B*s) : d = 0 ∧ s = 0 := by
  have x : d = 0 := by linarith
  rw [x, mul_zero, zero_add] at eq
  exact ⟨x, (mul_eq_zero.mp eq.symm).resolve_left (by linarith)⟩

theorem noisy_recovery (d : ℝ)
    (h : 385/1000000000*d ≤ 167/50*(2/100000000)) : d < 174/1000 := by
  linarith

theorem launch_shift (ha hb hc s P2 ρ : ℝ)
    (eq : ha*hb+hb*hc+hc*ha = 3/2*ρ) :
    ha*hb+hb*(hc+s)+(hc+s)*ha =
    3/2*(ρ+((P2+4/3*(ha+hb)*s)-P2)/2) := by
  linear_combination eq

end BO112

#print axioms BO112.momentum
#print axioms BO112.calibrated_ratio
#print axioms BO112.affine_panel
#print axioms BO112.same_secants
#print axioms BO112.ruler_bound
#print axioms BO112.same_report
#print axioms BO112.read_low
#print axioms BO112.read_high
#print axioms BO112.segment
#print axioms BO112.two_times
#print axioms BO112.exact_recovery
#print axioms BO112.noisy_recovery
#print axioms BO112.launch_shift
