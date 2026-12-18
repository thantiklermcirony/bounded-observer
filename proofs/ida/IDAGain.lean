import Std

/-!
# IDA, the value of one extra distinction

Fix a baseline record B and two available actions. In each distinguishable
subgroup Z, let d be the conditional mean utility of action 1 minus that of
action 0, weighted by subgroup mass and expressed in common integer units.
Use one entry per subgroup, aggregating indistinguishable cases first.
Zero is the score of always choosing action 0 after subtracting its utility.

These finite identities compare decision rules for *given* score differences.
They assume the same opportunities with and without the extra record. They
do not identify counterfactual outcomes, learn a rule or certify recovery.
-/

namespace IDAGain

def positiveMass (ds : List Int) : Int := (ds.map fun d => max d 0).sum
def negativeMass (ds : List Int) : Int := (ds.map fun d => max (-d) 0).sum
def absoluteMass (ds : List Int) : Int := (ds.map fun d => (d.natAbs : Int)).sum

/-- The best fixed choice, relative to always taking action 0. -/
def aggregate (ds : List Int) : Int := max ds.sum 0

/-- Each distinguishable subgroup can choose the higher scoring action. -/
def full (ds : List Int) : Int := positiveMass ds

def gain (ds : List Int) : Int := full ds - aggregate ds

private theorem splitMass (ds : List Int) :
    ds.sum = positiveMass ds - negativeMass ds ∧
    absoluteMass ds = positiveMass ds + negativeMass ds ∧
    0 ≤ positiveMass ds ∧ 0 ≤ negativeMass ds := by
  induction ds with
  | nil => simp [positiveMass, negativeMass, absoluteMass]
  | cons d ds ih =>
    simp only [positiveMass, negativeMass, absoluteMass, List.map_cons, List.sum_cons] at *
    omega

theorem gain_eq_min (ds : List Int) :
    gain ds = min (positiveMass ds) (negativeMass ds) := by
  have := splitMass ds
  unfold gain full aggregate
  omega

theorem gain_nonneg (ds : List Int) : 0 ≤ gain ds := by
  have := splitMass ds
  rw [gain_eq_min]
  omega

/-- Twice the gain is the triangle inequality gap. Doubling avoids division. -/
theorem gain_absolute (ds : List Int) :
    2 * gain ds = absoluteMass ds - (ds.sum.natAbs : Int) := by
  have := splitMass ds
  rw [gain_eq_min]
  omega

private theorem exists_in_cons {α : Type} {z : α} {zs : List α} {p : α → Prop} :
    (∃ x ∈ z :: zs, p x) ↔ p z ∨ ∃ x ∈ zs, p x := by
  simp only [List.mem_cons, or_and_right, exists_or, exists_eq_left]

theorem gain_pos_iff (ds : List Int) :
    0 < gain ds ↔ (∃ d ∈ ds, 0 < d) ∧ (∃ d ∈ ds, d < 0) := by
  suffices (0 < positiveMass ds ↔ ∃ d ∈ ds, 0 < d) ∧
           (0 < negativeMass ds ↔ ∃ d ∈ ds, d < 0) by
    rw [gain_eq_min, ← this.1, ← this.2]
    omega
  induction ds with
  | nil => simp [positiveMass, negativeMass]
  | cons d ds ih =>
    have h := splitMass ds
    rw [exists_in_cons, exists_in_cons, ← ih.1, ← ih.2]
    simp only [positiveMass, negativeMass, List.map_cons, List.sum_cons] at *
    omega

/-- A charge for observing Z must be beaten by the mass on each side. -/
theorem gain_after_cost (ds : List Int) (cost : Int) :
    0 < gain ds - cost ↔ cost < positiveMass ds ∧ cost < negativeMass ds := by
  rw [gain_eq_min]
  omega

/-- With several baseline records, optimise the fixed choice within each record. -/
theorem grouped_gain_pos_iff (groups : List (List Int)) :
    0 < (groups.map gain).sum ↔
    ∃ ds ∈ groups, (∃ d ∈ ds, 0 < d) ∧ (∃ d ∈ ds, d < 0) := by
  have nn (xs : List (List Int)) : 0 ≤ (xs.map gain).sum := by
    induction xs with
    | nil => simp
    | cons x xs ih =>
      have := gain_nonneg x
      rw [List.map_cons, List.sum_cons]
      omega
  induction groups with
  | nil => simp
  | cons ds rest ih =>
    rw [List.map_cons, List.sum_cons, exists_in_cons]
    simp only [← ih, ← gain_pos_iff ds]
    have := gain_nonneg ds
    have := nn rest
    omega

section Policy

variable {α : Type} (rows : List α) (d : α → Int) (choose : α → Bool)

def score : Int := (rows.map fun z => if choose z then d z else 0).sum

def oracle (z : α) : Bool := decide (0 < d z)

/-- A choice that differs from the best one costs the magnitude of its advantage.
Ties have zero cost whichever action is selected. -/
def disagreement : Int :=
  (rows.map fun z => if choose z = oracle d z then 0 else ((d z).natAbs : Int)).sum

/-- The aggregate baseline really is the better of the two constant rules. -/
theorem best_fixed :
    aggregate (rows.map d) =
      max (score rows d (fun _ => true)) (score rows d (fun _ => false)) := by
  have zero : score rows d (fun _ => false) = 0 := by
    induction rows with
    | nil => simp [score]
    | cons z rows ih =>
      simp [score] at ih ⊢
      exact ih
  rw [zero]
  simp [aggregate, score]

theorem oracle_score : score rows d (oracle d) = full (rows.map d) := by
  induction rows with
  | nil => simp [score, full, positiveMass]
  | cons z rows ih =>
    simp only [score, full, positiveMass, List.map_cons, List.sum_cons] at *
    simp only [oracle, decide_eq_true_eq] at ih ⊢
    split <;> omega

theorem regret :
    full (rows.map d) - score rows d choose = disagreement rows d choose ∧
    0 ≤ disagreement rows d choose := by
  induction rows with
  | nil => simp [score, full, positiveMass, disagreement]
  | cons z rows ih =>
    simp only [score, full, positiveMass, disagreement, List.map_cons, List.sum_cons] at *
    cases h : choose z <;> by_cases hd : 0 < d z <;>
      simp [oracle, hd] at ih ⊢ <;> omega

/-- The actual rule beats the best fixed choice after costs precisely when
the information gain covers both the observation charge and its mistakes. -/
theorem policy_improves_iff (cost : Int) :
    aggregate (rows.map d) < score rows d choose - cost ↔
    cost + disagreement rows d choose < gain (rows.map d) := by
  have := regret rows d choose
  unfold gain
  omega

/-- When the fitted rule takes the sign of an estimated difference, a sign
mistake costs at most the corresponding absolute estimation error. -/
theorem disagreement_le_error (estimate : α → Int) :
    disagreement rows d (oracle estimate) ≤
    (rows.map fun z => ((d z - estimate z).natAbs : Int)).sum := by
  induction rows with
  | nil => simp [disagreement]
  | cons z rows ih =>
    simp only [disagreement, List.map_cons, List.sum_cons] at *
    by_cases hd : 0 < d z <;> by_cases he : 0 < estimate z <;>
      simp [oracle, hd, he] at ih ⊢ <;> omega

end Policy

-- Separate baseline groups cannot be pooled to manufacture a sign change.
example : gain [3, -3] = 3 := by decide
example : ([[3], [-3]].map gain).sum = 0 := by decide
example : gain [0, 4, 0] = 0 := by decide

#print axioms gain_eq_min
#print axioms gain_nonneg
#print axioms gain_absolute
#print axioms gain_pos_iff
#print axioms gain_after_cost
#print axioms grouped_gain_pos_iff
#print axioms best_fixed
#print axioms oracle_score
#print axioms regret
#print axioms policy_improves_iff
#print axioms disagreement_le_error

end IDAGain
