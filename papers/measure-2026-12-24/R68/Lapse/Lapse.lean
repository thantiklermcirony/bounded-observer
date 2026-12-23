import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace TwoLapses

-- One real matrix component of the four limiting curvatures.
theorem signs (k a b e : ℝ)
    (pp : |k + a - b| ≤ e) (mp : |k - a - b| ≤ e)
    (pm : |k + a + b| ≤ e) :
    |a| ≤ e ∧ |b| ≤ e := by
  rw [abs_le] at pp mp pm
  simp only [abs_le]
  constructor <;> constructor <;> linarith

-- a_ij tracks the correction at site A, bounded across B. b_ij conversely.
theorem mixed_difference (a00 a01 a10 a11 b00 b01 b10 b11 e : ℝ)
    (a0 : |a00-a01| ≤ e/4) (a1 : |a10-a11| ≤ e/4)
    (b0 : |b00-b10| ≤ e/4) (b1 : |b01-b11| ≤ e/4) :
    |(a00+b00)-(a10+b10)-(a01+b01)+(a11+b11)| ≤ e := by
  rw [abs_le] at *
  constructor <;> linarith

theorem charge_selection (q r u v g c : ℝ)
    (hq : 0 ≤ q) (hr : 0 ≤ r) (hg : 0 < g) (hc : c ≠ 0)
    (h : (q^2-r^2)*g*c=0) (hQ : q+u=r+v) :
    q=r ∧ u=v := by
  have h2 := (mul_eq_zero.mp ((mul_eq_zero.mp h).resolve_right hc)).resolve_right hg.ne'
  have h3 : (q-r)*(q+r)=0 := by linarith
  rcases mul_eq_zero.mp h3 with h4 | h4 <;> constructor <;> linarith

-- If the second clock has yet to reach its entrance when the first has
-- already reached its exit then no monotone schedule of this shape hits both.
theorem disjoint_windows (a b : ℝ → ℝ) (c w t : ℝ)
    (ha : Monotone a) (hb : Monotone b)
    (early : c+w ≤ a c) (late : b c ≤ c-w) :
    ¬ (|a t-c| < w ∧ |b t-c| < w) := by
  rintro ⟨h1,h2⟩
  rw [abs_lt] at h1 h2
  rcases le_total t c with h | h
  · linarith [hb h]
  · linarith [ha h]

theorem skew (c : ℝ) (hc : 437/100 ≤ c) :
    c+29/100 ≤ c+7/100*c ∧ c-7/100*c ≤ c-29/100 := by
  constructor <;> linarith

theorem overlap (a b c d w : ℝ)
    (ha : |a-c| ≤ d) (hb : |b-c| ≤ d) (h : d < w) :
    |a-c| < w ∧ |b-c| < w := ⟨ha.trans_lt h,hb.trans_lt h⟩

-- Continuous cut interpolation. The bounded color function has spatial
-- Lipschitz constant eight when adjacent sites are a quarter unit apart.
theorem spacelike (a b d h t : ℝ) (hd : 0 < d)
    (hc : |a-b| ≤ 8*d) (hh : |h| ≤ 12/100) :
    |(t+h*a)-(t+h*b)| < d := by
  have e : (t+h*a)-(t+h*b)=h*(a-b) := by ring
  rw [e,abs_mul]
  have m := mul_le_mul hh hc (abs_nonneg _) (by norm_num : (0:ℝ) ≤ 12/100)
  linarith

theorem plateau_offset (a b : ℝ) (h : |a-b| ≤ 8/100) :
    16/100 ≤ (a+12/100)-(b-12/100) ∧ (a+12/100)-(b-12/100) ≤ 32/100 := by
  rw [abs_le] at h
  constructor <;> linarith

variable {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]

theorem transfer_lower (P : X →ₗ[ℝ] X) (x y : X) (l d : ℝ)
    (hP : ∀ z, ‖P z‖ ≤ ‖z‖) (hy : l ≤ ‖P y‖)
    (hd : ‖x-y‖ ≤ d) : l-d ≤ ‖P x‖ := by
  have h := (hP _).trans hd
  rw [map_sub] at h
  linarith [norm_sub_norm_le (P y) (P x),norm_sub_rev (P x) (P y)]

theorem required_action (P : X →ₗ[ℝ] X) (x y : X) (l d action : ℝ)
    (hP : ∀ z, ‖P z‖ ≤ ‖z‖) (hy : P y = 0)
    (hl : l ≤ ‖P x‖) (h : ‖x-y‖ ≤ d + action) :
    l-d ≤ action := by
  have h1 := (hP _).trans h
  rw [map_sub, hy, sub_zero] at h1
  linarith

-- Arbitrary endpoint gauge map. Its leakage into the measured subspace
-- on the untranslated-charge sector must pay for any remaining difference.
theorem gauge_gap (P G : X →ₗ[ℝ] X) (x y z : X) (l d leak : ℝ)
    (hp : ∀ v, ‖P v‖ ≤ ‖v‖) (hg : ∀ v, ‖G v‖ ≤ ‖v‖)
    (h : ‖y-z‖ ≤ d) (hl : l ≤ ‖P x‖) (hz : ‖P (G z)‖ ≤ leak) :
    l-d-leak ≤ ‖x-G y‖ := by
  have e : P x = P (x-G y) + P (G (y-z)) + P (G z) := by
    simp only [map_sub]
    abel
  have h1 : ‖P x‖ ≤ ‖x-G y‖ + d + leak := by
    rw [e]
    exact (norm_add_le _ _).trans (add_le_add
      ((norm_add_le _ _).trans (add_le_add (hp _) ((hp _).trans ((hg _).trans h)))) hz)
  linarith

-- Under a constant rotation along the carrier's slot, both local
-- transitions stay invariant if each contact conserves two-body charge.
theorem carrier_phase (a b m a' b' m' r s t : ℝ)
    (h1 : a+m=a'+r) (h2 : b+r=b'+m') :
    a*s+b*s+m*s = a'*s+b'*s+m'*s ∧
    a'*t+b'*t+m'*s-m*s = (a+b)*t + (m'-m)*(s-t) := by
  have h : a+b+m=a'+b'+m' := by linarith
  constructor
  · linear_combination s*h
  · linear_combination -t*h

theorem delivery (travelA travelB : ℝ)
    (ha : 93/100 * travelA ≤ 52/10 - 3)
    (hb : travelB ≤ 107/100 * (travelA + 1/2 - 1/4)) :
    travelB < 38/10 := by linarith

theorem ordered_contacts (a b : ℝ) (domain : a ≥ 52/10 ∨ b ≤ 38/10)
    (ha : a < 52/10) : b ≤ 38/10 := domain.resolve_left (not_le.mpr ha)

-- Telescope the interaction-picture maps of consecutive allowed cuts.
theorem consecutive {G : Type*} [Group G] (x y z : G) :
    (z*y⁻¹)*(y*x⁻¹) = z*x⁻¹ := by simp [mul_assoc]

-- Accumulation by real overlaps after choosing common phases.
theorem pair_overlap (r : ℝ) (n : ℕ) (hn : 0 ≤ r) (hu : r ≤ 1) :
    1-r^n ≤ (n : ℝ)*(1-r) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, Nat.cast_succ]
    have h := mul_nonneg (sub_nonneg.mpr (pow_le_one₀ hn hu (n:=n))) (sub_nonneg.mpr hu)
    linarith

end TwoLapses
#print axioms TwoLapses.signs
#print axioms TwoLapses.mixed_difference
#print axioms TwoLapses.charge_selection
#print axioms TwoLapses.disjoint_windows
#print axioms TwoLapses.skew
#print axioms TwoLapses.overlap
#print axioms TwoLapses.spacelike
#print axioms TwoLapses.plateau_offset
#print axioms TwoLapses.transfer_lower
#print axioms TwoLapses.required_action
#print axioms TwoLapses.gauge_gap
#print axioms TwoLapses.carrier_phase
#print axioms TwoLapses.delivery
#print axioms TwoLapses.ordered_contacts
#print axioms TwoLapses.consecutive
#print axioms TwoLapses.pair_overlap
