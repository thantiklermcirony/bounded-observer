import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Bind215
noncomputable section

-- x and y are squared magnitudes of the two fields at one point.
def overlap (x y : ℝ) := x*y / (1+x+y)

theorem overlap_bounds {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) :
    0 ≤ overlap x y ∧ overlap x y ≤ x ∧ overlap x y ≤ y := by
  have hd : 0 < 1+x+y := by linarith
  unfold overlap
  refine ⟨div_nonneg (mul_nonneg hx hy) hd.le, ?_, ?_⟩
  · rw [div_le_iff₀ hd]
    nlinarith
  · rw [div_le_iff₀ hd]
    nlinarith

theorem overlap_total {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) :
    4*overlap x y ≤ x+y := by
  unfold overlap
  rw [← mul_div_assoc, div_le_iff₀ (show 0 < 1+x+y by linarith)]
  nlinarith only [hx, hy, sq_nonneg (x-y)]

theorem potential_lower {x y γ : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (hg : 0 ≤ γ) :
    (1/2-γ/4)*(x+y) ≤ (x+y)/2 - γ*overlap x y := by
  linarith only [mul_le_mul_of_nonneg_left (overlap_total hx hy) hg]

-- Regional integrals. Q is the raw signed charge before choosing a sign.
structure Species where
  Q : ℝ
  F : ℝ
  M : ℝ

structure Region where
  first : Species
  second : Species
  w : ℝ

def Sign (s : ℝ) : Prop := s = 1 ∨ s = -1
def readSign (y : ℝ) : ℝ := if 0 < y then 1 else -1

-- The free energy inequalities and passage to integrals are inputs.
def Bound (s w : ℝ) (a : Species) : Prop :=
  s*a.Q ≤ a.F ∧ a.M/2 ≤ a.F ∧ w ≤ a.M

def Bounds (s t : ℝ) (r : Region) : Prop :=
  0 ≤ r.w ∧ Bound s r.w r.first ∧ Bound t r.w r.second

def gap (γ s t : ℝ) (r : Region) : ℝ :=
  s*r.first.Q + t*r.second.Q - r.first.F - r.second.F + γ*r.w

def combine (a b : Species) : Species := ⟨a.Q+b.Q, a.F+b.F, a.M+b.M⟩

def join (a b : Region) : Region :=
  ⟨combine a.first b.first, combine a.second b.second, a.w+b.w⟩

variable {s t γ δ : ℝ} {r inside outside : Region}

theorem gap_add (γ s t : ℝ) (a b : Region) :
    gap γ s t (join a b) = gap γ s t a + gap γ s t b := by
  unfold gap join combine
  ring

theorem gap_upper (γ : ℝ) (h : Bounds s t r) : gap γ s t r ≤ γ*r.w := by
  unfold gap
  linarith only [h.2.1.1, h.2.2.1]

theorem gap_inside (ho : Bounds s t outside)
    (hd : δ ≤ gap γ s t (join inside outside)) (ht : γ*outside.w ≤ δ/2) :
    δ/2 ≤ gap γ s t inside := by
  rw [gap_add] at hd
  linarith only [hd, ht, gap_upper γ ho]

-- Each species has its own lower bound from the same gap.
theorem both_charges (hg : 0 ≤ γ) (h : Bounds s t r) :
    gap γ s t r + (1/2-γ)*r.first.M ≤ s*r.first.Q ∧
    gap γ s t r + (1/2-γ)*r.second.M ≤ t*r.second.Q := by
  obtain ⟨_, ⟨hf, hm, hw⟩, ⟨hf', hm', hw'⟩⟩ := h
  unfold gap
  constructor
  · linarith only [hm, hf', mul_le_mul_of_nonneg_left hw hg]
  · linarith only [hm', hf, mul_le_mul_of_nonneg_left hw' hg]

theorem charge_floor (hg : 0 ≤ γ) (hg' : γ ≤ 1/2) (h : Bounds s t r) :
    gap γ s t r ≤ s*r.first.Q ∧ gap γ s t r ≤ t*r.second.Q := by
  have ha : 0 ≤ 1/2-γ := sub_nonneg.mpr hg'
  obtain ⟨hl, hr⟩ := both_charges hg h
  constructor
  · linarith only [hl, mul_nonneg ha (h.1.trans h.2.1.2.2)]
  · linarith only [hr, mul_nonneg ha (h.1.trans h.2.2.2.2)]

theorem local_floor (hg : 0 ≤ γ) (hg' : γ ≤ 1/2)
    (hi : Bounds s t inside) (ho : Bounds s t outside)
    (hd : δ ≤ gap γ s t (join inside outside)) (ht : γ*outside.w ≤ δ/2) :
    δ/2 ≤ s*inside.first.Q ∧ δ/2 ≤ t*inside.second.Q := by
  have h := gap_inside ho hd ht
  obtain ⟨hl, hr⟩ := charge_floor hg hg' hi
  exact ⟨h.trans hl, h.trans hr⟩

-- A stronger common floor follows because each M dominates w.
theorem strengthened_floor (hg : 0 < γ) (hg' : γ ≤ 1/2) (h : Bounds s t r) :
    gap γ s t r / (2*γ) ≤ s*r.first.Q ∧ gap γ s t r / (2*γ) ≤ t*r.second.Q := by
  have ha : 0 ≤ 1/2-γ := sub_nonneg.mpr hg'
  have hw : gap γ s t r / γ ≤ r.w := (div_le_iff₀ hg).mpr (by
    rw [mul_comm]
    exact gap_upper γ h)
  have aux (x : ℝ) (hx : r.w ≤ x) :
      gap γ s t r / (2*γ) ≤ gap γ s t r + (1/2-γ)*x := by
    have h1 := mul_le_mul_of_nonneg_left (hw.trans hx) ha
    have h2 : gap γ s t r / (2*γ) = gap γ s t r + (1/2-γ)*(gap γ s t r / γ) := by
      field_simp
      ring
    rw [h2]
    exact add_le_add_right h1 _
  obtain ⟨hl, hr⟩ := both_charges hg.le h
  exact ⟨(aux _ h.2.1.2.2).trans hl, (aux _ h.2.2.2.2).trans hr⟩

theorem local_strong_floor (hg : 0 < γ) (hg' : γ ≤ 1/2)
    (hi : Bounds s t inside) (ho : Bounds s t outside)
    (hd : δ ≤ gap γ s t (join inside outside)) (htail : γ*outside.w ≤ δ/2) :
    δ/(4*γ) ≤ s*inside.first.Q ∧ δ/(4*γ) ≤ t*inside.second.Q := by
  have h : δ/(4*γ) ≤ gap γ s t inside / (2*γ) := by
    rw [show δ/(4*γ) = (δ/2)/(2*γ) by ring]
    exact div_le_div_of_nonneg_right (gap_inside ho hd htail) (mul_nonneg (by norm_num) hg.le)
  obtain ⟨hl, hr⟩ := strengthened_floor hg hg' hi
  exact ⟨h.trans hl, h.trans hr⟩

theorem raw_sign {Q : ℝ} (hs : Sign s) (hq : 0 < s*Q) : readSign Q = s := by
  unfold readSign
  rcases hs with rfl | rfl
  · exact ite_eq_left (by linarith)
  · exact ite_eq_right (by linarith)

theorem global_signs (hs : Sign s) (ht : Sign t)
    (hg : 0 ≤ γ) (hg' : γ ≤ 1/2) (h : Bounds s t r) (hd : 0 < gap γ s t r) :
    readSign r.first.Q = s ∧ readSign r.second.Q = t := by
  obtain ⟨hl, hr⟩ := charge_floor hg hg' h
  exact ⟨raw_sign hs (hd.trans_le hl), raw_sign ht (hd.trans_le hr)⟩

theorem noisy_sign {Q y : ℝ} (hs : Sign s) (hq : δ/2 ≤ s*Q)
    (hy : |y-Q| < δ/2) : readSign y = s := by
  apply raw_sign hs
  obtain ⟨hl, hu⟩ := abs_lt.mp hy
  rcases hs with rfl | rfl <;> linarith

-- The estimator is a function only of each measured charge.
theorem read_both (hs : Sign s) (ht : Sign t) (hg : 0 < γ) (hg' : γ < 1/2)
    (hi : Bounds s t inside) (ho : Bounds s t outside)
    (hd : δ ≤ gap γ s t (join inside outside)) (htail : γ*outside.w ≤ δ/2)
    {y z : ℝ} (hy : |y-inside.first.Q| < δ/2) (hz : |z-inside.second.Q| < δ/2) :
    readSign y = s ∧ readSign z = t := by
  obtain ⟨hl, hr⟩ := local_floor hg.le hg'.le hi ho hd htail
  exact ⟨noisy_sign hs hl hy, noisy_sign ht hr hz⟩

end
end Bind215

#print axioms Bind215.overlap_bounds
#print axioms Bind215.overlap_total
#print axioms Bind215.potential_lower
#print axioms Bind215.gap_add
#print axioms Bind215.gap_upper
#print axioms Bind215.gap_inside
#print axioms Bind215.both_charges
#print axioms Bind215.charge_floor
#print axioms Bind215.local_floor
#print axioms Bind215.strengthened_floor
#print axioms Bind215.local_strong_floor
#print axioms Bind215.raw_sign
#print axioms Bind215.global_signs
#print axioms Bind215.noisy_sign
#print axioms Bind215.read_both
