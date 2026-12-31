import Mathlib.Basic.Complex.Basic
import Mathlib.Data.Fin.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

namespace Inside542
set_option maxRecDepth 4500
set_option maxHeartbeats 2000000

abbrev D := Fin 3

def g (m : D) : ℤ := if m = 0 then 2 else if m = 1 then -3 else 1

def h (a b c : D) : ℤ := g a + g b + g c

theorem pair_energy : ∀ a b c d : D, g a + g b = g c + g d →
    (a = c ∧ b = d) ∨ (a = d ∧ b = c) := by
  decide

theorem stationary_frequency : ∀ a b c x y z : D,
    h a b c = h x y z → a + b + c = x + y + z := by
  decide

theorem hidden_frequency : ∀ a b c : D, a ≠ 0 → b ≠ 0 → c ≠ 0 →
    a + b + c = 0 → a = b ∧ b = c := by
  decide

theorem stationary_offdiag {u v z : ℂ} (unequal : u ≠ v)
    (stationary : u * z = z * v) : z = 0 := by
  have t : (u-v)*z = 0 := by rw [sub_mul, stationary, mul_comm v, sub_self]
  exact (mul_eq_zero.mp t).resolve_left (sub_ne_zero.mpr unequal)

theorem zero_modes : ∀ a b c : D,
    h a b c = 0 ↔ ((b = a+1 ∧ c = a+2) ∨ (b = a+2 ∧ c = a+1)) := by
  decide

theorem rigid_orbit : ∀ a b c i j k : D, i ≠ 0 → j ≠ 0 → k ≠ 0 →
    h a b c = h (a+i) (b+j) (c+k) →
    h a b c = h (a+i+i) (b+j+j) (c+k+k) →
    i = j ∧ j = k ∧ h a b c = 0 := by
  decide

theorem no_partial_overlap : ∀ a b c t : D, t ≠ 0 →
    (h a b c = h (a+t) (b+t) (c+t) ↔ h a b c = 0) := by
  decide

theorem no_pair_orbit : ∀ a b i j : D, i ≠ 0 → j ≠ 0 →
    g a + g b = g (a+i) + g (b+j) →
    g a + g b ≠ g (a+i+i) + g (b+j+j) := by
  decide

theorem mixed_orbit : ∀ a b c i j k : D, i ≠ 0 → j ≠ 0 → k ≠ 0 →
    -g a + g b + g c = -g (a+i) + g (b+j) + g (c+k) →
    -g a + g b + g c ≠ -g (a+i+i) + g (b+j+j) + g (c+k+k) := by
  decide

theorem coherence_forbidden (x y w : ℂ) (first : x = y)
    (second : x = y*w) (nontrivial : w ≠ 1) : y = 0 := by
  have t : y*(w-1) = 0 := by rw [mul_sub, mul_one, ← second, first, sub_self]
  exact (mul_eq_zero.mp t).resolve_right (sub_ne_zero.mpr nontrivial)

theorem sum_is_sufficient (base : D → D → D → ℝ) (signal : D → D → ℝ)
    (guess : D → D → D → D) (best : D → D)
    (opt : ∀ s q, signal q s ≤ signal (best s) s) (a b c : D) :
    base a b c + signal (guess a b c) (a+b+c) ≤
    base a b c + signal (best (a+b+c)) (a+b+c) := by
  exact add_le_add_right (opt (a+b+c) (guess a b c)) _

theorem sharp_weight (mass overlap p : ℝ) (inside : overlap ≤ mass)
    (score : p = overlap + (1-mass)/3) : 1 - 3*(1-p)/2 ≤ overlap := by
  linarith

theorem ground_spare (supply exhaust : ℝ) (nonneg : 0 ≤ exhaust)
    (energy : -3 + supply = exhaust) : 3 ≤ supply := by
  linarith

theorem inaccessible_pair : ∀ a b : D, g a + g b < 2 → a = 1 ∨ b = 1 := by
  decide

theorem pair_ceiling (p x y z : ℝ) (total : x+y+z=1) (a : 0 ≤ x)
    (bound : 3*p ≤ x+2*y+2*z) : p ≤ 2/3 := by
  linarith

theorem clock_width (vmin vmax lo hi gap unit : ℝ)
    (low : hi + 2*unit ≤ vmax) (high : vmin ≤ lo - 3*unit)
    (arc : gap ≤ hi - lo) : 5*unit + gap ≤ vmax - vmin := by
  linarith

theorem retention_deficit (r p ux vy s t z : ℝ) (root : r*r=2)
    (score : 9*p = 3 + 2*(ux+vy))
    (d1 : s+t+z = 2-r*(ux+vy)) :
    3+2*r-9*p = r*(s+t+z) := by
  rw [score, d1]
  linear_combination (ux+vy) * root

theorem exact_alignment (x y z r : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hz : 0 ≤ z) (pos : 0 < r) (sat : r*(x+y+z)=0) :
    x=0 ∧ y=0 ∧ z=0 := by
  have h0 := (mul_eq_zero.mp sat).resolve_left pos.ne'
  exact ⟨by linarith, by linarith, by linarith⟩

theorem local_energy_counts (a b c : ℤ) (length : a+b+c=0)
    (one : 2*a-3*b+c=0) (two : -3*a+b+2*c=0) :
    a=0 ∧ b=0 ∧ c=0 := by
  exact ⟨by linarith, by linarith, by linarith⟩

theorem ternary_loss (a b c : ℝ) :
    3*(a^2+b^2+c^2)-(a+b+c)^2 = (a-b)^2+(b-c)^2+(c-a)^2 := by
  ring

theorem neighbour_bound (x y p q : ℝ) (hp : 0 < p) (hq : 0 < q) :
    2*x*y ≤ x^2*q/p + y^2*p/q := by
  apply (mul_le_mul_iff_left₀ (mul_pos hp hq)).mp
  have e : (x^2*q/p + y^2*p/q)*(p*q) = x^2*q^2+y^2*p^2 := by
    field_simp
  rw [e]
  nlinarith [sq_nonneg (x*q-y*p)]

theorem sine_recursion (x y z c : ℝ) :
    2*(x+y+z)+2*c*(x+y)+2*c*(y+z)+2*c*(z+x) =
      (2+4*c)*(x+y+z) := by
  ring

theorem finite_comparison (p c : ℝ) (strict : c < 1)
    (rayleigh : 9*p ≤ 5+4*c) : p < 1 := by
  linarith

open Finset

theorem fourier_reduction (F : D → D → D → ℂ)
    (hidden : ∀ i j k, i = 0 ∨ j = 0 ∨ k = 0 → F i j k = 0)
    (stationary : ∀ i j k, i+j+k ≠ 0 → F i j k = 0)
    (χ : D → D → ℂ) (charlaw : ∀ a b k, χ (a+b) k = χ a k * χ b k)
    (x y z : D) :
    ∑ i, ∑ j, ∑ k, F i j k * χ x i * χ y j * χ z k =
    ∑ i, F i i i * χ (x+y+z) i := by
  have diag : ∀ i j k, F i j k ≠ 0 → i = j ∧ j = k := by
    intro i j k hn
    apply hidden_frequency i j k
    · exact fun ex => hn (hidden _ _ _ (.inl ex))
    · exact fun ey => hn (hidden _ _ _ (.inr (.inl ey)))
    · exact fun ez => hn (hidden _ _ _ (.inr (.inr ez)))
    · by_contra hne
      exact hn (stationary _ _ _ hne)
  apply sum_congr rfl
  intro i _
  rw [sum_eq_single i]
  · rw [sum_eq_single i]
    · rw [charlaw, charlaw]
      ring
    · intro k _ hk
      have hz : F i i k = 0 := by
        by_contra hn
        exact hk (diag i i k hn).2.symm
      rw [hz, zero_mul, zero_mul, zero_mul]
    · simp
  · intro j _ hj
    apply sum_eq_zero
    intro k _
    have hz : F i j k = 0 := by
      by_contra hn
      exact hj (diag i j k hn).1.symm
    rw [hz, zero_mul, zero_mul, zero_mul]
  · simp

theorem graph_bound {V : Type*} [Fintype V] (A : V → V → ℝ)
    (symm : ∀ v w, A v w = A w v) (nn : ∀ v w, 0 ≤ A v w)
    (p x : V → ℝ) (pos : ∀ v, 0 < p v) (r : ℝ)
    (test : ∀ v, ∑ w, A v w * p w ≤ r * p v) :
    ∑ v, ∑ w, A v w * x v * x w ≤ r * ∑ v, (x v)^2 := by
  let T := fun v w => (x v)^2 / p v * (A v w * p w)
  have b : ∑ v, ∑ w, T v w ≤ r * ∑ v, (x v)^2 := by
    rw [mul_sum]
    apply sum_le_sum
    intro v _
    dsimp [T]
    rw [← mul_sum]
    have hh := mul_le_mul_of_nonneg_left (test v) (div_nonneg (sq_nonneg (x v)) (pos v).le)
    apply hh.trans
    have hp := pos v
    exact le_of_eq (by field_simp)
  have c : (2:ℝ) * (∑ v, ∑ w, A v w * x v * x w) ≤ ∑ v, ∑ w, (T v w + T w v) := by
    simp_rw [mul_sum]
    apply sum_le_sum
    intro v _
    apply sum_le_sum
    intro w _
    dsimp [T]
    rw [symm w v]
    have hh := mul_le_mul_of_nonneg_left (neighbour_bound (x v) (x w) (p v) (p w)
      (pos v) (pos w)) (nn v w)
    convert hh using 1 <;> ring
  simp_rw [sum_add_distrib] at c
  have sw : (∑ v, ∑ w, T w v) = ∑ v, ∑ w, T v w := sum_comm
  rw [sw] at c
  linarith

end Inside542

#print axioms Inside542.pair_energy
#print axioms Inside542.stationary_frequency
#print axioms Inside542.hidden_frequency
#print axioms Inside542.stationary_offdiag
#print axioms Inside542.zero_modes
#print axioms Inside542.rigid_orbit
#print axioms Inside542.no_partial_overlap
#print axioms Inside542.no_pair_orbit
#print axioms Inside542.mixed_orbit
#print axioms Inside542.coherence_forbidden
#print axioms Inside542.sum_is_sufficient
#print axioms Inside542.sharp_weight
#print axioms Inside542.ground_spare
#print axioms Inside542.inaccessible_pair
#print axioms Inside542.pair_ceiling
#print axioms Inside542.clock_width
#print axioms Inside542.retention_deficit
#print axioms Inside542.exact_alignment
#print axioms Inside542.local_energy_counts
#print axioms Inside542.ternary_loss
#print axioms Inside542.neighbour_bound
#print axioms Inside542.sine_recursion
#print axioms Inside542.finite_comparison
#print axioms Inside542.fourier_reduction
#print axioms Inside542.graph_bound
