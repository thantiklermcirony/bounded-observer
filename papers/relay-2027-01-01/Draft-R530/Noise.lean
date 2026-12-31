import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside530.Noise
open Finset
variable {I : Type} [Fintype I]

theorem weighted (c f z : I → ℝ) (N b E D : ℝ)
    (hf : ∀ i, 0 ≤ f i) (hz : ∀ i, 0 ≤ z i)
    (pointwise : ∀ i, N*c i^2 ≤ f i*z i) (n : 0 < N)
    (mass : ∑ i, f i = E) (budget : ∑ i, z i ≤ D) (score : ∑ i, c i = b) :
    N*b^2 ≤ E*D := by
  have hn := Real.sqrt_nonneg N
  have h : Real.sqrt N * |b| ≤ ∑ i, Real.sqrt (f i) * Real.sqrt (z i) := by
    rw [← score]
    apply (mul_le_mul_of_nonneg_left (abs_sum_le_sum_abs _ _) hn).trans
    rw [mul_sum]
    apply sum_le_sum
    intro i _
    rw [← Real.sqrt_sq_eq_abs,← Real.sqrt_mul n.le,← Real.sqrt_mul (hf i)]
    exact Real.sqrt_le_sqrt (pointwise i)
  have h2 := pow_le_pow_left₀ (mul_nonneg hn (abs_nonneg _)) h 2
  rw [mul_pow,Real.sq_sqrt n.le,sq_abs] at h2
  have cs := sum_mul_sq_le_sq_mul_sq (univ : Finset I)
    (fun i => Real.sqrt (f i)) (fun i => Real.sqrt (z i))
  simp_rw [Real.sq_sqrt (hf _),Real.sq_sqrt (hz _)] at cs
  rw [mass] at cs
  have pos : 0 ≤ E := mass ▸ sum_nonneg (fun i _ => hf i)
  exact h2.trans (cs.trans (mul_le_mul_of_nonneg_left budget pos))

theorem combined (N b D E r : ℝ) (hd : 0 ≤ D)
    (rank : N*b^2 ≤ r) (budget : E+r ≤ D^2+1) (second : N*b^2 ≤ E*D) :
    N*b^2*(D+1) ≤ D*(D^2+1) := by
  linarith only [mul_le_mul_of_nonneg_right rank hd,
    mul_le_mul_of_nonneg_right budget hd,second]

theorem mask (N D F b c : ℝ) (hN : 0 < N) (hD : 1 ≤ D)
    (mass : N*F ≤ N*D-1) (zero : N*c ≤ 1)
    (hs : 2*N*(b-c)^2 ≤ F*(D-1)) :
    2*max (N*b-1) 0 ^ 2 ≤ (D-1)*(N*D-1) := by
  have hz : max (N*b-1) 0 ≤ |N*(b-c)| :=
    max_le (by linarith [le_abs_self (N*(b-c))]) (abs_nonneg _)
  have h2 := pow_le_pow_left₀ (le_max_right _ _) hz 2
  rw [sq_abs] at h2
  linarith only [h2,mul_le_mul_of_nonneg_left hs hN.le,
    mul_le_mul_of_nonneg_right mass (sub_nonneg.mpr hD)]

theorem exactCount (N t : ℕ) (D : ℝ) (hd : 1 ≤ D)
    (pairs : D*(D-1)=2*t)
    (h : 2*((N:ℝ)-1)^2 ≤ (D-1)*(N*D-1)) :
    N ≤ t+1 := by
  by_contra! small
  have ht : (t:ℝ)+2 ≤ N := by exact_mod_cast (show t+2 ≤ N by omega)
  have hn : (0:ℝ) ≤ N := by positivity
  linarith only [hd,h,congrArg (fun z : ℝ => (N:ℝ)*z) pairs,
    mul_le_mul_of_nonneg_left ht hn]

theorem odd (m D : ℕ) (hm : 1 < m)
    (h : 2*(2*m^2) ≤ D*(D-1)+2) : 2*m < D := by
  by_contra! bad
  have a := Nat.mul_le_mul bad (Nat.sub_le_sub_right bad 1)
  have b : 2*m*(2*m-1)+2*m=2*m*(2*m) := by
    rw [← Nat.mul_succ]
    congr 1
    omega
  nlinarith

theorem sixteen (e : ℝ)
    (h : 2*max (65536*(1-2*e)-1) 0 ^ 2 ≤ (256-1)*(65536*256-1)) :
    (14713:ℝ)/100000 < e := by
  by_contra! bad
  rw [max_eq_left (by linarith : (0:ℝ) ≤ 65536*(1-2*e)-1)] at h
  nlinarith only [bad,h,sq_nonneg (e-14713/100000)]

end Inside530.Noise

#print axioms Inside530.Noise.weighted
#print axioms Inside530.Noise.combined
#print axioms Inside530.Noise.mask
#print axioms Inside530.Noise.exactCount
#print axioms Inside530.Noise.odd
#print axioms Inside530.Noise.sixteen
