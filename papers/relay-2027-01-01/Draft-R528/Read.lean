import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside528.Read

open Finset

theorem clip (x r : ℝ) (hr : r ≤ 2) (hx : x ≤ 2) :
    (2-r-max (x-r) 0)^2 ≤ (2-r)*(2-x) ∧
    (max (x-r) 0)^2 ≤ (x-r)^2 := by
  rcases le_total x r with h | h
  · rw [max_eq_right (by linarith : x-r ≤ 0)]
    constructor
    · nlinarith [mul_nonneg (sub_nonneg.mpr hr) (sub_nonneg.mpr h)]
    · simpa using sq_nonneg (x-r)
  · rw [max_eq_left (by linarith : 0 ≤ x-r)]
    constructor
    · nlinarith [mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr h)]
    · exact le_rfl

theorem triangle (x y : ℝ) (py : 0 ≤ y) :
    (|x|-y)^2 ≤ (x-y)^2 := by
  rcases le_total 0 x with h | h
  · rw [abs_of_nonneg h]
  · rw [abs_of_nonpos h]
    nlinarith [mul_nonpos_of_nonpos_of_nonneg h py]

theorem trace (x y : ℝ) (px : 0 ≤ x) (py : 0 ≤ y) :
    (x-y)^2 ≤ |x-y| *(x+y) := by
  rcases le_total x y with h | h
  · rw [abs_of_nonpos (by linarith : x-y ≤ 0)]
    nlinarith [mul_nonneg px (sub_nonneg.mpr h)]
  · rw [abs_of_nonneg (by linarith : 0 ≤ x-y)]
    nlinarith [mul_nonneg py (sub_nonneg.mpr h)]

theorem decision (a b c e l : ℝ) (h : a+b-2*c ≤ l)
    (he : 2*e=a+b-l) : e ≤ c := by
  linarith

theorem combine {I : Type} [Fintype I] (x y v w z : I → ℝ)
    (g p q s t : ℝ) (px : ∑ i, x i^2 ≤ p) (py : ∑ i, y i^2 ≤ q)
    (pv : ∑ i, v i^2 ≤ s) (pw : ∑ i, w i^2 ≤ t)
    (l : ∀ i, g*z i ≤ x i*w i+v i*y i) (pg : 0 ≤ g)
    (pz : 0 ≤ ∑ i, z i) :
    (g*∑ i, z i)^2 ≤ (p+q)*(s+t) := by
  have h : g*∑ i, z i ≤ (∑ i, x i*w i)+(∑ i, v i*y i) := by
    rw [mul_sum, ← sum_add_distrib]
    exact sum_le_sum (fun i _ => l i)
  have h1 := sum_mul_sq_le_sq_mul_sq (univ : Finset I) x w
  have h2 := sum_mul_sq_le_sq_mul_sq (univ : Finset I) v y
  have hx : 0 ≤ ∑ i, x i^2 := sum_nonneg (fun _ _ => sq_nonneg _)
  have hy : 0 ≤ ∑ i, y i^2 := sum_nonneg (fun _ _ => sq_nonneg _)
  have hv : 0 ≤ ∑ i, v i^2 := sum_nonneg (fun _ _ => sq_nonneg _)
  have hw : 0 ≤ ∑ i, w i^2 := sum_nonneg (fun _ _ => sq_nonneg _)
  have h3 := h1.trans (mul_le_mul px pw hw (hx.trans px))
  have h4 := h2.trans (mul_le_mul pv py hy (hv.trans pv))
  have h5 : 2*(∑ i, x i*w i)*(∑ i, v i*y i) ≤ p*s+q*t := by
    have hm := mul_le_mul h3 h4 (sq_nonneg _) (mul_nonneg (hx.trans px) (hw.trans pw))
    nlinarith only [hm,sq_nonneg (p*s-q*t), mul_nonneg (hx.trans px) (hv.trans pv),
      mul_nonneg (hy.trans py) (hw.trans pw)]
  have h6 := pow_le_pow_left₀ (mul_nonneg pg pz) h 2
  linarith only [h3,h4,h5,h6]

theorem certificate (e z g D K : ℝ) (he : 0 ≤ e) (hz : e ≤ z)
    (bound : (g*z)^2 ≤ D*K) (pg : 0 < g) :
    e^2 ≤ D*K/g^2 := by
  apply (le_div_iff₀ (by positivity : 0 < g^2)).mpr
  rw [mul_comm, ← mul_pow]
  exact (pow_le_pow_left₀ (mul_nonneg pg.le he) (mul_le_mul_of_nonneg_left hz pg.le) 2).trans bound

theorem readable (e K D : ℝ) (bound : e^2 ≤ D*K) (sat : D=0) : e=0 := by
  rw [sat,zero_mul] at bound
  nlinarith

end Inside528.Read

#print axioms Inside528.Read.clip
#print axioms Inside528.Read.triangle
#print axioms Inside528.Read.trace
#print axioms Inside528.Read.decision
#print axioms Inside528.Read.combine
#print axioms Inside528.Read.certificate
#print axioms Inside528.Read.readable
