import Mathlib

/- Finite algebra of the three passages. The dynamics, domains, trigonometric
   calibration and the error estimates for positive pulses are written proofs. -/
namespace R47Crossing

def base (t : ℝ) := 1 + 2*t
def early (_ : ℝ) : ℝ := 9
def late (t : ℝ) := 3*t

theorem meetings :
    base 4 = early 4 ∧ early 3 = late 3 ∧ late 1 = base 1 := by
  norm_num [base, early, late]

theorem branchGap (t : ℝ) :
    min (late t) (early t) - base t = min (t-1) (8-2*t) := by
  unfold late early base
  rcases le_total t 3 with h|h
  · rw [min_eq_left (by linarith : 3*t ≤ 9), min_eq_left (by linarith : t-1 ≤ 8-2*t)]
    ring
  · rw [min_eq_right (by linarith : 9 ≤ 3*t), min_eq_right (by linarith : 8-2*t ≤ t-1)]
    ring

theorem openGap {t : ℝ} (h : 1 < t) (g : t < 4) :
    0 < min (late t) (early t) - base t := by
  rw [branchGap, lt_min_iff]
  constructor <;> linarith

theorem noTwoLines {a b c d u v : ℝ} (hne : u ≠ v)
    (hu : a + b*u = c + d*u) (hv : a + b*v = c + d*v) :
    a = c ∧ b = d := by
  have h : (b-d)*(u-v) = 0 := by linarith
  have hd := (mul_eq_zero.mp h).resolve_right (sub_ne_zero.mpr hne)
  have he := sub_eq_zero.mp hd
  subst b
  exact ⟨by linarith, rfl⟩

theorem shiftLoad (n P s c y : ℝ) (hp : 0 < P) (hs : 0 < s) (hc : 0 < c)
    (hy : 0 < y) :
    24 * (P/(12*c*y^3)) * ((n^2*c/(2*s*P))*y^3) = n^2/s := by
  field_simp
  ring

theorem idealOutput (u v w : ℂ) :
    ((u+v*w)/2) + ((u-v*w)/2) = u ∧
    ((u+v*w)/2) - ((u-v*w)/2) = v*w := by
  constructor <;> ring

theorem normalizedPorts (u v : ℂ) (hu : Complex.normSq u = 1)
    (hv : Complex.normSq v = 1) :
    Complex.normSq ((u+v)/2) + Complex.normSq ((u-v)/2) = 1 := by
  rw [map_div₀, map_div₀, Complex.normSq_add, Complex.normSq_sub]
  norm_num [hu,hv]
  ring

theorem darkPort (u : ℂ) : (u + (-u))/2 = 0 := by ring

theorem readable {e a b : ℝ} (he' : e ≤ 96/10000000)
    (ha' : a ≤ 1/1000000)
    (hb : 0 ≤ b) (hb' : b ≤ a+e) :
    b^2 < 113/1000000000000 := by
  have h : b ≤ (106:ℝ)/10000000 := by linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (add_nonneg hb (show 0 ≤ (106:ℝ)/10000000 by norm_num))]

theorem fluxEnergy (g l y m : ℝ) (hl : 0 < l) (hy : 0 < y) :
    3*(g^2*m^2/(2*(l/y))) = (3*g^2*m^2/(2*l))*y := by
  field_simp

theorem halfLoads (a b n m : ℝ) :
    a*(n/2)^2+b*(m/2)^2=(a*n^2+b*m^2)/4 := by ring

theorem rescaledRate (a R K V : ℝ) (ha : 0 < a) :
    (a*R)/(12*K*(a*V)) = R/(12*K*V) := by
  rw [show 12*K*(a*V) = a*(12*K*V) by ring]
  exact mul_div_mul_left R (12*K*V) ha.ne'

theorem rescaledDrive (d r n : ℝ) (hd : 0 < d) (hr : 0 < r) :
    ((d^2)^2 * n^2) / (d^2 * r) = (d*n)^2/r := by
  field_simp

theorem normalizedMoment (a L W E : ℝ) (ha : 1 ≤ a)
    (hL : |L| ≤ E) (hW : |W| ≤ E) :
    |L/a + W| ≤ 2*E := by
  have hp : 0 < a := by linarith
  have hb : |L/a| ≤ E := by
    rw [abs_div, abs_of_pos hp]
    exact (div_le_iff₀ hp).mpr (hL.trans (le_mul_of_one_le_right ((abs_nonneg _).trans hL) ha))
  exact (abs_add_le _ _).trans (by linarith)

#print axioms rescaledRate
#print axioms rescaledDrive
#print axioms normalizedMoment
#print axioms fluxEnergy
#print axioms halfLoads
#print axioms meetings
#print axioms branchGap
#print axioms openGap
#print axioms noTwoLines
#print axioms shiftLoad
#print axioms idealOutput
#print axioms normalizedPorts
#print axioms darkPort
#print axioms readable
end R47Crossing
