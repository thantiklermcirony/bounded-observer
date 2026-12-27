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
namespace Record283
noncomputable section
set_option maxHeartbeats 2000000
set_option maxRecDepth 12000

/- Certificate of optimal disturbance of a finite reference.
   q is the returned law, p is the input law. h is zero off the allowed return set. -/
variable {ι : Type*} [Fintype ι]
def gain (q p : ι → ℝ) : ℝ := ∑ i, max (q i - p i) 0

theorem gain_eq_tv (q p : ι → ℝ) (eq : ∑ i, q i = ∑ i, p i) :
    2 * gain q p = ∑ i, |q i - p i| := by
  have hz : ∑ i, (q i - p i) = 0 := by rw [Finset.sum_sub_distrib, eq, sub_self]
  unfold gain
  have aux : (∑ i, |q i - p i|) = ∑ i, (|q i - p i| + (q i - p i)) := by
    rw [Finset.sum_add_distrib, hz, add_zero]
  rw [Finset.mul_sum, aux]
  apply Finset.sum_congr rfl
  intro i _
  rcases le_total 0 (q i - p i) with h|h
  · rw [max_eq_left h, abs_of_nonneg h]
    ring
  · rw [max_eq_right h, abs_of_nonpos h]
    ring

theorem local_bound {x h H : ℝ} (a : 0 ≤ h) (b : h ≤ H) : x*h ≤ max x 0 * H := by
  rcases le_total 0 x with hx|hx
  · rw [max_eq_left hx]
    exact mul_le_mul_of_nonneg_left b hx
  · rw [max_eq_right hx, zero_mul]
    exact mul_nonpos_of_nonpos_of_nonneg hx a

theorem local_sharp {x h H : ℝ} (pos : 0 < x → h = H) (neg : x < 0 → h = 0) :
    x*h = max x 0 * H := by
  rcases lt_trichotomy x 0 with t|t|t
  · rw [neg t, max_eq_right t.le, zero_mul, mul_zero]
  · rw [t, max_self, zero_mul, zero_mul]
  · rw [max_eq_left t.le, pos t]

theorem test_bound (q p h : ι → ℝ) (H : ℝ) (a : ∀ i, 0 ≤ h i) (b : ∀ i, h i ≤ H) :
    ∑ i, (q i - p i)*h i ≤ gain q p * H := by
  unfold gain
  rw [Finset.sum_mul]
  exact Finset.sum_le_sum fun i _ => local_bound (a i) (b i)

theorem test_sharp (q p h : ι → ℝ) (H : ℝ)
    (pos : ∀ i, p i < q i → h i = H) (neg : ∀ i, q i < p i → h i = 0) :
    ∑ i, (q i - p i)*h i = gain q p * H := by
  unfold gain
  rw [Finset.sum_mul]
  exact Finset.sum_congr rfl fun i _ =>
    local_sharp (fun t => pos i (sub_pos.mp t)) (fun t => neg i (sub_neg.mp t))

def pushes (K : ι → ι → ℝ) (q p : ι → ℝ) : Prop :=
  ∀ i, p i = ∑ j, K i j * q j

def lifetime (K : ι → ι → ℝ) (q h : ι → ℝ) : Prop :=
  ∀ j, q j ≠ 0 → h j - ∑ i, K i j * h i = 1

theorem push_swap (q p h : ι → ℝ) (K : ι → ι → ℝ) (w : pushes K q p) :
    ∑ i, p i * h i = ∑ j, q j * ∑ i, K i j * h i := by
  simp_rw [show ∀ i, p i = ∑ j, K i j * q j from w, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring

theorem residence (q p h : ι → ℝ) (K : ι → ι → ℝ)
    (w : pushes K q p) (l : lifetime K q h) (n : ∑ i, q i = 1) :
    ∑ i, (q i - p i)*h i = 1 := by
  simp_rw [sub_mul]
  rw [Finset.sum_sub_distrib, push_swap q p h K w, ← Finset.sum_sub_distrib]
  calc
    _ = ∑ i, q i := by
        apply Finset.sum_congr rfl
        intro i _
        rw [← mul_sub]
        by_cases t : q i = 0
        · rw [t, zero_mul]
        · rw [l i t, mul_one]
    _ = 1 := n

theorem variation_floor (q p h : ι → ℝ) (K : ι → ι → ℝ) (H : ℝ)
    (w : pushes K q p) (l : lifetime K q h) (n : ∑ i, q i = 1)
    (a : ∀ i, 0 ≤ h i) (b : ∀ i, h i ≤ H) (t : 0 < H) :
    1/H ≤ gain q p := by
  apply (div_le_iff₀ t).mpr
  exact (residence q p h K w l n).symm.le.trans (test_bound q p h H a b)

theorem variation_attained (q p h : ι → ℝ) (K : ι → ι → ℝ) (H : ℝ)
    (w : pushes K q p) (l : lifetime K q h) (n : ∑ i, q i = 1)
    (pos : ∀ i, p i < q i → h i = H) (neg : ∀ i, q i < p i → h i = 0)
    (t : 0 < H) : 1/H = gain q p := by
  apply (div_eq_iff t.ne').mpr
  exact (residence q p h K w l n).symm.trans (test_sharp q p h H pos neg)

/- A Green column balances every site except its source. -/
theorem column_mass (g u h d : ι → ℝ) (K : ι → ι → ℝ)
    (w : pushes K g u) (l : lifetime K g h) (eq : ∀ i, (g i - u i)*h i = d i) :
    ∑ i, g i = ∑ i, d i := by
  simp_rw [← eq, sub_mul]
  rw [Finset.sum_sub_distrib, push_swap g u h K w, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [← mul_sub]
  by_cases t : g i = 0
  · rw [t, zero_mul]
  · rw [l i t, mul_one]

theorem normalize_push (g u : ι → ℝ) (K : ι → ι → ℝ)
    (w : pushes K g u) (H : ℝ) :
    pushes K (fun i => g i / H) (fun i => u i / H) := by
  intro i
  simp only [w i, Finset.sum_div, mul_div_assoc]

theorem normalize_life (g h : ι → ℝ) (K : ι → ι → ℝ)
    (l : lifetime K g h) (H : ℝ) :
    lifetime K (fun i => g i / H) h := by
  exact fun i t => l i fun z => t (by simp [z])

theorem green_optimum (q p g u h : ι → ℝ) (K : ι → ι → ℝ) (H : ℝ)
    (w : pushes K q p) (l : lifetime K q h) (n : ∑ i, q i = 1)
    (a : ∀ i, 0 ≤ h i) (b : ∀ i, h i ≤ H) (t : 0 < H)
    (wg : pushes K g u) (lg : lifetime K g h) (ng : ∑ i, g i = H)
    (pos : ∀ i, u i < g i → h i = H) (neg : ∀ i, g i < u i → h i = 0) :
    gain (fun i => g i / H) (fun i => u i / H) ≤ gain q p := by
  apply le_trans _ (variation_floor q p h K H w l n a b t)
  apply le_of_eq
  symm
  apply variation_attained _ _ h K H (normalize_push g u K wg H) (normalize_life g h K lg H)
  · rw [← Finset.sum_div, ng, div_self t.ne']
  · exact fun i s => pos i ((div_lt_div_iff_of_pos_right t).mp s)
  · exact fun i s => neg i ((div_lt_div_iff_of_pos_right t).mp s)
  · exact t

theorem tent_life (D j : ℝ) :
    let h := fun i => 2*i*(D-i)
    h j - (h (j-1)+2*h j+h (j+1))/4 = 1 := by dsimp; ring

theorem tent_slope (D j : ℝ) :
    let f := fun i => i*(D-j)
    let g := fun i => j*(D-i)
    f j - (f (j-1)+2*f j+g (j+1))/4 = D/4 := by dsimp; ring

theorem centered (j : ℝ) : ((j-1) + 2*j + (j+1))/4 = j := by ring

theorem energy_change (j : ℝ) :
    ((4*(j-1))^2 + 2*(4*j)^2 + (4*(j+1))^2)/4 = (4*j)^2 + 8 := by ring

theorem middle_saturation {a b c v : ℝ}
    (norm : a^2 + 2*b^2 + c^2 + v^2 = 4*b^2)
    (ac : a*c = b^2) : a = c ∧ v = 0 ∧ a^2 = b^2 := by
  have h : (a-c)^2 + v^2 = 0 := by linear_combination norm - 2*ac
  have eq : a = c := by nlinarith [sq_nonneg v]
  subst c
  exact ⟨rfl, by nlinarith, by nlinarith⟩

theorem root_bound (a b t : ℝ) (ht : 0 < t) :
    2*(a*b) ≤ t*a^2 + b^2/t := by
  rw [← sub_le_iff_le_add', le_div_iff₀ ht]
  nlinarith [sq_nonneg (t*a-b)]

theorem overlap_dual (a b t : ι → ℝ) (K : ι → ι → ℝ) (B : ℝ)
    (w : pushes K (fun i => (a i)^2) (fun i => (b i)^2))
    (n : ∑ i, (a i)^2 = 1) (ht : ∀ i, 0 < t i)
    (bound : ∀ j, t j + ∑ i, K i j * (1/t i) ≤ 2*B) :
    ∑ i, a i*b i ≤ B := by
  have r := push_swap _ _ (fun i => 1/t i) K w
  simp only [mul_one_div] at r
  suffices h : 2*(∑ i, a i*b i) ≤ 2*B by linarith
  rw [Finset.mul_sum]
  apply le_trans (Finset.sum_le_sum (s := Finset.univ) fun i _ => root_bound (a i) (b i) (t i) (ht i))
  rw [Finset.sum_add_distrib, r, ← Finset.sum_add_distrib]
  calc
    _ ≤ ∑ i, (a i)^2 * (2*B) := by
        apply Finset.sum_le_sum
        intro i _
        rw [mul_comm (t i), ← mul_add]
        have u := bound i
        simp only [mul_one_div] at u
        exact mul_le_mul_of_nonneg_left u (sq_nonneg _)
    _ = _ := by rw [← Finset.sum_mul, n, one_mul]

/- Stationary construction on a finite ladder. k counts emitted pairs.
   a is the initial level, z the final level, R the remaining pairs,
   u the neutral tag. -/
theorem charge_split (n k : ℕ) (hk : k ≤ 2*n) :
    k / 2 ≤ n ∧ (k+1)/2 ≤ n ∧
    k + (n - (k+1)/2) = n + k/2 ∧
    (2*n-k)/2 = n - (k+1)/2 ∧
    n - (2*n-k+1)/2 = k/2 := by omega

theorem level_bound (n k r s : ℕ) (hr : r ≤ n)
    (hs : s ≤ k) (hu : s ≤ 2*r) (hl : k-s ≤ 2*(n-r)) :
    s ≤ k/2 + r ∧ k/2 + r - s ≤ n := by omega

theorem remaining (k r s : ℕ) (hs : s ≤ k) (hu : s ≤ 2*r) :
    k/2 + r - s + (k+1)/2 = (k-s) + r := by omega

theorem one_contact (a u h r l : ℕ)
    (src : a+u=h+r) (ok : l ≤ h) (legal : l ≤ a+1) :
    a+1-l + u = (h-l)+(r+1) := by omega

theorem clear_tag (a u n : ℕ) (fin : a+u=0+n) : u=n-a := by omega

theorem width_floor (a z n D : ℕ)
    (level : a ≤ D) (all : n+a=2*n+z) : n ≤ D := by omega

theorem pure_width_floor (a n D : ℕ)
    (low : n ≤ a) (high : a+n ≤ D) : 2*n ≤ D := by omega

theorem uniform_amplitude (w d b e : ℝ) (hd : 0 < d) (he : 0 < e) :
    (d*w/b)*(e/d)/e = w/b := by
  by_cases h : b = 0
  · simp [h]
  · field_simp

theorem negative_ratio (n : ℝ) (hn : 0 < n) :
    -(1+(2*n-1)/(2*n+1))/2 = -(2*n)/(2*n+1) := by
  have : 0 < 2*n+1 := by linarith
  field_simp
  ring

theorem adjacent_covariance (x y w : ι → ℝ) (a b : ℝ)
    (mean : ∑ i, w i * (x i - y i) = 0)
    (moment : ∑ i, w i * (x i)^2 = ∑ i, w i * (y i)^2) :
    ∑ i, w i * (x i - y i) * (y i - (b - a * y i)) =
    -(1+a)/2 * ∑ i, w i * (x i - y i)^2 := by
  have z : ∑ i, (w i * (x i)^2 - w i * (y i)^2) = 0 := by
    rw [Finset.sum_sub_distrib, moment, sub_self]
  calc
    _ = -(1+a)/2 * ∑ i, w i * (x i - y i)^2 +
        (1+a)/2 * ∑ i, (w i * (x i)^2 - w i * (y i)^2) -
        b * ∑ i, w i * (x i - y i) := by
        simp only [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
        exact Finset.sum_congr rfl fun _ _ => by ring
    _ = _ := by rw [z, mean]; ring

/- The path is the full set of observed partial sums, including zero. -/
theorem range_test (S : ι → ℤ) (D : ℤ) :
    (∃ e : ℤ, ∀ i, 0 ≤ e - S i ∧ e - S i ≤ D) ↔
      ∀ i j, S i - S j ≤ D := by
  classical
  constructor
  · rintro ⟨e, he⟩ i j
    have hi := he i
    have hj := he j
    omega
  · intro h
    by_cases ne : (Finset.univ : Finset ι).Nonempty
    · obtain ⟨i, _, best⟩ := Finset.exists_max_image Finset.univ S ne
      refine ⟨S i, fun j => ⟨?_,h i j⟩⟩
      exact sub_nonneg.mpr (best j (Finset.mem_univ j))
    · exact ⟨0, fun i => False.elim (ne ⟨i,Finset.mem_univ _⟩)⟩

theorem conserved_path (s e : ℕ → ℤ)
    (start : s 0 = 0) (step : ∀ k, s (k+1) - s k = e k - e (k+1)) :
    ∀ k, s k = e 0 - e k := by
  intro k
  induction k with
  | zero => simp [start]
  | succ k ih => linarith [step k]

theorem path_multiplicity (D w : ℕ) :
    (D+1-w) - (D-w) = if w ≤ D then 1 else 0 := by split <;> omega

theorem survival_difference (D : ℕ) (w : ι → ℕ) (p : ι → ℝ) :
    (∑ i, ((D+1-w i : ℕ) : ℝ)*p i) - (∑ i, ((D-w i : ℕ) : ℝ)*p i) =
      ∑ i, if w i ≤ D then p i else 0 := by
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [← sub_mul, ← Nat.cast_sub (show D - w i ≤ D+1-w i by omega), path_multiplicity]
  split <;> simp

theorem expected_range (D : ℝ) :
    ((D+1)*(D+2)*(D+3)-D*(D+1)*(D+2))/3 = (D+1)*(D+2) := by ring

/- Terminal survival and exact reference cost use the same lifetime. -/
theorem lifetime_step (x y h : ι → ℝ) (K : ι → ι → ℝ)
    (w : pushes K x y) (l : lifetime K x h) :
    ∑ i, x i*h i = ∑ i, x i + ∑ i, y i*h i := by
  rw [push_swap x y h K w, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  by_cases a : x i = 0
  · simp [a]
  · have hh := l i a
    linear_combination x i * hh

theorem survival_sum (x : ℕ → ι → ℝ) (h : ι → ℝ) (K : ι → ι → ℝ)
    (w : ∀ t, pushes K (x t) (x (t+1))) (l : ∀ t, lifetime K (x t) h)
    (n : ℕ) :
    ∑ i, x 0 i*h i = (∑ t ∈ Finset.range n, ∑ i, x t i) + ∑ i, x n i*h i := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih, lifetime_step (x n) (x (n+1)) h K (w n) (l n), add_assoc]

theorem reciprocal_law (x : ℕ → ι → ℝ) (h : ι → ℝ) (K : ι → ι → ℝ)
    (w : ∀ t, pushes K (x t) (x (t+1))) (l : ∀ t, lifetime K (x t) h)
    (cost : ℝ) (recip : cost * (∑ i, x 0 i*h i) = 1)
    (n : ℕ) :
    cost * ((∑ t ∈ Finset.range n, ∑ i, x t i) + ∑ i, x n i*h i) = 1 := by
  rw [← survival_sum x h K w l n, recip]

theorem bridge_step (a b c : ℝ) (hc : 0 < c) : (a/c)*(c*b)=a*b := by field_simp

theorem bounds_from_support (f w : ι → ℝ) (U : ℝ) (n : ∑ i, w i = 1)
    (h : ∀ i, f i ≤ w i * U) : ∑ i, f i ≤ U := by
  calc
    _ ≤ ∑ i, w i * U := Finset.sum_le_sum fun i _ => h i
    _ = U := by rw [← Finset.sum_mul, n, one_mul]

end

#print axioms gain_eq_tv
#print axioms local_bound
#print axioms local_sharp
#print axioms test_bound
#print axioms test_sharp
#print axioms push_swap
#print axioms residence
#print axioms variation_floor
#print axioms variation_attained
#print axioms column_mass
#print axioms normalize_push
#print axioms normalize_life
#print axioms green_optimum
#print axioms tent_life
#print axioms tent_slope
#print axioms centered
#print axioms energy_change
#print axioms middle_saturation
#print axioms root_bound
#print axioms overlap_dual
#print axioms charge_split
#print axioms level_bound
#print axioms remaining
#print axioms one_contact
#print axioms clear_tag
#print axioms width_floor
#print axioms pure_width_floor
#print axioms uniform_amplitude
#print axioms negative_ratio
#print axioms adjacent_covariance
#print axioms range_test
#print axioms conserved_path
#print axioms path_multiplicity
#print axioms survival_difference
#print axioms expected_range
#print axioms lifetime_step
#print axioms survival_sum
#print axioms reciprocal_law
#print axioms bridge_step
#print axioms bounds_from_support
end Record283
