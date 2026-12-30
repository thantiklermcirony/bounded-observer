import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Residual437

open Finset
open scoped RealInnerProductSpace

def loss (s : ℕ → ℝ) (n : ℕ) := s n - s (n+1)

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

-- Moving one adjoint step across the inner product adds one forward step.
theorem shift (X Y : ℕ → E) (s : ℕ → ℝ)
    (initial : ∀ i, ⟪Y 0,X i⟫ = s i)
    (dual : ∀ n i, ⟪Y (n+1),X i⟫ = ⟪Y n,X (i+1)⟫) (n i : ℕ) :
    ⟪Y n,X i⟫ = s (n+i) := by
  induction n generalizing i with
  | zero => simpa using initial i
  | succ n ih => rw [dual, ih, show n+1+i = n+(i+1) by omega]

noncomputable def remainder (t : Finset ℕ) (c : ℕ → ℝ) (X : ℕ → E) : E :=
  X 0 - ∑ i ∈ t, c i • (X i - X (i+1))

theorem overlap (t : Finset ℕ) (c s : ℕ → ℝ) (X : ℕ → E) (Y : E) (n : ℕ)
    (pair : ∀ i, ⟪Y,X i⟫ = s (n+i)) :
    s n = ⟪Y,remainder t c X⟫ + ∑ i ∈ t, c i * loss s (n+i) := by
  rw [remainder, inner_sub_right, inner_sum, pair, Nat.add_zero]
  simp_rw [real_inner_smul_right, inner_sub_right, pair, loss, Nat.add_assoc]
  exact (sub_add_cancel _ _).symm

theorem signed (t : Finset ℕ) (c s : ℕ → ℝ) (X : ℕ → E) (Y : E)
    (n : ℕ) (r : ℝ) (pair : ∀ i, ⟪Y,X i⟫ = s (n+i))
    (energy : ‖Y‖^2 ≤ s n) (fit : ‖remainder t c X‖ ≤ r) :
    s n ≤ r * Real.sqrt (s n) + ∑ i ∈ t, c i * loss s (n+i) := by
  have h : ⟪Y,remainder t c X⟫ ≤ r * Real.sqrt (s n) := by
    rw [mul_comm r]
    exact le_trans (real_inner_le_norm _ _) (mul_le_mul
      (Real.le_sqrt_of_sq_le energy) fit (norm_nonneg _) (Real.sqrt_nonneg _))
  exact le_trans (overlap t c s X Y n pair).le (add_le_add_left h _)

theorem positivePart (t : Finset ℕ) (c s : ℕ → ℝ) (n : ℕ) (r : ℝ)
    (fall : Antitone s)
    (bound : s n ≤ r * Real.sqrt (s n) + ∑ i ∈ t, c i * loss s (n+i)) :
    s n ≤ r * Real.sqrt (s n) + ∑ i ∈ t, max (c i) 0 * loss s (n+i) := by
  refine le_trans bound (add_le_add_right (sum_le_sum ?_) _)
  intro i _
  exact mul_le_mul_of_nonneg_right (le_max_left _ _)
    (sub_nonneg.mpr (fall (Nat.le_succ _)))

-- Every earlier decrement in the interval pays at least the later decrement.
theorem paid (s : ℕ → ℝ) (flat : Antitone (loss s)) (m k j : ℕ)
    (limit : m+k ≤ j+1) : (k : ℝ)*loss s j ≤ s m - s (m+k) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have hd := flat (show m+k ≤ j by omega)
    change loss s j ≤ s (m+k) - s (m+k+1) at hd
    rw [Nat.cast_succ, ← Nat.add_assoc]
    linarith only [hd, ih (by omega)]

theorem lossCeiling (s : ℕ → ℝ) (flat : Antitone (loss s))
    (m u j : ℕ) (hm : m < u) (hu : u ≤ j+1) :
    loss s j ≤ (s m - s u) / ((u-m : ℕ) : ℝ) := by
  have h := paid s flat m (u-m) j (by omega)
  rw [Nat.add_sub_of_le hm.le] at h
  rw [le_div_iff₀ (Nat.cast_pos.mpr (Nat.sub_pos_of_lt hm)), mul_comm]
  exact h

theorem twoCeilings (s : ℕ → ℝ) (flat : Antitone (loss s))
    (pos : ∀ i, 0 ≤ s i) (m n i : ℕ) (hm : m < n) :
    loss s (n+i) ≤ min (s m / ((n+i+1-m : ℕ) : ℝ))
      ((s m-s n) / ((n-m : ℕ) : ℝ)) := by
  apply le_min
  · exact le_trans (lossCeiling s flat m (n+i+1) (n+i) (by omega) le_rfl)
      (div_le_div_of_nonneg_right (sub_le_self _ (pos _)) (Nat.cast_nonneg _))
  · exact lossCeiling s flat m n (n+i) hm (by omega)

theorem late (t : Finset ℕ) (c s : ℕ → ℝ) (n : ℕ) (r : ℝ)
    (fall : Antitone s) (flat : Antitone (loss s)) (pos : ∀ i, 0 ≤ s i)
    (initial : s 0 = 1)
    (bound : s n ≤ r * Real.sqrt (s n) + ∑ i ∈ t, c i * loss s (n+i)) :
    s n ≤ r * Real.sqrt (s n) +
      ∑ i ∈ t, max (c i) 0 / (((n+i+1 : ℕ) : ℝ)) := by
  refine le_trans (positivePart t c s n r fall bound) (add_le_add_right (sum_le_sum ?_) _)
  intro i _
  have h := lossCeiling s flat 0 (n+i+1) (n+i) (by omega) le_rfl
  rw [initial, Nat.sub_zero] at h
  have h' := le_trans h (div_le_div_of_nonneg_right
    (sub_le_self _ (pos _)) (Nat.cast_nonneg _))
  simpa only [mul_one_div] using mul_le_mul_of_nonneg_left h' (le_max_right (c i) 0)

theorem rootCap (y r a b : ℝ) (hy : 0 ≤ y) (ha : 0 < a)
    (bound : a*y ≤ r * Real.sqrt y + b) :
    y ≤ ((r + Real.sqrt (r^2+4*a*b))/(2*a))^2 := by
  have sq : (2*a*Real.sqrt y - r)^2 ≤ r^2+4*a*b := by
    linarith only [mul_le_mul_of_nonneg_left bound ha.le,
      congrArg (fun z : ℝ => a^2*z) (Real.sq_sqrt hy)]
  have h : Real.sqrt y ≤ (r + Real.sqrt (r^2+4*a*b))/(2*a) := by
    rw [le_div_iff₀ (show 0 < 2*a by linarith)]
    linarith only [Real.le_sqrt_of_sq_le sq]
  exact le_trans (Real.sq_sqrt hy).ge (pow_le_pow_left₀ (Real.sqrt_nonneg _) h 2)

-- A linear majorant on partial sums allows negative coefficients to help.
theorem abelStep (c x : ℕ → ℝ) (a b : ℝ) (N : ℕ) (flat : Antitone x)
    (cap : ∀ k ≤ N, (∑ i ∈ range k, c i) ≤ a + b*(k : ℝ)) :
    (∑ i ∈ range N, c i * x i) +
        (a + b*(N : ℝ) - ∑ i ∈ range N, c i)*x N ≤
      a*x 0 + b*(∑ i ∈ range N, x i) := by
  induction N with
  | zero => simp
  | succ N ih =>
    have prev := ih (fun k hk => cap k (Nat.le_succ_of_le hk))
    have diff := mul_nonneg (sub_nonneg.mpr (cap (N+1) le_rfl))
      (sub_nonneg.mpr (flat (Nat.le_succ N)))
    simp only [sum_range_succ, Nat.cast_succ] at diff ⊢
    linarith only [prev, diff]

theorem abelBound (c x : ℕ → ℝ) (a b : ℝ) (N : ℕ)
    (flat : Antitone x) (pos : 0 ≤ x N)
    (cap : ∀ k ≤ N, (∑ i ∈ range k, c i) ≤ a + b*(k : ℝ)) :
    (∑ i ∈ range N, c i * x i) ≤ a*x 0 + b*(∑ i ∈ range N, x i) := by
  have h := mul_nonneg (sub_nonneg.mpr (cap N le_rfl)) pos
  exact le_trans (le_add_of_nonneg_right h) (abelStep c x a b N flat cap)

theorem lossSum (s : ℕ → ℝ) (n N : ℕ) :
    (∑ i ∈ range N, loss s (n+i)) = s n - s (n+N) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [sum_range_succ, ih, loss, ← Nat.add_assoc]
    ring

theorem prefixBound (s c : ℕ → ℝ) (m n N : ℕ) (r A B : ℝ)
    (hm : m ≤ n) (ha : 0 ≤ A) (hb : 0 ≤ B)
    (fall : Antitone s) (flat : Antitone (loss s)) (pos : ∀ i, 0 ≤ s i)
    (cap : ∀ k ≤ N, (∑ i ∈ range k, c i) ≤ A*((n-m : ℕ) : ℝ) + B*(k : ℝ))
    (bound : s n ≤ r * Real.sqrt (s n) + ∑ i ∈ range N, c i * loss s (n+i)) :
    (1+A-B)*s n ≤ r*Real.sqrt (s n) + A*s m := by
  have h := abelBound c (fun i => loss s (n+i)) _ B N
    (fun _ _ h => flat (Nat.add_le_add_left h n))
    (sub_nonneg.mpr (fall (Nat.le_succ _))) cap
  rw [lossSum, Nat.add_zero] at h
  have head := paid s flat m (n-m) n (by omega)
  rw [Nat.add_sub_of_le hm] at head
  linarith only [bound, h, mul_le_mul_of_nonneg_left head ha, mul_nonneg hb (pos (n+N))]

theorem certificate (s c : ℕ → ℝ) (m n N : ℕ) (r A B : ℝ) (X : ℕ → E) (Y : E)
    (hm : m ≤ n) (ha : 0 ≤ A) (hb : 0 ≤ B) (slope : B < 1+A)
    (fall : Antitone s) (flat : Antitone (loss s)) (pos : ∀ i, 0 ≤ s i)
    (cap : ∀ k ≤ N, (∑ i ∈ range k, c i) ≤ A*((n-m : ℕ) : ℝ) + B*(k : ℝ))
    (pair : ∀ i, ⟪Y,X i⟫ = s (n+i)) (energy : ‖Y‖^2 ≤ s n)
    (fit : ‖remainder (range N) c X‖ ≤ r) :
    s n ≤ ((r + Real.sqrt (r^2+4*(1+A-B)*(A*s m)))/(2*(1+A-B)))^2 :=
  rootCap _ _ _ _ (pos n) (sub_pos.mpr slope)
    (prefixBound s c m n N r A B hm ha hb fall flat pos cap
      (signed (range N) c s X Y n r pair energy fit))

end Residual437

#print axioms Residual437.shift
#print axioms Residual437.overlap
#print axioms Residual437.signed
#print axioms Residual437.positivePart
#print axioms Residual437.paid
#print axioms Residual437.lossCeiling
#print axioms Residual437.twoCeilings
#print axioms Residual437.late
#print axioms Residual437.rootCap
#print axioms Residual437.abelStep
#print axioms Residual437.abelBound
#print axioms Residual437.lossSum
#print axioms Residual437.prefixBound
#print axioms Residual437.certificate
