import InsideKernel.Law
import Mathlib.Analysis.Complex.Order
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
open Matrix
open scoped ComplexOrder

namespace SignedSource

variable {n : ℕ}

def energy (X : Matrix (Fin n) (Fin n) ℂ) := (Xᴴ * X).trace

theorem paired (X D : Matrix (Fin n) (Fin n) ℂ) :
    energy (X + D) + energy (X - D) - 2 * energy X = 2 * energy D := by
  unfold energy
  rw [conjTranspose_add, conjTranspose_sub]
  simp only [add_mul,mul_add,sub_mul,mul_sub,trace_add,trace_sub]
  ring

theorem identified (X D : Matrix (Fin n) (Fin n) ℂ)
    (plus : energy (X + D) = energy X)
    (minus : energy (X - D) = energy X) : D = 0 := by
  have h : 2 * energy D = 0 := by rw [← paired X D,plus,minus]; ring
  exact trace_conjTranspose_mul_self_eq_zero_iff.mp
    ((mul_eq_zero.mp h).resolve_left (by norm_num))

theorem scalarShift (X B : Matrix (Fin n) (Fin n) ℂ) {s : ℂ} (hs : s ≠ 0)
    (plus : energy (X + s • (B - 1)) = energy X)
    (minus : energy (X - s • (B - 1)) = energy X) : B = 1 := by
  have h := identified X _ plus minus
  exact sub_eq_zero.mp ((smul_eq_zero.mp h).resolve_left hs)

theorem rankCost {E a b : ℝ} (h : a ≤ E + b) (hb : b ≤ a) :
    (a-b)^2 ≤ E^2 := by
  exact pow_le_pow_left₀ (sub_nonneg.mpr hb) (by linarith) _

theorem momentError (X D : Matrix (Fin n) (Fin n) ℂ) (ε : ℝ)
    (plus : (energy (X + D)).re ≤ (energy X).re + ε)
    (minus : (energy (X - D)).re ≤ (energy X).re + ε) :
    (energy D).re ≤ ε := by
  have h := congrArg Complex.re (paired X D)
  rw [Complex.sub_re,Complex.add_re, two_mul, two_mul,Complex.add_re,Complex.add_re] at h
  linarith

theorem scaledPair (X D : Matrix (Fin n) (Fin n) ℂ) (s : ℂ) :
    energy (X + s • D) + energy (X - s • D) - 2 * energy X =
      2 * (star s * (s * energy D)) := by
  rw [paired]
  unfold energy
  rw [conjTranspose_smul,Matrix.smul_mul,Matrix.mul_smul,trace_smul,trace_smul,smul_eq_mul,smul_eq_mul]

theorem periodLift (x y ω : ℝ) (z : ℤ) (hω : 0 < ω)
    (same : y-x = ω * z) (short : |y-x| < ω) : y = x := by
  rw [same,abs_mul,abs_of_pos hω] at short
  have h : |(z:ℝ)| < 1 := by
    apply lt_of_mul_lt_mul_left _ hω.le
    simpa using short
  have g : |z| < 1 := by exact_mod_cast h
  have hz : z = 0 := by rw [abs_lt] at g; omega
  exact sub_eq_zero.mp (by simpa [hz] using same)

theorem signedSpectrum (X B : Matrix (Fin n) (Fin n) ℂ) {s : ℂ} (hs : s ≠ 0)
    (x y z : Fin n → ℝ) (p q : Fin n → ℤ) (ω : ℝ) (hω : 0 < ω)
    (m : energy X = ∑ i, (x i : ℂ)^2)
    (a : energy (X + s • (B - 1)) = ∑ i, (y i : ℂ)^2)
    (b : energy (X - s • (B - 1)) = ∑ i, (z i : ℂ)^2)
    (py : ∀ i, y i - x i = ω * p i) (pz : ∀ i, z i - x i = ω * q i)
    (sy : ∀ i, |y i - x i| < ω) (sz : ∀ i, |z i - x i| < ω) : B = 1 := by
  have yx : y = x := funext fun i => periodLift _ _ _ _ hω (py i) (sy i)
  have zx : z = x := funext fun i => periodLift _ _ _ _ hω (pz i) (sz i)
  exact scalarShift X B hs (by rw [a,m,yx]) (by rw [b,m,zx])

theorem measuredBand (a b c u v w ea eb ec ra rb rc : ℝ)
    (ha : -ea ≤ a-u ∧ a-u ≤ ea+ra)
    (hb : -eb ≤ b-v ∧ b-v ≤ eb+rb)
    (hc : -ec ≤ c-w ∧ c-w ≤ ec+rc) :
    (u+v)/2-w-(ea+eb)/2-ec-rc ≤ (a+b)/2-c ∧
    (a+b)/2-c ≤ (u+v)/2-w+(ea+eb)/2+ec+(ra+rb)/2 := by
  constructor <;> linarith

def fourth (f : ℝ → ℝ) (h : ℝ) :=
  f (2*h) + f (-2*h) - 4*f h - 4*f (-h) + 6*f 0

theorem meanZero (a b c h : ℝ) :
    fourth (fun s => a + b*s + c*s^2) h = 0 := by
  unfold fourth
  ring

theorem reciprocalFourth (x h : ℝ) (u : 1+2*h*x ≠ 0) (v : 1-2*h*x ≠ 0)
    (p : 1+h*x ≠ 0) (q : 1-h*x ≠ 0) :
    fourth (fun s => s^2/(1+s*x)) h =
      24*h^4*x^2/((1+2*h*x)*(1-2*h*x)*(1+h*x)*(1-h*x)) := by
  simp only [fourth]
  rw [show 1 + -2 * h * x = 1 - 2 * h * x by ring,
    show 1 + -h * x = 1 - h * x by ring]
  simp only [zero_pow (by decide : 2 ≠ 0), zero_div, mul_zero,add_zero]
  field_simp
  ring

theorem twoLevelDisagreement {p q : ℝ} (b : p ≤ 0.019)
    (c : 0.992 ≤ q) :
    0.916 < q - 4*p*(1-p) := by nlinarith [sq_nonneg p, sq_nonneg (p-0.019)]

end SignedSource

#print axioms SignedSource.paired
#print axioms SignedSource.identified
#print axioms SignedSource.scalarShift
#print axioms SignedSource.rankCost
#print axioms SignedSource.momentError
#print axioms SignedSource.scaledPair
#print axioms SignedSource.periodLift
#print axioms SignedSource.signedSpectrum
#print axioms SignedSource.measuredBand
#print axioms SignedSource.meanZero
#print axioms SignedSource.reciprocalFourth
#print axioms SignedSource.twoLevelDisagreement
