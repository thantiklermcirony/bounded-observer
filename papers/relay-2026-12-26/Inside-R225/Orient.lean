import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Choose
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Tactic.NormNum

namespace Orient225

variable {X Y : Type*}

def Rectangle (a : X → Y → ℝ) : Prop :=
  ∀ x z p q, 0 ≤ (a x p * a x q) * (a z p * a z q)

-- Two nonzero rows give the same sign for the comparison of a pair of columns.
theorem transport (a b : ℝ) (h : 0 ≤ a*b) (ha : 0 < a) : 0 ≤ b := by
  by_contra! neg
  exact (not_lt.mpr h) (mul_neg_of_pos_of_neg ha neg)

noncomputable def flip (r : ℝ) : ℝ := if r < 0 then -1 else 1

theorem flip_sq (r : ℝ) : flip r ^ 2 = 1 := by
  unfold flip
  split <;> norm_num

theorem flip_pos (r : ℝ) (h : r ≠ 0) : 0 < flip r * r := by
  unfold flip
  split <;> simp <;> grind

theorem column_agreement (a : X → Y → ℝ) (h : Rectangle a)
    (p q : Y) (z : X) (hz : a z p * a z q ≠ 0) (x : X) :
    0 ≤ flip (a z p * a z q) * (a x p * a x q) := by
  apply transport (flip (a z p*a z q)*(a z p*a z q)) _ _ (flip_pos _ hz)
  have e := h z x p q
  convert e using 1
  have t := flip_sq (a z p*a z q)
  linear_combination (a z p*a z q)*(a x p*a x q) * t

-- Multipliers ±1 exist for any sign table having simultaneous witnesses for
-- triples of columns and a nonempty entry in each row. Entries may vanish.
theorem orient (a : X → Y → ℝ) (h : Rectangle a) (o : Y)
    (meet : ∀ p q, ∃ t : X, a t o ≠ 0 ∧ a t p ≠ 0 ∧ a t q ≠ 0)
    (active : ∀ x, ∃ p, a x p ≠ 0) :
    ∃ (r : X → ℝ) (c : Y → ℝ),
      (∀ x, r x ^ 2 = 1) ∧ (∀ p, c p ^ 2 = 1) ∧
      ∀ x p, 0 ≤ r x * (c p * a x p) := by
  classical
  choose z hz using (fun p => meet p p)
  let c := fun p => flip (a (z p) o * a (z p) p)
  have sq : ∀ p, c p ^ 2 = 1 := fun _ => flip_sq _
  have cn : ∀ p, c p ≠ 0 := by
    intro p e
    have ee := sq p
    rw [e] at ee
    norm_num at ee
  have base : ∀ x p, 0 ≤ c p * (a x o * a x p) := by
    intro x p
    exact column_agreement a h o p (z p)
      (mul_ne_zero (hz p).1 (hz p).2.1) x
  have pair : ∀ x p q, 0 ≤ (c p*a x p)*(c q*a x q) := by
    intro x p q
    obtain ⟨t,ho,hp,hq⟩ := meet p q
    have cp := base t p
    have cq := base t q
    have pos : 0 < (c p*a t p)*(c q*a t q) := by
      apply pos_of_mul_pos_right _ (sq_nonneg (a t o))
      have pp := lt_of_le_of_ne cp (Ne.symm (mul_ne_zero (cn p) (mul_ne_zero ho hp)))
      have pq := lt_of_le_of_ne cq (Ne.symm (mul_ne_zero (cn q) (mul_ne_zero ho hq)))
      convert mul_pos pp pq using 1
      ring
    apply transport _ _ _ pos
    convert h t x p q using 1
    calc
      _ = (c p)^2 * (c q)^2 * ((a t p*a t q)*(a x p*a x q)) := by ring
      _ = _ := by rw [sq,sq,one_mul,one_mul]
  choose b hb using active
  refine ⟨fun x => flip (c (b x)*a x (b x)), c, fun _ => flip_sq _, sq, ?_⟩
  intro x p
  have nc := mul_ne_zero (cn (b x)) (hb x)
  apply transport _ _ _ (flip_pos _ nc)
  convert pair x (b x) p using 1
  dsimp only
  generalize (c (b x) * a x (b x)) = u
  calc
    _ = flip u ^ 2 * (u * (c p * a x p)) := by ring
    _ = _ := by rw [flip_sq,one_mul]


-- The reverse implication needs no hypothesis on the zero pattern.
theorem rect_of_signs (a : X → Y → ℝ) (r : X → ℝ) (c : Y → ℝ)
    (hr : ∀ x, r x ^ 2 = 1) (hc : ∀ p, c p ^ 2 = 1)
    (h : ∀ x p, 0 ≤ r x * (c p * a x p)) : Rectangle a := by
  intro x z p q
  convert mul_nonneg (mul_nonneg (h x p) (h x q)) (mul_nonneg (h z p) (h z q)) using 1
  symm
  calc
    _ = (r x)^2*(r z)^2*(c p)^2*(c q)^2 *
        ((a x p * a x q) * (a z p * a z q)) := by ring
    _ = _ := by rw [hr,hr,hc,hc,one_mul,one_mul,one_mul,one_mul]

-- On a full affine frequency line, all zero crossings agree.
theorem line_ratio (a b s t : ℝ) (ha : a ≠ 0) (hb : b ≠ 0)
    (h : ∀ u v : ℝ, 0 ≤ (a*(u-s) * (a*(v-s))) * (b*(u-t)*(b*(v-t)))) :
    s=t := by
  by_contra ne
  have h1 := h ((s+t)/2) (max s t+1)
  have f : 0 < max s t + 1 - s := by linarith [le_max_left s t]
  have g : 0 < max s t + 1 - t := by linarith [le_max_right s t]
  have hp := mul_pos (mul_pos (sq_pos_of_ne_zero ha) (sq_pos_of_ne_zero hb))
    (mul_pos (sq_pos_of_ne_zero (sub_ne_zero.mpr ne)) (mul_pos f g))
  linarith only [h1, hp]

-- A triangular contact identity from the comparison of two exchange costs.
theorem contact (a b c d e f : ℝ) (ha : 0 < a) (hb : 0 < b)
    (h : c*d/a = e*f/b) : c*d*b=e*f*a := by
  exact (div_eq_div_iff ha.ne' hb.ne').mp h

-- Two pulses of opposite relative sign defeat either orientation of a zero diagonal.
theorem pulse (x y : ℝ) (h : x=0) (ne : y ≠ 0) :
    (2*x+2*y)*(2*x-2*y)<0 := by
  rw [h]
  nlinarith [sq_pos_of_ne_zero ne]

theorem bounded_copies (a C : ℝ) (h : ∀ n : ℕ, -C ≤ n*a) : 0 ≤ a := by
  by_contra! neg
  have hn : 0 < -a := neg_pos.mpr neg
  obtain ⟨n,hc⟩ := exists_nat_gt (C / (-a))
  have := (div_lt_iff₀ hn).mp hc
  linarith [h n]

theorem opposite_front (v : ℝ) (hv : 1 < v) :
    (1-v)*1*((1+v)*1)<0 := by
  nlinarith

theorem product_negative (r : ℝ) (hr : 0 < r) :
    (-3*r*r)*(r*r)<0 := by
  have hp := sq_pos_of_ne_zero (ne_of_gt hr)
  nlinarith [sq_pos_of_ne_zero (ne_of_gt hp)]

theorem robust_corner (d : ℝ) (hh : d ≤ 3/20) :
    3*(1+d)^2 < 6*(1-d)^2 ∧ 3*(1+d)^2 < 12*(1-d)^2 := by
  constructor <;> nlinarith [sq_nonneg d]


-- Angular test, using squared sines and normalized band curvatures.
theorem cap_bounds (a b c : ℝ) (h : a+b+c=1)
    (ha : 0 ≤ a)
    (cap : a + b ≤ 1/100) :
    64/125*a + 16/5*b + 1/5*c ≤ 23/100 ∧
    317/100 ≤ 64/125*a + 1/5*b + 16/5*c := by
  constructor <;> linarith

theorem double_ratio : (2600:ℝ) < ((317/100)/(23/100))^3 := by norm_num

theorem gains_cancel (r s u v : ℝ) (hs : s ≠ 0)
    (hu : u ≠ 0) (hv : v ≠ 0) : (u*r/v)/(u*s/v)=r/s := by
  field_simp


-- Ray bracketing from a bounded detector cell.
theorem axis_cap (m s delta : ℝ) (h : delta < s)
    (cell : s*m ≤ 1+delta*m) : m ≤ 1/(s-delta) := by
  exact (le_div_iff₀ (sub_pos.mpr h)).mpr (by linarith)

theorem location_cap (k s delta M residual : ℝ) (h : 0 < s)
    (seen : 0 ≤ 1 - s*k + residual) (r : residual ≤ delta*M) :
    k ≤ (1+delta*M)/s := by
  exact (le_div_iff₀ h).mpr (by linarith)

theorem recover_form (a b : ℝ) :
    ((a+b)-(b-a))/2 = a ∧ (((a+b)+(b-a))/2)^2 = b^2 := by
  constructor <;> ring

-- Two directions of a symmetric two-pulse work matrix remain opposite.
theorem signed_pair (b c e : ℝ) (h : |b| ≤ e) (hc : e < c) :
    0 < 2*b+2*c ∧ 2*b-2*c < 0 := by
  obtain ⟨lo,hi⟩ := abs_le.mp h
  constructor <;> linarith

end Orient225

#print axioms Orient225.transport
#print axioms Orient225.flip_sq
#print axioms Orient225.flip_pos
#print axioms Orient225.column_agreement
#print axioms Orient225.orient
#print axioms Orient225.rect_of_signs
#print axioms Orient225.line_ratio
#print axioms Orient225.contact
#print axioms Orient225.pulse
#print axioms Orient225.bounded_copies
#print axioms Orient225.opposite_front
#print axioms Orient225.product_negative
#print axioms Orient225.robust_corner
#print axioms Orient225.cap_bounds
#print axioms Orient225.double_ratio
#print axioms Orient225.gains_cancel
#print axioms Orient225.axis_cap
#print axioms Orient225.location_cap
#print axioms Orient225.recover_form
#print axioms Orient225.signed_pair
