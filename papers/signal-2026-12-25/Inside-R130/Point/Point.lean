import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Point
open Real

-- Bound the derivative norm on the top k-dimensional test space.
theorem cutoff (P M Q T Y : ℝ) (hp : 0 < P)
    (bound : -Q ≤ M - Y^2 / (4*P) + T*Y) :
    Y ≤ 2*P*T + 2*√(P*(M+Q)+(P*T)^2) := by
  have h : Y^2/(4*P) ≤ M + Q + T*Y := by linarith
  rw [div_le_iff₀ (by positivity : 0 < 4*P)] at h
  have h' : (Y-2*P*T)^2 ≤ 4*(P*(M+Q)+(P*T)^2) := by nlinarith
  let C := P*(M+Q)+(P*T)^2
  have hC : 0 ≤ C := by dsimp [C]; nlinarith [sq_nonneg (Y-2*P*T)]
  have hs := Real.sq_sqrt hC
  by_contra! hn
  change 2*P*T + 2*√C < Y at hn
  change (Y-2*P*T)^2 ≤ 4*C at h'
  nlinarith [mul_pos (by linarith : 0 < Y-2*P*T-2*√C)
    (by linarith [Real.sqrt_nonneg C] : 0 < Y-2*P*T+2*√C)]

theorem intensity (A B U D : ℝ) (a : 0 ≤ A) (b : 0 ≤ B)
    (u : A ≤ U) (v : B ≤ U) (d : |A-B| ≤ D) :
    |A^2-B^2| ≤ 2*U*D := by
  rw [sq_sub_sq,abs_mul,abs_of_nonneg (add_nonneg a b)]
  nlinarith [mul_le_mul d (by linarith : A+B ≤ 2*U)
    (add_nonneg a b) ((abs_nonneg _).trans d)]

theorem dual (P C Y : ℝ) (hp : 0 < P) (hc : 0 < C) :
    Y ≤ √(P/C)*(C+Y^2/(4*P)) := by
  let D := √(P/C)
  have hd : 0 < D := by dsimp [D]; positivity
  have hd2 : D^2*C = P := by
    rw [show D^2 = P/C from Real.sq_sqrt (by positivity)]
    field_simp
  change Y ≤ D*(C+Y^2/(4*P))
  apply (mul_le_mul_iff_right₀ hd).mp
  field_simp
  nlinarith [sq_nonneg (D*Y-2*P),congrArg (fun x : ℝ => 4*P*x) hd2]

-- E ≤ -R in the tail. Bound each denominator against the dual norm weight.
theorem tail (Q R E x : ℝ) (hq : 0 ≤ Q) (hr : Q < R)
    (he : E ≤ -R) (hx : -Q ≤ x) :
    1/(x-E) ≤ (2*R/(R-Q))*(1/(R-E)) := by
  have ha : 0 < x-E := by linarith
  have hb : 0 < R-E := by linarith
  have hc : 0 < R-Q := by linarith
  field_simp
  nlinarith [mul_nonneg (by linarith : 0 ≤ R+Q) (by linarith : 0 ≤ -E-R),
    mul_nonneg (by linarith : 0 ≤ R) (by linarith : 0 ≤ x+Q)]

-- Scaling bounds for the scalar example.
theorem wave (B : ℝ) (h : B ≤ (1+B)/7000) : B ≤ 1/6999 := by
  linarith

theorem support (v : ℝ) (lo : 126/100 ≤ v) (hi : v ≤ 1595/1000) :
    9/10 < v - v^3/6 := by
  nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr hi))
    (by linarith : 0 ≤ v+126/100+1595/1000)]

theorem square_error (y s : ℝ) (hs : |s| ≤ 1) (hy : |y-s| ≤ 1/5000) :
    |y^2-s^2| ≤ 1/2000 := by
  have h : |y+s| ≤ 2001/1000 := by
    rw [abs_le] at hs hy ⊢
    constructor <;> linarith
  rw [sq_sub_sq,abs_mul]
  nlinarith [mul_le_mul hy h (abs_nonneg _) (by norm_num : (0:ℝ) ≤ 1/5000)]

theorem shift (m b : ℝ) (hm : 499/1000 ≤ m) (hM : m ≤ 501/1000)
    (hb : (4499/5000)^2 ≤ b) (hB : b ≤ (5001/5000)^2) :
    3/2 ≤ b/m ∧ b/m ≤ 21/10 := by
  have p : 0 < m := by linarith
  rw [le_div_iff₀ p, div_le_iff₀ p]
  constructor <;> linarith

theorem width (m b c u v : ℝ) (hm : 499/1000 ≤ m)
    (h : |u-v| ≤ 1/400) (hb : |b-u| ≤ 1/2000) (hc : |c-v| ≤ 1/2000) :
    |(b-c)/m| ≤ 71/10000 := by
  have p : 0 < m := by linarith
  rw [abs_div,abs_of_pos p,div_le_iff₀ p]
  rw [abs_le] at h hb hc ⊢
  constructor <;> linarith

theorem transform (t : ℝ) (ht : 0 ≤ t) (hT : t ≤ 1/10000) :
    81/10000*(2/(149/100)^2+2*t^2) < 74/10000 := by
  nlinarith [mul_self_le_mul_self ht hT]

-- If p(a) is positive and nonincreasing then 1-(l/r)^4 controls
-- the largest excursion of m from the flat baseline.
theorem fourth (x : ℝ) :
    1-x^4 ≤ 4*(1-x) := by
  nlinarith [mul_nonneg (sq_nonneg (1-x))
    (by nlinarith [sq_nonneg (1+x)] : 0 ≤ x^2+2*x+3)]

theorem stress (P h z t m A : ℝ) (hp : 0 < P) (hh : 0 < h) (hz : h < z)
    (hm : 0 ≤ m) (mass : t ≤ 4*P*h*A)
    (peak : A ≤ m*(2*h/(z-h))*(1-((z-h)/(z+h))^4)) :
    t ≤ 64*P*m*h^3/(z^2-h^2) := by
  have hl : 0 < z-h := by linarith
  have hr : 0 < z+h := by linarith
  have hx := fourth ((z-h)/(z+h))
  calc
    t ≤ 4*P*h*A := mass
    _ ≤ 4*P*h*(m*(2*h/(z-h))*(4*(1-(z-h)/(z+h)))) := by
      exact mul_le_mul_of_nonneg_left (peak.trans
        (mul_le_mul_of_nonneg_left hx (by positivity))) (by positivity)
    _ = 64*P*m*h^3/(z^2-h^2) := by
      rw [sq_sub_sq]
      field_simp
      ring

end Point

#print axioms Point.cutoff
#print axioms Point.intensity
#print axioms Point.dual
#print axioms Point.tail
#print axioms Point.wave
#print axioms Point.support
#print axioms Point.square_error
#print axioms Point.shift
#print axioms Point.width
#print axioms Point.transform
#print axioms Point.fourth
#print axioms Point.stress
