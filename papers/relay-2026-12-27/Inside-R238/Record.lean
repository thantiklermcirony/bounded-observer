import Mathlib.NumberTheory.SumFourSquares
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Record238
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000
open Finset


/- Supply the charge paths within exactly one fixed energy eigenspace.
   Circle momenta are signed integers. Only the last four need be nonnegative. -/
def charge (n k j : ℕ) : ℤ := (n : ℤ)*(2*(j : ℤ)-(k : ℤ))

theorem same_step (n k j : ℕ) :
    charge n k (j+1) - charge n k j = 2 * (n : ℤ) := by
  unfold charge
  push_cast
  ring

theorem five_circles (n k j : ℕ) (hj : j ≤ k) :
    ∃ a b c d : ℤ,
    charge n k j ^ 2 + a ^ 2 + b ^ 2 + c ^ 2 + d ^ 2 = ((n:ℤ)*k)^2 := by
  obtain ⟨a,b,c,d,h⟩ := Nat.sum_four_squares (4*n^2*j*(k-j))
  refine ⟨a,b,c,d,?_⟩
  have H := congrArg (fun z : ℕ => (z : ℤ)) h
  simp only [Nat.cast_add, Nat.cast_pow, Nat.cast_mul, Nat.cast_sub hj,
    Nat.cast_ofNat] at H
  unfold charge
  linarith

theorem charge_span (a b n k : ℝ) (h : b - a = 2 * n * k) :
    2*(n*k)^2 ≤ a^2+b^2 := by
  have h' := congrArg (fun z : ℝ => z^2) h
  nlinarith [sq_nonneg (a+b)]

theorem energy_floor (a b n k E : ℝ) (hn : 0 < n) (h : b-a = 2*n*k)
    (ha : a^2 ≤ 2*n^2*E) (hb : b^2 ≤ 2*n^2*E) : k^2/2 ≤ E := by
  apply le_of_mul_le_mul_left _ (by positivity : 0 < 4*n^2)
  nlinarith [charge_span a b n k h]

theorem circle_pair (q n : ℝ) (hn : n ≠ 0) (he : q^2 = (q+2*n)^2) :
    q = -n := by
  have hp : n * (q+n) = 0 := by nlinarith
  exact eq_neg_of_add_eq_zero_left ((mul_eq_zero.mp hp).resolve_left hn)

theorem sector_coherence (u v : ℝ) : 2*u*v ≤ u^2+v^2 := by
  nlinarith [sq_nonneg (u-v)]

theorem path_edge (x y a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    2*x*y ≤ b/a*x^2+a/b*y^2 := by
  field_simp
  nlinarith [sq_nonneg (b*x-a*y)]

theorem sine_mode (x y : ℝ) :
    Real.sin (x-y) + Real.sin (x+y) = 2*Real.cos y * Real.sin x := by
  rw [Real.sin_sub, Real.sin_add]
  ring

/- Vertex j has positive weight w(j+1). Both end weights vanish. -/
theorem path_bound (m : ℕ) (x w : ℕ → ℝ) (c : ℝ)
    (left : w 0 = 0) (right : w (m+1) = 0) (last : x m = 0)
    (pos : ∀ i < m, 0 < w (i+1))
    (eig : ∀ i < m, w i + w (i+2) = 2*c*w (i+1)) :
    (∑ i ∈ range m, x i*x (i+1)) ≤ c * (∑ i ∈ range m, x i ^ 2) := by
  let f : ℕ → ℝ := fun j => w j/w (j+1)*x j^2
  have localBound (i : ℕ) (hi : i ∈ range m) :
      2*(x i*x (i+1)) ≤ 2*c*x i^2 + (f (i+1)-f i) := by
    have hm := mem_range.mp hi
    have ha := pos i hm
    have he : w i / w (i+1) + w (i+2) / w (i+1) = 2*c := by
      rw [← add_div, eig i hm, mul_div_cancel_right₀ _ ha.ne']
    have hp := congrArg (fun z : ℝ => z*x i^2) he
    dsimp [f] at *
    rcases (Nat.lt_or_eq_of_le (Nat.succ_le_of_lt hm)) with hl|hl
    · have h := path_edge (x i) (x (i+1)) (w (i+1)) (w (i+2)) ha (pos (i+1) hl)
      linarith
    · rw [show i+1=m from hl, last]
      rw [show i+2=m+1 by omega, right] at hp
      simp only [zero_div, add_zero] at hp
      rw [show i+1=m from hl] at hp
      linarith
  have h := Finset.sum_le_sum localBound
  rw [sum_add_distrib, sum_range_sub, ← Finset.mul_sum, ← Finset.mul_sum] at h
  have h0 : f 0 = 0 := by simp [f,left]
  have hm : f m = 0 := by simp [f,last]
  rw [h0,hm] at h
  linarith

theorem path_saturated (m : ℕ) (w : ℕ → ℝ) (c : ℝ)
    (left : w 0 = 0) (right : w (m+1) = 0)
    (eig : ∀ i < m, w i + w (i+2) = 2*c*w (i+1)) :
    (∑ i ∈ range m, w (i+1)*w (i+2)) = c * (∑ i ∈ range m, w (i+1)^2) := by
  let f : ℕ → ℝ := fun i => w i*w (i+1)
  have hd : (∑ i ∈ range m, 2*(w (i+1)*w (i+2))) =
      ∑ i ∈ range m, (2*c*w (i+1)^2 + (f (i+1)-f i)) := by
    apply Finset.sum_congr rfl
    intro i hi
    dsimp [f]
    have h := congrArg (fun z : ℝ => z*w (i+1)) (eig i (mem_range.mp hi))
    linarith
  rw [sum_add_distrib, sum_range_sub, ← Finset.mul_sum, ← Finset.mul_sum] at hd
  have h0 : f 0 = 0 := by simp [f,left]
  have hm : f m = 0 := by simp [f,right]
  rw [h0,hm] at hd
  linarith

def angle (m : ℕ) : ℝ := Real.pi / ((m : ℝ) + 1)
def weights (m i : ℕ) : ℝ := Real.sin ((i : ℝ) * angle m)

theorem right_end (m : ℕ) : weights m (m+1) = 0 := by
  unfold weights angle
  push_cast
  rw [mul_div_cancel₀ _ (by positivity : (m:ℝ)+1 ≠ 0), Real.sin_pi]

theorem weight_positive (m i : ℕ) (hi : i < m) : 0 < weights m (i+1) := by
  unfold weights angle
  apply Real.sin_pos_of_pos_of_lt_pi
  · positivity
  push_cast
  rw [← mul_div_assoc]
  apply (div_lt_iff₀ (by positivity : (0:ℝ) < (m:ℝ)+1)).2
  have h : (i:ℝ) < m := by exact_mod_cast hi
  nlinarith [mul_pos (sub_pos.mpr h) Real.pi_pos]

theorem sine_rec (m i : ℕ) :
    weights m i + weights m (i+2) = 2*Real.cos (angle m) * weights m (i+1) := by
  unfold weights
  push_cast
  have hs := sine_mode (((i:ℝ)+1)*angle m) (angle m)
  rw [show ((i:ℝ)+1)*angle m - angle m = (i:ℝ)*angle m by ring,
      show ((i:ℝ)+1)*angle m + angle m = ((i:ℝ)+2)*angle m by ring] at hs
  exact hs

theorem best_reference (m : ℕ) (x : ℕ → ℝ) (last : x m = 0) :
    (∑ i ∈ range m, x i*x (i+1)) ≤ Real.cos (angle m) * (∑ i ∈ range m, x i^2) :=
  path_bound m x (weights m) (Real.cos (angle m)) (by simp [weights]) (right_end m)
    last (weight_positive m) (fun i _ => sine_rec m i)

theorem optimal_reference (m : ℕ) :
    (∑ i ∈ range m, weights m (i+1)*weights m (i+2)) =
      Real.cos (angle m) * (∑ i ∈ range m, weights m (i+1)^2) :=
  path_saturated m (weights m) (Real.cos (angle m)) (by simp [weights]) (right_end m)
    (fun i _ => sine_rec m i)

/- One pulse and the comparison of two signs. -/
theorem clock_force (p g L : ℝ) :
    (p - g*L)^2 / 2 = p^2 / 2 - p*L*g + L^2*g^2/2 := by ring

theorem positive_energy (p q r s g L : ℝ) :
    0 ≤ (p^2 + (q-g*L)^2 + r^2 + s^2)/2 := by positivity

theorem one_shift (s m g ε : ℝ) (hs : s^2=1) (hm : m^2=1) :
    (s-g*(ε*m))^2/2 - 1/2 = -ε*(s*m)*g + ε^2*g^2/2 := by
  linear_combination hs/2 + (g^2*ε^2/2)*hm

theorem two_shift (a b m r g ε : ℝ) (ha : a^2=1) (hb : b^2=1)
    (hm : m^2=1) (hr : r^2=1) :
    (a-g*(ε*m))^2/2 + (b-g*(ε*r))^2/2 - 1 =
      -ε*(a*m+b*r)*g + ε^2*g^2 := by
  linear_combination ha/2 + hb/2 + (g^2*ε^2/2)*hm + (g^2*ε^2/2)*hr

theorem common_reversal (a m r : ℝ) (ha : a^2 = 1) :
    (-a*m)*(-a*r) = m*r := by
  linear_combination (m*r)*ha

theorem opposite_alignment (a m r : ℝ) (ha : a^2 = 1) :
    (-a*m)*(a*r) = -(m*r) := by
  linear_combination (-m*r)*ha

theorem flag_projector (p : ℝ) (hp : p^2=1) :
    ((1-p)/2)^2 = (1-p)/2 := by linarith

theorem no_absolute_sign (a b c d : ℝ) :
    ((a-b)+(b-a)+(c-d)+(d-c))/4 = 0 := by ring

theorem dilation_increment (t b E h : ℝ) (hb : b ≠ 0) :
    b*((h+E)*t/b^2-h*t/b^2)=E*t/b := by field_simp; ring

theorem circle_limit (p d : ℝ) (hd : d ≤ 1)
    (h : p ≤ 1/2 + d/4) : p ≤ 3/4 := by linarith

theorem witness (n p : ℝ) (hn : 169 ≤ n)
    (h : 1-p ≤ (84/n)^2) : 3/4 < p := by
  have hx : 84/n < 1/2 := (div_lt_iff₀ (by linarith : 0 < n)).2 (by linarith)
  have hy : 0 ≤ 84/n := div_nonneg (by norm_num) (by linarith)
  nlinarith

theorem read_interval (b t : ℝ) (hb : 95/100 ≤ b) (hb' : b ≤ 105/100)
    (ht : 42/10 ≤ t) (ht' : t ≤ 475/100) : 4 ≤ t/b ∧ t/b ≤ 5 := by
  have hp : 0 < b := by linarith
  exact ⟨(le_div_iff₀ hp).2 (by linarith), (div_le_iff₀ hp).2 (by linarith)⟩

end

#print axioms same_step
#print axioms five_circles
#print axioms charge_span
#print axioms energy_floor
#print axioms circle_pair
#print axioms sector_coherence
#print axioms path_edge
#print axioms sine_mode
#print axioms path_bound
#print axioms path_saturated
#print axioms right_end
#print axioms weight_positive
#print axioms sine_rec
#print axioms best_reference
#print axioms optimal_reference
#print axioms clock_force
#print axioms positive_energy
#print axioms one_shift
#print axioms two_shift
#print axioms common_reversal
#print axioms opposite_alignment
#print axioms flag_projector
#print axioms no_absolute_sign
#print axioms dilation_increment
#print axioms circle_limit
#print axioms witness
#print axioms read_interval
end Record238
