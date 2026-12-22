import Mathlib
noncomputable section
open Real
namespace PairMeter

def axes : Fin 3 → ℝ × ℝ
  | 0 => (1/Real.sqrt 3,0)
  | 1 => (-1/(2*Real.sqrt 3),1/2)
  | 2 => (-1/(2*Real.sqrt 3),-1/2)

theorem unit (i j : Fin 3) (h : i ≠ j) :
    ((axes i).1 - (axes j).1)^2 + ((axes i).2 - (axes j).2)^2 = 1 := by
  have hp : 0 < Real.sqrt 3 := by positivity
  have hs := Real.sq_sqrt (show (0:ℝ) ≤ 3 by norm_num)
  fin_cases i <;> fin_cases j <;> try contradiction
  all_goals norm_num [axes]
  all_goals field_simp
  all_goals nlinarith

def B (a : ℝ) := !![a, (1:ℝ);1,-a]

theorem square (a : ℝ) :
    B a * B a = (1+a^2) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [B,Matrix.mul_apply,Fin.sum_univ_two] <;> ring

def hit (t : ℝ) := ((1 - Real.sin (2*t)^2 / 4) + Real.sin t ^ 2) / 2
def score (c t : ℝ) :=
  (1+c)/2 * hit t + (1-c)/2 * (1-hit t)

theorem law (c t : ℝ) : score c t = (1+c*Real.sin t^4)/2 := by
  unfold score hit
  rw [Real.sin_two_mul]
  have h : Real.cos t ^ 2 = 1 - Real.sin t ^ 2 := by linarith [Real.sin_sq_add_cos_sq t]
  simp only [mul_pow,h]
  ring

theorem best (c : ℝ) : score c (Real.pi/2) = (1+c)/2 := by
  simp [law]

/-- For a binary question with sign-labelled mixture components, x and y
    are acceptance probabilities conditional on the two components. -/
theorem ceiling (c x y : ℝ) (hc : 0 ≤ c) (hx : x ≤ 1) (hy : 0 ≤ y) :
    (((1+c)/2*x + (1-c)/2*y) + ((1-c)/2*(1-x) + (1+c)/2*(1-y))) / 2
       ≤ score c (Real.pi/2) := by
  rw [best]
  nlinarith

def J (c : ℝ) := ((1+c)*Real.log (1+c)+(1-c)*Real.log (1-c))/2

theorem value (c : ℝ) :
    score c (Real.pi/2) * Real.log (2 * score c (Real.pi/2)) +
    (1-score c (Real.pi/2))*Real.log (2 * (1-score c (Real.pi/2))) = J c := by
  rw [best,show 2*((1+c)/2) = 1+c by ring,
    show 2*(1-(1+c)/2) = 1-c by ring]
  unfold J
  ring

end PairMeter

#print axioms PairMeter.unit
#print axioms PairMeter.square
#print axioms PairMeter.law
#print axioms PairMeter.best
#print axioms PairMeter.ceiling
#print axioms PairMeter.value
