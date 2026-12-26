import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Record213
noncomputable section

-- Dimensionless variables for either receiver. The integral estimates
-- for the ODE and passage from pointwise bounds to means are inputs.
def Level (a : ℝ) : Prop := a = 1 ∨ a = 2

def Box (x : ℝ) : Prop := 7/8 ≤ x ∧ x ≤ 17/8

def threshold : ℝ := 1476/512
def margin : ℝ := 19/512

theorem margin_pos : 0 < margin := by
  norm_num [margin]

theorem target_box {a x : ℝ} (ha : Level a) (hx : |x - a| < 1/8) :
    7/8 < x ∧ x < 17/8 := by
  obtain ⟨hl, hu⟩ := abs_lt.mp hx
  rcases ha with rfl | rfl <;> constructor <;> linarith

theorem initial_box {a x : ℝ} (ha : Level a) (hx : |x - a| ≤ 1/32) :
    Box x := by
  obtain ⟨hl, hu⟩ := target_box ha (lt_of_le_of_lt hx (by norm_num))
  exact ⟨hl.le, hu.le⟩

theorem force_upper {u v b : ℝ} (hu : Box u) (hv : Box v) (hb : v ≤ b) :
    u*v^2 ≤ (17/8)*b^2 := by
  have hv0 : 0 ≤ v := by linarith [hv.1]
  have hs : v^2 ≤ b^2 := by nlinarith
  exact mul_le_mul hu.2 hs (sq_nonneg v) (by norm_num)

theorem acceleration_bound {u v : ℝ} (hu : Box u) (hv : Box v) :
    |-u*v^2| ≤ (17/8 : ℝ)^3 ∧ (17/8 : ℝ)^3 < 10 := by
  have h := force_upper hu hv hv.2
  have hp : 0 ≤ u*v^2 := mul_nonneg (by linarith [hu.1]) (sq_nonneg v)
  rw [neg_mul, abs_neg, abs_of_nonneg hp]
  constructor <;> linarith

-- x - a = initial offset + initial velocity * t + integral remainder.
theorem position_bound {x a offset speed t rem : ℝ}
    (he : x - a = offset + speed*t + rem)
    (ho : |offset| ≤ 1/32) (hs : |speed| ≤ 1/64)
    (ht : 0 ≤ t) (ht' : t ≤ 1/8) (hr : |rem| ≤ 5*t^2) :
    |x - a| ≤ 57/512 := by
  have hst : |speed*t| ≤ (1/64 : ℝ)*(1/8) := by
    rw [abs_mul, abs_of_nonneg ht]
    exact mul_le_mul hs ht' ht (by norm_num)
  have ht2 : t^2 ≤ (1/8 : ℝ)^2 := by nlinarith
  rw [he]
  linarith only [abs_add_le (offset + speed*t) rem, abs_add_le offset (speed*t),
    ho, hst, hr, ht2]

theorem interior {a x : ℝ} (ha : Level a) (hx : |x - a| ≤ 57/512) :
    |x - a| < 1/8 ∧ 7/8 < x ∧ x < 17/8 := by
  have h := lt_of_le_of_lt hx (show (57/512 : ℝ) < 1/8 by norm_num)
  exact ⟨h, target_box ha h⟩

theorem own_bit {a x : ℝ} (ha : Level a) (hx : |x - a| ≤ 1/8) :
    (x < 3/2 ↔ a = 1) ∧ (3/2 < x ↔ a = 2) := by
  obtain ⟨hl, hu⟩ := abs_le.mp hx
  rcases ha with rfl | rfl <;> constructor <;> constructor <;> intro h <;> linarith

theorem low_force {u v : ℝ} (hu : Box u) (hv : |v - 1| ≤ 1/8) :
    u*v^2 ≤ 1377/512 := by
  obtain ⟨hl, hh⟩ := abs_le.mp hv
  have h := force_upper hu (show Box v from ⟨by linarith, by linarith⟩)
    (show v ≤ 9/8 by linarith)
  linarith only [h]

theorem high_force {u v : ℝ} (hu : Box u) (hv : |v - 2| ≤ 1/8) :
    1575/512 ≤ u*v^2 := by
  have hl := (abs_le.mp hv).1
  have hs : (15/8 : ℝ)^2 ≤ v^2 := by nlinarith
  have h := mul_le_mul hu.1 hs (sq_nonneg _) (by linarith [hu.1])
  linarith only [h]

-- The measured value is -8 times the final velocity, with signed error
-- in that scaled reading. The initial velocity contributes another bias.
theorem read_bias {vi vf mean err y : ℝ} (hi : |vi| ≤ 1/64)
    (he : vf = vi - mean/8) (hm : y = -8*vf + err) (herr : |err| ≤ 1/32) :
    |y - mean| ≤ 80/512 := by
  obtain ⟨hi1, hi2⟩ := abs_le.mp hi
  obtain ⟨he1, he2⟩ := abs_le.mp herr
  apply abs_le.mpr
  constructor <;> linarith

def MeanBounds (a mean : ℝ) : Prop :=
  (a = 1 → mean ≤ 1377/512) ∧ (a = 2 → 1575/512 ≤ mean)

def Read (a y : ℝ) : Prop :=
  (a = 1 ∧ y ≤ threshold - margin) ∨ (a = 2 ∧ threshold + margin ≤ y)

theorem read_with_margin {a mean y : ℝ} (ha : Level a) (hb : MeanBounds a mean)
    (hy : |y - mean| ≤ 80/512) : Read a y := by
  obtain ⟨hl, hu⟩ := abs_le.mp hy
  rcases ha with h | h
  · left
    refine ⟨h, ?_⟩
    unfold threshold margin
    linarith only [hb.1 h, hu]
  · right
    refine ⟨h, ?_⟩
    unfold threshold margin
    linarith only [hb.2 h, hl]

theorem decode {a y : ℝ} (h : Read a y) :
    (y < threshold ↔ a = 1) ∧ (threshold < y ↔ a = 2) := by
  have hp := margin_pos
  rcases h with ⟨h, hy⟩ | ⟨h, hy⟩ <;>
    constructor <;> constructor <;> intro h' <;> linarith

-- One port's hypotheses include the partner-dependent bounds on the
-- mean force. No assumption is made about the receiver's own bit here.
def Port (a vi vf mean err y : ℝ) : Prop :=
  Level a ∧ MeanBounds a mean ∧ |vi| ≤ 1/64 ∧ vf = vi - mean/8 ∧
    y = -8*vf + err ∧ |err| ≤ 1/32

theorem port_reads {a vi vf mean err y : ℝ} (h : Port a vi vf mean err y) :
    Read a y := by
  obtain ⟨ha, hb, hi, he, hm, herr⟩ := h
  exact read_with_margin ha hb (read_bias hi he hm herr)

theorem two_way {a b ui uf um ue uy vi vf vm ve vy : ℝ}
    (hu : Port b ui uf um ue uy) (hv : Port a vi vf vm ve vy) :
    Read b uy ∧ Read a vy ∧ (threshold < uy ↔ b = 2) ∧ (threshold < vy ↔ a = 2) := by
  have u := port_reads hu
  have v := port_reads hv
  exact ⟨u, v, (decode u).2, (decode v).2⟩

end
end Record213

#print axioms Record213.margin_pos
#print axioms Record213.target_box
#print axioms Record213.initial_box
#print axioms Record213.force_upper
#print axioms Record213.acceleration_bound
#print axioms Record213.position_bound
#print axioms Record213.interior
#print axioms Record213.own_bit
#print axioms Record213.low_force
#print axioms Record213.high_force
#print axioms Record213.read_bias
#print axioms Record213.read_with_margin
#print axioms Record213.decode
#print axioms Record213.port_reads
#print axioms Record213.two_way
