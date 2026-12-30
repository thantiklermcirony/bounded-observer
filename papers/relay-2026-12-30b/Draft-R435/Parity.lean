import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Parity435

-- Each list entry has its own fair sign, even when entries coincide.
noncomputable def signMean : List ℝ → (ℝ → ℝ) → ℝ
  | [], f => f 0
  | b :: bs, f => signMean bs (fun x => (f (x+b) + f (x-b))/2)

noncomputable def cosineProduct (bs : List ℝ) (u : ℝ) : ℝ :=
  (bs.map (fun b => Real.cos (u*b))).prod

theorem meanMonotone (bs : List ℝ) (f g : ℝ → ℝ) (h : ∀ x, f x ≤ g x) :
    signMean bs f ≤ signMean bs g := by
  induction bs generalizing f g with
  | nil => exact h 0
  | cons b bs ih =>
    rw [signMean, signMean]
    apply ih
    intro x
    linarith only [h (x+b), h (x-b)]

theorem meanAffine (bs : List ℝ) (f g : ℝ → ℝ) (a b c : ℝ) :
    signMean bs (fun x => a*f x + b*g x + c) =
      a*signMean bs f + b*signMean bs g + c := by
  induction bs generalizing f g with
  | nil => rfl
  | cons d bs ih =>
    rw [signMean, signMean, signMean, ← ih]
    congr 1
    funext x
    ring

theorem meanSquare (bs : List ℝ) (f : ℝ → ℝ) :
    (signMean bs f)^2 ≤ signMean bs (fun x => (f x)^2) := by
  induction bs generalizing f with
  | nil => exact le_rfl
  | cons b bs ih =>
    rw [signMean, signMean]
    refine le_trans (ih _) (meanMonotone bs _ _ ?_)
    intro x
    linarith only [sq_nonneg (f (x+b) - f (x-b))]

theorem meanCos (bs : List ℝ) (u : ℝ) :
    signMean bs (fun x => Real.cos (u*x)) = cosineProduct bs u := by
  induction bs with
  | nil => simp [signMean, cosineProduct]
  | cons b bs ih =>
    have h : (fun x => (Real.cos (u*(x+b)) + Real.cos (u*(x-b)))/2) =
        (fun x => Real.cos (u*b) * Real.cos (u*x) + 0*x + 0) := by
      funext x
      rw [mul_add, mul_sub, Real.cos_add, Real.cos_sub]
      ring
    rw [signMean, h, meanAffine, ih]
    simp [cosineProduct]

theorem meanSinSquare (bs : List ℝ) (t : ℝ) :
    signMean bs (fun x => Real.sin (2*t*x)^2) =
      (1 - cosineProduct bs (4*t))/2 := by
  have h : (fun x => Real.sin (2*t*x)^2) =
      (fun x => (-1/2)*Real.cos (4*t*x) + 0*x + 1/2) := by
    funext x
    rw [show 4*t*x = 2*(2*t*x) by ring, Real.cos_two_mul_eq_one_sub]
    ring
  rw [h, meanAffine, meanCos]
  ring

theorem meanSinFourth (bs : List ℝ) (t : ℝ) :
    signMean bs (fun x => Real.sin (2*t*x)^4) =
      (3 - 4*cosineProduct bs (4*t) + cosineProduct bs (8*t))/8 := by
  have h : (fun x => Real.sin (2*t*x)^4) =
      (fun x => (-1/2)*Real.cos (4*t*x) + (1/8)*Real.cos (8*t*x) + 3/8) := by
    funext x
    rw [show 8*t*x = 2*(4*t*x) by ring, Real.cos_two_mul,
      show 4*t*x = 2*(2*t*x) by ring, Real.cos_two_mul_eq_one_sub]
    ring
  rw [h, meanAffine, meanCos, meanCos]
  ring

theorem readiness (bs : List ℝ) (t : ℝ) :
    (1 - cosineProduct bs (4*t))^2 / 4 ≤
      signMean bs (fun x => Real.sin (2*t*x)^4) := by
  have h := meanSquare bs (fun x => Real.sin (2*t*x)^2)
  have factor : (fun x => (Real.sin (2*t*x)^2)^2) =
      (fun x => Real.sin (2*t*x)^4) := by
    funext x
    ring
  rw [meanSinSquare, factor] at h
  linarith only [h]

end Parity435

#print axioms Parity435.meanMonotone
#print axioms Parity435.meanAffine
#print axioms Parity435.meanSquare
#print axioms Parity435.meanCos
#print axioms Parity435.meanSinSquare
#print axioms Parity435.meanSinFourth
#print axioms Parity435.readiness
