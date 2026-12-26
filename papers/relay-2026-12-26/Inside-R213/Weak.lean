import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith

namespace Weak213
noncomputable section

-- The partner's level is 1 or 2. The nonnegative weight need not be uniform.
def Level (a : ℝ) : Prop := a = 1 ∨ a = 2

theorem low_square {v : ℝ} (hv : |v - 1| ≤ 1/8) : v^2 ≤ 81/64 := by
  obtain ⟨hl, hu⟩ := abs_le.mp hv
  nlinarith

theorem high_square {v : ℝ} (hv : |v - 2| ≤ 1/8) : 225/64 ≤ v^2 := by
  have hl := (abs_le.mp hv).1
  nlinarith

theorem weighted_low {v w : ℝ} (hv : |v - 1| ≤ 1/8) (hw : 0 ≤ w) :
    w*v^2 ≤ w*(81/64) :=
  mul_le_mul_of_nonneg_left (low_square hv) hw

theorem weighted_high {v w : ℝ} (hv : |v - 2| ≤ 1/8) (hw : 0 ≤ w) :
    w*(225/64) ≤ w*v^2 :=
  mul_le_mul_of_nonneg_left (high_square hv) hw

-- M and N are the true integrated mass and signal. The weighted
-- integration step and the measurement bounds are external inputs.
def Measurement (M N m n : ℝ) : Prop :=
  0 < M ∧ |m - M| ≤ M/16 ∧ |n - N| ≤ M/4

def Port (a M N m n : ℝ) : Prop :=
  Level a ∧ Measurement M N m n ∧
    (a = 1 → N ≤ (81/64)*M) ∧ (a = 2 → (225/64)*M ≤ N)

def Read (a M m n : ℝ) : Prop :=
  (a = 1 ∧ n - 2*m ≤ -(23/64)*M) ∨ (a = 2 ∧ (73/64)*M ≤ n - 2*m)

variable {a M N m n : ℝ}

theorem mass_positive (h : Measurement M N m n) : 0 < m := by
  have hl := (abs_le.mp h.2.1).1
  linarith only [h.1, hl]

theorem low_margin (h : Measurement M N m n) (hl : N ≤ (81/64)*M) :
    n - 2*m ≤ -(23/64)*M := by
  linarith only [hl, (abs_le.mp h.2.1).1, (abs_le.mp h.2.2).2]

theorem high_margin (h : Measurement M N m n) (hh : (225/64)*M ≤ N) :
    (73/64)*M ≤ n - 2*m := by
  linarith only [hh, (abs_le.mp h.2.1).2, (abs_le.mp h.2.2).1]

theorem port_reads (h : Port a M N m n) : Read a M m n := by
  obtain ⟨ha, hm, hl, hh⟩ := h
  rcases ha with h1 | h2
  · exact Or.inl ⟨h1, low_margin hm (hl h1)⟩
  · exact Or.inr ⟨h2, high_margin hm (hh h2)⟩

theorem decode (h : Port a M N m n) :
    (n - 2*m < 0 ↔ a = 1) ∧ (0 < n - 2*m ↔ a = 2) := by
  have hp : 0 < M := h.2.1.1
  rcases port_reads h with ⟨ha, hy⟩ | ⟨ha, hy⟩ <;>
    constructor <;> constructor <;> intro h' <;> linarith

-- The two receivers may have unrelated masses and measurement errors.
theorem two_way {b P Q p q : ℝ} (hu : Port b M N m n) (hv : Port a P Q p q) :
    Read b M m n ∧ Read a P p q ∧ (0 < n - 2*m ↔ b = 2) ∧ (0 < q - 2*p ↔ a = 2) :=
  ⟨port_reads hu, port_reads hv, (decode hu).2, (decode hv).2⟩

end
end Weak213

#print axioms Weak213.low_square
#print axioms Weak213.high_square
#print axioms Weak213.weighted_low
#print axioms Weak213.weighted_high
#print axioms Weak213.mass_positive
#print axioms Weak213.low_margin
#print axioms Weak213.high_margin
#print axioms Weak213.port_reads
#print axioms Weak213.decode
#print axioms Weak213.two_way
