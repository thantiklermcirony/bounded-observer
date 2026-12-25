import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Recall
noncomputable section

def a (p q : ℝ) := (1-p)*(1-2*q)
def b (p q : ℝ) := (2*p-1)*q

/-- z is total double-error mass, h the excess in the common class. -/
def Fits (p q z h : ℝ) : Prop :=
  0 ≤ z+h ∧ z+h ≤ 2*p*q ∧ 0 ≤ z-h ∧ z-h ≤ 2*(1-p)*q

/-- Probabilities of answering one in order 11, 10, 01, 00. -/
def Rule (x y t w : ℝ) : Prop :=
  0 ≤ x ∧ x ≤ 1 ∧ 0 ≤ y ∧ y ≤ 1 ∧ 0 ≤ t ∧ t ≤ 1 ∧ 0 ≤ w ∧ w ≤ 1

def score (p q h x y t w : ℝ) :=
  p + x*(a p q-h) + (y+t)*(h-b p q) + w*(-p*(1-2*q)-h)

def value (p q z : ℝ) := max p (max (1-q) (p+a p q-z))

theorem weighted_errors (p q z h : ℝ) :
    Fits p q z h ↔
    0 ≤ (z+h)/2 ∧ (z+h)/2 ≤ p*q ∧ 0 ≤ (z-h)/2 ∧ (z-h)/2 ≤ (1-p)*q := by
  unfold Fits
  constructor <;> rintro ⟨_, _, _, _⟩ <;> refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

theorem observed (p q z h : ℝ) :
    (z+h)/2 + ((1-p)*(1-2*q)+(z-h)/2) = a p q+z ∧
    (p*q-(z+h)/2) + ((1-p)*q-(z-h)/2) = q-z ∧
    (p*(1-2*q)+(z+h)/2) + (z-h)/2 = p*(1-2*q)+z := by
  unfold a
  refine ⟨?_, ?_, ?_⟩ <;> ring

theorem expected (p q z h x y t w : ℝ) :
    (1-x)*((z+h)/2) + x*((1-p)*(1-2*q)+(z-h)/2) +
    (2-y-t)*(p*q-(z+h)/2) + (y+t)*((1-p)*q-(z-h)/2) +
    (1-w)*(p*(1-2*q)+(z+h)/2) + w*((z-h)/2) =
    score p q h x y t w := by
  unfold score a b
  ring

theorem single (p q h : ℝ) : score p q h 1 1 0 0 = 1-q := by
  unfold score a b
  ring

theorem attainable (p q z : ℝ) :
    ∃ x y t w, Rule x y t w ∧ ∀ h, Fits p q z h → value p q z ≤ score p q h x y t w := by
  unfold value
  rcases le_total (max (1-q) (p+a p q-z)) p with hp|hp
  · rw [max_eq_left hp]
    refine ⟨0, 0, 0, 0, by norm_num [Rule], ?_⟩
    intro h _
    simp [score]
  rw [max_eq_right hp]
  rcases le_total (p+a p q-z) (1-q) with hk|hk
  · rw [max_eq_left hk]
    refine ⟨1, 1, 0, 0, by norm_num [Rule], ?_⟩
    intro h _
    exact le_of_eq (single p q h).symm
  rw [max_eq_right hk]
  refine ⟨1, 0, 0, 0, by norm_num [Rule], ?_⟩
  rintro h ⟨_, _, hz, _⟩
  unfold score
  linarith

theorem adversary {p q z : ℝ} (hp : 1/2 ≤ p) (hp' : p ≤ 1)
    (hz : 0 ≤ z) (hq : z ≤ q) : Fits p q z (min z (b p q)) := by
  have hq' := hz.trans hq
  have hb : 0 ≤ b p q := mul_nonneg (by linarith) hq'
  have hc : 0 ≤ (1-p)*q := mul_nonneg (by linarith) hq'
  have h₁ := le_min hz hb
  have h₂ := min_le_right z (b p q)
  have h₃ := min_le_left z (b p q)
  have h₄ : z-2*(1-p)*q ≤ min z (b p q) := by
    unfold b
    exact le_min (by linarith) (by linarith)
  unfold b at *
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

theorem tight {p q z x y t w : ℝ} (hp : 1/2 ≤ p)
    (hz : 0 ≤ z) (hq : z ≤ q) (hq' : q ≤ 1/2)
    (hr : Rule x y t w) :
    score p q (min z (b p q)) x y t w ≤ value p q z := by
  obtain ⟨hx, hx', hy, _, ht, _, hw, _⟩ := hr
  have hb : 0 ≤ b p q := mul_nonneg (by linarith) (hz.trans hq)
  let m := min z (b p q)
  have hd := mul_nonpos_of_nonneg_of_nonpos (add_nonneg hy ht)
    (sub_nonpos.mpr (min_le_right z (b p q)))
  have hpq := mul_nonneg (show 0 ≤ p by linarith) (show 0 ≤ 1-2*q by linarith)
  have he := mul_nonpos_of_nonneg_of_nonpos hw
    (show -p*(1-2*q)-m ≤ 0 by dsimp [m]; linarith [le_min hz hb])
  have hl : p + x*(a p q-m) ≤ value p q z := by
    unfold value
    rcases le_total (a p q) m with hc|hc
    · exact le_max_of_le_left (by linarith [mul_nonpos_of_nonneg_of_nonpos hx (sub_nonpos.mpr hc)])
    have hh := mul_le_of_le_one_left (sub_nonneg.mpr hc) hx'
    refine le_max_of_le_right ?_
    unfold m at *
    rcases le_total z (b p q) with h|h
    · rw [min_eq_left h] at hh ⊢
      exact le_max_of_le_right (by linarith)
    rw [min_eq_right h] at hh ⊢
    unfold a b at *
    exact le_max_of_le_left (by linarith)
  unfold m at hl he
  unfold score
  linarith

theorem minimax {p q z : ℝ} (hp : 1/2 ≤ p) (hp' : p ≤ 1)
    (hz : 0 ≤ z) (hq : z ≤ q) (hq' : q ≤ 1/2) :
    (∃ x y t w, Rule x y t w ∧ ∀ h, Fits p q z h → value p q z ≤ score p q h x y t w) ∧
    (∃ h, Fits p q z h ∧ ∀ x y t w, Rule x y t w → score p q h x y t w ≤ value p q z) :=
  ⟨attainable p q z, min z (b p q), adversary hp hp' hz hq,
   fun _ _ _ _ hr => tight hp hz hq hq' hr⟩

theorem worthwhile (p q z c : ℝ) (hc : 0 ≤ c) :
    max p (1-q) + c < value p q z ↔ z+c < min (a p q) (b p q) := by
  unfold value
  have ha := le_max_left p (1-q)
  have hb := le_max_right p (1-q)
  rw [lt_max_iff, lt_max_iff, lt_min_iff]
  unfold a b
  constructor
  · rintro (h | h | h)
    · linarith
    · linarith
    · constructor <;> linarith
  rintro ⟨h, k⟩
  exact Or.inr (Or.inr (by rw [← lt_sub_iff_add_lt, max_lt_iff]; constructor <;> linarith))

end
end Recall
#print axioms Recall.weighted_errors
#print axioms Recall.observed
#print axioms Recall.expected
#print axioms Recall.single
#print axioms Recall.attainable
#print axioms Recall.adversary
#print axioms Recall.tight
#print axioms Recall.minimax
#print axioms Recall.worthwhile
