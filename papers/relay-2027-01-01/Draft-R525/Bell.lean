import Chance


namespace Inside525.Bell

/-- Probability difference of two branches sharing a complement. -/
theorem pivot (a b c e : ℝ)
    (first : |a+c-1| ≤ e) (second : |b+c-1| ≤ e) : |a-b| ≤ 2*e := by
  simp only [abs_le] at *
  constructor <;> linarith

theorem scale (r : ℕ → ℝ) (c : ℕ → ℝ) (e : ℝ)
    (pair : ∀ j ∈ ({1,2,4,8,16,20} : Finset ℕ), |r j + c j - 1| ≤ e)
    (t₂ : |r 1 + r 1 + c 2 - 1| ≤ e)
    (t₄ : |r 2 + r 2 + c 4 - 1| ≤ e)
    (t₈ : |r 4 + r 4 + c 8 - 1| ≤ e)
    (t₁₆ : |r 8 + r 8 + c 16 - 1| ≤ e)
    (t₂₀ : |r 16 + r 4 + c 20 - 1| ≤ e) :
    |r 1 + r 2 - 3/20 * r 20| ≤ 37/10*e := by
  have a := Inside525.Chance.low _ _ _ _ _ t₂ (pair 2 (by decide))
  have b := Inside525.Chance.low _ _ _ _ _ t₄ (pair 4 (by decide))
  have d := Inside525.Chance.low _ _ _ _ _ t₈ (pair 8 (by decide))
  have g := Inside525.Chance.low _ _ _ _ _ t₁₆ (pair 16 (by decide))
  have h := Inside525.Chance.low _ _ _ _ _ t₂₀ (pair 20 (by decide))
  simp only [abs_le] at *
  constructor <;> linarith only [a,b,d,g,h]

theorem score (q u v a b e κ : ℝ)
    (herald : 0 < q)
    (scaleCheck : |u+v-3/20*q| ≤ 37/10*e)
    (lowLoss : |a-u| ≤ 2*e+κ) (highLoss : |b-v| ≤ 2*e+κ) :
    |(1-(a+b)/q) - 17/20| ≤ (77/10*e+2*κ)/q := by
  rw [show 1 - (a+b)/q - 17/20 = (3/20*q-(a+b))/q by field_simp; ring,
    abs_div,abs_of_pos herald]
  apply (div_le_div_iff_of_pos_right herald).mpr
  simp only [abs_le] at *
  constructor <;> linarith

theorem separated (p q e κ : ℝ)
    (herald : 0 < q) (noise : 77*e+20*κ < q)
    (w : |p - 17/20| ≤ (77/10*e+2*κ)/q) : (3:ℝ)/4 < p := by
  have s : (77/10*e+2*κ)/q < 1/10 := (div_lt_iff₀ herald).mpr (by linarith)
  rw [abs_le] at w
  linarith

theorem classical (a b c d : Bool) :
    (if a = c then 1 else 0) + (if a = d then 1 else 0) +
    (if b = c then 1 else 0) + (if b ≠ d then 1 else 0) ≤ (3:ℕ) := by
  cases a <;> cases b <;> cases c <;> cases d <;> decide

/-- Squared length of the four integer components of the projected Bell vector.
The projectors have denominators two and ten, the vector has norm sqrt two. -/
def numerator (x y a b : Bool) : ℤ :=
  let s : ℤ := if a then -1 else 1
  let t : ℤ := if b then -1 else 1
  let u := if x then 1 else 1+s
  let v := if x then s else 0
  let w := if x then 1 else 1-s
  let r := 5+3*t
  let f := if y then -4*t else 4*t
  let g := 5-3*t
  (u*r+v*f)^2+(u*f+v*g)^2+(v*r+w*f)^2+(v*f+w*g)^2

theorem allWeights (x y a b : Bool) :
    numerator x y a b =
    40 * (if (a != b) = (x && y) then (if x then 9 else 8)
      else (if x then 1 else 2)) := by
  cases x <;> cases y <;> cases a <;> cases b <;> decide

theorem finiteBell (r c : ℕ → ℝ) (e κ : ℝ)
    (pair : ∀ j ∈ ({1,2,4,8,16,20} : Finset ℕ), |r j + c j - 1| ≤ e)
    (t₂ : |r 1 + r 1 + c 2 - 1| ≤ e)
    (t₄ : |r 2 + r 2 + c 4 - 1| ≤ e)
    (t₈ : |r 4 + r 4 + c 8 - 1| ≤ e)
    (t₁₆ : |r 8 + r 8 + c 16 - 1| ≤ e)
    (t₂₀ : |r 16 + r 4 + c 20 - 1| ≤ e)
    (a b : ℝ) (herald : 0 < r 20)
    (lowLoss : |a-r 1| ≤ 2*e+κ) (highLoss : |b-r 2| ≤ 2*e+κ)
    (noise : 77*e+20*κ < r 20) :
    (3:ℝ)/4 < 1 - (a+b)/r 20 := by
  have h := scale r c e pair t₂ t₄ t₈ t₁₆ t₂₀
  exact separated _ _ _ _ herald noise (score _ _ _ _ _ _ _ herald h lowLoss highLoss)

theorem threeShifts (a b c r x y u τ : ℝ)
    (first : |x-a| ≤ τ) (second : |y-b| ≤ τ)
    (common : |u-c| ≤ τ) (pair : r+c=1) (triple : x+y+u=1) :
    |a+b-r| ≤ 3*τ := by
  simp only [abs_le] at *
  constructor <;> linarith

theorem twoShifts (a b c x y τ : ℝ)
    (first : |x-a| ≤ τ) (second : |y-c| ≤ τ)
    (pair : b+c=1) (observed : x+y=1) : |a-b| ≤ 2*τ := by
  simp only [abs_le] at *
  constructor <;> linarith

theorem operational (r : ℕ → ℝ) (a b τ : ℝ)
    (t₂ : |r 1 + r 1 - r 2| ≤ 3*τ)
    (t₄ : |r 2 + r 2 - r 4| ≤ 3*τ)
    (t₈ : |r 4 + r 4 - r 8| ≤ 3*τ)
    (t₁₆ : |r 8 + r 8 - r 16| ≤ 3*τ)
    (t₂₀ : |r 16 + r 4 - r 20| ≤ 3*τ)
    (l : |a-r 1| ≤ 2*τ) (h : |b-r 2| ≤ 2*τ)
    (herald : 0 < r 20) :
    |(1 - (a+b)/r 20) - 17/20| ≤ (191/20*τ)/r 20 := by
  rw [show 1 - (a+b)/r 20 - 17/20 = (3/20*r 20-(a+b))/r 20 by
    field_simp; ring, abs_div,abs_of_pos herald]
  apply (div_le_div_iff_of_pos_right herald).mpr
  simp only [abs_le] at *
  constructor <;> linarith

theorem threshold (p q τ : ℝ) (herald : 0 < q) (localBound : p ≤ 3/4)
    (limit : |p - 17/20| ≤ (191/20*τ)/q) : 2*q ≤ 191*τ := by
  have g : (1:ℝ)/10 ≤ (191/20*τ)/q := by rw [abs_le] at limit; linarith
  rw [le_div_iff₀ herald] at g
  linarith

end Inside525.Bell

#print axioms Inside525.Bell.pivot
#print axioms Inside525.Bell.scale
#print axioms Inside525.Bell.score
#print axioms Inside525.Bell.separated
#print axioms Inside525.Bell.classical
#print axioms Inside525.Bell.allWeights
#print axioms Inside525.Bell.finiteBell
#print axioms Inside525.Bell.threeShifts
#print axioms Inside525.Bell.twoShifts
#print axioms Inside525.Bell.operational
#print axioms Inside525.Bell.threshold
