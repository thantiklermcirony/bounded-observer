import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Choice
noncomputable section

/-- A row of potential means under two options at equal burden. -/
structure Row where
  basic : ℝ
  extra : ℝ
  offer : ℝ
  quiet : ℝ
  p : basic ∈ Set.Icc (0:ℝ) 1
  q : extra ∈ Set.Icc (0:ℝ) 1
  y : offer ∈ Set.Icc (0:ℝ) 1
  z : quiet ∈ Set.Icc (0:ℝ) 1

def value (x : Row) (p : ℝ) := p*x.offer + (1-p)*x.quiet
def change (x : Row) := value x x.extra - value x x.basic
def room (x : Row) := |x.extra-x.basic|

theorem contrast (x : Row) : change x = (x.extra-x.basic)*(x.offer-x.quiet) := by
  unfold change value
  ring

theorem limit (x : Row) : |change x| ≤ room x := by
  rw [contrast,abs_mul]
  apply mul_le_of_le_one_right (abs_nonneg _)
  rw [abs_le]
  constructor <;> linarith [x.y.1,x.y.2,x.z.1,x.z.2]

theorem ceiling (xs : List Row) :
    |(xs.map change).sum| ≤ (xs.map room).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons,List.sum_cons]
    exact (abs_add_le _ _).trans (add_le_add (limit x) ih)

theorem constantEffect (xs : List Row) (t : ℝ)
    (fixed : ∀ x ∈ xs, x.offer-x.quiet=t) :
    (xs.map change).sum = ((xs.map Row.extra).sum-(xs.map Row.basic).sum)*t := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons,List.sum_cons,contrast]
    rw [fixed x (by simp),ih (by intro y h; exact fixed y (by simp [h]))]
    ring

theorem retire (xs : List Row) (d : ℝ) (threshold : (xs.map room).sum < d) :
    (xs.map change).sum < d :=
  lt_of_le_of_lt (le_trans (le_abs_self _) (ceiling xs)) threshold

/-- Weighted average success cannot exceed one or the sum of both
    nonnegative potential success means. -/
theorem envelope (xs : List Row) :
    (xs.map (fun x => value x x.extra)).sum ≤ (xs.length:ℝ) ∧
    (xs.map (fun x => value x x.extra)).sum ≤
       (xs.map Row.offer).sum + (xs.map Row.quiet).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have a : value x x.extra ≤ 1 := by
      unfold value
      nlinarith [mul_nonneg x.q.1 (sub_nonneg.mpr x.y.2),
        mul_nonneg (sub_nonneg.mpr x.q.2) (sub_nonneg.mpr x.z.2)]
    have b : value x x.extra ≤ x.offer+x.quiet := by
      unfold value
      nlinarith [mul_nonneg x.q.1 x.z.1, mul_nonneg (sub_nonneg.mpr x.q.2) x.y.1]
    simp only [List.map_cons,List.sum_cons,List.length_cons,Nat.cast_succ]
    constructor <;> linarith [ih.1,ih.2]

theorem oracle (xs : List Row) (a b : ℝ)
    (y : (xs.map Row.offer).sum=a) (z : (xs.map Row.quiet).sum=b) :
    (xs.map (fun x => value x x.extra)).sum - max a b ≤
      min (min a b) (xs.length-max a b) := by
  have h := envelope xs
  rw [y,z] at h
  rcases le_total a b with e|e
  · rw [min_eq_left e,max_eq_right e]
    exact le_min (by linarith) (by linarith)
  · rw [min_eq_right e,max_eq_left e]
    exact le_min (by linarith) (by linarith)

end
end Choice

#print axioms Choice.contrast
#print axioms Choice.limit
#print axioms Choice.ceiling
#print axioms Choice.constantEffect
#print axioms Choice.retire
#print axioms Choice.envelope
#print axioms Choice.oracle
