import Trine

namespace Inside518.Certificate

/-- A sub-idempotent cannot use the entire trace budget and be proper.
Strict positivity for the difference is supplied by R514. -/
theorem noProperPart {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    [FiniteDimensional ℝ V] (D : Inside514.Device V) (p q : V)
    (pp : D.j p p = p) (qq : D.j q q = q) (pq : D.j p q = q)
    (tp : D.t p = 1) (tq : 1 ≤ D.t q) : p = q := by
  by_contra h
  have pos : 0 < D.t (D.j (p-q) (p-q)) :=
    D.candidate.forcePositive _ (sub_ne_zero.mpr h)
  simp only [map_sub, LinearMap.sub_apply, D.symm q p, pp, qq, pq, tp] at pos
  linarith

/-- A weight near one leaves little room to rescale the overlap readings. -/
theorem traceBudget (l τ : ℝ) (hl : 0.998 ≤ l) (ht : 1 ≤ τ) (cap : l*τ ≤ 1) :
    l*τ ≤ 1 ∧ 0.998 ≤ l*τ ∧ τ ≤ 500/499 := by
  have h := mul_le_mul_of_nonneg_right hl (show 0 ≤ τ by linarith)
  exact ⟨cap, by linarith, by linarith⟩

theorem strongPair (a b τ : ℝ) (lo : 0.115 ≤ a) (hi : a ≤ 0.135)
    (err : |a-b| ≤ 0.004) (tlo : 1 ≤ τ) (thi : τ ≤ 500/499) :
    0.111 ≤ τ*b ∧ τ*b ≤ 0.14 := by
  obtain ⟨hm, hp⟩ := abs_le.mp err
  have h := show 0 ≤ τ by linarith
  constructor
  · have m := mul_le_mul_of_nonneg_left (show 0.111 ≤ b by linarith) h
    linarith
  · have m := mul_le_mul_of_nonneg_left (show b ≤ 0.139 by linarith) h
    linarith

theorem weakPair (a b τ : ℝ) (hi : a ≤ 0.010)
    (err : |a-b| ≤ 0.004) (tlo : 1 ≤ τ) (thi : τ ≤ 500/499) :
    τ*b ≤ 0.015 := by
  have hm := (abs_le.mp err).1
  have m := mul_le_mul_of_nonneg_left (show b ≤ 0.014 by linarith)
    (show 0 ≤ τ by linarith)
  linarith

/-- Four strong pairs and two weak pairs exclude rank at most three. -/
theorem rankBound (a b c d e f r : ℝ)
    (ha : a ≤ 0.14) (hb : b ≤ 0.14) (hc : c ≤ 0.14) (hd : d ≤ 0.14)
    (he : e ≤ 0.015) (hf : f ≤ 0.015) (hr : 0 ≤ r)
    (bound : 16 ≤ r*(4+2*(a+b+c+d+e+f))) : 3 < r := by
  have h : 4+2*(a+b+c+d+e+f) ≤ 5.18 := by linarith
  have m := mul_le_mul_of_nonneg_left h hr
  linarith only [bound, m]

/-- The scaled triple stays strictly below the product of the strong pairs. -/
theorem tripleGap (a b c v τ : ℝ) (ha : 0.111 ≤ a) (hb : 0.111 ≤ b)
    (hc : 0.111 ≤ c) (hv : |v| ≤ 0.032) (tlo : 1 ≤ τ) (thi : τ ≤ 500/499) :
    (τ^2*v)^2 < a*b*c := by
  have hτ : τ^2 ≤ (500/499 : ℝ)^2 := pow_le_pow_left₀ (by linarith) thi 2
  have ht : |τ^2*v| ≤ (500/499 : ℝ)^2 * 0.032 := by
    rw [abs_mul, abs_of_nonneg (sq_nonneg τ)]
    exact mul_le_mul hτ hv (abs_nonneg _) (sq_nonneg _)
  have hab : (0.111 : ℝ)*0.111 ≤ a*b :=
    mul_le_mul ha hb (by norm_num) (by linarith)
  calc
    (τ^2*v)^2 = |τ^2*v|^2 := (sq_abs _).symm
    _ ≤ ((500/499 : ℝ)^2 * 0.032)^2 := pow_le_pow_left₀ (abs_nonneg _) ht 2
    _ < (0.111 : ℝ)*0.111*0.111 := by norm_num
    _ ≤ a*b*c := mul_le_mul hab hc (by norm_num) (by linarith)

/-- A rotation estimate with a sum-of-squares certificate. -/
theorem rotation (x y A B : ℝ) (unit : x^2 + y^2 = 1) :
    x^2*A^2/2 + y^2*B^2/2 + 2*x*y*A*B ≤ 3*(A^2+B^2)/4 := by
  have h := congrArg (fun t => t * (A^2+B^2)) unit
  linarith only [h, sq_nonneg (x*A-y*B), sq_nonneg (x*B-y*A)]

end Inside518.Certificate

#print axioms Inside518.Certificate.noProperPart
#print axioms Inside518.Certificate.traceBudget
#print axioms Inside518.Certificate.strongPair
#print axioms Inside518.Certificate.weakPair
#print axioms Inside518.Certificate.rankBound
#print axioms Inside518.Certificate.tripleGap
#print axioms Inside518.Certificate.rotation
