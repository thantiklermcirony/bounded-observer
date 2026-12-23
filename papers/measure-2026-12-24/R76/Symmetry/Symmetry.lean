import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace Symmetry
open Complex
noncomputable section

-- The signed map in a direction eigenbasis.
def read (g : ℝ) (a b p : ℂ) : ℂ :=
  ((a+b)/2 - I*g*(a-b)/2)*p

theorem reverseLabels (g : ℝ) (a b p : ℂ) :
    read g (-a) (-b) p = - read g a b p := by
  unfold read
  ring

theorem reverseProcessing (g : ℝ) (a b p : ℂ) :
    starRingEnd ℂ (read g a b p) =
    read (-g) (starRingEnd ℂ a) (starRingEnd ℂ b) (starRingEnd ℂ p) := by
  unfold read
  simp only [map_mul,map_div₀,map_sub,map_add,map_ofNat,conj_I,conj_ofReal,ofReal_neg]
  ring

theorem changingSign (g : ℝ) (a p : ℂ) :
    read g a (-a) p = -I*g*a*p := by
  unfold read
  ring

theorem bareCovariance (g : ℝ) (a p : ℂ) (ha : a ≠ 0) (hp : p ≠ 0)
    (even : read g a (-a) p = read (-g) a (-a) p) :
    g = 0 := by
  rw [changingSign,changingSign] at even
  have h := mul_left_cancel₀ (neg_ne_zero.mpr I_ne_zero)
    (mul_right_cancel₀ ha (mul_right_cancel₀ hp even))
  have h' : g = -g := ofReal_injective h
  linarith

theorem diagonalParity (g : ℝ) (a p : ℂ) (ha : a ≠ 0)
    (odd : read g a a p = - read (-g) a a p) : p = 0 := by
  have h : a*p = 0 := by
    unfold read at odd
    linear_combination odd/2
  exact (mul_eq_zero.mp h).resolve_left ha

-- A second read with a reversed reference has gain g^2 on a changing sign.
theorem doubleRead (g : ℝ) (a p : ℂ) (ha : a^2 = 1) :
    read (-g) a (-a) (read g a (-a) p) = (g:ℂ)^2*p := by
  rw [changingSign,changingSign,ofReal_neg]
  calc
    _ = -I^2*a^2*(g:ℂ)^2*p := by ring
    _ = _ := by rw [I_sq,ha];ring

theorem reciprocalGain (g : ℝ) (a p : ℂ) (ha : a^2 = 1) (hp : p ≠ 0)
    (recover : read (-g) a (-a) (read g a (-a) p) = p) :
    g = 1 ∨ g = -1 := by
  rw [doubleRead _ _ _ ha] at recover
  have eq : (g:ℂ)^2 = 1 := mul_right_cancel₀ hp (recover.trans (one_mul _).symm)
  have h : g^2=1 := ofReal_injective (by rw [ofReal_pow,ofReal_one,eq])
  have k : (g-1)*(g+1)=0 := by nlinarith
  exact (mul_eq_zero.mp k).imp (by intro j;linarith) (by intro j;linarith)

-- A conserved velocity cannot supply a nonzero sign on a finite clock.
-- In the energy basis h is the row minus column energy.
theorem stationaryVelocity (h d v : ℂ)
    (velocity : v = I*h*d) (stationary : h*v=0) : v = 0 := by
  rcases mul_eq_zero.mp stationary with h0|v0
  · rw [velocity,h0,mul_zero,zero_mul]
  · exact v0

-- Active exchanges connect the reference signs on adjacent edges.
theorem localAgreement (a b l r : ℂ) (ha : a^2=1) (hb : b^2=1)
    (active : l+r ≠ 0) (consistent : a*l=b*r) : a=b ∧ l=r := by
  have second : b*l=a*r := by
    linear_combination a*b*consistent - b*l*ha + a*r*hb
  have h : (a-b)*(l+r)=0 := by
    linear_combination consistent - second
  have same := sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right active)
  have nz : a ≠ 0 := by
    intro h0
    rw [h0,zero_pow (by decide)] at ha
    exact zero_ne_one ha
  rw [← same] at consistent
  exact ⟨same,mul_left_cancel₀ nz consistent⟩

theorem connectedSigns (a l r : ℕ → ℂ) (n : ℕ)
    (signs : ∀ i, i ≤ n → a i ^ 2 = 1)
    (hops : ∀ i, i < n → l i + r i ≠ 0)
    (balance : ∀ i, i < n → a i * l i = a (i+1) * r i)
    (j : ℕ) (hj : j ≤ n) : a 0 = a j := by
  induction j with
  | zero => rfl
  | succ k ih =>
    exact (ih (Nat.le_of_succ_le hj)).trans
      (localAgreement _ _ _ _ (signs k (Nat.le_of_succ_le hj))
        (signs (k+1) hj) (hops k hj) (balance k hj)).1

theorem disagreementResidual (a b l r : ℂ) (conflict : b = -a) :
    a*l-b*r=a*(l+r) := by
  rw [conflict]
  ring

theorem twoShareGain (a b l r : ℂ) (matchPrice : l=r) (active : l+r ≠ 0)
    (balance : a*l=b*r) : a=b := by
  have h : (a-b)*(l+r) = 0 := by
    rw [matchPrice] at balance ⊢
    linear_combination 2*balance
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right active)

section Pairing
variable {V : Type*} [AddCommGroup V] (T A : V → V)
   (odd : ∀ x, A (T x) = -(T (A x))) (realT : ∀ x, T (-x) = -T x)
   (E : V → Prop) (stable : ∀ x, E x → E (T x))

include odd stable in
theorem plusToMinus (x : V) (hx : E x) (pos : A x = x) :
    E (T x) ∧ A (T x) = -T x := by
  exact ⟨stable x hx, by rw [odd,pos]⟩

include odd stable realT in
theorem minusToPlus (x : V) (hx : E x) (neg : A x = -x) :
    E (T x) ∧ A (T x) = T x := by
  exact ⟨stable x hx, by rw [odd,neg,realT,neg_neg]⟩

include odd stable realT in
theorem pairedSectors (inv : Function.Involutive T) :
    Nonempty ({x : V // E x ∧ A x = x} ≃ {x : V // E x ∧ A x = -x}) := by
  refine ⟨⟨fun x => ⟨T x, plusToMinus T A odd E stable x x.prop.1 x.prop.2⟩,
    fun x => ⟨T x, minusToPlus T A odd realT E stable x x.prop.1 x.prop.2⟩,
    fun x => Subtype.ext (inv x), fun x => Subtype.ext (inv x)⟩⟩
end Pairing

-- D = Z + B, where B is the joint term gY⊗Y/2.
theorem meterSquare {R : Type*} [Ring R] (z b c : R) (hz : z*z=1)
    (hb : b*b=c) (h : b*z= -(z*b)) : (z+b)*(z+b)=1+c := by
  rw [add_mul,mul_add,mul_add,hz,hb,h]
  rw [←add_assoc, add_assoc (1 : R) (z*b),add_neg_cancel,add_zero]

-- For a Y eigenvalue s, the unnormalized copy gate takes
-- (1,0,i*s,0) to (1,i*s,i*s,-1).
theorem copyPhase (s : ℂ) (sign : s^2=1) : (I*s)*(I*s) = -1 := by
  calc
    _ = I^2*s^2 := by ring
    _ = -1 := by rw [I_sq,sign,mul_one]

theorem distantControls (p q r : ℝ) (hp : p=1/2) (hq : q=1/2)
    (same : r=p*q + (1-p)*(1-q)) : r=1/2 := by
  rw [same,hp,hq]
  ring

theorem depthBound (d : ℕ) (full : ¬(2*d<33)) : 17 ≤ d := by
  omega

def count (offset slope g z yy : ℝ) : ℝ :=
  offset + slope*(z+g*yy/2)

theorem calibratedContrast (offset slope g : ℝ) :
    2*(count offset slope g 0 1 - count offset slope g 0 (-1)) =
    g*(count offset slope g 1 0 - count offset slope g (-1) 0) := by
  unfold count
  ring

theorem identify (offset slope g : ℝ) (hs : slope ≠ 0) :
    2*(count offset slope g 0 1 - count offset slope g 0 (-1)) /
    (count offset slope g 1 0 - count offset slope g (-1) 0) = g := by
  rw [calibratedContrast]
  apply mul_div_cancel_right₀
  have e : count offset slope g 1 0 - count offset slope g (-1) 0 = 2*slope := by
    unfold count
    ring
  rw [e]
  exact mul_ne_zero two_ne_zero hs

theorem gainError (g n d u v e : ℝ) (hd : v ≠ 0)
    (ideal : 2*n=g*d) (gain : |g| ≤ 2) (hn : |u-n| ≤ 2*e)
    (hm : |v-d| ≤ 2*e) : |2*u/v-g| ≤ (8*e)/|v| := by
  rw [div_sub' hd,abs_div]
  apply div_le_div_of_nonneg_right _ (abs_nonneg v)
  have bound : |g| * |v-d| ≤ 2*(2*e) :=
    mul_le_mul gain hm (abs_nonneg _) (by exact zero_le_two)
  calc
    _ = |2*(u-n)-g*(v-d)| := by
      congr 1
      linear_combination ideal
    _ ≤ |2*(u-n)| + |g*(v-d)| := abs_sub _ _
    _ ≤ 8*e := by
      rw [abs_mul,abs_mul,abs_of_pos (by exact zero_lt_two : (0:ℝ)<2)]
      linarith

theorem pickupConfounding (offset slope g k z yy : ℝ) :
    count offset slope g z (k*yy) = count offset slope (k*g) z yy := by
  unfold count
  ring
end

#print axioms reverseLabels
#print axioms reverseProcessing
#print axioms changingSign
#print axioms bareCovariance
#print axioms diagonalParity
#print axioms doubleRead
#print axioms reciprocalGain
#print axioms stationaryVelocity
#print axioms localAgreement
#print axioms connectedSigns
#print axioms disagreementResidual
#print axioms twoShareGain
#print axioms plusToMinus
#print axioms minusToPlus
#print axioms pairedSectors
#print axioms meterSquare
#print axioms copyPhase
#print axioms distantControls
#print axioms depthBound
#print axioms calibratedContrast
#print axioms identify
#print axioms gainError
#print axioms pickupConfounding
end Symmetry
