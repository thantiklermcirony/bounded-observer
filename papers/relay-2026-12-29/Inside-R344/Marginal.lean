import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
R344. Pair cancellation and an observable on three sites.

These are scalar identities for products of conditional means. The
contrasts and the reduction of the physical measurement to these means
are inputs. The feasible choice below uses h > 0 and also works at
h = 58/60.
-/

namespace Marginal344

noncomputable section

/-- Uniform over the two matched label pairs. -/
def matched (xL xH yL yH : ℝ) : ℝ := (xL * yL + xH * yH) / 2

/-- Uniform over the two opposite label pairs. -/
def opposite (xL xH yL yH : ℝ) : ℝ := (xL * yH + xH * yL) / 2

/-- Independent uniform labels. -/
def independent (xL xH yL yH : ℝ) : ℝ := ((xL + xH) / 2) * ((yL + yH) / 2)

/-- The parameter p is the total matched probability. -/
def mixture (p xL xH yL yH : ℝ) : ℝ :=
  p * matched xL xH yL yH + (1 - p) * opposite xL xH yL yH

def activeGap (r xL xH yL yH : ℝ) : ℝ :=
  4 * r * (independent xL xH yL yH - opposite xL xH yL yH)

def markerGap (w ℓ xL xH yL yH : ℝ) : ℝ :=
  w * (mixture ((1 - ℓ) / 2) xL xH yL yH - mixture ((1 + ℓ) / 2) xL xH yL yH)

def strength (M w h : ℝ) : ℝ := 2 * M / (w * h ^ 2)

/-- Device I minus device II on a block of probability 4r. -/
theorem active (r xL xH yL yH : ℝ) :
    activeGap r xL xH yL yH = r * (xH - xL) * (yH - yL) := by
  unfold activeGap independent opposite
  ring

/-- Device I minus device II on the marker pair. -/
theorem marker (w ℓ xL xH yL yH : ℝ) :
    markerGap w ℓ xL xH yL yH = -w * ℓ * (xH - xL) * (yH - yL) / 2 := by
  unfold markerGap mixture matched opposite
  ring

variable {M w h : ℝ}

theorem feasible (hM : 0 < M) (hw : 0 < w) (hh : 0 < h)
    (hcap : 2 * M < w * h ^ 2) :
    0 < strength M w h ∧ strength M w h < 1 := by
  unfold strength
  constructor
  · positivity
  · exact (div_lt_one (by positivity)).mpr hcap

/-- For this strength both devices use valid interior probabilities. -/
theorem probabilities {ℓ : ℝ} (hl : 0 < ℓ) (hu : ℓ < 1) :
    0 < (1 - ℓ) / 2 ∧ (1 - ℓ) / 2 < (1 + ℓ) / 2 ∧ (1 + ℓ) / 2 < 1 := by
  constructor
  · linarith
  · constructor <;> linarith

/-- M is the net active contribution for the original pair statistic. -/
theorem cancellation (M : ℝ) (hw : 0 < w) (hh : 0 < h) :
    M - w * strength M w h * h * h / 2 = 0 := by
  unfold strength
  field_simp
  ring

/-- The two marker contrasts h hide the full active pair contribution. -/
theorem pair_gap (M : ℝ) (hw : 0 < w) (hh : 0 < h)
    (xL xH yL yH : ℝ) (hx : xH - xL = h) (hy : yH - yL = h) :
    M + markerGap w (strength M w h) xL xH yL yH = 0 := by
  rw [marker, hx, hy]
  linear_combination cancellation M hw hh

/-- At the new observable the two first-bank contrasts have opposite
signs. After tuning, both contributions have the same sign. -/
theorem third_value (M r58 : ℝ) (hw : 0 < w) (hh : 0 < h) :
    r58 * (-(4 / 60)) * h - w * strength M w h * (4 / 60) * h / 2 =
      -(4 / 60) * (r58 * h + M / h) := by
  unfold strength
  field_simp
  ring

theorem third_negative (hM : 0 < M) (hh : 0 < h) {r58 : ℝ} (hr : 0 ≤ r58) :
    -(4 / 60) * (r58 * h + M / h) < 0 := by
  rw [neg_mul]
  exact neg_neg_of_pos (by positivity)

/-- The active and marker means may have arbitrary offsets. Only their
contrasts matter. All other contributions are assumed to cancel. -/
theorem third_gap (hM : 0 < M) (hw : 0 < w) (hh : 0 < h)
    {r58 : ℝ} (hr : 0 ≤ r58) (xL xH yL yH aL aH bL bH : ℝ)
    (hx : xH - xL = -(4 / 60)) (hy : yH - yL = h)
    (ha : aH - aL = 4 / 60) (hb : bH - bL = h) :
    activeGap r58 xL xH yL yH + markerGap w (strength M w h) aL aH bL bH < 0 := by
  rw [active, marker, hx, hy, ha, hb]
  calc
    _ = -(4 / 60) * (r58 * h + M / h) := by
      linear_combination third_value M r58 hw hh
    _ < 0 := third_negative hM hh hr

/-- One admissible choice simultaneously removes the pair difference
and leaves a strictly negative three-site difference. -/
theorem separator (hM : 0 < M) (hw : 0 < w) (hh : 0 < h)
    (hcap : 2 * M < w * h ^ 2) {r58 : ℝ} (hr : 0 ≤ r58) :
    ∃ ℓ : ℝ, 0 < ℓ ∧ ℓ < 1 ∧ M - w * ℓ * h * h / 2 = 0 ∧
      r58 * (-(4 / 60)) * h - w * ℓ * (4 / 60) * h / 2 < 0 := by
  obtain ⟨hl, hu⟩ := feasible hM hw hh hcap
  refine ⟨strength M w h, hl, hu, cancellation M hw hh, ?_⟩
  rw [third_value M r58 hw hh]
  exact third_negative hM hh hr

#print axioms active
#print axioms marker
#print axioms feasible
#print axioms probabilities
#print axioms cancellation
#print axioms pair_gap
#print axioms third_value
#print axioms third_negative
#print axioms third_gap
#print axioms separator

end

end Marginal344
