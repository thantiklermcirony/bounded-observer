import Mathlib
open Polynomial Finset Complex
noncomputable section
namespace Blind

def prodRoots : List ℂ → Polynomial ℂ
  | [] => 1
  | a::L => (X - C a)*prodRoots L

theorem vanish (L : List ℂ) (z : ℂ) (hz : z ∈ L) : (prodRoots L).eval z = 0 := by
  induction L with
  | nil => simp at hz
  | cons a L ih =>
    rcases List.mem_cons.mp hz with e|e
    · simp [prodRoots,e]
    · simp [prodRoots,ih e]

theorem leading (L : List ℂ) : (prodRoots L).Monic ∧ (prodRoots L).natDegree = L.length := by
  induction L with
  | nil => simp [prodRoots]
  | cons a L ih =>
    rw [prodRoots]
    refine ⟨(monic_X_sub_C a).mul ih.1,?_⟩
    rw [natDegree_mul (monic_X_sub_C a).ne_zero ih.1.ne_zero,natDegree_X_sub_C,
      ih.2,List.length_cons,Nat.add_comm]

theorem bound (L : List ℂ) (hu : ∀ z ∈ L, ‖z‖=1) (k : ℕ) :
    ‖(prodRoots L).coeff k‖ ≤ (L.length.choose k : ℝ) := by
  induction L generalizing k with
  | nil => cases k <;> simp [prodRoots,Polynomial.coeff_one]
  | cons a L ih =>
    have ha := hu a (by simp)
    have hi := ih (fun z hz => hu z (by simp [hz]))
    rw [prodRoots,sub_mul,coeff_sub,coeff_C_mul,List.length_cons]
    cases k with
    | zero =>
      rw [coeff_X_mul_zero,zero_sub,norm_neg,norm_mul,ha,one_mul]
      simpa using hi 0
    | succ k =>
      rw [coeff_X_mul,Nat.choose_succ_succ,Nat.cast_add]
      apply (norm_sub_le _ _).trans
      rw [norm_mul,ha,one_mul]
      exact add_le_add (hi k) (hi (k+1))

theorem kill {h : ℕ} {ξ : ℂ} (root : IsPrimitiveRoot ξ h)
    {k : ℕ} (hk : 0 < k) (lt : k < h) :
    (∑ i ∈ range h, (ξ ^ k)^i) = 0 := by
  have a := geom_sum_mul (ξ^k) h
  have b : (ξ^k)^h = 1 := by rw [←pow_mul,Nat.mul_comm,pow_mul,root.pow_eq_one,one_pow]
  rw [b,sub_self] at a
  exact (mul_eq_zero.mp a).resolve_right (sub_ne_zero.mpr
    (root.pow_ne_one_of_pos_of_lt hk.ne' lt))

def gap (h : ℕ) (c : ℕ → ℂ) (a d : ℝ) (z : ℂ) :=
  a + (∑ j ∈ range (h-1), (c j * z^(j+1)).re) - 2*d*(z^h).re

theorem average {h : ℕ} {ξ : ℂ} (root : IsPrimitiveRoot ξ h)
    (c : ℕ → ℂ) (a d : ℝ) (y : ℂ) :
    (∑ i ∈ range h, gap h c a d (y * ξ^i)) = (h:ℝ)*(a-2*d*(y^h).re) := by
  have zero (j : ℕ) (hj : j ∈ range (h-1)) :
      (∑ i ∈ range h, (c j * (y * ξ^i)^(j+1)).re) = 0 := by
    have e (i : ℕ) : c j * (y * ξ^i)^(j+1) = c j * y^(j+1) * (ξ^(j+1))^i := by
      rw [mul_pow,←pow_mul,←pow_mul ξ,Nat.mul_comm i, mul_assoc]
    simp_rw [e]
    rw [←Complex.re_sum,←Finset.mul_sum,kill root (by omega)
      (by have := mem_range.mp hj; omega),mul_zero,zero_re]
  have t (i : ℕ) : (y * ξ^i)^h = y^h := by
    rw [mul_pow,←pow_mul,Nat.mul_comm,pow_mul,root.pow_eq_one,one_pow,mul_one]
  simp only [gap,t,sum_sub_distrib,sum_add_distrib]
  rw [Finset.sum_comm (f:=fun i j => (c j * (y * ξ^i)^(j+1)).re),
      Finset.sum_eq_zero zero]
  simp [mul_sub]

theorem forced {h : ℕ} (hh : 0<h) {ξ y : ℂ} (root : IsPrimitiveRoot ξ h)
    (hy : y^h = -1) (c : ℕ → ℂ) (a d : ℝ)
    (positive : ∀ i ∈ range h, 0 ≤ gap h c a d (ξ^i)) :
    ∃ i ∈ range h, 4*d ≤ gap h c a d (y * ξ^i) := by
  have v := average root c a d 1
  simp only [one_mul,one_pow,one_re,mul_one] at v
  have s := Finset.sum_nonneg positive
  rw [v] at s
  have w := average root c a d y
  rw [hy,neg_re,one_re] at w
  by_contra! hn
  have z := Finset.sum_lt_sum_of_nonempty (Finset.nonempty_range_iff.mpr hh.ne') hn
  rw [w,sum_const,card_range,nsmul_eq_mul] at z
  linarith

end Blind
#print axioms Blind.vanish
#print axioms Blind.leading
#print axioms Blind.bound
#print axioms Blind.kill
#print axioms Blind.average
#print axioms Blind.forced
