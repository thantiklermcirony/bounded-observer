import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Algebra.BigOperators.NatAntidiagonal
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Analysis.Complex.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

open Matrix
open scoped ComplexOrder
namespace Record285
noncomputable section
set_option maxHeartbeats 2000000
set_option maxRecDepth 12000

/- Prefix bounds and the surviving rows. -/
theorem hidden_cut {a b x y d w : ℤ}
    (ha : w ≤ a) (hb : a ≤ d - w) (h : b < 0 ∨ d < b)
    (eq : x - y = b - a) : x - y < -w ∨ w < x - y := by omega

theorem retained_row {ι : Type} [Fintype ι] (f u : ι → ℂ) (p : ι → Prop)
    [DecidablePred p] (zero : ∑ i, f i * u i = 0)
    (bw : ∀ i, ¬p i → f i = 0) :
    ∑ i, f i * (if p i then u i else 0) = 0 := by
  rw [← zero]
  apply Finset.sum_congr rfl
  intro i _
  by_cases hi : p i
  · simp [hi]
  · rw [bw i hi, zero_mul, zero_mul]

theorem same_level {x y z t v : ℤ}
    (h : 0 ≤ x - y) (g : x - y ≤ v) (l : 0 ≤ z - t) (r : z - t ≤ v) :
    -v ≤ (x - y) - (z - t) ∧ (x - y) - (z - t) ≤ v := by omega

/- Multiplication by a kernel of order two. -/
theorem minor_sum (p q a b : ι → ℝ) (i j : ι) :
    (p i * q j - p j * q i) * (a i * b j - a j * b i) =
      p i * a i * (q j * b j) - p i * b i * (q j * a j) +
      (p j * a j * (q i * b i) - p j * b j * (q i * a i)) := by ring

theorem order_pass {ι : Type} [Fintype ι] (p q a b : ι → ℝ)
    (h : ∀ i j, 0 ≤ (p i * q j - p j * q i) * (a i * b j - a j * b i)) :
    (∑ i, p i * b i) * (∑ j, q j * a j) ≤
      (∑ i, p i * a i) * (∑ j, q j * b j) := by
  have hh := Finset.sum_nonneg (s := Finset.univ) fun i _ =>
    Finset.sum_nonneg (s := Finset.univ) fun j _ => h i j
  simp_rw [minor_sum, Finset.sum_add_distrib, Finset.sum_sub_distrib,
    ← Finset.mul_sum, ← Finset.sum_mul] at hh
  simp_rw [← Finset.mul_sum] at hh
  linarith

theorem weight_compare {p q u v a b x y : ℝ}
    (h : p*q ≤ u*v) (k : a*b ≤ x*y) (hn : 0 ≤ a*b) (hu : 0 ≤ u*v) :
    (p*a)*(q*b) ≤ (u*x)*(v*y) := by
  calc
    _ = (p*q)*(a*b) := by ring
    _ ≤ (u*v)*(x*y) := mul_le_mul h k hn hu
    _ = _ := by ring

theorem cdf_order {a b : ℝ} (h : a * (1-b) ≤ b * (1-a)) : a ≤ b := by linarith

theorem quantile {x y w : ℤ} {u : ℝ} (p q : ℤ → ℝ)
    (lo : ∀ i, p i ≤ q i) (hi : ∀ i, q i ≤ p (i+w))
    (hx : ∀ i, x ≤ i ↔ u ≤ p i) (hy : ∀ i, y ≤ i ↔ u ≤ q i) :
    0 ≤ x-y ∧ x-y ≤ w := by
  have f := (hy x).mpr (le_trans ((hx x).mp le_rfl) (lo x))
  have g := (hx (y+w)).mpr (le_trans ((hy y).mp le_rfl) (hi y))
  omega

theorem broad_exit {m w x y e : ℤ} (lo : 0 ≤ x-y) (hi : x-y ≤ w)
    (h : x+e < 0 ∨ m+w < x+e) : y+e < 0 ∨ m < y+e := by omega

theorem translated_cover {g a i d x : ℤ} (l : a-g ≤ i) (h : i ≤ a)
    (e : 0 ≤ x+i) (r : x+i ≤ d) : 0 ≤ x+a ∧ x+a ≤ d+g := by omega

theorem cover_choice (d g i : ℕ) (hi : i ≤ d) :
    let a := min ((i / (g+1)) * (g+1) + g) d
    i ≤ a ∧ a ≤ i+g := by
  have h := Nat.mod_add_div i (g+1)
  have k := Nat.mod_lt i (show 0 < g+1 by omega)
  rw [Nat.mul_comm] at h
  dsimp
  omega

theorem weighted_prefix {ι κ : Type} [Fintype ι] [Fintype κ]
    (P Q : ι → ℝ) (B : κ → ℝ) (K : ι → κ → ℝ) (r : ℝ)
    (h : ∀ i, ∑ j, K i j * B j = Q i * r) :
    ∑ j, (∑ i, P i * K i j) * B j = (∑ i, P i * Q i) * r := by
  simp_rw [Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  simp_rw [mul_assoc, ← Finset.mul_sum, h]

theorem two_sector {x y b : ℝ} (hx : 0 ≤ x) (hb : 0 ≤ b) (hy : b ≤ y) :
    0 ≤ x+b ∧ 0 ≤ y-b ∧ x+b+(y-b)=x+y := by
  constructor
  · linarith
  constructor
  · linarith
  · ring

/- Exact clearing, for counts of ones and of spare zeros. -/
theorem clear_flow (m j : ℕ) :
    ((m + j + 1 : ℕ) : ℝ) * (Nat.choose (m+j) j : ℝ) =
      ((j+1 : ℕ) : ℝ) * Nat.choose (m+j+1) (j+1) := by
  exact_mod_cast (show (m+j+1) * Nat.choose (m+j) j =
    (j+1)*Nat.choose (m+j+1) (j+1) by
    rw [mul_comm (j+1), Nat.add_one_mul_choose_eq])

theorem transfer (m j : ℕ) :
    ((j:ℝ)+1)/(m+j+1) * Nat.choose (m+j+1) (j+1) =
      (Nat.choose (m+j) j : ℝ) := by
  have h := clear_flow m j
  push_cast at h
  field_simp
  linarith

theorem clear_one (y m j l : ℕ) :
    (Nat.choose y (l+1) : ℝ) * Nat.choose (m+j) j +
    Nat.choose y l * (((j:ℝ)+1)/(m+j+1)*Nat.choose (m+j+1) (j+1)) =
    (Nat.choose (y+1) (l+1) : ℝ) * Nat.choose (m+j) j := by
  rw [transfer, Nat.choose_succ_succ']
  push_cast
  ring

theorem clear_zero (m j : ℕ) :
    (Nat.choose (m+j+1) (j+1) : ℝ) -
    ((j:ℝ)+1)/(m+j+1)*Nat.choose (m+j+1) (j+1) =
    Nat.choose (m+j) (j+1) := by
  rw [transfer, Nat.choose_succ_succ']
  push_cast
  ring

theorem terminal_charge {i t z u : ℤ} (h : t+z=2*u)
    (q : z ≤ u+i) : u-i ≤ t := by omega

theorem terminal_capacity {ι : Type} [Fintype ι] (R : ι → ℝ) (α n : ℝ)
    (h : ∀ i, α ≤ R i) (cap : ∑ i, R i ≤ n) :
    (Fintype.card ι : ℝ) * α ≤ n := by
  have h' : ∑ _i : ι, α ≤ ∑ i, R i :=
    Finset.sum_le_sum (fun i _ => h i)
  simpa using le_trans h' cap

theorem clear_sum {ι : Type} [Fintype ι] (R F : ι → ℝ) (c : ℝ)
    (h : ∀ i, c ≤ F i) (p : ∀ i, 0 ≤ R i) :
    c * (∑ i, R i) ≤ ∑ i, R i * F i := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  rw [mul_comm]
  exact mul_le_mul_of_nonneg_left (h i) (p i)

theorem ratio_product {n : ℕ} {x : ℝ} (hi : x ≤ 1) :
    1 - (n:ℝ)*x ≤ (1-x)^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ]
    push_cast
    have f := mul_le_mul_of_nonneg_right ih (sub_nonneg.mpr hi)
    nlinarith [mul_nonneg (Nat.cast_nonneg (α := ℝ) n) (sq_nonneg x)]

theorem budget_clear {d w t : ℝ} (hd : 0 ≤ d) (ht : 0 ≤ t)
    (bound : 4*w*(2*d+w) ≤ t+d+1) :
    3/4 ≤ 1-w*((2*d+w)/(t+d+1)) := by
  field_simp
  linarith

/- The dark comparison, including both real coordinates of complex inputs. -/
theorem dark_ideal (a r u : ℝ) : r * (a * u) - a * (r * u) = 0 := by ring

theorem norm_two (a b x y : ℝ) :
    (a*x+b*y)^2 + (b*x-a*y)^2 = (a^2+b^2)*(x^2+y^2) := by ring

theorem comparison (a r x y : ℝ) (ha : 1 ≤ a) (hr : a^2 ≤ r^2) :
    (1+a) * (a*x+r*y)^2 ≤ 2*a*(a+r^2)*(x^2+y^2) := by
  have e : 0 ≤ (a-1)*(r^2-a^2)*(x^2+y^2) :=
    mul_nonneg (mul_nonneg (by linarith) (by linarith)) (by positivity)
  have f : 0 ≤ (1+a)*(r*x-a*y)^2 :=
    mul_nonneg (by linarith) (sq_nonneg _)
  linarith only [show 0 ≤ (a-1)*(r^2-a^2)*(x^2+y^2) + (1+a)*(r*x-a*y)^2 from add_nonneg e f]

theorem comparison_complex (a r : ℝ) (x y : ℂ) (ha : 1 ≤ a) (hr : a^2 ≤ r^2) :
    (1+a)*Complex.normSq ((a:ℂ)*x+(r:ℂ)*y) ≤
      2*a*(a+r^2)*(Complex.normSq x+Complex.normSq y) := by
  simp only [Complex.normSq_apply, Complex.add_re, Complex.add_im, Complex.mul_re,
    Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero, add_zero]
  linarith [comparison a r x.re y.re ha hr, comparison a r x.im y.im ha hr]

theorem loss_elsewhere {a y : ℝ} (h : 1 ≤ a) :
    (1+a)*y^2 ≤ 2*a*y^2 := mul_le_mul_of_nonneg_right (by linarith) (sq_nonneg _)

theorem certified_miss {M U V : ℝ} (u : U ≤ 1) (v : V ≤ 1)
    (h : 79^2 * M ≤ 156 * (U+V)) : M ≤ 312/6241 ∧ M < 1/20 := by
  constructor <;> linarith

/- Symmetry-reduced survival counts. Even when W=1. -/
def survive (wide : Bool) : ℕ → ℕ × ℕ × ℕ
  | 0 => (1,1,1)
  | n+1 =>
    let (a,b,c) := survive wide n
    (2*a+b,a+2*b+c,if wide then b+3*c else 2*b+2*c)

def allStarts (n s t : ℕ) : Prop :=
  let (a,b,c) := survive false n
  let (x,y,z) := survive true n
  a*t ≤ x*s ∧ b*t ≤ y*s ∧ c*t ≤ z*s ∧ b*t ≤ z*s ∧ a*t ≤ y*s

set_option maxHeartbeats 8000000 in
theorem example608 : allStarts 583 21 (30*5*78^2) := by
  unfold allStarts
  dsimp only
  decide +kernel

/- Exact frontier without a charge register and positive-error sensitivity. -/
theorem no_register_price {ι : Type} [Fintype ι] (p f : ι → ℝ) (L : ι → Prop)
    [DecidablePred L] (g : ℝ) (hp : ∀ i, 0 ≤ p i)
    (hf : ∀ i, 0 ≤ f i) (guar : ∀ i, L i → g ≤ f i) :
    g * (∑ i, if L i then p i else 0) ≤ ∑ i, p i * f i := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  by_cases h : L i
  · simp only [h, ↓reduceIte]
    rw [mul_comm]
    exact mul_le_mul_of_nonneg_left (guar i h) (hp i)
  · simpa [h] using mul_nonneg (hp i) (hf i)

theorem no_register_attain {ι : Type} [Fintype ι] (p : ι → ℝ) (L : ι → Prop)
    [DecidablePred L] (g : ℝ) :
    (∑ i, p i * (if L i then g else 0)) = g * ∑ i, if L i then p i else 0 := by
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  by_cases h : L i <;> simp [h,mul_comm]

theorem range_count (D r : ℕ) :
    (D+1-r) - (D-r) = if r ≤ D then 1 else 0 := by
  split <;> omega

theorem noisy_price {a b c : ℝ} (x : 0 ≤ b) (y : a ≤ b+c) :
    (max (a-c) 0)^2 ≤ b^2 := by
  have f : max (a-c) 0 ≤ b := max_le (by linarith) x
  exact pow_le_pow_left₀ (le_max_right _ _) f 2

theorem interior_excludes {a b c : ℝ} (ha : 0 ≤ a)
    (x : 3/5 ≤ a^2) (y : c^2 ≤ 1/10) (e : a ≤ b+c) :
    1/20 < b^2 := by
  have q : 3/4 < a := by nlinarith
  have r : c < 1/3 := by nlinarith
  have h : 5/12 < b := by linarith
  nlinarith

theorem zero_slack {x : ℝ} (z : x^2 ≤ 0) : x = 0 := by nlinarith


end

#print axioms hidden_cut
#print axioms retained_row
#print axioms same_level
#print axioms minor_sum
#print axioms order_pass
#print axioms weight_compare
#print axioms cdf_order
#print axioms quantile
#print axioms broad_exit
#print axioms translated_cover
#print axioms cover_choice
#print axioms weighted_prefix
#print axioms two_sector
#print axioms clear_flow
#print axioms transfer
#print axioms clear_one
#print axioms clear_zero
#print axioms terminal_charge
#print axioms terminal_capacity
#print axioms clear_sum
#print axioms ratio_product
#print axioms budget_clear
#print axioms dark_ideal
#print axioms norm_two
#print axioms comparison
#print axioms comparison_complex
#print axioms loss_elsewhere
#print axioms certified_miss
#print axioms example608
#print axioms no_register_price
#print axioms no_register_attain
#print axioms range_count
#print axioms noisy_price
#print axioms interior_excludes
#print axioms zero_slack
end Record285
