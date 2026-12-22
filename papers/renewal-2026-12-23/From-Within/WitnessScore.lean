import Mathlib
noncomputable section
open Real
namespace WitnessScore

def penalty (p q : ℝ) := q-p - p*(log q - log p)

theorem strict {p q : ℝ} (hp : 0 < p) (hq : 0 < q) :
    0 ≤ penalty p q ∧ (penalty p q = 0 ↔ p = q) := by
  by_cases eq : p = q
  · simp [penalty,eq]
  have h := log_lt_sub_one_of_pos (div_pos hq hp) (by
    intro bad
    exact eq ((div_eq_one_iff_eq hp.ne').mp bad).symm)
  rw [log_div hq.ne' hp.ne'] at h
  have a := mul_lt_mul_of_pos_left h hp
  rw [mul_sub p (q / p),mul_div_cancel₀ _ hp.ne'] at a
  have t : 0 < penalty p q := by unfold penalty; linarith
  exact ⟨t.le,iff_of_false t.ne' eq⟩

/-- T is encoded by edges with nonnegative weight. Balance compares
the average input and output point probability under the UNIFORM input.
The observed score uses the product input instead. -/
theorem conservation {ι : Type*} [Fintype ι] (w p q : ι → ℝ)
    (positive : ∀ i, 0 ≤ w i) (hp : ∀ i, 0 < p i) (hq : ∀ i, 0 < q i)
    (balance : ∑ i, w i*(q i-p i) = 0) :
    0 ≤ ∑ i, w i*p i*(log (p i)-log (q i)) ∧
    ((∑ i, w i*p i*(log (p i)-log (q i))) = 0 ↔ ∀ i, w i ≠ 0 → p i = q i) := by
  have id : ∑ i, w i*p i*(log (p i)-log (q i)) = ∑ i, w i*penalty (p i) (q i) := by
    rw [← zero_add (∑ i, w i*p i*(log (p i)-log (q i))),← balance,← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    unfold penalty
    ring
  have nn (i : ι) : 0 ≤ w i*penalty (p i) (q i) :=
    mul_nonneg (positive i) (strict (hp i) (hq i)).1
  rw [id]
  refine ⟨Finset.sum_nonneg (fun i _ => nn i),?_⟩
  rw [Finset.sum_eq_zero_iff_of_nonneg (fun i _ => nn i)]
  constructor
  · intro h i hi
    exact (strict (hp i) (hq i)).2.mp
      ((mul_eq_zero.mp (h i (Finset.mem_univ i))).resolve_left hi)
  · intro h i _
    by_cases z : w i = 0
    · rw [z,zero_mul]
    · rw [(strict (hp i) (hq i)).2.mpr (h i z),mul_zero]

def sums (a b c : ℝ) : Fin 6 → ℝ := ![a+a,a+b,a+c,b+b,b+c,c+c]

/-- Any distinct unordered pair with the same additive score must
be 02 versus 11, and the three scores must be equally spaced. -/
theorem resonance {a b c : ℝ} (h : a < b) (k : b < c)
    (i j : Fin 6) (ne : i ≠ j) (eq : sums a b c i = sums a b c j) :
    a+c = 2*b ∧ ((i = 2 ∧ j = 3) ∨ (i = 3 ∧ j = 2)) := by
  fin_cases i <;> fin_cases j <;> norm_num [sums] at eq ⊢ <;> norm_num at ne <;> linarith

theorem geometric {p q r : ℝ} (hp : 0 < p) (hq : 0 < q) (hr : 0 < r)
    (eq : -log p + -log r = 2*(-log q)) : q*q = p*r := by
  apply log_injOn_pos (mul_pos hq hq) (mul_pos hp hr)
  change log (q*q) = log (p*r)
  rw [log_mul hq.ne' hq.ne',log_mul hp.ne' hr.ne']
  linarith

end WitnessScore

#print axioms WitnessScore.strict
#print axioms WitnessScore.conservation
#print axioms WitnessScore.resonance
#print axioms WitnessScore.geometric
