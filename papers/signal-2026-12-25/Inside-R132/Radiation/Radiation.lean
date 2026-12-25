import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Radiation
open Finset
open MeasureTheory
noncomputable section

theorem lapseCancel (n k f : ℝ) (hn : n ≠ 0) (hk : k ≠ 0) :
    n*f / (-(n*k)) = -f/k := by
  field_simp

theorem conservedTrace (a rho p drho : ℝ)
    (h : a*drho = -3*(rho+p)) :
    4*a^4*rho + a^5*drho = a^4*(rho-3*p) := by
  linear_combination a^4*h

theorem unitBias (u v q : ℝ) (hu : 0 < u) (hv : 0 < v) (hq : 0 < q) :
    q/u = q/v ↔ u = v := by
  rw [div_eq_div_iff hu.ne' hv.ne']
  constructor
  · exact fun h => (mul_left_cancel₀ hq.ne' h).symm
  · intro h
    rw [h]

theorem clockSum (S : Finset ℕ) (J f : ℕ → ℝ) (g : ℝ) :
    (∑ i ∈ S, J i * (f i * g)) = (∑ i ∈ S, J i * f i)*g := by
  rw [sum_mul]
  exact sum_congr rfl (fun i _ => (mul_assoc (J i) (f i) g).symm)

theorem localRate (U G : ℝ → ℝ) (q f H r b : ℝ)
    (hU : HasDerivAt U f q) (hG : HasDerivAt G H (U q))
    (he : U q * H = -r * G (U q)) :
    HasDerivAt (fun x => (U x-b)*G (U x))
      ((1-r)* (f*G (U q)) - b*H*f) q := by
  convert (hU.sub_const b).mul (hG.comp q hU) using 1
  · rfl
  change (1-r)*(f*G (U q)) - b*H*f = f*G (U q) + (U q-b)*(H*f)
  linear_combination -f * he

theorem routeRate (S : Finset ℕ) (U G : ℕ → ℝ → ℝ)
    (f H : ℕ → ℝ) (q r : ℝ)
    (hU : ∀ i ∈ S, HasDerivAt (U i) (f i) q)
    (hG : ∀ i ∈ S, HasDerivAt (G i) (H i) (U i q))
    (he : ∀ i ∈ S, U i q * H i = -r * G i (U i q)) :
    HasDerivAt (fun x => ∑ i ∈ S, U i x*G i (U i x))
      ((1-r)*(∑ i ∈ S, f i*G i (U i q))) q := by
  rw [mul_sum]
  apply HasDerivAt.fun_sum
  intro i hi
  simpa using localRate (U i) (G i) q (f i) (H i) r 0 (hU i hi) (hG i hi) (he i hi)

theorem intervalRate (W T : ℝ → ℝ) (x y r : ℝ)
    (hd : ∀ q ∈ Set.uIcc x y, HasDerivAt W ((1-r)*T q) q)
    (hint : IntervalIntegrable T volume x y) :
    W y - W x = (1-r)*(∫ q in x..y, T q) := by
  rw [← intervalIntegral.integral_const_mul]
  exact (intervalIntegral.integral_eq_sub_of_hasDerivAt hd (hint.const_mul (1-r))).symm

theorem missingClock (u b g f H r : ℝ) (hu : u ≠ 0)
    (he : u*H = -r*g) :
    (1-r)*(f*g) - b*H*f = (1-r*(1-b/u))*(f*g) := by
  field_simp
  linear_combination -b*f*he

theorem hiddenBounds (r app b h : ℝ) (hr : 0 ≤ r) (hb : 0 ≤ b)
    (hbh : b ≤ h) (hh : h < 1) (happ : app = r*(1-b)) :
    app ≤ r ∧ r ≤ app/(1-h) := by
  constructor
  · nlinarith
  · rw [le_div_iff₀ (by linarith : 0 < 1-h)]
    nlinarith

theorem twoIntervals (A B I C D J c r : ℝ)
    (h1 : A + c*B = (1-r)*I) (h2 : C + c*D = (1-r)*J)
    (hdet : I*D-J*B ≠ 0) :
    1-r = (A*D-C*B)/(I*D-J*B) := by
  rw [eq_div_iff hdet]
  linear_combination -D*h1 + B*h2

theorem logObstruction (A B C D c : ℝ)
    (h1 : A + c*B = 0) (h2 : C + c*D = 0) : A*D-C*B = 0 := by
  linear_combination D*h1 - B*h2

def det (a b c d e f g h i : ℝ) :=
  a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)

theorem fourSettings (a b c d e f g h i j k l z m r : ℝ)
    (h1 : a + z*d + m*g = (1-r)*j)
    (h2 : b + z*e + m*h = (1-r)*k)
    (h3 : c + z*f + m*i = (1-r)*l) :
    det a b c d e f g h i = (1-r)*det j k l d e f g h i := by
  unfold det
  linear_combination (e*i-f*h)*h1 - (d*i-f*g)*h2 + (d*h-e*g)*h3

end
end Radiation

#print axioms Radiation.lapseCancel
#print axioms Radiation.conservedTrace
#print axioms Radiation.unitBias
#print axioms Radiation.clockSum
#print axioms Radiation.localRate
#print axioms Radiation.routeRate
#print axioms Radiation.intervalRate
#print axioms Radiation.missingClock
#print axioms Radiation.hiddenBounds
#print axioms Radiation.twoIntervals
#print axioms Radiation.logObstruction
#print axioms Radiation.fourSettings
