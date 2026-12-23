import Mathlib

/-!
Active capture. These theorems concern local stress, balance, reconstruction
from a continuous expansion curve, and exact tests from finitely many readings.
-/
namespace Capture
noncomputable section
open Matrix

/-- E + i B as columns, after normalizing the common positive Gram value. -/
theorem three_required {n : ℕ} (Z : Matrix (Fin 3) (Fin n) ℂ)
    (h : Z * Zᴴ = 1) : 3 ≤ n := by
  have u := Matrix.rank_mul_le_left Z Zᴴ
  rw [h, Matrix.rank_one, Fintype.card_fin] at u
  exact u.trans (by simpa using Z.rank_le_card_width)

/-- Two opposite plane waves and one parallel electric and magnetic pair. -/
theorem three_suffice (a b c d v : ℝ)
    (h₁ : a^2+b^2=v^2) (h₂ : c^2+d^2=v^2) :
    let X := a^2+b^2+c^2+d^2+v^2
    let Y := X-(a^2+b^2+c^2+d^2)
    X=3*v^2 ∧ X-2*v^2=v^2 ∧ Y=v^2 ∧
      a*b+(-b)*a+c*d+d*(-c)=0 ∧ a^2+b^2-(c^2+d^2)=0 := by
  dsimp
  constructor
  · linarith
  constructor
  · linarith
  exact ⟨by ring, by ring, by linarith⟩

theorem matching (Q q κ E dE curl : ℝ) (hQ : Q ≠ 0)
    (h : q+κ=0) (hM : q*E+Q*dE = -Q*curl-κ*E) :
    dE = -curl := by
  apply mul_left_cancel₀ hQ
  linear_combination hM - E*h

theorem required (Q q κ E dE curl : ℝ) (sig : E ≠ 0)
    (free : dE = -curl) (hM : q*E+Q*dE = -Q*curl-κ*E) :
    q+κ=0 := by
  apply mul_right_cancel₀ sig
  linear_combination hM - Q*free

theorem material_gain (e b κ q : ℝ) (h : q = -κ) :
    κ*e - q/4 * (2*(b-e)) = κ*(e+b)/2 := by
  rw [h]
  ring

/-- Conversion of a packet to internal rest energy. -/
theorem exchange (lam b q dq db u du : ℝ) (hb : 0 < b)
    (he : b*du = -lam*dq) :
    (lam*dq/b-lam*q*db/b^2) + du + lam*q*db/b^2 = 0 ∧
    lam*dq + db*u + b*du = db*u := by
  constructor
  · field_simp
    linear_combination b*he
  · linarith

/-- First derivative in scale recovers the material term. -/
theorem derivative_read {lam b q' u' : ℝ} {q u : ℝ → ℝ}
    (hq : HasDerivAt q q' b) (hu : HasDerivAt u u' b)
    (ex : b*u' = -lam*q') :
    HasDerivAt (fun x => lam*q x + x*u x) (u b) b := by
  convert (hq.const_mul lam).add ((hasDerivAt_id' b).mul hu) using 1
  linarith

/-- Differentiated inverse split. -/
theorem derivative_split {b : ℝ} {R m : ℝ → ℝ} {r : ℝ}
    (hR : HasDerivAt R (m b) b) (hm : HasDerivAt m r b) :
    HasDerivAt (fun x => R x - x*m x) (-b*r) b := by
  convert hR.sub ((hasDerivAt_id' b).mul hm) using 1
  ring

theorem inverse_unique (lam b q u R m : ℝ) (hl : lam ≠ 0)
    (hR : R = lam*q + b*u) (hm : m = u) :
    q = (R-b*m)/lam := by
  apply (eq_div_iff hl).mpr
  rw [hm,hR]
  ring

theorem affine_pair (a b U S x y : ℝ) (hab : a < b)
    (hx : x=S+a*U) (hy : y=S+b*U) :
    (y-x)/(b-a)=U ∧ (b*x-a*y)/(b-a)=S := by
  rw [hx,hy]
  constructor
  · apply (div_eq_iff (sub_ne_zero.mpr hab.ne')).mpr
    ring
  · apply (div_eq_iff (sub_ne_zero.mpr hab.ne')).mpr
    ring

theorem affine_error (a b x y e : ℝ) (ha : 0 < a) (hab : a < b)
    (hx : |x| ≤ e) (hy : |y| ≤ e) :
    |(b*x-a*y)/(b-a)| ≤ (b+a)*e/(b-a) := by
  rw [abs_div,abs_of_pos (sub_pos.mpr hab)]
  apply div_le_div_of_nonneg_right _ (sub_nonneg.mpr hab.le)
  refine (abs_sub _ _).trans ?_
  rw [abs_mul, abs_mul, abs_of_pos ha, abs_of_pos (ha.trans hab)]
  nlinarith

theorem delayed_conversion (b early late dq : ℝ)
    (h : 0 < early) (he : early < late) (hs : late < b) (hd : 0 < dq) :
    dq*(b/late-1) < dq*(b/early-1) := by
  apply mul_lt_mul_of_pos_left _ hd
  exact sub_lt_sub_right (div_lt_div_of_pos_left ((h.trans he).trans hs) h he) 1

#print axioms three_required
#print axioms three_suffice
#print axioms matching
#print axioms required
#print axioms material_gain
#print axioms exchange
#print axioms derivative_read
#print axioms derivative_split
#print axioms inverse_unique
#print axioms affine_pair
#print axioms affine_error
#print axioms delayed_conversion
end
end Capture
