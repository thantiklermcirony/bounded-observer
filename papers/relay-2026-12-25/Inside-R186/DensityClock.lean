import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Fintype.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

open Finset
namespace DensityClock
set_option maxHeartbeats 3200000
set_option maxRecDepth 8000


/- m_n and m_(n+1) at the reference strength nu = 4. -/
def pair : ℕ → ℤ × ℤ
  | 0 => (1, 4)
  | n+1 =>
    let a := pair n
    let j : ℤ := n+1
    (a.2, 4*((2*j+1)*a.2 + j^2*a.1))

def m (i : ℕ) : ℤ := (pair i).1

def coeff (i : ℕ) : ℤ :=
  match i with
  | 0 => -164990048610855121047
  | 1 => 93077667185841869910
  | 2 => -16430063226598409497
  | 3 => 1330946941532230125
  | 4 => -58275864331881411
  | 5 => 1503030992515017
  | 6 => -23911377319746
  | 7 => 239151576588
  | 8 => -1495392999
  | 9 => 5632476
  | 10 => -11610
  | 11 => 10
  | _ => 0

def form (d : ℕ) (c b : ℕ → ℤ) : ℤ :=
  ∑ i ∈ range d, ∑ j ∈ range d, c i * c j * b (i+j+1)

theorem negative : form 12 coeff m < 0 := by decide +kernel

theorem positiveRates {ι : Type} (s : Finset ι) (w x : ι → ℝ)
    (hw : ∀ a ∈ s, 0 ≤ w a) (hx : ∀ a ∈ s, 0 ≤ x a)
    (d : ℕ) (c b : ℕ → ℤ)
    (matchRates : ∀ k < 2*d, (b k : ℝ) = ∑ a ∈ s, w a * x a ^ k) :
    0 ≤ (form d c b : ℝ) := by
  let h := fun (a : ι) (i : ℕ) => (c i : ℝ) * x a ^ i
  have e : (form d c b : ℝ) =
      ∑ a ∈ s, w a * x a * (∑ i ∈ range d, h a i)^2 := by
    unfold form
    simp only [Int.cast_sum, Int.cast_mul]
    trans ∑ i ∈ range d, ∑ a ∈ s, ∑ j ∈ range d,
      w a * x a * (h a i * h a j)
    · apply sum_congr rfl
      intro i hi
      rw [sum_comm (s := s)]
      apply sum_congr rfl
      intro j hj
      have h1 := mem_range.mp hi
      have h2 := mem_range.mp hj
      rw [matchRates _ (by omega), mul_sum]
      apply sum_congr rfl
      intro a _
      dsimp [h]
      rw [pow_add, pow_add, pow_one]
      ring
    · rw [sum_comm]
      apply sum_congr rfl
      intro a _
      rw [sq, sum_mul, mul_sum]
      apply sum_congr rfl
      intro i _
      rw [mul_sum, mul_sum]
  rw [e]
  exact sum_nonneg fun a ha => mul_nonneg (mul_nonneg (hw a ha) (hx a ha)) (sq_nonneg _)

theorem noMatch23 {ι : Type} (s : Finset ι) (w x : ι → ℝ)
    (hw : ∀ a ∈ s, 0 ≤ w a) (hx : ∀ a ∈ s, 0 ≤ x a) :
    ¬ (∀ k < 24, (m k : ℝ) = ∑ a ∈ s, w a * x a ^ k) := by
  intro h
  have pos := positiveRates s w x hw hx 12 coeff m h
  have neg : (form 12 coeff m : ℝ) < 0 := by exact_mod_cast negative
  exact (not_lt.mpr pos) neg


open MeasureTheory

theorem noMeasureMatch23 {Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω) (x : Ω → ℝ)
    (hx : ∀ a, 0 ≤ x a)
    (hi : ∀ k < 24, Integrable (fun a => x a ^ k) μ)
    (mom : ∀ k < 24, (∫ a, x a ^ k ∂μ) = (m k : ℝ)) : False := by
  let t := fun (i j : ℕ) (a : Ω) => (coeff i : ℝ) * coeff j * x a ^ (i+j+1)
  have ht : ∀ i ∈ range 12, ∀ j ∈ range 12, Integrable (t i j) μ := by
    intro i h j k
    have h1 := mem_range.mp h
    have h2 := mem_range.mp k
    exact (hi (i+j+1) (by omega)).const_mul _
  have hu : ∀ i ∈ range 12, Integrable (fun a => ∑ j ∈ range 12, t i j a) μ := by
    intro i h
    exact integrable_finsetSum _ (ht i h)
  have e : (∫ a, ∑ i ∈ range 12, ∑ j ∈ range 12, t i j a ∂μ) = (form 12 coeff m : ℝ) := by
    rw [integral_finsetSum _ hu]
    unfold form
    simp only [Int.cast_sum, Int.cast_mul]
    apply sum_congr rfl
    intro i h
    rw [integral_finsetSum _ (ht i h)]
    apply sum_congr rfl
    intro j k
    have h1 := mem_range.mp h
    have h2 := mem_range.mp k
    dsimp [t]
    rw [integral_const_mul, mom _ (by omega)]
  have neg : (form 12 coeff m : ℝ) < 0 := by exact_mod_cast negative
  apply (not_lt.mpr _ ) neg
  rw [← e]
  apply integral_nonneg
  intro a
  have g : (∑ i ∈ range 12, ∑ j ∈ range 12, t i j a) =
      x a * (∑ i ∈ range 12, (coeff i : ℝ) * x a ^ i)^2 := by
    rw [sq, sum_mul, mul_sum]
    apply sum_congr rfl
    intro i _
    rw [mul_sum, mul_sum]
    apply sum_congr rfl
    intro j _
    dsimp [t]
    rw [pow_add, pow_add, pow_one]
    ring
  change 0 ≤ ∑ i ∈ range 12, ∑ j ∈ range 12, t i j a
  rw [g]
  exact mul_nonneg (hx a) (sq_nonneg _)

theorem scoreSign (p : ℝ) (hp : 0 < p) :
    0 < (1-2*p)^2-(1-p)^2 ↔ 2/3 < p := by
  rw [show (1-2*p)^2-(1-p)^2=p*(3*p-2) by ring]
  rw [mul_pos_iff_of_pos_left hp]
  constructor <;> intro w <;> linarith

theorem scorePower (f : ℝ) (e : 0 ≤ f) (p : ℝ) :
    -f * p^2 ≤ 0 := mul_nonpos_of_nonpos_of_nonneg (by linarith) (sq_nonneg _)

theorem shear (c : ℝ) :
    (1-16*c)^2-4*(-8*c+64*c^2) = 1 ∧
    ((4+(-8*c+64*c^2))/2)^2 = (2-4*c+32*c^2)^2 := by
  constructor <;> ring

theorem tilt (g u x r : ℝ) (hr : 0 ≤ r)
    (ht : (g-u)*x ≤ 0) : -x*r*u ≤ -x*r*g := by
  nlinarith [mul_nonpos_of_nonpos_of_nonneg ht hr]

theorem testBudget : ((101:ℝ)/100)^24/2^7 < 1/100 := by norm_num
theorem pulseBudget : (768768:ℝ)*(1/256)^2*(1024/3003)/4 = 1 := by norm_num

theorem doubleCounting (d a b : ℝ) (u : a = d) (v : b = d) (w : a + b = d) :
    d = 0 := by linarith

theorem concentration (a b u v : ℝ) :
    (a^2+b^2)*(u^2+v^2)-(a*u+b*v)^2 = (a*v-b*u)^2 := by ring

theorem squareRootSlope (m g h : ℝ) (hg : g ≠ 0)
    (eq : -2*m*h/g = 1) : 2*m*h + g = 0 := by
  have e := (div_eq_iff hg).mp eq
  linarith


theorem energyGrouping (u v x y : ℝ) (h : 0 < u*y-v*x) :
    (u*x+v*y)^2 < (u^2+v^2)*(x^2+y^2) := by
  have e := concentration u v x y
  linarith [sq_pos_of_pos h]

theorem fixedSample (k n r : ℝ) (hn : 0 < n) (hr : 0 ≤ r)
    (h : k ≤ n) : k*r/n ≤ r := by
  apply (div_le_iff₀ hn).mpr
  nlinarith [mul_le_mul_of_nonneg_right h hr]

end DensityClock

#print axioms DensityClock.negative
#print axioms DensityClock.positiveRates
#print axioms DensityClock.noMatch23
#print axioms DensityClock.noMeasureMatch23
#print axioms DensityClock.scoreSign
#print axioms DensityClock.scorePower
#print axioms DensityClock.shear
#print axioms DensityClock.tilt
#print axioms DensityClock.testBudget
#print axioms DensityClock.pulseBudget
#print axioms DensityClock.doubleCounting
#print axioms DensityClock.concentration
#print axioms DensityClock.squareRootSlope
#print axioms DensityClock.energyGrouping
#print axioms DensityClock.fixedSample
