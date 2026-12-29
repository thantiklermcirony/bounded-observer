import Mathlib

/-! Algebra of the two arms, finite-read error accumulation and propagation. -/
namespace Reader383
open Real
noncomputable section

theorem pairCancel (n d l r : ℝ) (hd : 0 < d)
    (h : (n+d)*l = (n-d)*r) : n*(l-r)/d = -(l+r) := by
  rw [div_eq_iff hd.ne']
  linarith

theorem port1 (m g U : ℂ) (matchPort : U+g*m = 0) :
    (-Complex.I+U+g*m+Complex.I, Complex.I-Complex.I, -U-g*m)
       = ((0:ℂ),0,0) := by
  rw [show U = -g*m by linear_combination matchPort]
  refine Prod.ext ?_ (Prod.ext ?_ ?_) <;> simp only <;> ring

theorem port2 (d g : ℂ) (matchPort : g*d = -2*Complex.I) :
    (Complex.I+g*d+Complex.I, -Complex.I-g*d-Complex.I)
       = ((0:ℂ),0) := by
  rw [matchPort]
  refine Prod.ext ?_ ?_ <;> simp only <;> ring

theorem comparison {E : Type*} [MetricSpace E]
    (x z : ℕ → E) (U : ℕ → E → E) (r : ℕ → ℝ)
    (unit : ∀ j a b, dist (U j a) (U j b) ≤ dist a b)
    (advance : ∀ j, x (j+1) = U j (x j))
    (err : ∀ j, dist (U j (z j)) (z (j+1)) ≤ r j)
    (n : ℕ) :
    dist (x n) (z n) ≤ dist (x 0) (z 0) + ∑ j ∈ Finset.range n, r j := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [advance, Finset.sum_range_succ, ← add_assoc]
    exact (dist_triangle _ (U n (z n)) _).trans
      (add_le_add ((unit n _ _).trans ih) (err n))

theorem loss (a b c f s : ℝ) (h : b ≤ c) (p : 0 ≤ a) :
    a*b + a*(1-s)*b + s*(1+a*b) + f ≤ s+2*a*c+f := by
  linarith only [mul_le_mul_of_nonneg_left h p]

theorem failure (s k a e q : ℝ) (h : s ≤ e/2) (j : k*a ≤ e/2)
    (hq : 0 ≤ q) (bound : q ≤ s+k*a) : q^2 ≤ e^2 := by
  exact pow_le_pow_left₀ hq (by linarith) 2

theorem repeatedSize (f : ℕ → ℝ) (s c : ℝ)
    (cap : f 0 ≤ c) (nonneg : ∀ i, 0 ≤ f i)
    (each : ∀ i, s ≤ f i - f (i+1)) (n : ℕ) :
    n*s ≤ c := by
  have h : ∑ _j ∈ Finset.range n, s ≤ ∑ j ∈ Finset.range n, (f j - f (j+1)) :=
    Finset.sum_le_sum (fun j _ => each j)
  rw [Finset.sum_range_sub', Finset.sum_const, Finset.card_range, nsmul_eq_mul] at h
  linarith [nonneg n]

theorem travel (d : ℕ → ℝ → ℝ) (c : ℝ) (hc : 0 ≤ c)
    (base : ∀ t : ℝ, 0 ≤ t → d 0 t ≤ 1)
    (smooth : ∀ n, Continuous (d n))
    (recursion : ∀ n t, 0 ≤ t → d (n+1) t ≤ c * ∫ s in (0:ℝ)..t, d n s)
    (n : ℕ) (t : ℝ) (ht : 0 ≤ t) :
    d n t ≤ c^n * t^n / n.factorial := by
  induction n generalizing t with
  | zero => simpa using base t ht
  | succ n ih =>
    have hm : (∫ s in (0:ℝ)..t, d n s) ≤
        ∫ s in (0:ℝ)..t, (c^n / (n.factorial:ℝ)) * s^n := by
      refine intervalIntegral.integral_mono_on ht
        ((smooth n).intervalIntegrable _ _) ((by fun_prop : Continuous
        (fun s : ℝ => (c^n / (n.factorial:ℝ)) * s^n)).intervalIntegrable _ _) ?_
      intro s hs
      exact (ih s hs.1).trans_eq (by ring)
    refine (recursion n t ht).trans ((mul_le_mul_of_nonneg_left hm hc).trans_eq ?_)
    rw [intervalIntegral.integral_const_mul, integral_pow, zero_pow (Nat.succ_ne_zero n),
      sub_zero, Nat.factorial_succ]
    push_cast
    have hp : (0:ℝ) < n.factorial := by positivity
    field_simp
    ring

end
end Reader383
#print axioms Reader383.pairCancel
#print axioms Reader383.port1
#print axioms Reader383.port2
#print axioms Reader383.comparison
#print axioms Reader383.loss
#print axioms Reader383.failure
#print axioms Reader383.repeatedSize
#print axioms Reader383.travel
