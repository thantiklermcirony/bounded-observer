import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Power214
noncomputable section
open Polynomial Finset

-- Roots are real, with multiplicity. No choice of pairing is used in
-- forming any power sum from the measured monic product.
def moment (P : ℝ[X]) (k : ℕ) : ℝ := (P.roots.map (fun x => x^k)).sum

def q (a b x : ℝ) : ℝ := x^2 - a*x - b

def residual (P : ℝ[X]) (a b : ℝ) : ℝ :=
  moment P 4 - 2*a*moment P 3 + (a^2-2*b)*moment P 2 +
  2*a*b*moment P 1 + b^2*moment P 0

variable {I : Type*} [Fintype I]

def total (A B : I → ℝ) : ℝ[X] :=
  ∏ i, (X^2 - C (A i)*X - C (B i))

def rootList (r : I → ℝ) := (univ : Finset I).val.map r

theorem linear_roots (r : I → ℝ) :
    (∏ i, (X - C (r i))).roots = rootList r := by
  have h := roots_multiset_prod_X_sub_C (rootList r)
  simp only [rootList, Multiset.map_map, Function.comp_def] at h
  exact h

theorem split_total (r s : I → ℝ) :
    total (fun i => r i + s i) (fun i => -(r i*s i)) =
    (∏ i, (X - C (r i))) * (∏ i, (X - C (s i))) := by
  unfold total
  rw [← prod_mul_distrib]
  apply prod_congr rfl
  intro i _
  rw [map_add, map_neg, map_mul]
  ring

theorem total_roots (r s : I → ℝ) :
    (total (fun i => r i + s i) (fun i => -(r i*s i))).roots =
      rootList r + rootList s := by
  have hn (t : I → ℝ) : ∏ i, (X - C (t i)) ≠ 0 :=
    prod_ne_zero_iff.mpr (fun i _ => X_sub_C_ne_zero (t i))
  rw [split_total, roots_mul (mul_ne_zero (hn r) (hn s)), linear_roots, linear_roots]

theorem read_moment (r s : I → ℝ) (k : ℕ) :
    moment (total (fun i => r i + s i) (fun i => -(r i*s i))) k =
      ∑ i, ((r i)^k + (s i)^k) := by
  unfold moment
  rw [total_roots, Multiset.map_add, Multiset.sum_add, sum_add_distrib]
  simp only [rootList, Multiset.map_map, Function.comp_def]
  rfl

theorem count_roots (r s : I → ℝ) :
    moment (total (fun i => r i + s i) (fun i => -(r i*s i))) 0 =
      2*(Fintype.card I : ℝ) := by
  rw [read_moment]
  simp
  ring

theorem residual_squares (r s : I → ℝ) (a b : ℝ) :
    residual (total (fun i => r i + s i) (fun i => -(r i*s i))) a b =
      ∑ i, (q a b (r i)^2 + q a b (s i)^2) := by
  simp only [residual, read_moment, mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  unfold q
  ring

theorem residual_nonneg (r s : I → ℝ) (a b : ℝ) :
    0 ≤ residual (total (fun i => r i + s i) (fun i => -(r i*s i))) a b := by
  rw [residual_squares]
  exact sum_nonneg (fun i _ => add_nonneg (sq_nonneg _) (sq_nonneg _))

theorem residual_zero (r s : I → ℝ) (a b : ℝ) :
    residual (total (fun i => r i + s i) (fun i => -(r i*s i))) a b = 0 ↔
      ∀ i, q a b (r i) = 0 ∧ q a b (s i) = 0 := by
  rw [residual_squares, sum_eq_zero_iff_of_nonneg
    (fun i _ => add_nonneg (sq_nonneg _) (sq_nonneg _))]
  simp only [mem_univ, forall_true_left]
  apply forall_congr'
  intro i
  rw [add_eq_zero_iff_of_nonneg (sq_nonneg _) (sq_nonneg _), sq_eq_zero_iff, sq_eq_zero_iff]

theorem two_roots {r s a b : ℝ} (hrs : r ≠ s) :
    q a b r = 0 ∧ q a b s = 0 ↔ r+s = a ∧ -(r*s) = b := by
  unfold q
  constructor
  · rintro ⟨hr, hs⟩
    have h : (r-s)*(r+s-a) = 0 := by linarith only [hr, hs]
    have ha := sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr hrs))
    rw [← ha] at hr
    exact ⟨ha, by linarith only [hr]⟩
  · rintro ⟨rfl, rfl⟩
    constructor <;> ring

theorem exact_alignment (r s : I → ℝ) (hne : ∀ i, r i ≠ s i) (a b : ℝ) :
    residual (total (fun i => r i + s i) (fun i => -(r i*s i))) a b = 0 ↔
      ∀ i, r i + s i = a ∧ -(r i*s i) = b := by
  rw [residual_zero]
  exact forall_congr' (fun i => two_roots (hne i))

-- If A and B are the input coefficients, the two root equations
-- provide their sum and product identities without further normalization.
theorem identifies_factors (A B r s : I → ℝ) (hs : ∀ i, s i < 0) (hr : ∀ i, 0 < r i)
    (h : ∀ i, q (A i) (B i) (r i) = 0 ∧ q (A i) (B i) (s i) = 0) (a b : ℝ) :
    residual (total A B) a b = 0 ↔ ∀ i, A i = a ∧ B i = b := by
  have hne (i : I) : r i ≠ s i := ne_of_gt ((hs i).trans (hr i))
  have hpair (i : I) := (two_roots (hne i)).mp (h i)
  have ha : A = fun i => r i+s i := funext (fun i => (hpair i).1.symm)
  have hb : B = fun i => -(r i*s i) := funext (fun i => (hpair i).2.symm)
  rw [ha, hb]
  exact exact_alignment r s hne a b

-- For approximate agreement, recover the drift by subtraction and
-- the constant by interpolation at zero between opposite signed roots.
theorem stable_pair {r s a b δ m : ℝ} (hm : 0 < m) (hr : m ≤ r) (hs : m ≤ -s)
    (h1 : |q a b r| ≤ δ) (h2 : |q a b s| ≤ δ) :
    |r+s-a| ≤ δ/m ∧ |-(r*s)-b| ≤ δ := by
  have hg : 0 < r-s := by linarith
  have diff : (r+s-a)*(r-s) = q a b r - q a b s := by unfold q; ring
  have interp : (-(r*s)-b)*(r-s) = r*q a b s + (-s)*q a b r := by unfold q; ring
  constructor
  · have upper : |r+s-a| * (r-s) ≤ δ+δ := by
      calc
        _ = |q a b r - q a b s| := by rw [← diff, abs_mul, abs_of_pos hg]
        _ ≤ _ := (abs_sub _ _).trans (add_le_add h1 h2)
    have lower := mul_le_mul_of_nonneg_left (show 2*m ≤ r-s by linarith)
      (abs_nonneg (r+s-a))
    rw [le_div_iff₀ hm]
    linarith only [upper, lower]
  · apply (mul_le_mul_iff_left₀ hg).mp
    calc
      _ = |r*q a b s + (-s)*q a b r| := by rw [← interp, abs_mul, abs_of_pos hg]
      _ ≤ |r*q a b s| + |(-s)*q a b r| := abs_add_le _ _
      _ = r * |q a b s| + (-s) * |q a b r| := by
        rw [abs_mul, abs_mul, abs_of_pos (hm.trans_le hr), abs_of_pos (hm.trans_le hs)]
      _ ≤ r*δ + (-s)*δ := add_le_add (mul_le_mul_of_nonneg_left h2 (hm.le.trans hr))
        (mul_le_mul_of_nonneg_left h1 (hm.le.trans hs))
      _ = _ := by ring

theorem stable_alignment (r s : I → ℝ) {a b m δ : ℝ}
    (hm : 0 < m) (hr : ∀ i, m ≤ r i) (hs : ∀ i, m ≤ -s i) (hd : 0 ≤ δ)
    (h : residual (total (fun i => r i + s i) (fun i => -(r i*s i))) a b ≤ δ^2) :
    ∀ i, |r i + s i - a| ≤ δ/m ∧ |-(r i*s i)-b| ≤ δ := by
  intro i
  rw [residual_squares] at h
  have hi : q a b (r i)^2 + q a b (s i)^2 ≤ δ^2 :=
    (single_le_sum (f := fun j => q a b (r j)^2 + q a b (s j)^2)
      (fun j _ => add_nonneg (sq_nonneg _) (sq_nonneg _)) (mem_univ i)).trans h
  apply stable_pair hm (hr i) (hs i)
  · exact (sq_le_sq.mp ((le_add_of_nonneg_right (sq_nonneg _)).trans hi)).trans_eq
      (abs_of_nonneg hd)
  · exact (sq_le_sq.mp ((le_add_of_nonneg_left (sq_nonneg _)).trans hi)).trans_eq
      (abs_of_nonneg hd)

-- A candidate can be read directly from the product, without choosing
-- which of its positive and negative roots belong to the same field.
def candidateA (P : ℝ[X]) := 2 * moment P 1 / moment P 0
def candidateB (P : ℝ[X]) := moment P 2 / moment P 0 - (candidateA P)^2/2

theorem read_candidate [Nonempty I] (r s : I → ℝ) {a b : ℝ}
    (h : ∀ i, r i + s i = a ∧ -(r i*s i) = b) :
    let P := total (fun i => r i + s i) (fun i => -(r i*s i))
    candidateA P = a ∧ candidateB P = b := by
  let P := total (fun i => r i + s i) (fun i => -(r i*s i))
  have hs0 : moment P 0 = 2*(Fintype.card I : ℝ) := count_roots r s
  have hs1 : moment P 1 = (Fintype.card I : ℝ) * a := by
    rw [show moment P 1 = _ from read_moment r s 1]
    simp [fun i => (h i).1]
  have hs2 : moment P 2 = (Fintype.card I : ℝ) * (a^2 + 2*b) := by
    have he (i : I) : r i ^ 2 + s i ^ 2 = a^2 + 2*b := by
      rw [← (h i).1, ← (h i).2]
      ring
    rw [show moment P 2 = _ from read_moment r s 2]
    simp [he, mul_add]
  have hc : (Fintype.card I : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr Fintype.card_ne_zero
  have hn : moment P 0 ≠ 0 := hs0.symm ▸ mul_ne_zero (by norm_num) hc
  have ha : candidateA P = a := by
    apply (div_eq_iff hn).mpr
    rw [hs1, hs0]
    ring
  refine ⟨ha, ?_⟩
  change candidateB P = b
  unfold candidateB
  rw [ha, sub_eq_iff_eq_add, div_eq_iff hn, hs2, hs0]
  ring

theorem certificate [Nonempty I] (r s : I → ℝ) (hne : ∀ i, r i ≠ s i) :
    let P := total (fun i => r i + s i) (fun i => -(r i*s i))
    residual P (candidateA P) (candidateB P) = 0 ↔
    ∃ a b : ℝ, ∀ i, r i+s i = a ∧ -(r i*s i) = b := by
  dsimp only
  rw [exact_alignment r s hne]
  constructor
  · intro h
    exact ⟨_, _, h⟩
  · rintro ⟨a, b, h⟩
    obtain ⟨ha, hb⟩ := read_candidate r s h
    rw [ha, hb]
    exact h

end
end Power214

#print axioms Power214.linear_roots
#print axioms Power214.split_total
#print axioms Power214.total_roots
#print axioms Power214.read_moment
#print axioms Power214.count_roots
#print axioms Power214.residual_squares
#print axioms Power214.residual_nonneg
#print axioms Power214.residual_zero
#print axioms Power214.two_roots
#print axioms Power214.exact_alignment
#print axioms Power214.identifies_factors
#print axioms Power214.stable_pair
#print axioms Power214.stable_alignment
#print axioms Power214.read_candidate
#print axioms Power214.certificate
