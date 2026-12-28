import Mathlib.RingTheory.RootsOfUnity.PrimitiveRoots
import Mathlib.Analysis.Complex.Basic

/-!
R344. Exact endpoint extraction by finite phase averaging.

The exponents have already been shifted into [0,L]. Both endpoints
are multiples of L, and the sampling deliberately keeps both. The
coefficients and sector data are inputs. There is no assumption of
independence among the summands.
-/

namespace Filter344

open Finset

variable {ι : Type*} [Fintype ι] {L : ℕ} {ζ : ℂ}

/-- The unnormalized sum for a single shifted exponent. -/
theorem phase_sum (h : IsPrimitiveRoot ζ L) {n : ℕ} (hn : n ≤ L) :
    ∑ j ∈ range L, (ζ ^ n) ^ j = if n = 0 ∨ n = L then (L : ℂ) else 0 := by
  split
  · next he =>
      rcases he with hz | ht
      · simp [hz]
      · simp [ht, h.pow_eq_one]
  · next he =>
      have ne : ζ ^ n ≠ 1 := by
        intro hv
        have hl := Nat.le_of_dvd (by omega : 0 < n) ((h.pow_eq_one_iff_dvd n).mp hv)
        omega
      have eq : (ζ ^ n) ^ L = 1 := by
        rw [← pow_mul, Nat.mul_comm, pow_mul, h.pow_eq_one, one_pow]
      refine (mul_eq_zero.mp ?_).resolve_right (sub_ne_zero.mpr ne)
      rw [geom_sum_mul, eq, sub_self]

/-- Average over L samples, with no assumption on the number of terms. -/
noncomputable def reading (L : ℕ) (ζ : ℂ) (n : ι → ℕ) (a : ι → ℂ) : ℂ :=
  (∑ j ∈ range L, ∑ k, a k * (ζ ^ n k) ^ j) / (L : ℂ)

/-- All and only contributions at exponents 0 and L survive. -/
theorem endpoints (hL : 0 < L) (h : IsPrimitiveRoot ζ L)
    (n : ι → ℕ) (a : ι → ℂ) (hn : ∀ k, n k ≤ L) :
    reading L ζ n a = ∑ k ∈ univ.filter (fun k => n k = 0 ∨ n k = L), a k := by
  have hnz : (L : ℂ) ≠ 0 := by exact_mod_cast hL.ne'
  rw [reading, sum_comm, div_eq_iff hnz, sum_filter, sum_mul]
  refine sum_congr rfl ?_
  intro k _
  rw [← mul_sum, phase_sum h (hn k)]
  split <;> simp

/-- Unique extremes give exactly two terms, even with repeated interior exponents. -/
theorem two_terms (hL : 0 < L) (h : IsPrimitiveRoot ζ L)
    (n : ι → ℕ) (a : ι → ℂ) (hn : ∀ k, n k ≤ L)
    (x y : ι) (h0 : ∀ k, n k = 0 ↔ k = x) (h1 : ∀ k, n k = L ↔ k = y) :
    reading L ζ n a = a x + a y := by
  classical
  have hxy : x ≠ y := by
    intro he
    have hx := (h0 x).mpr rfl
    have hy := (h1 x).mpr he
    omega
  have e : univ.filter (fun k => n k = 0 ∨ n k = L) = {x, y} := by
    ext k
    simp [h0 k, h1 k]
  rw [endpoints hL h n a hn, e, sum_pair hxy]

/-- For two sector counts, the real reading equals twice the common
real endpoint weight. The upper bounds may be different. -/
theorem sector_sum {M N : ℕ} (hL : 0 < M + N) (h : IsPrimitiveRoot ζ (M + N))
    (r s : ι → ℕ) (a : ι → ℂ) (hr : ∀ k, r k ≤ M) (hs : ∀ k, s k ≤ N)
    (x y : ι) (h0 : ∀ k, r k = 0 ∧ s k = 0 ↔ k = x)
    (h1 : ∀ k, r k = M ∧ s k = N ↔ k = y)
    (P : ℝ) (hx : (a x).re = P) (hy : (a y).re = P) :
    (reading (M + N) ζ (fun k => r k + s k) a).re = 2 * P := by
  have hz : ∀ k, r k + s k = 0 ↔ k = x := by
    intro k
    rw [← h0 k]
    omega
  have ht : ∀ k, r k + s k = M + N ↔ k = y := by
    intro k
    rw [← h1 k]
    have := hr k
    have := hs k
    omega
  rw [two_terms hL h _ a (fun k => Nat.add_le_add (hr k) (hs k)) x y hz ht,
    Complex.add_re, hx, hy, two_mul]

/-- When the two measured joint weights differ by the real part of
the shifted signal at each sample, their mean difference extracts
the real part of the endpoint sum. -/
theorem real_readings (hL : 0 < L) (h : IsPrimitiveRoot ζ L)
    (n : ι → ℕ) (a : ι → ℂ) (hn : ∀ k, n k ≤ L)
    (p q : ℕ → ℝ)
    (hp : ∀ j ∈ range L, p j - q j = (∑ k, a k * (ζ ^ n k) ^ j).re) :
    (∑ j ∈ range L, (p j - q j)) / (L : ℝ) =
      ∑ k ∈ univ.filter (fun k => n k = 0 ∨ n k = L), (a k).re := by
  have e := congrArg Complex.re (endpoints hL h n a hn)
  rw [reading, Complex.div_natCast_re, Complex.re_sum, Complex.re_sum] at e
  rw [sum_congr rfl hp]
  exact e

#print axioms phase_sum
#print axioms endpoints
#print axioms two_terms
#print axioms sector_sum
#print axioms real_readings

end Filter344
