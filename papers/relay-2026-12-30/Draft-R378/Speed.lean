import Mathlib

/-!
R378. Weighted traversal inequality in the notation of Machine.md, Section 4.
The weights are the unnormalized successful path masses, with sum h.
Flow decomposition, the capacity estimates and their physical interpretation
are inputs to this file. The proof uses affine bounds and telescoping logs.
-/

namespace Speed378
open Finset
noncomputable section

def slope (r : ℝ) : ℝ := r / (1-r)^2

def charge (U : ℕ → ℝ) (n : ℕ) : ℝ :=
  ∑ j ∈ range n, U (j+1) / (U (j+1) - U j)

theorem tangent {q r : ℝ} (hq : 0 < q) (hq' : q < 1) (hr : 0 < r) (hr' : r < 1) :
    1/(1-r) + slope r * (Real.log q - Real.log r) ≤ 1/(1-q) := by
  have hs : 0 ≤ slope r := by unfold slope; positivity
  have hl := Real.log_le_sub_one_of_pos (div_pos hq hr)
  rw [Real.log_div hq.ne' hr.ne'] at hl
  refine le_trans (add_le_add_right (mul_le_mul_of_nonneg_left hl hs) _) ?_
  have h1 : 0 < 1-r := sub_pos.mpr hr'
  have h2 : 0 < 1-q := sub_pos.mpr hq'
  unfold slope
  field_simp
  linarith only [sq_nonneg (q-r)]

theorem edge {x y r : ℝ} (hx : 0 < x) (hy : x < y) (hr : 0 < r) (hr' : r < 1) :
    1/(1-r) + slope r * (Real.log x - Real.log y - Real.log r) ≤ y/(y-x) := by
  have hp := hx.trans hy
  have ht := tangent (div_pos hx hp) ((div_lt_one hp).mpr hy) hr hr'
  rw [Real.log_div hx.ne' hp.ne'] at ht
  have hc : 1-x/y = (y-x)/y := by field_simp
  rw [hc, div_div_eq_mul_div, one_mul] at ht
  exact ht

theorem telescope {r : ℝ} (hr : 0 < r) (hr' : r < 1)
    (U : ℕ → ℝ) (n : ℕ) (hu : ∀ j < n, 0 < U j ∧ U j < U (j+1)) :
    (n:ℝ)/(1-r) + slope r * (Real.log (U 0) - Real.log (U n) -
      (n:ℝ)*Real.log r) ≤ charge U n := by
  unfold charge
  induction n with
  | zero => simp
  | succ n ih =>
    have hi := ih fun j hj => hu j (Nat.lt_succ_of_lt hj)
    have hj := hu n (Nat.lt_succ_self n)
    have he := edge hj.1 hj.2 hr hr'
    rw [sum_range_succ, Nat.cast_succ, add_div]
    linarith only [hi, he]

theorem path_cost {a C r : ℝ} {n : ℕ} (ha : 0 < a) (hc : 0 < C)
    (hr : 0 < r) (hr' : r < 1) (he : r^n = a/C)
    (U : ℕ → ℝ) (h0 : U 0 = a) (hn : 0 < U n)
    (hu : ∀ j < n, 0 < U j ∧ U j < U (j+1)) :
    (n:ℝ)/(1-r) + slope r * (1-U n/C) ≤ charge U n := by
  have hs : 0 ≤ slope r := by unfold slope; positivity
  have hl := Real.log_le_sub_one_of_pos (div_pos hn hc)
  rw [Real.log_div hn.ne' hc.ne'] at hl
  have ht := telescope hr hr' U n hu
  rw [h0, ← Real.log_pow, he, Real.log_div ha.ne' hc.ne'] at ht
  apply le_trans _ ht
  exact add_le_add_right (mul_le_mul_of_nonneg_left (by linarith only [hl]) hs) _

theorem start_cost {a u : ℝ} (ha : 0 < a) (hu : 0 < u) (h : ℝ) :
    2*h-h^2/a*u ≤ a/u := by
  field_simp
  linarith only [sq_nonneg (a-h*u)]

variable {I : Type*} [Fintype I]

theorem weighted {a C h r : ℝ} {n : ℕ}
    (ha : 0 < a) (hc : 0 < C) (hr : 0 < r) (hr' : r < 1) (he : r^n = a/C)
    (w u : I → ℝ) (U : I → ℕ → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hm : ∑ i, w i = h) (hp : ∀ i, 0 < u i)
    (h0 : ∀ i, U i 0 = a) (hn : ∀ i, 0 < U i n)
    (hu : ∀ i, ∀ j < n, 0 < U i j ∧ U i j < U i (j+1))
    (hc0 : ∑ i, w i * u i ≤ a) (hcn : ∑ i, w i * U i n ≤ h*C) :
    h^2 + h*((n:ℝ)/(1-r)) ≤ ∑ i, w i * (a/u i + charge (U i) n) := by
  have hs : 0 ≤ slope r := by unfold slope; positivity
  have per (i : I) :
      w i*(2*h+(n:ℝ)/(1-r)+slope r) - h^2/a*(w i*u i) -
        slope r/C*(w i*U i n) ≤ w i*(a/u i + charge (U i) n) := by
    have hstep := path_cost ha hc hr hr' he (U i) (h0 i) (hn i) (hu i)
    have ht := mul_le_mul_of_nonneg_left (add_le_add (start_cost ha (hp i) h) hstep) (hw i)
    apply le_trans _ ht
    apply le_of_eq
    ring
  have ht := sum_le_sum fun i (_ : i ∈ univ) => per i
  rw [sum_sub_distrib, sum_sub_distrib, ← sum_mul, ← mul_sum, ← mul_sum, hm] at ht
  have hfirst := mul_le_mul_of_nonneg_left hc0 (show 0 ≤ h^2/a by positivity)
  have hlast := mul_le_mul_of_nonneg_left hcn (div_nonneg hs hc.le)
  rw [div_mul_cancel₀ _ ha.ne'] at hfirst
  rw [mul_comm h C, ← mul_assoc, div_mul_cancel₀ _ hc.ne'] at hlast
  linarith only [ht, hfirst, hlast]

theorem speed {a b h cost : ℝ} {n : ℕ} (ha : 0 < a) (hb : 0 < b)
    (hh : 0 < h) (hn : 0 < n)
    (w u : I → ℝ) (U : I → ℕ → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hm : ∑ i, w i = h) (hp : ∀ i, 0 < u i)
    (h0 : ∀ i, U i 0 = a) (hp' : ∀ i, 0 < U i n)
    (hu : ∀ i, ∀ j < n, 0 < U i j ∧ U i j < U i (j+1))
    (hc0 : ∑ i, w i * u i ≤ a) (hcn : ∑ i, w i * U i n ≤ h*a+b)
    (hcost : ∑ i, w i * (a/u i + charge (U i) n) ≤ cost) :
    h^2 + h*((n:ℝ)/(1-(h*a/(h*a+b))^((n:ℝ)⁻¹))) ≤ cost := by
  have hc : 0 < a+b/h := by positivity
  have hs : h*(a+b/h) = h*a+b := by field_simp
  have hl : h*a/(h*a+b) = a/(a+b/h) := by field_simp
  have hq : 0 < h*a/(h*a+b) := by positivity
  have hq' : h*a/(h*a+b) < 1 := (div_lt_one (by positivity)).mpr (by linarith only [hb])
  have hr := Real.rpow_pos_of_pos hq ((n:ℝ)⁻¹)
  have hr' := Real.rpow_lt_one hq.le hq' (show 0 < (n:ℝ)⁻¹ by positivity)
  have he := (Real.rpow_inv_natCast_pow hq.le hn.ne').trans hl
  rw [← hs] at hcn
  exact le_trans (weighted ha hc hr hr' he w u U hw hm hp h0 hp' hu hc0 hcn) hcost

theorem geometric {r : ℝ} (hr : r < 1) (U : ℕ → ℝ) (n : ℕ)
    (hu : ∀ j < n, 0 < U (j+1)) (hg : ∀ j < n, U j = r*U (j+1)) :
    charge U n = (n:ℝ)/(1-r) := by
  unfold charge
  calc
    _ = ∑ _j ∈ range n, 1/(1-r) := by
      apply sum_congr rfl
      intro j hj
      have h := mem_range.mp hj
      have ht := hu j h
      have hn := sub_pos.mpr hr
      rw [hg j h, show U (j+1)-r*U (j+1)=(1-r)*U (j+1) by ring]
      field_simp
    _ = _ := by rw [sum_const, card_range, nsmul_eq_mul, ← mul_div_assoc, mul_one]

#print axioms tangent
#print axioms edge
#print axioms telescope
#print axioms path_cost
#print axioms start_cost
#print axioms weighted
#print axioms speed
#print axioms geometric

end
end Speed378
