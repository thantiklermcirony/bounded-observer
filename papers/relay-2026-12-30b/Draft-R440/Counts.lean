import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Counts440

open Finset

-- The cycle may have any positive length, including the trivial case d = 1.
-- Natural subtraction charges only the downward jumps.
variable {d : ℕ} [NeZero d] (n : ZMod d → ℕ)

def dropAt (i : ZMod d) : ℕ := n i - n (i + 1)

def loss : ℕ := ∑ i, dropAt n i

def minimum : ℕ := (univ.image n).min' (univ_nonempty.image n)

theorem minimumAttained : ∃ j, n j = minimum n := by
  obtain ⟨j, _, h⟩ := mem_image.mp ((univ.image n).min'_mem (univ_nonempty.image n))
  exact ⟨j,h⟩

theorem minimumLe (i : ZMod d) : minimum n ≤ n i :=
  min'_le _ _ (mem_image.mpr ⟨i, mem_univ i, rfl⟩)

-- Telescope along a forward path, even if it wraps around the labels.
omit [NeZero d] in
theorem path (i : ZMod d) (k : ℕ) :
    n i ≤ n (i + k) + ∑ t ∈ range k, dropAt n (i + t) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [sum_range_succ, Nat.cast_succ, ← add_assoc i]
    unfold dropAt at ih ⊢
    omega

-- A path of length at most d uses each directed edge at most once.
theorem pathLoss (i : ZMod d) (k : ℕ) (hk : k ≤ d) :
    ∑ t ∈ range k, dropAt n (i + t) ≤ loss n := by
  apply sum_le_sum_of_injOn (fun t : ℕ => i + (t : ZMod d))
  · intro x hx y hy he
    have hx' : x < d := (mem_range.mp hx).trans_le hk
    have hy' : y < d := (mem_range.mp hy).trans_le hk
    have h := congrArg ZMod.val (add_left_cancel he : (x : ZMod d) = y)
    rwa [ZMod.val_natCast_of_lt hx', ZMod.val_natCast_of_lt hy'] at h
  · exact subset_univ _
  · exact fun _ _ => le_rfl
  · exact fun _ _ _ => Nat.zero_le _

theorem pair (i j : ZMod d) : n i ≤ n j + loss n := by
  have h := (path n i (j - i).val).trans
    (Nat.add_le_add_left (pathLoss n i _ (ZMod.val_lt (j - i)).le) _)
  simpa only [ZMod.natCast_zmod_val, add_sub_cancel] using h

theorem pointwise (i : ZMod d) : n i ≤ minimum n + loss n := by
  obtain ⟨j, hj⟩ := minimumAttained n
  rw [← hj]
  exact pair n i j

-- One label attains the minimum. Only the other d - 1 can contribute.
theorem totalBound : (∑ i, n i) ≤ d * minimum n + (d - 1) * loss n := by
  obtain ⟨j,hj⟩ := minimumAttained n
  have hd : 1 ≤ d := Nat.pos_of_ne_zero (NeZero.ne d)
  calc
    _ = (∑ i ∈ univ.erase j, n i) + n j := (sum_erase_add _ n (mem_univ j)).symm
    _ ≤ (∑ _i ∈ univ.erase j, (minimum n + loss n)) + minimum n :=
      Nat.add_le_add (sum_le_sum fun i _ => pointwise n i) hj.le
    _ = (d - 1) * (minimum n + loss n) + minimum n := by
      rw [sum_const, nsmul_eq_mul, card_erase_of_mem (mem_univ j), card_univ, ZMod.card,
        Nat.cast_id]
    _ = _ := by
      rw [Nat.mul_add, add_right_comm, ← Nat.succ_mul, Nat.succ_eq_add_one,
        Nat.sub_add_cancel hd]

theorem excess : (∑ i, n i) - d * minimum n ≤ (d - 1) * loss n := by
  have h := totalBound n
  omega

theorem constantOfZero (h : loss n = 0) (i : ZMod d) : n i = minimum n := by
  have hi := pointwise n i
  rw [h, add_zero] at hi
  exact le_antisymm hi (minimumLe n i)

theorem dividesOfZero (h : loss n = 0) : d ∣ ∑ i, n i := by
  refine ⟨minimum n, ?_⟩
  calc
    _ = ∑ _i : ZMod d, minimum n := sum_congr rfl fun i _ => constantOfZero n h i
    _ = _ := by rw [sum_const, nsmul_eq_mul, card_univ, ZMod.card, Nat.cast_id]

end Counts440

#print axioms Counts440.minimumAttained
#print axioms Counts440.minimumLe
#print axioms Counts440.path
#print axioms Counts440.pathLoss
#print axioms Counts440.pair
#print axioms Counts440.pointwise
#print axioms Counts440.totalBound
#print axioms Counts440.excess
#print axioms Counts440.constantOfZero
#print axioms Counts440.dividesOfZero
