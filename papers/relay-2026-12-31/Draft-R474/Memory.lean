import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

/-! Local, reversible writes on a directed bond. Only indices below
the given circumference represent physical cells. -/
namespace Memory474

inductive Cell where
  | quiet
  | plus
  | minus
  deriving DecidableEq

open Cell

def flip : Cell → Cell
  | quiet => quiet
  | plus => minus
  | minus => plus

theorem twice (x : Cell) : flip (flip x) = x := by cases x <;> rfl

def orient (b : Bool) (x : Cell) := if b then flip x else x

theorem alternate (b : Bool) (x : Cell) :
    orient (!b) x = flip (orient b x) := by
  cases b <;> simp [orient, twice]

def board (s : ℕ → Cell) (b : Bool) (z j : ℕ) :=
  if j < z then flip (orient b (s j)) else orient b (s j)

def put (r : ℕ → Cell) (z j : ℕ) :=
  if j = z then flip (r j) else r j

theorem undo (r : ℕ → Cell) (z : ℕ) : put (put r z) z = r := by
  funext j
  by_cases e : j=z <;> simp [put,e,twice]

theorem advance (s : ℕ → Cell) (b : Bool) (z : ℕ) :
    put (board s b z) z = board s b (z+1) := by
  funext j
  rcases lt_trichotomy j z with a|a|a
  · simp [board,put,a,a.ne,show j < z+1 by omega]
  · simp [board,put,a]
  · simp [board,put,a.ne',show ¬ j < z by omega,show ¬ j < z+1 by omega]

theorem retreat (s : ℕ → Cell) (b : Bool) (z : ℕ) :
    put (board s b (z+1)) z = board s b z := by
  rw [← advance,undo]

theorem seam (s : ℕ → Cell) (b : Bool) (n j : ℕ) (hj : j < n+1) :
    put (board s b n) n j = board s (!b) 0 j := by
  rw [advance]
  simp [board,hj,alternate]

theorem local_read (s : ℕ → Cell) (b : Bool) (z : ℕ) :
    board s b z z = orient b (s z) := by
  simp [board]

theorem one_lap (s : ℕ → Cell) (z j : ℕ) :
    board s true z j = flip (board s false z j) := by
  by_cases a : j < z <;> simp [board,a,orient]

theorem different_sheets (s : ℕ → Cell) (z j : ℕ) (h : s j ≠ quiet) :
    board s true z j ≠ board s false z j := by
  by_cases a : j < z <;> cases b : s j <;> simp [board,a,b,orient,flip] <;> exact h b

theorem free_launch (s : ℕ → Cell) (z : ℕ) (h : ∀ j, j < z → s j = quiet) :
    board s false z = s := by
  funext j
  by_cases a : j < z
  · simp [board,orient,a,h _ a,flip]
  · simp [board,orient,a]

theorem two_records (s : ℕ → Cell) (i j z : ℕ) (x : s i = plus)
    (y : s j = plus) (ready : z ≤ i ∧ z ≤ j ∨ i < z ∧ j < z) :
    board s false z i = board s false z j := by
  rcases ready with h|h
  · simp [board,x,y,not_lt.mpr h.1,not_lt.mpr h.2]
  · simp [board,x,y,h.1,h.2]

theorem plus_sent (s : ℕ → Cell) (z j : ℕ) (x : s j = plus) (h : j < z) :
    board s false z j = minus := by simp [board,orient,x,h,flip]

theorem plus_returned (s : ℕ → Cell) (z j : ℕ) (x : s j = plus) (h : z ≤ j) :
    board s false z j = plus := by simp [board,orient,x,not_lt.mpr h]

theorem cannot_store_first_crossing (s : ℕ → Cell) (z : ℕ) :
    ∀ f : (ℕ → Cell) → Bool, f (put (put s z) z) = f s := by simp [undo]

end Memory474

#print axioms Memory474.twice
#print axioms Memory474.alternate
#print axioms Memory474.undo
#print axioms Memory474.advance
#print axioms Memory474.retreat
#print axioms Memory474.seam
#print axioms Memory474.local_read
#print axioms Memory474.one_lap
#print axioms Memory474.different_sheets
#print axioms Memory474.free_launch
#print axioms Memory474.two_records
#print axioms Memory474.plus_sent
#print axioms Memory474.plus_returned
#print axioms Memory474.cannot_store_first_crossing
