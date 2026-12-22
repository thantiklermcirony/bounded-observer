import Tree

namespace ReadBudget
open Finset
noncomputable section

/-- M candidate records, J proxy states. E j i is the probability of
    guessing i on proxy j. Includes an optional inconclusive output. -/
theorem count {M J : ℕ} (classOf : Fin M → Fin J)
    (correct : Fin M → ℝ) (E : Fin J → Fin M → ℝ) (err : ℝ)
    (nonneg : ∀ j i, 0 ≤ E j i)
    (mass : ∀ j, ∑ i, E j i ≤ 1)
    (near : ∀ i, correct i ≤ E (classOf i) i + err) :
    ∑ i, correct i ≤ (J:ℝ) + M*err := by
  have line : ∀ i, correct i ≤ (∑ j, E j i) + err := by
    intro i
    exact (near i).trans (add_le_add_left
      (single_le_sum (s := univ) (f := fun j => E j i)
        (fun j _ => nonneg j i) (mem_univ (classOf i))) _)
  calc
    _ ≤ ∑ i, ((∑ j, E j i) + err) := sum_le_sum fun i _ => line i
    _ = (∑ j, ∑ i, E j i) + M*err := by
      rw [sum_add_distrib,sum_comm]
      simp
    _ ≤ (∑ _j : Fin J, (1:ℝ)) + M*err := by
      gcongr
      exact mass _
    _ = _ := by simp

/-- Accuracy against a pure state proxy. x is the Bloch radius, y the
    cosine of the angle, q its lifted height, f squared fidelity. -/
theorem near_boundary {x y q t f : ℝ} (hx : 0 ≤ x) (cap : x ≤ 1)
    (sphere : x^2 + q^2 = 1) (hq : q^2 ≤ t^2)
    (chord : 2-2*y ≤ t^2) (fid : 2*f = 1+x*y) :
    1-f ≤ 3*t^2/4 := by
  have e : x*(1-y) ≤ t^2/2 := by
    calc
      _ ≤ x*(t^2/2) := by gcongr; linarith
      _ ≤ 1*(t^2/2) := by gcongr
      _ = t^2/2 := by ring
  nlinarith [mul_nonneg hx (sub_nonneg.mpr cap)]

theorem accuracy {t f a : ℝ} {N : ℕ} (hf : 0 ≤ f) (hle : f ≤ 1)
    (proxy : 1-f ≤ 3*t^2/4) (bound : a^2 ≤ 1-f^N) (ht : 0 ≤ t) :
    a ≤ Real.sqrt N * t := by
  have h : a^2 ≤ (N:ℝ)*t^2 := by
    apply (bound.trans (TreeRecord.product_deficit hf hle N)).trans
    exact mul_le_mul_of_nonneg_left (by nlinarith [sq_nonneg t]) (by positivity)
  rw [← Real.sq_sqrt (Nat.cast_nonneg N : (0:ℝ) ≤ N), ← mul_pow] at h
  exact le_of_sq_le_sq h (by positivity)

/-- If correct weight at least p M and the best proxy error is p/2
    with C/t^k proxies, one obtains p M t^k ≤ 2 C. -/
theorem shift {p C t m j w : ℝ} {k : ℕ}
    (hp : p*m ≤ w) (bound : w ≤ j + m*(p/2))
    (cover : j*t^k ≤ C) (ht : 0 ≤ t) :
    p*m*t^k ≤ 2*C := by
  calc
    _ ≤ (2*j)*t^k := mul_le_mul_of_nonneg_right (by linarith) (by positivity)
    _ = 2*(j*t^k) := by ring
    _ ≤ 2*C := by linarith

theorem disk {p C m N : ℝ} (hN : 0 < N)
    (h : p*m*(p/(2*Real.sqrt N))^1 ≤ 2*C) :
    p^2*m ≤ 4*C*Real.sqrt N := by
  rw [pow_one, ← mul_div_assoc] at h
  have u := (div_le_iff₀ (by positivity : 0 < 2*Real.sqrt N)).mp h
  linarith

theorem ball {p C m N : ℝ} (hN : 0 < N)
    (h : p*m*(p/(2*Real.sqrt N))^2 ≤ 2*C) :
    p^3*m ≤ 8*C*N := by
  rw [div_pow,mul_pow,Real.sq_sqrt hN.le, ← mul_div_assoc] at h
  have u := (div_le_iff₀ (by positivity : 0 < (2:ℝ)^2*N)).mp h
  linarith

#print axioms count
#print axioms near_boundary
#print axioms accuracy
#print axioms shift
#print axioms disk
#print axioms ball
end
end ReadBudget
