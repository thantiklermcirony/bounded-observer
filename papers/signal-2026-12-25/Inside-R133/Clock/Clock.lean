import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Clock
noncomputable section

def charge (u x f : ℝ) := u + f + (1-f)*x

theorem pivot (u f : ℝ) : charge u 1 f = u+1 := by unfold charge; ring

theorem blind (x f : ℝ) : f*x+(1-f)*x = x := by ring

theorem drift (u x f d : ℝ) :
    charge (u+d*(x-1)) x (f+d) = charge u x f := by
  unfold charge
  ring

def jerk (s p m k b a f : ℝ) := (m*p - k*(b-a-(1-f)/s))/s

theorem difference (s p m k b a f g : ℝ) :
    jerk s p m k b a f - jerk s p m k b a g = -k*(f-g)/s^2 := by
  unfold jerk
  simp only [div_eq_mul_inv]
  ring

theorem gainDerivative (p : ℝ → ℝ) (x k s : ℝ)
    (hz : p x ≠ 0) (hp : HasDerivAt p (k / p x) x) :
    HasDerivAt (fun t => (p t / s)^2) (2*k/s^2) x := by
  convert (hp.div_const s).pow 2 using 1
  simp only [Nat.cast_ofNat, Nat.reduceSub, pow_one, div_eq_mul_inv]
  linear_combination 2*k*(s⁻¹)^2 * (mul_inv_cancel₀ hz).symm

theorem ratio (s p m k b a f g : ℝ) (hs : s ≠ 0) (hk : k ≠ 0) :
    -2*(jerk s p m k b a f - jerk s p m k b a g)/(2*k/s^2) = f-g := by
  rw [difference]
  field_simp

theorem squaredGain (s k f g : ℝ) (hs : s ≠ 0) (hk : k ≠ 0)
    (u v : ℝ) (hu : u ≠ 0) (hv : v ≠ 0) :
    -2 * (v/u^3 * (-k*(f-g)/s^2)) / ((v/u^2)^2 * (2*k/s^2)) =
    u / v * (f-g) := by
  field_simp

def delta3 (h y0 y1 y2 y3 : ℝ) := (y3-3*y2+3*y1-y0)/h^3
def poly (a b c j t : ℝ) := a+b*t+c*t^2/2+j*t^3/6

theorem exactCubic (a b c j t h : ℝ) (hh : h ≠ 0) :
    delta3 h (poly a b c j t) (poly a b c j (t+h))
      (poly a b c j (t+2*h)) (poly a b c j (t+3*h)) = j := by
  unfold delta3 poly
  field_simp
  ring

theorem thirdError (a b c d e : ℝ) (ha : |a| ≤ e) (hb : |b| ≤ e)
    (hc : |c| ≤ e) (hd : |d| ≤ e) :
    |d-3*c+3*b-a| ≤ 8*e := by
  simp only [abs_le] at *
  constructor <;> linarith

def excess (a b c d e : ℝ) := (a-4*b+6*c-4*d+e)/4

theorem affine (a b c d e x y : ℝ) :
    excess (x+y*a) (x+y*b) (x+y*c) (x+y*d) (x+y*e) =
    y*excess a b c d e := by
  unfold excess
  ring

theorem excessError (a b c d e r : ℝ) (ha : |a| ≤ r) (hb : |b| ≤ r)
    (hc : |c| ≤ r) (hd : |d| ≤ r) (he : |e| ≤ r) :
    |excess a b c d e| ≤ 4*r := by
  unfold excess
  simp only [abs_le] at *
  constructor <;> linarith

theorem chargeDifference (u x f g : ℝ) :
    -charge u x f - (-charge u x g) = (x-1)*(f-g) := by
  unfold charge
  ring

theorem resolved (s t e : ℝ) (he : e ≤ 1/4000)
    (hs : 19/8400 ≤ s) (ht : |t-s| ≤ 4*e) : 4*e < t := by
  rw [abs_le] at ht
  linarith

theorem rejectMass (p m : ℝ) (h : 144*p ≤ m) (hm : m ≤ (1/2000:ℝ)^2) :
    p ≤ 1/576000000 := by linarith

theorem tailMean (q E c : ℝ) (h : 12 ≤ |E-c|) (hq : |q+E| ≤ 6*|E-c|) :
    |q+E| ≤ (E-c)^2/2 := by
  nlinarith [sq_abs (E-c)]

theorem finiteBudget (a b : ℝ) (ha : a ≤ 36/1000000) (hb : b ≤ (1/2000:ℝ)^2/2) :
    a+b ≤ 4/100000 := by linarith

theorem powerRatio (A D L r : ℝ) (hA : A = r*L) (hD : D = (2*r-1)*L)
    (hL : L ≠ 0) : A/(2*A-D) = r := by
  rw [show 2*A-D=L by rw [hA,hD]; ring,hA]
  exact mul_div_cancel_right₀ r hL

theorem halfOnly (D L r : ℝ) (hD : D = (2*r-1)*L)
    (hL : L ≠ 0) : D = 0 ↔ r = 1/2 := by
  rw [hD,mul_eq_zero]
  constructor
  · rintro (h | h)
    · linarith
    · exact (hL h).elim
  · intro h
    left
    linarith

theorem disjoint (A D b : ℝ) (hA : 3*b < A)
    (hh : |D| ≤ b) (hl : |D-A| ≤ 2*b) : False := by
  rw [abs_le] at hh hl
  linarith

theorem sharpSix (f e g : ℝ) (hf : f ≤ 1) (hg : g=1/10)
    (hc : (99/8)*g - 105*e ≤ f) : 19/8400 ≤ e := by linarith

end
end Clock

#print axioms Clock.pivot
#print axioms Clock.blind
#print axioms Clock.drift
#print axioms Clock.difference
#print axioms Clock.gainDerivative
#print axioms Clock.ratio
#print axioms Clock.squaredGain
#print axioms Clock.exactCubic
#print axioms Clock.thirdError
#print axioms Clock.affine
#print axioms Clock.excessError
#print axioms Clock.chargeDifference
#print axioms Clock.resolved
#print axioms Clock.rejectMass
#print axioms Clock.tailMean
#print axioms Clock.finiteBudget
#print axioms Clock.powerRatio
#print axioms Clock.halfOnly
#print axioms Clock.disjoint
#print axioms Clock.sharpSix
