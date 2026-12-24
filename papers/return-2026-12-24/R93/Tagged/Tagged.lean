import Pair
namespace BO93.Tagged
open BO93.Pair BO93.Escape

/-- For each member of a finite ensemble, both rest-frame photon energies,
opening cosine and an overall gain times the normalized event weight. -/
structure Event (m d : ℝ) where
  x : ℝ
  y : ℝ
  c : ℝ
  w : ℝ
  hx : 0 ≤ x
  hy : 0 ≤ y
  hc : -1 ≤ c
  hk : c ≤ 1
  hw : 0 ≤ w
  hs : m^2 = (m+d)^2 - 2*(m+d)*(x+y)+2*x*y*(1-c)
  hE : x+y ≤ d

noncomputable section
variable {ι κ : Type*} [Fintype ι] [Fintype κ] {m d : ℝ}
def gain (e : ι → Event m d) := ∑ i, (e i).w
def mean (e : ι → Event m d) := (∑ i, ((e i).x + (e i).y) * (e i).w)/2

theorem enclose (hm : 0 < m) (hd : 0 < d) (e : ι → Event m d) :
    edge m d * gain e ≤ 2 * mean e ∧ 2 * mean e ≤ d * gain e := by
  unfold gain mean
  rw [mul_div_cancel₀ _ (two_ne_zero : (2:ℝ) ≠ 0), Finset.mul_sum, Finset.mul_sum]
  constructor
  · apply Finset.sum_le_sum
    intro i _
    let t := e i
    exact mul_le_mul_of_nonneg_right
      (recoil hm hd t.hx t.hy t.hc t.hk t.hs t.hE).1 t.hw
  · exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (e i).hE (e i).hw

abbrev groundMass (L J c : ℝ) := mass L J c 1 0
abbrev high (L J c : ℝ) := mass L J c 2 0 - groundMass L J c
abbrev low (L J c : ℝ) := mass L J c 1 2 - groundMass L J c

theorem test {L J c : ℝ} (hL : L = 1 ∨ L = 3) (hJ : 0 < J) (hc : 0 ≤ c)
    (e : ι → Event (groundMass L J c) (high L J c))
    (f : κ → Event (groundMass L J c) (low L J c))
    (hs : gain e = gain f) (hw : 0 < gain e) :
    (L = 1 ∧ mean e/mean f ≤ 9/4) ∨ (L = 3 ∧ 45/16 ≤ mean e/mean f) := by
  obtain ⟨ha,hb,hg⟩ := pairGaps L J c
  have hp : 0 < L := by rcases hL with h | h <;> linarith
  have hm : 0 < groundMass L J c := by
    unfold groundMass
    nlinarith [mul_pos hp hJ]
  have h₁ : 0 < high L J c := by
    unfold high groundMass
    nlinarith [mul_pos hp hJ]
  have h₂ : 0 < low L J c := by unfold low groundMass; linarith
  have hbds := enclose hm h₂ f
  rw [← hs] at hbds
  have h := enclose hm h₁ e
  have hr : ready L J c (gain e) (mean e) (mean f) := ⟨h.1,h.2,hbds⟩
  rcases hL with ht | ht
  · subst L
    exact .inl ⟨rfl,(discriminate hJ hc hw).1 hr⟩
  · subst L
    exact .inr ⟨rfl,(discriminate hJ hc hw).2 hr⟩

#print axioms enclose
#print axioms test
end
end BO93.Tagged
