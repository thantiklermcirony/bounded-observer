import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

namespace Wear

/- All cells are fractions of the full eligible roster in the wearable arm.
   a,b = masked success,failure on agreement of the frozen rules.
   c,d = masked success,failure on disagreement.
   u,z = active success mass on agreement,disagreement respectively.
   p = success rate under the comparator without the device.
   k bounds the change in success mass on agreements, on the full-roster scale.
   These are population identities, with no sampling guarantee. -/

/-- Exact agreement on the outcome leaves only the disagreement mass free. -/
theorem bounds (a b c d p z : ℝ) (total : a+b+c+d=1)
    (nonneg : 0 ≤ z) (capacity : z ≤ c+d) :
    a-p ≤ a+z-p ∧ a+z-p ≤ 1-b-p := by
  constructor <;> linarith

/-- Gain over the masked rule is bounded by failures on disagreement.
    The cost of wearing it is included in the comparison with p. -/
theorem headroom (a c d p z : ℝ) (capacity : z ≤ c+d) :
    a+z-p ≤ d-(p-(a+c)) := by
  linarith

/-- For every net gain in the interval, split both disagreement cells into
    active successes and residual failures. Agreement outcomes are fixed. -/
theorem sharp (a b c d p gain : ℝ) (total : a+b+c+d=1)
    (hc : 0 ≤ c) (hd : 0 ≤ d)
    (lo : a-p ≤ gain) (hi : gain ≤ 1-b-p) :
    ∃ x y : ℝ, 0 ≤ x ∧ x ≤ c ∧ 0 ≤ y ∧ y ≤ d ∧ a+x+y-p=gain := by
  rcases le_total (gain+p-a) c with h|h
  · exact ⟨gain+p-a, 0, by linarith, h, le_rfl, hd, by linarith⟩
  · exact ⟨c, gain+p-a-c, hc, le_rfl, by linarith, by linarith, by linarith⟩

/-- Allow a change in agreement success mass, clipping success to [0,1]. -/
theorem sensitivity (a b c d p u z k : ℝ) (total : a+b+c+d=1)
    (hu : 0 ≤ u) (ua : u ≤ a+b) (hz : 0 ≤ z) (zd : z ≤ c+d)
    (agree : |u-a| ≤ k) :
    max 0 (a-k)-p ≤ u+z-p ∧ u+z-p ≤ min 1 (1-b+k)-p := by
  obtain ⟨h₁,h₂⟩ := abs_le.mp agree
  constructor
  · apply sub_le_sub_right
    exact max_le (by linarith) (by linarith)
  · apply sub_le_sub_right
    exact le_min (by linarith) (by linarith)

/-- Even the stronger limit on total mass flipping either way permits every
    gain in the clipped interval. The witnesses are active success masses
    inside the four original masked cells a,b,c,d in that order. -/
theorem sensitivitySharp (a b c d p k gain : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d) (hk : 0 ≤ k)
    (total : a+b+c+d=1)
    (lo : max 0 (a-k)-p ≤ gain) (hi : gain ≤ min 1 (1-b+k)-p) :
    ∃ w x y z : ℝ, 0 ≤ w ∧ w ≤ a ∧ 0 ≤ x ∧ x ≤ b ∧
      0 ≤ y ∧ y ≤ c ∧ 0 ≤ z ∧ z ≤ d ∧
      (a-w)+x ≤ k ∧ w+x+y+z-p=gain := by
  obtain ⟨h₁,h₂⟩ := max_le_iff.mp (show max 0 (a-k) ≤ gain+p by linarith)
  obtain ⟨h₃,h₄⟩ := le_min_iff.mp (show gain+p ≤ min 1 (1-b+k) by linarith)
  rcases le_total (gain+p) a with low|above
  · exact ⟨gain+p, 0, 0, 0, h₁, low, le_rfl, hb, le_rfl, hc, le_rfl, hd,
      by linarith, by linarith⟩
  rcases le_total (gain+p) (a+c+d) with mid|high
  · obtain ⟨y,z,hy,yc,hz,zd,ex⟩ :=
      sharp a b c d p gain total hc hd (by linarith) (by linarith)
    exact ⟨a, 0, y, z, ha, le_rfl, le_rfl, hb, hy, yc, hz, zd,
      by linarith, by linarith⟩
  · exact ⟨a, gain+p-a-c-d, c, d, ha, le_rfl, by linarith, by linarith,
      hc, le_rfl, hd, le_rfl, by linarith, by linarith⟩

/-- A limit on flips among agreements implies the net-mass limit. -/
theorem flips (a w x k : ℝ) (hw : w ≤ a) (hx : 0 ≤ x)
    (changed : (a-w)+x ≤ k) : |w+x-a| ≤ k := by
  apply abs_le.mpr
  constructor <;> linarith

/-- Unknown outcomes cannot increase the upper bound beyond this expression.
    f and g count only confirmed agreement failures and comparator successes.
    Use full denominators. These inequalities require comparable rates. -/
theorem incomplete (b p k active f g : ℝ)
    (cap : active ≤ 1) (ceiling : active ≤ 1-b+k)
    (verifiedFail : f ≤ b) (verifiedYes : g ≤ p) :
    active-p ≤ min 1 (1-f+k)-g := by
  exact sub_le_sub (le_min cap (by linarith)) verifiedYes

/-- A joint error allowance must be established separately before using
    observed rates for population decisions. -/
theorem exclude (active p b k f g err target : ℝ)
    (ceiling : active ≤ 1-b+k) (joint : f+g-err ≤ b+p)
    (tooSmall : 1-f-g+k+err < target) :
    active-p < target := by
  linarith

end Wear
#print axioms Wear.bounds
#print axioms Wear.headroom
#print axioms Wear.sharp
#print axioms Wear.sensitivity
#print axioms Wear.sensitivitySharp
#print axioms Wear.flips
#print axioms Wear.incomplete
#print axioms Wear.exclude
