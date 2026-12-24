import Mathlib

/-! R93. Kinematics in the emitting frame. Mean bounds concern
paired totals or their expectations under unbiased photon counting. -/
namespace BO93.Escape

noncomputable section

def edge (m d : ℝ) := d * (2*m+d) / (2*(m+d))

def mate (m d x : ℝ) :=
  ((m+d) * (edge m d - x)) / (m+d-2*x)

theorem limits {m d : ℝ} (hm : 0 < m) (hd : 0 < d) :
    d/2 < edge m d ∧ 2 * edge m d < m+d ∧ edge m d < d := by
  unfold edge
  refine ⟨?_, ?_, ?_⟩
  all_goals
    field_simp
    nlinarith [mul_pos hm hd, sq_pos_of_pos hm, sq_pos_of_pos hd]

theorem recoil {m d x y c : ℝ} (hm : 0 < m) (hd : 0 < d)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hc : -1 ≤ c) (hk : c ≤ 1)
    (hs : m^2 = (m+d)^2 - 2*(m+d)*(x+y)+2*x*y*(1-c))
    (hE : x+y ≤ d) :
    edge m d ≤ x+y ∧ x ≤ edge m d ∧ y ≤ edge m d := by
  have hp : 0 < 2 * (m + d) := by positivity
  have hh : 2*(m+d)*(x+y) ≤ d*(2*m+d)+4*x*y := by
    nlinarith [mul_nonneg (mul_nonneg hx hy) (show 0 ≤ 1+c by linarith)]
  have hl : 2*(m+d)*(x+y) ≥ d*(2*m+d) := by
    nlinarith [mul_nonneg (mul_nonneg hx hy) (sub_nonneg.mpr hk)]
  have ht : (m+d-2*x)*(m+d-2*y) > 0 := by nlinarith [sq_pos_of_pos hm]
  have hs' : 0 < m+d-2*x ∧ 0 < m+d-2*y := by
    rcases mul_pos_iff.mp ht with h | h
    · exact h
    · exfalso
      linarith [h.1,h.2]
  unfold edge
  exact ⟨(div_le_iff₀ hp).mpr (by linarith),
    (le_div_iff₀ hp).mpr (by nlinarith [mul_nonneg hs'.1.le hy]),
    (le_div_iff₀ hp).mpr (by nlinarith [mul_nonneg hs'.2.le hx])⟩

theorem mirror {m d x : ℝ} (hm : 0 < m) (hd : 0 < d) (hx : x ≤ edge m d) :
    mate m d (mate m d x) = x ∧
    2*(m+d)*(x + mate m d x - edge m d) = 4*x*mate m d x := by
  have he := (limits hm hd).2.1
  have h : 0 < m+d-2*x := by linarith
  have h' : 0 < m+d-2*mate m d x := by
    unfold mate
    field_simp
    nlinarith [mul_pos (show 0 < m+d by positivity) (sub_pos.mpr he)]
  unfold mate at h' ⊢
  constructor
  · rw [div_eq_iff h'.ne']
    have hh := div_mul_cancel₀ ((m+d)*(edge m d - x)) h.ne'
    linarith only [hh]
  · field_simp
    ring

theorem midpoint {m d x : ℝ} (hm : 0 < m) (hd : 0 < d) (hx : x ≤ edge m d) :
    2*(m+d)*(x + mate m d x - edge m d) ≤ d^2 ∧
    (2*(m+d)*(x + mate m d x - edge m d) = d^2 ↔ x = d/2) := by
  have h : 0 < m+d-2*x := by linarith [(limits hm hd).2.1]
  have hsq : d^2 - 2*(m+d)*(x + mate m d x - edge m d) =
      (m+d)*(2*x-d)^2/(m+d-2*x) := by
    unfold mate edge
    field_simp
    ring
  constructor
  · exact sub_nonneg.mp (hsq.symm ▸ (by positivity : 0 ≤ (m+d)*(2*x-d)^2/(m+d-2*x)))
  · rw [← sub_eq_zero, show 2*(m+d)*(x + mate m d x - edge m d) - d^2 =
       -((m+d)*(2*x-d)^2/(m+d-2*x)) by linarith]
    have ha : 0 < m+d := by positivity
    simp [div_eq_zero_iff,h.ne',ha.ne']
    constructor <;> intro <;> linarith

theorem meanReal {a b m s A B : ℝ} (hb : 0 < b) (hr : 2*a = 3*b)
    (hm : a ≤ 3*m) (hs : 0 < s) (ha : 2*A ≤ a*s) (hl : edge m b*s ≤ 2*B) :
    0 < B ∧ A/B ≤ 9/4 := by
  have hm' : 0 < m := by linarith
  have h : 2*b/3 ≤ edge m b := by
    unfold edge
    field_simp
    nlinarith [mul_nonneg (show 0 ≤ 2*m-b by linarith) hb.le]
  have hg := mul_le_mul_of_nonneg_right h hs.le
  have hp : 0 < B := by linarith [mul_pos hb hs]
  exact ⟨hp,(div_le_iff₀ hp).mpr (by linarith [congrArg (· * s) hr])⟩

theorem meanComplex {a b m s A B : ℝ} (hb : 0 < b) (hr : 2*a = 9*b)
    (hm : a ≤ 3*m) (hs : 0 < s) (ha : edge m a*s ≤ 2*A)
    (hl : 2*B ≤ b*s) (hp : 0 < B) : 45/16 ≤ A/B := by
  have hm' : 0 < m := by linarith
  have ha' : 0 < a := by linarith
  have h : 5*a/8 ≤ edge m a := by
    unfold edge
    field_simp
    nlinarith [mul_nonneg (show 0 ≤ 3*m-a by linarith) ha'.le]
  exact (le_div_iff₀ hp).mpr (by
    linarith [mul_le_mul_of_nonneg_right h hs.le,congrArg (· * s) hr])

#print axioms limits
#print axioms recoil
#print axioms mirror
#print axioms midpoint
#print axioms meanReal
#print axioms meanComplex
end
end BO93.Escape
