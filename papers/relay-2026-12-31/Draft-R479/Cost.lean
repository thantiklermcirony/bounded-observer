import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Cost of detecting different clock relations.
Each replica selects two signed phase labels. A term survives if the
bank totals in every phase coordinate belong to the integer kernel.
A rate array may use a different counter type on each side. -/
namespace Cost479

variable {J H L A : Type*} [Fintype J] {n : J → ℕ}

def Relation (r : J → H → ℤ) (d : J → ℤ) : Prop :=
  ∀ h, ∑ j, r j h * d j = 0

def cost (d : J → ℤ) : ℤ := ∑ j, |d j|

def count (n : J → ℕ) : ℤ := ∑ j, (n j : ℤ)

def signed (x : A → ℤ) (s : A × Bool) : ℤ :=
  if s.2 then x s.1 else -x s.1

abbrev Labels (n : J → ℕ) (A : Type*) := ∀ j, Fin (n j) → A × Bool

def total (p q : Labels n A) (x : A → ℤ) (j : J) : ℤ :=
  ∑ i, (signed x (p j i) - signed x (q j i))

def projected (p q : Labels n A) (x : A → ℤ) (j : J) : ℤ :=
  ∑ i, (signed x (p j i) - signed x (q j i))/2

theorem unit (x : A → ℤ) (hx : ∀ a, x a = 1 ∨ x a = -1) (s : A × Bool) :
    signed x s = 1 ∨ signed x s = -1 := by
  have h := hx s.1
  unfold signed
  split <;> omega

omit [Fintype J] in
theorem twice_projection (p q : Labels n A) (x : A → ℤ)
    (hx : ∀ a, x a = 1 ∨ x a = -1) (j : J) :
    total p q x j = 2 * projected p q x j := by
  unfold total projected
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  have u := unit x hx (p j i)
  have v := unit x hx (q j i)
  omega

omit [Fintype J] in
theorem bank_bound (p q : Labels n A) (x : A → ℤ)
    (hx : ∀ a, x a = 1 ∨ x a = -1) (j : J) :
    |projected p q x j| ≤ (n j : ℤ) := by
  have cap : ∑ _i : Fin (n j), (1 : ℤ) = (n j : ℤ) := by simp
  rw [← cap, abs_le, ← Finset.sum_neg_distrib]
  constructor
  · apply Finset.sum_le_sum
    intro i _
    have u := unit x hx (p j i)
    have v := unit x hx (q j i)
    omega
  · apply Finset.sum_le_sum
    intro i _
    have u := unit x hx (p j i)
    have v := unit x hx (q j i)
    omega

theorem projected_cost (p q : Labels n A) (x : A → ℤ)
    (hx : ∀ a, x a = 1 ∨ x a = -1) :
    cost (projected p q x) ≤ count n :=
  Finset.sum_le_sum fun j _ => bank_bound p q x hx j

theorem relation_twice (r : J → H → ℤ) (d e : J → ℤ)
    (twice : ∀ j, d j = 2 * e j) : Relation r d ↔ Relation r e := by
  unfold Relation
  apply forall_congr'
  intro h
  have eq : ∀ j, r j h * d j = 2 * (r j h * e j) := by
    intro j
    rw [twice]
    ring
  simp_rw [eq]
  rw [← Finset.mul_sum]
  omega

variable [DecidableEq A]

def point (a b : A) : ℤ := if b = a then 1 else 0

def Survives (r : J → H → ℤ) (p q : Labels n A) : Prop :=
  ∀ a, Relation r (total p q (point a))

theorem signed_expand [Fintype A] (x : A → ℤ) (s : A × Bool) :
    signed x s = ∑ a, x a * signed (point a) s := by
  rcases s with ⟨a,b⟩
  cases b <;> simp [point, signed, mul_ite]

omit [Fintype J] in
theorem total_expand [Fintype A] (p q : Labels n A) (x : A → ℤ) (j : J) :
    total p q x j = ∑ a, x a * total p q (point a) j := by
  unfold total
  symm
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  simp_rw [mul_sub, Finset.sum_sub_distrib]
  rw [← signed_expand, ← signed_expand]

theorem test_vectors [Fintype A] (r : J → H → ℤ) (p q : Labels n A)
    (ok : Survives r p q) (x : A → ℤ) : Relation r (total p q x) := by
  intro h
  simp_rw [total_expand p q x, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_eq_zero
  intro a _
  simp_rw [mul_left_comm (r _ h) (x a)]
  rw [← Finset.mul_sum, ok a h, mul_zero]

theorem signed_coordinate (a : A) (s : A × Bool) :
    signed (fun _ => 1) s - signed (fun b => if b=a then -1 else 1) s =
      2 * signed (point a) s := by
  simp only [signed, point]
  split_ifs <;> omega

omit [Fintype J] in
theorem isolate_coordinate (p q : Labels n A) (a : A) (j : J) :
    total p q (fun _ => 1) j - total p q (fun b => if b=a then -1 else 1) j =
      2 * total p q (point a) j := by
  unfold total
  rw [← Finset.sum_sub_distrib, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  have u := signed_coordinate a (p j i)
  have v := signed_coordinate a (q j i)
  omega

theorem survival_test [Fintype A] (r : J → H → ℤ) (p q : Labels n A) :
    Survives r p q ↔ ∀ x : A → ℤ, (∀ a, x a=1 ∨ x a= -1) →
      Relation r (projected p q x) := by
  constructor
  · intro ok x hx
    exact (relation_twice r _ _ (twice_projection p q x hx)).mp
      (test_vectors r p q ok x)
  · intro ok a
    have all : ∀ x : A → ℤ, (∀ b, x b=1 ∨ x b= -1) →
        Relation r (total p q x) := by
      intro x hx
      exact (relation_twice r _ _ (twice_projection p q x hx)).mpr (ok x hx)
    apply (relation_twice r _ _ (isolate_coordinate p q a)).mp
    intro h
    simp_rw [mul_sub]
    rw [Finset.sum_sub_distrib, all (fun _ => 1) (by simp) h,
      all (fun b => if b=a then -1 else 1) (by intro b; split <;> omega) h, sub_self]

theorem same_survival [Fintype A] (r : J → H → ℤ) (s : J → L → ℤ)
    (p q : Labels n A)
    (agree : ∀ d, cost d ≤ count n → (Relation r d ↔ Relation s d)) :
    Survives r p q ↔ Survives s p q := by
  rw [survival_test, survival_test]
  exact forall_congr' fun x => forall_congr' fun hx =>
    agree _ (projected_cost p q x hx)

theorem witness [Fintype A] (r : J → H → ℤ) (s : J → L → ℤ)
    (p q : Labels n A) (diff : ¬(Survives r p q ↔ Survives s p q)) :
    ∃ d, cost d ≤ count n ∧ ¬(Relation r d ↔ Relation s d) := by
  by_contra bad
  apply diff
  apply same_survival
  intro d hd
  by_contra mismatch
  exact bad ⟨d,hd,mismatch⟩

theorem lower_bound [Fintype A] (r : J → H → ℤ) (s : J → L → ℤ)
    (p q : Labels n A) (D : ℤ)
    (minimum : ∀ d, ¬(Relation r d ↔ Relation s d) → D ≤ cost d)
    (diff : ¬(Survives r p q ↔ Survives s p q)) :
    D ≤ count n := by
  obtain ⟨d, budget, delta⟩ := witness r s p q diff
  exact (minimum d delta).trans budget

/- The weight of any retained term can live in an arbitrary additive
   commutative monoid. The two arrays must use the same list of weights. -/
open scoped Classical in
theorem retained_sum [Fintype A] {I M : Type*} [Fintype I] [AddCommMonoid M]
    (r : J → H → ℤ) (s : J → L → ℤ)
    (p q : I → Labels n A) (w : I → M)
    (agree : ∀ d, cost d ≤ count n → (Relation r d ↔ Relation s d)) :
    (∑ i, if Survives r (p i) (q i) then w i else 0) =
      ∑ i, if Survives s (p i) (q i) then w i else 0 := by
  apply Finset.sum_congr rfl
  intro i _
  simp only [same_survival r s (p i) (q i) agree]

/- Conversely, two phase coordinates realize any given relation at its
   exact cost as a survival test. This is an assertion about the frequency
   expansion. Observable noncancellation requires separate coefficient bounds. -/

def copies (d : J → ℤ) (j : J) : ℕ := (d j).natAbs

def mark (d : J → ℤ) (a : Bool) : Labels (copies d) Bool :=
  fun j _ => (a, decide (0 ≤ d j))

theorem exact_count (d : J → ℤ) : count (copies d) = cost d := by
  apply Finset.sum_congr rfl
  intro j _
  simp [copies]

omit [Fintype J] in
theorem mark_column (d : J → ℤ) (a : Bool) (j : J) :
    total (mark d false) (mark d true) (point a) j =
      if a then -(d j) else d j := by
  have cap : (copies d j : ℤ) = (if 0 ≤ d j then d j else -d j) := by
    by_cases h : 0 ≤ d j
    · simp [copies, h, abs_of_nonneg h]
    · simp [copies, h, abs_of_neg (lt_of_not_ge h)]
  cases a <;> by_cases h : 0 ≤ d j <;>
    simp [total, mark, signed, point, h, cap]

theorem mark_test (r : J → H → ℤ) (d : J → ℤ) :
    Survives r (mark d false) (mark d true) ↔ Relation r d := by
  constructor
  · intro ok h
    have e := ok false h
    simp only [mark_column, Bool.false_eq_true, ite_false] at e
    exact e
  · intro ok a h
    cases a
    · simpa only [mark_column, Bool.false_eq_true, ite_false] using ok h
    · simp only [mark_column, ite_true, mul_neg, Finset.sum_neg_distrib,
        ok h, neg_zero]

theorem budget_iff (r : J → H → ℤ) (s : J → L → ℤ) (N : ℤ) :
    (∀ d, cost d ≤ N → (Relation r d ↔ Relation s d)) ↔
    ∀ m : J → ℕ, count m ≤ N → ∀ p q : Labels m Bool,
      (Survives r p q ↔ Survives s p q) := by
  constructor
  · intro agree m hm p q
    exact same_survival r s p q fun d hd => agree d (hd.trans hm)
  · intro tests d hd
    have eq := tests (copies d) (by rw [exact_count]; exact hd)
      (mark d false) (mark d true)
    rwa [mark_test, mark_test] at eq

theorem least_cost (r : J → H → ℤ) (s : J → L → ℤ) (d : J → ℤ)
    (delta : ¬(Relation r d ↔ Relation s d))
    (least : ∀ e, ¬(Relation r e ↔ Relation s e) → cost d ≤ cost e) :
    IsLeast {N : ℤ | ∃ m : J → ℕ, count m = N ∧ ∃ p q : Labels m Bool,
      ¬(Survives r p q ↔ Survives s p q)} (cost d) := by
  constructor
  · refine ⟨copies d, exact_count d, mark d false, mark d true, ?_⟩
    rwa [mark_test, mark_test]
  · rintro N ⟨m, rfl, p, q, diff⟩
    exact lower_bound r s p q (cost d) least diff

/- The minimum-cost comparison may share shorter relations. Maximizing
   the squared integer coefficients among shortest differences excludes
   every nonzero common relation in the chosen coordinate box. -/

def score (d : J → ℤ) : ℤ := ∑ j, d j ^ 2

theorem costs_in_box (d c : J → ℤ) (box : ∀ j, |c j| ≤ |d j|) :
    cost (d+c) + cost (d-c) = 2 * cost d := by
  unfold cost
  rw [← Finset.sum_add_distrib, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  simp only [Pi.add_apply, Pi.sub_apply]
  have b := abs_le.mp (box j)
  by_cases h : 0 ≤ d j
  · rw [abs_of_nonneg h] at b
    rw [abs_of_nonneg h, abs_of_nonneg (show 0 ≤ d j + c j by omega),
      abs_of_nonneg (show 0 ≤ d j - c j by omega)]
    omega
  · have neg := lt_of_not_ge h
    rw [abs_of_neg neg] at b
    rw [abs_of_neg neg, abs_of_nonpos (show d j + c j ≤ 0 by omega),
      abs_of_nonpos (show d j - c j ≤ 0 by omega)]
    omega

theorem scores (d c : J → ℤ) :
    score (d+c) + score (d-c) = 2 * score d + 2 * score c := by
  unfold score
  rw [← Finset.sum_add_distrib, Finset.mul_sum, Finset.mul_sum,
    ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro j _
  simp only [Pi.add_apply, Pi.sub_apply]
  ring

theorem translate (r : J → H → ℤ) (d c : J → ℤ) (hc : Relation r c) :
    (Relation r (d+c) ↔ Relation r d) ∧ (Relation r (d-c) ↔ Relation r d) := by
  constructor
  · unfold Relation
    apply forall_congr'
    intro h
    simp_rw [Pi.add_apply, mul_add]
    rw [Finset.sum_add_distrib, hc h, add_zero]
  · unfold Relation
    apply forall_congr'
    intro h
    simp_rw [Pi.sub_apply, mul_sub]
    rw [Finset.sum_sub_distrib, hc h, sub_zero]

theorem no_common_in_box (r : J → H → ℤ) (s : J → L → ℤ) (d c : J → ℤ)
    (diff : ¬(Relation r d ↔ Relation s d))
    (best : ∀ e, ¬(Relation r e ↔ Relation s e) →
      cost d ≤ cost e ∧ (cost e = cost d → score e ≤ score d))
    (box : ∀ j, |c j| ≤ |d j|) (hr : Relation r c) (hs : Relation s c) :
    ∀ j, c j = 0 := by
  have pr := translate r d c hr
  have ps := translate s d c hs
  obtain ⟨u, U⟩ := best (d+c) (by rwa [pr.1, ps.1])
  obtain ⟨v, V⟩ := best (d-c) (by rwa [pr.2, ps.2])
  have equal := costs_in_box d c box
  have sum := scores d c
  have up := U (by omega)
  have down := V (by omega)
  have small : score c ≤ 0 := by omega
  intro j
  have one : c j ^ 2 ≤ score c := Finset.single_le_sum
    (f := fun i => c i ^ 2) (fun i _ => sq_nonneg _) (Finset.mem_univ j)
  by_contra bad
  have big := sq_pos_of_ne_zero bad
  omega

theorem orientation_gap (m : ℕ) :
    465^2 * (846:ℕ)^(1+m) + 6 * 109^2 * 172^(1+m) <
      500^2 * 866^(1+m) := by
  induction m with
  | zero => decide
  | succ m ih =>
    rw [← Nat.add_assoc, pow_succ, pow_succ, pow_succ]
    omega

end Cost479

#print axioms Cost479.unit
#print axioms Cost479.twice_projection
#print axioms Cost479.bank_bound
#print axioms Cost479.projected_cost
#print axioms Cost479.relation_twice
#print axioms Cost479.signed_expand
#print axioms Cost479.total_expand
#print axioms Cost479.test_vectors
#print axioms Cost479.signed_coordinate
#print axioms Cost479.isolate_coordinate
#print axioms Cost479.survival_test
#print axioms Cost479.same_survival
#print axioms Cost479.witness
#print axioms Cost479.lower_bound
#print axioms Cost479.retained_sum
#print axioms Cost479.exact_count
#print axioms Cost479.mark_column
#print axioms Cost479.mark_test
#print axioms Cost479.budget_iff
#print axioms Cost479.least_cost
#print axioms Cost479.costs_in_box
#print axioms Cost479.scores
#print axioms Cost479.translate
#print axioms Cost479.no_common_in_box
#print axioms Cost479.orientation_gap
