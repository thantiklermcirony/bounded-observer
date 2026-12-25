import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.ODE.Gronwall
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Module
import Mathlib.Tactic.Positivity

open Real Filter Set
open scoped Topology
noncomputable section

namespace Flight

set_option maxHeartbeats 1200000

def amp (k j : ℕ) (t : ℝ) : ℝ := sin t ^ k * cos t ^ j

theorem derivative (k j : ℕ) (t : ℝ) : HasDerivAt (amp k j)
    (k * amp (k-1) (j+1) t - j * amp (k+1) (j-1) t) t := by
  convert ((hasDerivAt_sin t).pow k).mul ((hasDerivAt_cos t).pow j) using 1
  · funext u
    simp [amp]
  unfold amp
  cases k <;> cases j <;> simp only [Nat.cast_succ, Nat.cast_zero,
    Nat.succ_sub_one, Nat.zero_sub, Pi.pow_apply, pow_succ, pow_zero] <;> ring

abbrev Vec (m : ℕ) := Fin (m+1) → ℝ

def clip (m i : ℕ) : Fin (m+1) := ⟨min i m, by omega⟩

def rhs (m : ℕ) (v : Vec m) (k : Fin (m+1)) : ℝ :=
  k.val * v (clip m (k.val-1)) - ((m-k.val : ℕ) : ℝ) * v (clip m (k.val+1))

def path (m : ℕ) (t : ℝ) (k : Fin (m+1)) := amp k.val (m-k.val) t

theorem solves (m : ℕ) (t : ℝ) :
    HasDerivAt (path m) (rhs m (path m t)) t := by
  apply hasDerivAt_pi.mpr
  intro k
  change HasDerivAt (amp k.val (m-k.val)) _ _
  convert derivative k.val (m-k.val) t using 1
  unfold rhs path clip
  dsimp only
  congr 1
  · by_cases h : k.val = 0
    · simp [h]
    · congr 2 <;> omega
  · by_cases h : k.val = m
    · simp [h]
    · congr 2 <;> omega

theorem bound (m : ℕ) (v : Vec m) : ‖rhs m v‖ ≤ m * ‖v‖ := by
  apply (pi_norm_le_iff_of_nonneg (by positivity)).mpr
  intro k
  unfold rhs
  rw [Real.norm_eq_abs]
  refine (abs_sub _ _).trans ?_
  rw [abs_mul, abs_mul, abs_of_nonneg (Nat.cast_nonneg k.val),
    abs_of_nonneg (show (0:ℝ) ≤ ((m-k.val : ℕ) : ℝ) by positivity), ← Real.norm_eq_abs, ← Real.norm_eq_abs]
  refine (add_le_add (mul_le_mul_of_nonneg_left (norm_le_pi_norm v _) (Nat.cast_nonneg _))
    (mul_le_mul_of_nonneg_left (norm_le_pi_norm v _) (Nat.cast_nonneg _))).trans ?_
  rw [← add_mul, ← Nat.cast_add, Nat.add_sub_of_le (by omega)]

theorem launch (m : ℕ) (k : Fin (m+1)) :
    path m 0 k = if k.val = 0 then 1 else 0 := by
  by_cases h : k.val = 0 <;> simp [path, amp, h]

theorem unique (m : ℕ) (f : ℝ → Vec m)
    (h : ∀ t, HasDerivAt f (rhs m (f t)) t)
    (initial : ∀ k, f 0 k = if k.val = 0 then 1 else 0)
    (t : ℝ) (ht : 0 ≤ t) : f t = path m t := by
  let g := f - path m
  have dg (u : ℝ) : HasDerivAt g (rhs m (g u)) u := by
    convert (h u).sub (solves m u) using 1
    funext k
    simp only [g, rhs, Pi.sub_apply]
    ring
  have hz : g 0 = 0 := by
    funext k
    simp [g, initial, launch]
  have z := eq_zero_of_abs_deriv_le_mul_abs_self_of_eq_zero_right
    (b := t) (K := m) (f' := fun u => rhs m (g u))
    (fun u _ => (dg u).continuousAt.continuousWithinAt)
    (fun u _ => (dg u).hasDerivWithinAt) hz (fun _ _ => bound m _) t ⟨ht, le_rfl⟩
  exact sub_eq_zero.mp z

theorem transfer (m : ℕ) (f : ℝ → Vec m)
    (h : ∀ t, HasDerivAt f (rhs m (f t)) t)
    (initial : ∀ k, f 0 k = if k.val = 0 then 1 else 0)
    (k : Fin (m+1)) : f (π/2) k = if k.val = m then 1 else 0 := by
  rw [unique m f h initial _ (by positivity)]
  by_cases e : k.val = m
  · simp [e, path, amp]
  · have q : m-k.val ≠ 0 := by omega
    simp [e, path, amp, zero_pow q]

end Flight
#print axioms Flight.derivative
#print axioms Flight.solves
#print axioms Flight.bound
#print axioms Flight.launch
#print axioms Flight.unique
#print axioms Flight.transfer
