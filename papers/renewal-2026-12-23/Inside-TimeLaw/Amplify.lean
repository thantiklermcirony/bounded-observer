import Mathlib
namespace Amplify

/-- x is one minus squared fidelity. Repetition is independent. -/
noncomputable def loss (n : ℕ) (x : ℝ) := 1-(1-x)^n

theorem upper {x : ℝ} (h : x≤1) (n : ℕ) : loss n x ≤ n*x := by
  have a := one_add_mul_le_pow (show -2 ≤ -x by linarith) n
  unfold loss
  rw [← sub_eq_add_neg] at a
  linarith

theorem detected {y : ℝ} (p : 0<y) (q : y≤1) {m : ℕ} (h : 1 ≤ m*y) :
    1/2 ≤ loss m y := by
  have a : 2 ≤ (1+y)^m := by
    linarith [one_add_mul_le_pow (show -2 ≤ y by linarith) m]
  have b : (1+y)^m*(1-y)^m ≤ 1 := by
    rw [← mul_pow]
    exact pow_le_one₀ (mul_nonneg (by linarith) (by linarith)) (by nlinarith)
  have c := mul_le_mul_of_nonneg_right a (pow_nonneg (show 0≤1-y by linarith) m)
  unfold loss
  linarith

theorem ratio {x y e : ℝ} (px : 0≤x) (hx : x≤1) (hy : y≤1) (pe : 0<e)
    (test : ∀ m : ℕ, loss m x < e → loss m y < 1/2) :
    y ≤ 2/e*x := by
  by_cases py : 0<y
  · let m := ⌈1/y⌉₊
    have ml : 1 ≤ m*y := (div_le_iff₀ py).mp (Nat.le_ceil _)
    have mu : (m:ℝ)*y ≤ 2 := by
      have z : (m:ℝ) < 1/y+1 := Nat.ceil_lt_add_one (by positivity)
      have a := (lt_div_iff₀ py).mp (show (m:ℝ)-1 < 1/y by linarith)
      linarith
    have d : e ≤ loss m x := le_of_not_gt fun a =>
       (not_lt_of_ge (detected py hy ml)) (test m a)
    have z := mul_le_mul_of_nonneg_right (d.trans (upper hx m)) py.le
    field_simp
    nlinarith [mul_le_mul_of_nonneg_right mu px]
  · exact (le_of_not_gt py).trans (by positivity)

theorem rare {p q c : ℝ} (hp : 0<p)
    (test : ∀ n : ℕ, q^n ≤ c*p^n) : q ≤ p := by
  by_contra! h
  have gt : 1 < q/p := (one_lt_div hp).mpr h
  obtain ⟨n,hn⟩ := pow_unbounded_of_one_lt c gt
  rw [div_pow] at hn
  exact (not_lt_of_ge (test n)) ((lt_div_iff₀ (pow_pos hp n)).mp hn)

theorem marginal {I : Type} [Fintype I] (p q : I → ℝ) (c : ℝ)
    (hp : ∀ i, 0<p i) (total : ∑ i, p i = ∑ i, q i)
    (test : ∀ i, ∀ n : ℕ, q i^n ≤ c*p i^n) : p=q := by
  have le (i) := rare (hp i) (test i)
  funext i
  by_contra h
  exact (ne_of_lt (Finset.sum_lt_sum (s := Finset.univ) (fun i _ => le i)
    ⟨i,Finset.mem_univ _,lt_of_le_of_ne (le i) (Ne.symm h)⟩)) total.symm

end Amplify

#print axioms Amplify.upper
#print axioms Amplify.detected
#print axioms Amplify.ratio
#print axioms Amplify.rare
#print axioms Amplify.marginal
