import Mathlib

namespace Common
open Finset

/-- If two phase classes occur, every label differs from a label present in the set. -/
theorem other_class {ι κ : Type*} (R : Finset ι) (phase : ι → κ)
    (mixed : ∃ a ∈ R, ∃ b ∈ R, phase a ≠ phase b)
    (i : ι) : ∃ j ∈ R, phase i ≠ phase j := by
  obtain ⟨a, ha, b, hb, hab⟩ := mixed
  by_cases h : phase i = phase a
  · exact ⟨b, hb, h.symm ▸ hab⟩
  · exact ⟨a, ha, h⟩

/-- Distinct phase labels give edges. The whole nonconstant set has diameter at most two. -/
theorem diameter_two {ι κ : Type*} (R : Finset ι) (phase : ι → κ) (d : ι → ι → ℕ)
    (tri : ∀ i k j, d i j ≤ d i k + d k j)
    (mixed : ∃ a ∈ R, ∃ b ∈ R, phase a ≠ phase b)
    (edge : ∀ i ∈ R, ∀ j ∈ R, phase i ≠ phase j → d i j ≤ 1)
    (i j : ι) (hi : i ∈ R) (hj : j ∈ R) : d i j ≤ 2 := by
  by_cases h : phase i = phase j
  · obtain ⟨k, hk, hik⟩ := other_class R phase mixed i
    have hkj : phase k ≠ phase j := fun e => hik (h.trans e.symm)
    exact (tri i k j).trans (Nat.add_le_add (edge i hi k hk hik) (edge k hk j hj hkj))
  · exact (edge i hi j hj h).trans (by decide)

/-- Two phase sets through a common pivot can produce a new edge of length at most four. -/
theorem diameter_four {ι κ : Type*} (R S : Finset ι) (f g : ι → κ) (d : ι → ι → ℕ)
    (tri : ∀ i k j, d i j ≤ d i k + d k j)
    (mf : ∃ a ∈ R, ∃ b ∈ R, f a ≠ f b)
    (mg : ∃ a ∈ S, ∃ b ∈ S, g a ≠ g b)
    (ef : ∀ i ∈ R, ∀ j ∈ R, f i ≠ f j → d i j ≤ 1)
    (eg : ∀ i ∈ S, ∀ j ∈ S, g i ≠ g j → d i j ≤ 1)
    (i k j : ι) (hi : i ∈ R) (hk : k ∈ R) (hk' : k ∈ S) (hj : j ∈ S) :
    d i j ≤ 4 := by
  exact (tri i k j).trans (Nat.add_le_add (diameter_two R f d tri mf ef i k hi hk)
    (diameter_two S g d tri mg eg k j hk' hj))

/-- The alternating product on a square is multiplicative. -/
theorem square_product {K : Type*} [CommGroup K] (a b c d w x y z : K) :
    ((a*w)*(d*z))/((b*x)*(c*y)) = ((a*d)/(b*c))*((w*z)/(x*y)) := by
  simp only [div_eq_mul_inv, mul_inv_rev]
  ac_rfl

/-- A nontrivial alternating product requires at least one of the four ratios to differ. -/
theorem quarter {K : Type*} [Group K] [DecidableEq K] (a b c d : K) (h : a*d ≠ b*c) :
    (1:ℝ)/4 ≤ ((if a = 1 then 0 else 1) + (if b = 1 then 0 else 1) +
      (if c = 1 then 0 else 1) + (if d = 1 then 0 else 1))/4 := by
  split_ifs with ha hb hc hd <;> norm_num
  exact h (by rw [ha, hb, hc, hd])

/-- Multiplication by a common phase cannot erase both unequal labels. -/
theorem half_per_square {K : Type*} [Group K] (z a b : K) (h : a ≠ b)
    (p q r s : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (hr : 0 ≤ r) (hs : 0 ≤ s)
    (ha : z*a ≠ 1 → 1/4 ≤ p ∧ 1/4 ≤ q) (hb : z*b ≠ 1 → 1/4 ≤ r ∧ 1/4 ≤ s) :
    1/2 ≤ p + q + r + s := by
  by_cases e : z*a = 1
  · obtain ⟨u,v⟩ := hb (fun t => h (mul_left_cancel (e.trans t.symm)))
    linarith
  · obtain ⟨u,v⟩ := ha e
    linarith

/-- Four vertices of a parallelogram lie on the complex unit circle. -/
theorem circle_orthogonal (x y a b c d : ℝ)
    (h0 : x^2+y^2=1) (h1 : (x+a)^2+(y+b)^2=1)
    (h2 : (x+c)^2+(y+d)^2=1) (h3 : (x+a+c)^2+(y+b+d)^2=1) :
    a*c+b*d=0 := by
  linear_combination h0/2 - h1/2 - h2/2 + h3/2

/-- Two nonzero orthogonal increments have nonzero determinant. -/
theorem independent_pair (a b c d : ℝ) (hu : 0 < a^2+b^2) (hv : 0 < c^2+d^2)
    (ho : a*c+b*d=0) : a*d-b*c ≠ 0 := by
  have eq : (a*d-b*c)^2 = (a^2+b^2)*(c^2+d^2) := by
    linear_combination -(a*c+b*d)*ho
  have pos : 0 < (a*d-b*c)^2 := eq.symm ▸ mul_pos hu hv
  exact fun h => by rw [h] at pos; norm_num at pos

/-- At most two nonzero increments in a pairwise orthogonal family in the plane. -/
theorem two_increments {ι : Type*} (s : Finset ι) (x y : ι → ℝ)
    (nz : ∀ i ∈ s, 0 < x i ^ 2 + y i ^ 2)
    (orth : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → x i*x j + y i*y j = 0) :
    s.card ≤ 2 := by
  by_contra! h
  obtain ⟨a,b,c,ha,hb,hc,hab,hac,hbc⟩ := two_lt_card_iff.mp h
  have det := independent_pair _ _ _ _ (nz a ha) (nz b hb) (orth a ha b hb hab)
  have hx : (x a*y b - y a*x b)*x c = 0 := by
    linear_combination y b * (orth a ha c hc hac) - y a * (orth b hb c hc hbc)
  have hy : (x a*y b - y a*x b)*y c = 0 := by
    linear_combination x a * (orth b hb c hc hbc) - x b * (orth a ha c hc hac)
  have pos := nz c hc
  rw [(mul_eq_zero.mp hx).resolve_left det, (mul_eq_zero.mp hy).resolve_left det] at pos
  norm_num at pos

/-- Capacity of one additive slice, given its unit-modulus corners. -/
theorem slice_capacity {ι : Type*} (s : Finset ι) (x y : ι → ℝ) (a b : ℝ)
    (nz : ∀ i ∈ s, 0 < x i ^ 2 + y i ^ 2)
    (base : a^2 + b^2 = 1)
    (single : ∀ i ∈ s, (a+x i)^2 + (b+y i)^2 = 1)
    (pair : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → (a+x i+x j)^2 + (b+y i+y j)^2 = 1) :
    s.card ≤ 2 := by
  apply two_increments s x y nz
  intro i hi j hj hij
  exact circle_orthogonal _ _ _ _ _ _ base (single i hi) (single j hj) (pair i hi j hj hij)

/-- Average over the exterior settings for one fixed flip. -/
theorem row_capacity {σ ρ : Type*} [DecidableEq ρ] (Ω : Finset σ) (R : Finset ρ)
    (w : σ → ℝ) (active : σ → Finset ρ) (hw : ∀ s ∈ Ω, 0 ≤ w s)
    (total : ∑ s ∈ Ω, w s = 1) (cap : ∀ s ∈ Ω, (active s).card ≤ 2) :
    ∑ r ∈ R, ∑ s ∈ Ω, w s * (if r ∈ active s then 1 else 0) ≤ 2 := by
  rw [sum_comm]
  calc
    _ ≤ ∑ s ∈ Ω, w s * 2 := by
      apply sum_le_sum
      intro s hs
      rw [← mul_sum]
      apply mul_le_mul_of_nonneg_left _ (hw s hs)
      rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one]
      have sub : R.filter (fun r => r ∈ active s) ⊆ active s :=
        fun _ hr => (mem_filter.mp hr).2
      exact_mod_cast (card_le_card sub).trans (cap s hs)
    _ = 2 := by rw [← sum_mul, total, one_mul]

/-- Each flip spends at most two, while each square needs at least one half. -/
theorem square_budget {ι ρ : Type*} (V : Finset ι) (R : Finset ρ) (f : ι → ρ → ℝ)
    (row : ∀ i ∈ V, ∑ r ∈ R, f i r ≤ 2)
    (col : ∀ r ∈ R, 1/2 ≤ ∑ i ∈ V, f i r) : R.card ≤ 4 * V.card := by
  have hu : ∑ i ∈ V, ∑ r ∈ R, f i r ≤ (V.card:ℝ)*2 := by
    simpa only [sum_const, nsmul_eq_mul] using sum_le_sum row
  have hl : (R.card:ℝ)*(1/2) ≤ ∑ r ∈ R, ∑ i ∈ V, f i r := by
    simpa only [sum_const, nsmul_eq_mul] using sum_le_sum col
  rw [sum_comm] at hl
  have t : (R.card:ℝ) ≤ 4 * (V.card:ℝ) := by linarith
  exact_mod_cast t

end Common
#print axioms Common.other_class
#print axioms Common.diameter_two
#print axioms Common.diameter_four
#print axioms Common.square_product
#print axioms Common.quarter
#print axioms Common.half_per_square
#print axioms Common.circle_orthogonal
#print axioms Common.independent_pair
#print axioms Common.two_increments
#print axioms Common.slice_capacity
#print axioms Common.row_capacity
#print axioms Common.square_budget
