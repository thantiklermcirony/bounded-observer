import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R339. A weighted certificate for a finite energy list.

Indices include multiplicity. Pairs are ordered and the total count
includes the diagonal. The certificate has strictly positive weights.
The count used to test balance is unweighted.
-/

namespace Static339
noncomputable section
open Finset

variable {ι : Type*}

def gap (E : ι → ℝ) (i j : ι) := (E i - E j)^2

variable [Fintype ι]

def certificate (E : ι → ℝ) (w : ι → ι → ℝ) (a : ℝ) : ℝ :=
  ∑ i, ∑ j, w i j * gap E i j * (gap E i j - a)^2

def mean (E : ι → ℝ) : ℝ := (∑ i, E i) / (Fintype.card ι : ℝ)

def count (E : ι → ℝ) (x : ℝ) := (univ.filter (fun i => E i = x)).card

def unequal (E : ι → ℝ) : ℝ := ∑ i, ∑ j, if E i = E j then (0 : ℝ) else 1

variable {E : ι → ℝ} {w : ι → ι → ℝ} {a x y : ℝ}

theorem pair_count (E : ι → ℝ) :
    unequal E = ((univ.filter (fun z : ι × ι => E z.1 ≠ E z.2)).card : ℝ) := by
  have h : (∑ z : ι × ι, if E z.1 ≠ E z.2 then (1 : ℝ) else 0) =
      ((univ.filter (fun z : ι × ι => E z.1 ≠ E z.2)).card : ℝ) := by
    rw [← sum_filter]
    simp
  rw [← h, Fintype.sum_prod_type]
  simp [unequal, ite_not]

theorem certificate_iff (hw : ∀ i j, 0 < w i j) :
    certificate E w a = 0 ↔ ∀ i j, gap E i j = 0 ∨ gap E i j = a := by
  have hn (i j : ι) : 0 ≤ w i j * gap E i j * (gap E i j - a)^2 :=
    mul_nonneg (mul_nonneg (hw i j).le (sq_nonneg _)) (sq_nonneg _)
  rw [certificate, sum_eq_zero_iff_of_nonneg (fun i _ =>
    sum_nonneg (fun j _ => hn i j))]
  constructor
  · intro h i j
    have hj := (sum_eq_zero_iff_of_nonneg (fun j _ => hn i j)).mp
      (h i (mem_univ i)) j (mem_univ j)
    simpa [mul_eq_zero, (hw i j).ne', sub_eq_zero] using hj
  · intro h i _
    refine sum_eq_zero fun j _ => ?_
    rcases h i j with hz | hz <;> simp [hz]

omit [Fintype ι] in
theorem two_levels (h : ∀ i j, gap E i j = 0 ∨ gap E i j = a)
    {i j : ι} (hne : E i ≠ E j) :
    gap E i j = a ∧ ∀ l, E l = E i ∨ E l = E j := by
  have he (s t : ι) (hn : E s ≠ E t) : (E s - E t)^2 = a :=
    (h s t).resolve_left (pow_ne_zero _ (sub_ne_zero.mpr hn))
  have hij := he i j hne
  refine ⟨hij, fun l => ?_⟩
  by_cases hi : E l = E i
  · exact Or.inl hi
  by_cases hj : E l = E j
  · exact Or.inr hj
  have hli := he l i hi
  have hlj := he l j hj
  have hc : (E i - E j) * (E i + E j - 2 * E l) = 0 := by nlinarith
  have hd := (mul_eq_zero.mp hc).resolve_left (sub_ne_zero.mpr hne)
  have hm : E l = (E i + E j) / 2 := by linarith
  rw [hm] at hli
  have hz : (E i - E j)^2 = 0 := by nlinarith
  exact False.elim (hne (sub_eq_zero.mp (sq_eq_zero_iff.mp hz)))

theorem levels_sum (hne : x ≠ y) (h : ∀ i, E i = x ∨ E i = y) (f : ℝ → ℝ) :
    ∑ i, f (E i) = (count E x : ℝ) * f x + (count E y : ℝ) * f y := by
  have he (i : ι) : f (E i) = (if E i = x then f x else 0) +
      (if E i = y then f y else 0) := by
    rcases h i with hx | hy
    · simp [hx, hne]
    · simp [hy, Ne.symm hne]
  simp only [he, sum_add_distrib, ← sum_filter, sum_const, nsmul_eq_mul, count]

theorem totals (hne : x ≠ y) (h : ∀ i, E i = x ∨ E i = y) :
    (count E x : ℝ) + count E y = Fintype.card ι := by
  simpa using (levels_sum hne h (fun _ => 1)).symm

theorem unequal_formula (hne : x ≠ y) (h : ∀ i, E i = x ∨ E i = y) :
    unequal E = 2 * (count E x : ℝ) * count E y := by
  unfold unequal
  rw [levels_sum hne h (fun t => ∑ j, if t = E j then (0 : ℝ) else 1),
    levels_sum hne h (fun t => if x = t then (0 : ℝ) else 1),
    levels_sum hne h (fun t => if y = t then (0 : ℝ) else 1)]
  simp [hne, Ne.symm hne]
  ring

theorem balance (hne : x ≠ y) (h : ∀ i, E i = x ∨ E i = y) :
    unequal E = (Fintype.card ι : ℝ)^2 / 2 ↔ count E x = count E y := by
  rw [unequal_formula hne h, ← totals hne h]
  constructor
  · intro he
    have hz : ((count E x : ℝ) - count E y)^2 = 0 := by nlinarith
    exact_mod_cast sub_eq_zero.mp (sq_eq_zero_iff.mp hz)
  · intro he
    rw [he]
    ring

variable [Nonempty ι]

theorem distinct (hp : unequal E = (Fintype.card ι : ℝ)^2 / 2) :
    ∃ i j, E i ≠ E j := by
  have hk : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  by_contra! h
  have hz : unequal E = 0 := by
    unfold unequal
    exact sum_eq_zero fun i _ => sum_eq_zero fun j _ => by simp [h i j]
  rw [hz] at hp
  exact (ne_of_gt (by positivity : 0 < (Fintype.card ι : ℝ)^2 / 2)) hp.symm

theorem midpoint (hne : x ≠ y) (h : ∀ i, E i = x ∨ E i = y) :
    mean E = (x+y)/2 ↔ count E x = count E y := by
  have hk : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  rw [mean, div_eq_iff hk.ne', levels_sum hne h (fun t => t), ← totals hne h]
  constructor
  · intro he
    have hz : ((count E x : ℝ) - count E y) * (x-y) = 0 := by linarith
    have ht := sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_right (sub_ne_zero.mpr hne))
    exact_mod_cast ht
  · intro he
    rw [he]
    ring

/-- Half the ordered pairs already exclude a constant list. -/
theorem balanced_levels (hw : ∀ i j, 0 < w i j) (hc : certificate E w a = 0)
    (hp : unequal E = (Fintype.card ι : ℝ)^2 / 2) :
    ∃ x y, x ≠ y ∧ (x-y)^2 = a ∧ (∀ i, E i = x ∨ E i = y) ∧
      count E x = count E y ∧ mean E = (x+y)/2 := by
  obtain ⟨i, j, hn⟩ := distinct hp
  obtain ⟨hg, h⟩ := two_levels ((certificate_iff hw).mp hc) hn
  have hb := (balance hn h).mp hp
  exact ⟨E i, E j, hn, hg, h, hb, (midpoint hn h).mpr hb⟩

theorem centered (hw : ∀ i j, 0 < w i j) (hc : certificate E w a = 0)
    (hp : unequal E = (Fintype.card ι : ℝ)^2 / 2) :
    ∀ i, (E i - mean E)^2 = a/4 := by
  obtain ⟨x, y, _, hg, h, _, hm⟩ := balanced_levels hw hc hp
  intro i
  rw [hm, ← hg]
  rcases h i with hx | hy
  · rw [hx]; ring
  · rw [hy]; ring

/-- Exact converse when the squared gap is positive. -/
theorem characterization (hw : ∀ i j, 0 < w i j) (ha : 0 < a) :
    (certificate E w a = 0 ∧ unequal E = (Fintype.card ι : ℝ)^2 / 2) ↔
    ∀ i, (E i - mean E)^2 = a/4 := by
  constructor
  · exact fun h => centered hw h.1 h.2
  intro he
  obtain ⟨i⟩ := (inferInstance : Nonempty ι)
  let x := E i
  let y := 2 * mean E - E i
  have hn : x ≠ y := by
    intro hxy
    have hz : E i - mean E = 0 := by unfold x y at hxy; linarith
    have hh := he i
    rw [hz] at hh
    linarith
  have h : ∀ j, E j = x ∨ E j = y := by
    intro j
    have hz : (E j - x) * (E j - y) = 0 := by
      unfold x y
      nlinarith [he i, he j]
    simpa only [mul_eq_zero, sub_eq_zero] using hz
  have hm : mean E = (x+y)/2 := by unfold x y; ring
  have hg : (x-y)^2 = a := by unfold x y; nlinarith [he i]
  refine ⟨(certificate_iff hw).mpr ?_, (balance hn h).mpr ((midpoint hn h).mp hm)⟩
  intro s t
  unfold gap
  rcases h s with hs | hs <;> rcases h t with ht | ht <;> rw [hs, ht]
  · left; ring
  · exact Or.inr hg
  · right; rw [← hg]; ring
  · left; ring

end

#print axioms pair_count
#print axioms certificate_iff
#print axioms two_levels
#print axioms levels_sum
#print axioms totals
#print axioms unequal_formula
#print axioms balance
#print axioms distinct
#print axioms midpoint
#print axioms balanced_levels
#print axioms centered
#print axioms characterization

end Static339
