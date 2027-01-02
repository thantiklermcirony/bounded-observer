import Mathlib
namespace Port
open Matrix
/-! A nonzero positive line spread eventually reverses the energy order.
    At one line only, the port part separates. -/

theorem enough (a s : ℝ) (pos : 0 < s) :
    ∃ n : ℕ, a - (n:ℝ)*s < 0 := by
  obtain ⟨n,h⟩ := exists_nat_gt (a/s)
  exact ⟨n, sub_neg.mpr ((div_lt_iff₀ pos).mp h)⟩

theorem one_line (a b : ℝ) (ordered : a ≤ b)
    (cycles : ∀ n : ℕ, 0 ≤ ((n:ℝ)+1)*a - (n:ℝ)*b) :
    a = b ∧ 0 ≤ a := by
  have base := cycles 0
  constructor
  · by_contra ne
    obtain ⟨n,h⟩ := enough a (b-a) (sub_pos.mpr (lt_of_le_of_ne ordered ne))
    linarith [cycles n]
  · simpa using base

theorem none_neutral (a v : ℝ) (hv : 0 ≤ v)
    (cycles : ∀ n : ℕ, 0 ≤ a - (n:ℝ)*v) : v = 0 := by
  by_contra ne
  obtain ⟨n,h⟩ := enough a v (lt_of_le_of_ne hv (Ne.symm ne))
  exact (not_lt_of_ge (cycles n)) h

theorem release (w r norm : ℝ) (hw : w < 0) (hr : r < 1) (hn : 0 < norm) :
    0 < -w * (1-r) * norm :=
  mul_pos (mul_pos (neg_pos.mpr hw) (sub_pos.mpr hr)) hn

variable {ι : Type*} [Fintype ι]
local notation "B" => Matrix ι ι ℂ
local notation "M" => Matrix (Fin 2) (Fin 2) B

theorem autonomous [DecidableEq ι] (H : M) (a : B)
    (step : H * single 1 0 (1:B) - single 1 0 (1:B) * H = single 1 0 a)
    (herm : H 1 0 = (H 0 1).conjTranspose) :
    H 0 1 = 0 ∧ H 1 0 = 0 ∧ H 1 1 = H 0 0 + a := by
  have z := congrArg (fun V : M => V 0 0) step
  have e := congrArg (fun V : M => V 1 0) step
  simp [Matrix.mul_apply, Matrix.single_apply] at z e
  refine ⟨z, ?_, ?_⟩
  · simp [herm, z]
  · rw [sub_eq_iff_eq_add] at e
    exact e.trans (add_comm _ _)

end Port
#print axioms Port.enough
#print axioms Port.one_line
#print axioms Port.none_neutral
#print axioms Port.release
#print axioms Port.autonomous
