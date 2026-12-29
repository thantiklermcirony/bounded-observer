import InsideKernel.Law
import Cycle

/-! A capacity inequality in the original return words. -/
namespace Exchange364
open InsideKernel.Reconstruction
open scoped ComplexOrder
noncomputable section
variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}

def mass (W : M → ℂ) (x : M) : ℝ := (W (star x * x)).re

theorem single (law : Law W) (x : M) : 0 ≤ W (star x * x) := by
  have h := law 1 1 (fun _ => 1) (fun _ _ => x) (fun _ => 1)
  simpa only [Fin.sum_univ_one, inv_one, mul_one, one_mul, side_one,
    Fin.prod_univ_one, star_one] using h

theorem positive (law : Law W) (x : M) : 0 ≤ mass W x :=
  (Complex.nonneg_iff.mp (single law x)).1

/-- Antisymmetrize two paths. The cross terms weigh their joining. -/
theorem exchange (law : Law W) (x y : M) :
    mass W (x * y) ≤ mass W x * mass W y := by
  have h := law.two 2 ![1, Equiv.swap 0 1] (fun _ => ![x, star y]) ![1, -1]
  have s2 : (Equiv.swap (0 : Fin 2) 1) * (Equiv.swap (0 : Fin 2) 1) = 1 :=
    Equiv.swap_mul_self _ _
  simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.cons_val_fin_one, inv_one, mul_one, one_mul, Equiv.swap_inv, s2, side_one,
    side_swap, Fin.prod_univ_two, Equiv.Perm.one_apply, Equiv.swap_apply_left,
    Equiv.swap_apply_right, star_one, star_star, star_neg] at h
  have xy : W (y * star y * (star x * x)) = W (star (x * y) * (x * y)) := by
    rw [mul_assoc, law.start y, star_mul]
    simp only [mul_assoc]
  rw [law.start (star x * x) (y * star y), xy,law.start y (star y)] at h
  simp only [neg_one_mul, neg_neg, one_mul] at h
  have hh := (Complex.nonneg_iff.mp h).1
  unfold mass
  have im : (W (star x * x)).im = 0 := (Complex.nonneg_iff.mp (single law x)).2.symm
  simp only [Complex.add_re, Complex.mul_re, Complex.neg_re, im, zero_mul, mul_zero] at hh
  linarith

variable {I : Type*} [Fintype I]

def resolved (W : M → ℂ) (p : I → M) : Prop :=
  ∀ g, ∑ b, mass W (p b * g) = mass W g

theorem conserve (p : I → M) (u : M) (res : resolved W p)
    (iso : star u * u = 1) (a : I) :
    ∑ b, mass W (p b * (u * p a)) = mass W (p a) := by
  rw [res]
  have e : star (u * p a) * (u * p a) = star (p a) * p a := by
    rw [star_mul, mul_assoc, ← mul_assoc (star u), iso, one_mul]
  unfold mass
  rw [e]

omit [Fintype I] in
theorem capacity (law : Law W) (p : I → M) (u : M)
    (a b : I) (g : M) (inside : p a * g = g) :
    mass W (p b * (u * g)) ≤ mass W (p b * (u * p a)) * mass W g := by
  simpa only [mul_assoc,inside] using exchange law (p b * (u * p a)) g

theorem whole (law : Law W) (x : M) (sharp : star x * x = x) :
    ∃ m : ℕ, mass W x = m := by
  obtain ⟨m,hm⟩ := law.share_whole sharp
  exact ⟨m,by simp [mass,sharp,hm]⟩

open Finset
theorem widths (law : Law W) (p : I → M) (res : resolved W p)
    (sharp : ∀ a, star (p a) * p a = p a) :
    ∃ m : I → ℕ, (∀ a, mass W (p a) = m a) ∧
      (↑(∑ a, m a) : ℝ) = (W 1).re := by
  choose m hm using fun a => whole law (p a) (sharp a)
  refine ⟨m, hm, ?_⟩
  rw [Nat.cast_sum]
  simp_rw [← hm]
  have h := res 1
  simp only [mul_one] at h
  simpa only [mass, star_one, mul_one] using h

theorem deficit (m n : I → ℕ) (small : ∑ a, m a ≤ ∑ a, n a)
    (wrong : m ≠ n) : ∃ a, m a < n a := by
  by_contra! h
  obtain ⟨a,ha⟩ := Function.ne_iff.mp wrong
  exact small.not_gt (sum_lt_sum (s := univ) (f := n) (g := m) (fun j _ => h j)
    ⟨a,mem_univ _, lt_of_le_of_ne (h a) (Ne.symm ha)⟩)

def rate (W : M → ℂ) (p : I → M) (u g : M) (b : I) :=
  mass W (p b * (u * g)) / mass W g

theorem lap (law : Law W) (p : I → M) (u : M) (res : resolved W p)
    (iso : star u * u = 1) (a : I) {n : ℕ} (hn : 0 < n)
    (f : Fin n → I) (inject : Function.Injective f) (g : Fin n → M)
    (supported : ∀ i, p a * g i = g i) :
    ∏ i, rate W p u (g i) (f i) ≤ (mass W (p a) / n) ^ n := by
  classical
  apply Cycle364.budget hn
  · exact fun i => div_nonneg (positive law _) (positive law _)
  calc
    _ ≤ ∑ i, mass W (p (f i) * (u * p a)) := by
      refine sum_le_sum fun i _ => ?_
      unfold rate
      by_cases h : 0 < mass W (g i)
      · exact (div_le_iff₀ h).mpr (capacity law p u a (f i) (g i) (supported i))
      · rw [le_antisymm (not_lt.mp h) (positive law _), div_zero]
        exact positive law _
    _ ≤ ∑ b, mass W (p b * (u * p a)) := by
      let C := fun b => mass W (p b * (u * p a))
      change ∑ i, C (f i) ≤ ∑ b, C b
      rw [← sum_image inject.injOn]
      exact sum_le_sum_of_subset_of_nonneg (subset_univ _) fun b _ _ => positive law _
    _ = _ := conserve p u res iso a

/-- Direct physical interface in return words. The link from observed outcomes
to these ratios is stated as a step inequality for survival probabilities. -/
theorem law_trial (law : Law W) (p : I → M) (u : M) (res : resolved W p)
    (iso : star u * u = 1) (sharp : ∀ a, star (p a) * p a = p a)
    (n : I → ℕ) (visits : ∀ a, n a = 1 ∨ n a = 2 ∨ n a = 3)
    (small : (W 1).re ≤ ↑(∑ a, n a))
    (wrong : ∃ a, mass W (p a) ≠ ↑(n a))
    (f : (a : I) → Fin (n a) → I) (inj : ∀ a, Function.Injective (f a))
    (g : ℕ → (a : I) → Fin (n a) → M)
    (support : ∀ k a i, p a * g k a i = g k a i)
    (S : ℕ → ℝ) (h0 : S 0 ≤ 1) (nn : ∀ k, 0 ≤ S k)
    (chain : ∀ k < 12, ∀ a, S (k+1) ≤ S k * ∏ i, rate W p u (g k a i) (f a i)) :
    S 12 < 458 / 1000000000 := by
  obtain ⟨m, hm, size⟩ := widths law p res sharp
  have le : ∑ a, m a ≤ ∑ a, n a := by exact_mod_cast size.le.trans small
  have diff : m ≠ n := by
    intro eq
    obtain ⟨a,bad⟩ := wrong
    exact bad (by rw [hm,eq])
  obtain ⟨a,ha⟩ := deficit m n le diff
  apply Cycle364.twelve S h0
  intro k hk
  apply (chain k hk a).trans
  apply mul_le_mul_of_nonneg_left _ (nn k)
  have z := lap law p u res iso a (Nat.zero_le _ |>.trans_lt ha) (f a) (inj a)
    (g k a) (support k a)
  rw [hm] at z
  exact z.trans (Cycle364.shortfall _ _ (visits a) ha)

#print axioms single
#print axioms positive
#print axioms exchange
#print axioms conserve
#print axioms capacity
#print axioms whole
#print axioms widths
#print axioms deficit
#print axioms lap
#print axioms law_trial

end
end Exchange364
