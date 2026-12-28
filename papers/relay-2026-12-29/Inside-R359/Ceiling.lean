import Mathlib

/-! Scalar steps from the local Choi spectra in Joint.md. -/
namespace Ceiling359

def allowed (f x : ℤ) : Prop :=
  (f = 1 ∧ (x = 1 ∨ x = -1)) ∨ (f = 0 ∧ (x = 0 ∨ x = -2))

theorem product (f g x y : ℤ) (a : allowed f x) (b : allowed g y) :
    let d := f+g-x-y
    let n := (1-f)*(1-g)
    x*y ≤ f*g+d ∧ 2*(x*y-f*g) ≤ d+4*n := by
  rcases a with ⟨rfl, rfl|rfl⟩ | ⟨rfl, rfl|rfl⟩ <;>
    rcases b with ⟨rfl, rfl|rfl⟩ | ⟨rfl, rfl|rfl⟩ <;> decide

theorem envelope {h n x y e : ℝ}
    (first : e ≤ h+(1+h-n-x-y))
    (second : 2*(e-h) ≤ (1+h-n-x-y)+4*n) :
    5*(e-h) ≤ 4*(1+h-x-y) := by
  linarith

theorem feasible {w h n x y r : ℝ} (lo : w ≤ x) (lo' : w ≤ y)
    (sector : x+y ≤ 1+h-n) (ratio : r*h ≤ n) :
    2*w-1 ≤ (1-r)*h := by linarith

theorem first_gap {w h n x y r H e : ℝ} (lo : w ≤ x) (lo' : w ≤ y)
    (first : e ≤ h+(1+h-n-x-y)) (ratio : r*h ≤ n)
    (upper : h ≤ H) (pr : r ≤ 1) :
    w^2+2*w-1-(2-r)*H + (w+4/5)*((x-w)+(y-w)) ≤ x*y-e := by
  nlinarith [mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr lo'),
    mul_nonneg (sub_nonneg.mpr upper) (show 0 ≤ 2-r by linarith)]

theorem second_gap {w h x y H e : ℝ} (lo : w ≤ x) (lo' : w ≤ y)
    (bound : 5*(e-h) ≤ 4*(1+h-x-y)) (upper : h ≤ H) :
    w^2- H - 4/5*(1+H-2*w) + (w+4/5)*((x-w)+(y-w)) ≤ x*y-e := by
  nlinarith [mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr lo')]

theorem absorb {w B u v : ℝ} (pos : 7/10 ≤ w) (cap : B ≤ 9/100)
    (pu : 0 ≤ u) (pv : 0 ≤ v) (hu : w+u ≤ 1) (hv : w+v ≤ 1) :
    B*(1+5/2*u)*(1+5/2*v) ≤ B + (w+4/5)*(u+v) := by
  have x : 2*(u*v) ≤ (3/10)*(u+v) := by nlinarith
  have y := mul_le_mul_of_nonneg_right cap (mul_nonneg pu pv)
  have z := mul_le_mul_of_nonneg_right cap (add_nonneg pu pv)
  have s := mul_nonneg (sub_nonneg.mpr pos) (add_nonneg pu pv)
  linarith

theorem construction {w h r : ℝ}
    (lo : 7/10 ≤ w) (hi : w ≤ 3/4)
    (a : 2*w-1 ≤ (1-r)*h) (b : h ≤ w^2)
    (rr : 0 ≤ r) (small : r ≤ 3/11) :
    let n := max (r*h) ((1+h-2*w)/5)
    let z := (1+h-2*w-n)/4
    let p := (1-h-n)/2
    0 ≤ z ∧ z ≤ n ∧ n/9 ≤ p/3 ∧ p/3 ≤ h ∧ h+p-2*z=w ∧
    h+4*z = min ((2-r)*h+1-2*w) (h+4/5*(1+h-2*w)) := by
  have hp : 0 ≤ h := by
    by_contra! q
    nlinarith
  have base : 0 ≤ 1+h-2*w := by nlinarith
  have hc : h ≤ 9/16 := by nlinarith
  have top : r*h ≤ 27/176 := by nlinarith
  dsimp
  rcases le_total (r*h) ((1+h-2*w)/5) with t|t
  · rw [max_eq_right t, min_eq_right (by linarith)]
    refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith
  · rw [max_eq_left t, min_eq_left (by linarith)]
    refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem threshold {h e : ℝ} (full : (3/4:ℝ)^2 ≤ e)
    (upper : 5*(e-h) ≤ 4*(1+h-3/4-3/4)) :
    77/9 ≤ 16*h := by linarith

theorem hidden :
    let h : ℚ := 77/144
    let n : ℚ := 1/144
    let p : ℚ := 33/144
    h+2*p+n=1 ∧ h+p-2*n=3/4 ∧ h+4*n=(3/4)^2 ∧
    h/(n/9)=693 ∧ 16*h=77/9 := by
  norm_num

end Ceiling359

#print axioms Ceiling359.product
#print axioms Ceiling359.envelope
#print axioms Ceiling359.feasible
#print axioms Ceiling359.first_gap
#print axioms Ceiling359.second_gap
#print axioms Ceiling359.absorb
#print axioms Ceiling359.construction
#print axioms Ceiling359.threshold
#print axioms Ceiling359.hidden
