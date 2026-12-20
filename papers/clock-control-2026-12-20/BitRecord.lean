import Mathlib

/-!
A binary drive on one path with gain minus one over 96. The most recent bit
is first. The deterministic separation refers to exact terminal values.
The two-state relay realizes the same law in its marginal probability only.
-/

namespace BitRecord

def bit (x : Bool) : ℚ := if x then 1 else 0

def score : List Bool → ℚ
  | [] => 0
  | x :: xs => bit x - score xs / 96

theorem score_bound (xs : List Bool) : -2 ≤ score xs ∧ score xs ≤ 2 := by
  induction xs with
  | nil => norm_num [score]
  | cons x xs ih =>
    cases x <;> norm_num [score, bit] <;> constructor <;> linarith

theorem score_distance {xs ys : List Bool} (len : xs.length = ys.length)
    (ne : xs ≠ ys) : (1/96 : ℚ)^(xs.length - 1) ≤ |score xs - score ys| := by
  induction xs generalizing ys with
  | nil => cases ys <;> simp_all
  | cons x xs ih =>
    cases ys with
    | nil => simp at len
    | cons y ys =>
      simp only [List.length_cons, Nat.succ.injEq] at len
      simp only [List.length_cons, Nat.add_sub_cancel, score]
      by_cases he : x = y
      · subst y
        have hn : xs ≠ ys := by exact fun c => ne (congrArg (List.cons x) c)
        have hd := ih len hn
        have hlen : 1 ≤ xs.length := by
          cases xs <;> cases ys <;> simp_all
        rw [show bit x - score xs / 96 - (bit x - score ys / 96) =
                -(score xs - score ys) / 96 by ring, abs_div, abs_neg, abs_of_pos (by norm_num : (0:ℚ)<96)]
        calc
          _ = (1/96 : ℚ)^(xs.length - 1) / 96 := by
            conv_lhs => rw [← Nat.sub_add_cancel hlen, pow_succ]
            ring
          _ ≤ _ := div_le_div_of_nonneg_right hd (by norm_num)
      · by_cases t : xs.length = 0
        · have t' : ys.length = 0 := len.symm.trans t
          have hx := List.length_eq_zero_iff.mp t
          have hy := List.length_eq_zero_iff.mp t'
          subst xs
          subst ys
          cases x <;> cases y <;> norm_num [bit,score] at *
        have le : (1/96 : ℚ)^xs.length ≤ 1/96 := by
          have hx : 1 ≤ xs.length := by omega
          simpa using (pow_le_pow_of_le_one (by norm_num : (0:ℚ) ≤ 1/96)
            (by norm_num : (1:ℚ)/96 ≤ 1) hx)
        have hx := score_bound xs
        have hy := score_bound ys
        apply le.trans
        cases x <;> cases y <;> norm_num [bit,le_abs] at *
        · right; linarith
        · left; linarith

theorem oldest_bit (xs : List Bool) :
    |score (xs ++ [true]) - score (xs ++ [false])| = (1/96 : ℚ)^xs.length := by
  induction xs with
  | nil => norm_num [bit,score]
  | cons x xs ih =>
    simp only [List.cons_append, score, List.length_cons]
    rw [show bit x - score (xs ++ [true]) / 96 - (bit x - score (xs ++ [false]) / 96)
          = -(score (xs ++ [true]) - score (xs ++ [false])) / 96 by ring,
        abs_div, abs_neg, abs_of_pos (by norm_num : (0:ℚ)<96), ih, pow_succ]
    ring

/-- With probability 95/96 output the drive bit, otherwise complement the
previous bit. The initial probability of one is 1/97. -/
def probability : List Bool → ℚ
  | [] => 1/97
  | x :: xs => (95/96)*bit x + (1 - probability xs)/96

theorem probability_valid (xs : List Bool) :
    0 ≤ probability xs ∧ probability xs ≤ 1 := by
  induction xs with
  | nil => norm_num [probability]
  | cons x xs ih =>
    cases x <;> norm_num [bit,probability] <;> constructor <;> linarith

theorem recovered_mean (xs : List Bool) :
    (probability xs - 1/97) / (95/96) = score xs := by
  induction xs with
  | nil => norm_num [score, probability]
  | cons x xs ih =>
    rw [probability, score, ← ih]
    ring

end BitRecord
