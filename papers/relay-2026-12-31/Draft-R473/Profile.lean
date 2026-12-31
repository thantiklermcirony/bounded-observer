import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

/-! Equal unsigned costs, different integer turns. The word has 2m
letters. true means advancing and false means reversing one increment. -/
namespace Profile473

def displacement (l : List Bool) : ℤ := (l.length : ℤ) - 2 * l.count false

theorem bounded (l : List Bool) :
    -(l.length : ℤ) ≤ displacement l ∧ displacement l ≤ l.length := by
  have := List.count_le_length (a := false) (l := l)
  unfold displacement
  omega

theorem flat_count (m : ℕ) (l : List Bool) (h : l.length = 2*m) :
    displacement l = 0 ↔ l.count false = m := by
  unfold displacement
  omega

theorem whole_turns (m : ℕ) (l : List Bool) (h : l.length = 2*m)
    (p : 0 < m) (k : ℤ) (close : displacement l = k*(2*m)) :
    k = -1 ∨ k = 0 ∨ k = 1 := by
  have b := bounded l
  have z : 0 < (m:ℤ) := by omega
  by_cases a : k < -1
  · have s := mul_lt_mul_of_pos_right a (show 0 < (2*(m:ℤ)) by omega)
    omega
  · by_cases u : 1 < k
    · have s := mul_lt_mul_of_pos_right u (show 0 < (2*(m:ℤ)) by omega)
      omega
    · omega

theorem prefix_count (m : ℕ) (pos : 1 ≤ m) (l : List Bool) (h : l.length = 2*m)
    (close : displacement l = 0) :
    1 ≤ (l.take (m+1)).count false ∧ (l.take (m+1)).count false ≤ m := by
  have e := (flat_count m l h).mp close
  have a := congrArg (List.count false) (List.take_append_drop (m+1) l)
  simp only [List.count_append] at a
  have b := List.count_le_length (a := false) (l := l.drop (m+1))
  rw [List.length_drop] at b
  omega

theorem mismatch (m c : ℕ) (h : 1 ≤ c) (p : c < m) :
    ¬ (2*(m:ℤ)) ∣ (2*(c:ℤ)) := by
  intro a
  obtain ⟨k, e⟩ := a
  by_cases t : k ≤ 0
  · have := mul_nonpos_of_nonneg_of_nonpos (show (0:ℤ) ≤ 2*m by omega) t
    omega
  · have := mul_le_mul_of_nonneg_left (show 1 ≤ k by omega)
      (show (0:ℤ) ≤ 2*m by omega)
    omega

def rise (m : ℕ) := List.replicate m true
def fall (m : ℕ) := List.replicate m false

theorem paired_values (m : ℕ) :
    displacement (rise m ++ rise m) = 2*(m:ℤ) ∧
    displacement (rise m ++ fall m) = 0 := by
  have r : (rise m).count false = 0 := by simp [rise,List.count_replicate]
  have v : (fall m).count false = m := by simp [fall]
  simp only [displacement,List.count_append,r,v,List.length_append]
  simp only [rise,fall,List.length_replicate]
  omega

theorem paired_prefix (m : ℕ) :
    (rise m ++ rise m).take m = (rise m ++ fall m).take m := by
  have h : (rise m).length = m := by simp [rise]
  have a : (rise m ++ rise m).take (rise m).length = rise m := List.take_left
  have b : (rise m ++ fall m).take (rise m).length = rise m := List.take_left
  rw [h] at a b
  exact a.trans b.symm

theorem first_negative (l : List Bool) (h : 1 ≤ l.count false) :
    ∃ j : ℕ, 1 ≤ j ∧ j ≤ l.length ∧ (l.take j).count false = 1 := by
  induction l with
  | nil => simp at h
  | cons x xs ih =>
    cases x with
    | false => exact ⟨1, le_rfl, by simp, by simp⟩
    | true =>
      have k : 1 ≤ xs.count false := by simpa using h
      obtain ⟨j,lo,hi,p⟩ := ih k
      exact ⟨j+1,by omega,by simp [hi],by simp [p]⟩

theorem distinguish (m : ℕ) (l : List Bool) (big : 2 ≤ m)
    (h : l.length = 2*m) (z : displacement l = 0) :
    ∃ j : ℕ, 1 ≤ j ∧ j ≤ m+1 ∧
      ¬ (2*(m:ℤ)) ∣ (2*((l.take j).count false : ℤ)) := by
  obtain ⟨j,lo,hi,p⟩ := first_negative _ (prefix_count m (by omega) l h z).1
  rw [List.length_take] at hi
  rw [List.take_take,min_eq_left (show j ≤ m+1 by omega)] at p
  exact ⟨j,lo,by omega,mismatch m _ (by omega) (by omega)⟩

/-- The first two length-m windows overlap in m-1 increments. -/
theorem two_windows (m a b c : ℕ) (big : 2 ≤ m)
    (left : a ≤ 1) (middle : b ≤ m-1) (right : c ≤ 1)
    (lo : 1 ≤ a+b+c) (hi : a+b+c ≤ m) :
    (1 ≤ a+b ∧ a+b < m) ∨ (1 ≤ b+c ∧ b+c < m) := by
  omega

theorem minimax_rule (a b : ℝ) (e : a ≤ 1) (g : a ≤ b) :
    1/(2-a) ≤ 1-(1-b)/(2-a) := by
  have h : 0 < 2-a := by linarith
  field_simp
  linarith

theorem bias (a : ℝ) (h : 0 < a) (e : a ≤ 1) :
    1/2 < 1/(2-a) := by
  have d : 0 < 2-a := by linarith
  field_simp
  linarith

theorem gap_budget (a b : ℝ) (p : a+b < 1/10) :
    0 < 1-10*(a+b) := by linarith

theorem plateau (d m t : ℕ) (h : t ≤ d+m+1) :
    (t-(d+m))*(t-(d+m))/4 = 0 := by
  have : t-(d+m)=0 ∨ t-(d+m)=1 := by omega
  rcases this with a|a <;> rw [a]

end Profile473

#print axioms Profile473.bounded
#print axioms Profile473.flat_count
#print axioms Profile473.whole_turns
#print axioms Profile473.prefix_count
#print axioms Profile473.mismatch
#print axioms Profile473.paired_values
#print axioms Profile473.paired_prefix
#print axioms Profile473.first_negative
#print axioms Profile473.distinguish
#print axioms Profile473.two_windows
#print axioms Profile473.minimax_rule
#print axioms Profile473.bias
#print axioms Profile473.gap_budget
#print axioms Profile473.plateau
