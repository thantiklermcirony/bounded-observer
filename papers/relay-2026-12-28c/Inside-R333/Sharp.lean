import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Nat.Choose.Central
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-!
R333. Sharp scalar comparison and finite nonnegative mixtures.
The index k refers to degree 2k. For modes other than the quartic, the
Legendre value bound and the formula at zero are explicit hypotheses.
The moment recurrence is an implication from two moment identities.
-/

namespace Sharp333
noncomputable section

def P4 (x : ℝ) : ℝ := (35*x^4 - 30*x^2 + 3)/8

theorem quarticGap (x : ℝ) :
    16/7*(1-P4 0) - (1-P4 x) = (5/56)*(7*x^2-3)^2 := by
  unfold P4
  ring

theorem quartic (x : ℝ) :
    1-P4 x ≤ 16/7*(1-P4 0) := by
  rw [← sub_nonneg, quarticGap]
  positivity

theorem quarticEquality (x : ℝ) :
    1-P4 x = 16/7*(1-P4 0) ↔ 7*x^2 = 3 := by
  rw [eq_comm, ← sub_eq_zero, quarticGap, mul_eq_zero, sq_eq_zero_iff, sub_eq_zero]
  norm_num

theorem attained :
    ∃ x : ℝ, -1 ≤ x ∧ x ≤ 1 ∧ 0 < 1-P4 0 ∧ 1-P4 x = 16/7*(1-P4 0) := by
  refine ⟨Real.sqrt (3/7), ?_, ?_, ?_, ?_⟩
  · linarith [Real.sqrt_nonneg (3/7)]
  · exact (Real.sqrt_le_iff.mpr ⟨by norm_num, by norm_num⟩)
  · norm_num [P4]
  · rw [quarticEquality, Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 3/7)]
    norm_num

theorem optimal (C : ℝ)
    (bound : ∀ x : ℝ, -1 ≤ x → x ≤ 1 → 1-P4 x ≤ C*(1-P4 0)) :
    16/7 ≤ C := by
  obtain ⟨x, lo, hi, hp, he⟩ := attained
  exact (mul_le_mul_iff_left₀ hp).mp (he ▸ bound x lo hi)

theorem otherGap (y z : ℝ) (hy : -(1/2) ≤ y) (hz : z ≤ 35/128) :
    9/56 ≤ 16/7*(1-z) - (1-y) := by
  linarith

theorem otherStrict (y z : ℝ) (hy : -(1/2) ≤ y) (hz : z ≤ 35/128) :
    1-y < 16/7*(1-z) := by
  linarith [otherGap y z hy hz]

def c (k : ℕ) : ℝ := (k.centralBinom : ℝ) / 4^k

theorem cPositive (k : ℕ) : 0 < c k := by
  unfold c
  have hc := Nat.centralBinom_pos k
  positivity

theorem cRecurrence (k : ℕ) :
    c (k+1) = ((2*(k:ℝ)+1)/(2*(k+1))) * c k := by
  have h : ((k:ℝ)+1) * ↑((k+1).centralBinom) = 2*(2*(k:ℝ)+1)*↑k.centralBinom := by
    exact_mod_cast Nat.succ_mul_centralBinom_succ k
  unfold c
  rw [pow_succ]
  field_simp
  linear_combination 2*h

theorem cDecreasing : StrictAnti c := by
  apply strictAnti_nat_of_succ_lt
  intro k
  rw [cRecurrence]
  have h : (2*(k:ℝ)+1)/(2*(k+1)) < 1 := by
    rw [div_lt_iff₀ (by positivity)]
    linarith
  exact mul_lt_of_lt_one_left (cPositive k) h

theorem cFour : c 4 = 35/128 := by
  have he : Nat.centralBinom 4 = 70 := by decide
  norm_num [c, he]

theorem cBound (k : ℕ) (hk : 0 < k) (h2 : k ≠ 2) :
    (-1:ℝ)^k*c k ≤ 35/128 := by
  by_cases h : 4 ≤ k
  · have h1 : (-1:ℝ)^k ≤ 1 := by
      calc
        _ ≤ |(-1:ℝ)^k| := le_abs_self _
        _ = 1 := by rw [abs_pow, abs_neg, abs_one, one_pow]
    calc
      _ ≤ 1*c k := mul_le_mul_of_nonneg_right h1 (cPositive k).le
      _ = c k := one_mul _
      _ ≤ c 4 := cDecreasing.antitone h
      _ = _ := cFour
  · have ho : k=1 ∨ k=3 := by omega
    have hneg : (-1:ℝ)^k = -1 := by rcases ho with rfl | rfl <;> norm_num
    rw [hneg]
    linarith [cPositive k]

theorem moment (n k i j b : ℝ)
    (first : j = 2*(k+1)*b)
    (second : j = 2*(2*k+1)*b - (n*(n+1)-2*k*(2*k+1))*i) :
    k*j = (k+1)*(n-2*k)*(n+2*k+1)*i := by
  linear_combination (2*k+1)*first - (k+1)*second

/-- The assumptions needed at a fixed x for the modes indexed by k. -/
def Mode (x : ℝ) (k : ℕ) (y z : ℝ) : Prop :=
  (k = 0 ∧ y = 1 ∧ z = 1) ∨
  (k = 2 ∧ y = P4 x ∧ z = P4 0) ∨
  (0 < k ∧ k ≠ 2 ∧ -(1/2) ≤ y ∧ z = (-1:ℝ)^k*c k)

theorem modeBound (x : ℝ) (k : ℕ) (y z : ℝ) (hm : Mode x k y z) :
    1-y ≤ 16/7*(1-z) ∧
    (1-y = 16/7*(1-z) ↔ k = 0 ∨ (k = 2 ∧ 7*x^2 = 3)) := by
  rcases hm with ⟨rfl,rfl,rfl⟩ | ⟨rfl,rfl,rfl⟩ | ⟨hk,h2,hy,rfl⟩
  · norm_num
  · exact ⟨quartic x, by simpa using quarticEquality x⟩
  · have hlt := otherStrict y _ hy (cBound k hk h2)
    exact ⟨hlt.le, by simp [hlt.ne, hk.ne', h2]⟩

/-- An arbitrary finite nonnegative mixture of comparisons. -/
theorem weighted {ι : Type*} (s : Finset ι) (w a b : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hb : ∀ i ∈ s, a i ≤ (16/7)*b i) :
    (∑ i ∈ s, w i*a i) ≤ (16/7)*∑ i ∈ s, w i*b i ∧
    ((∑ i ∈ s, w i*a i) = (16/7)*∑ i ∈ s, w i*b i ↔
      ∀ i ∈ s, 0 < w i → a i = (16/7)*b i) := by
  have h : ∀ i ∈ s, w i*a i ≤ (16/7)*(w i*b i) := by
    intro i hi
    rw [mul_left_comm (16/7:ℝ)]
    exact mul_le_mul_of_nonneg_left (hb i hi) (hw i hi)
  rw [Finset.mul_sum, Finset.sum_eq_sum_iff_of_le h]
  refine ⟨Finset.sum_le_sum h, ?_⟩
  constructor
  · intro ht i hi hp
    have he := ht i hi
    rw [mul_left_comm (16/7:ℝ)] at he
    exact mul_left_cancel₀ hp.ne' he
  · intro ht i hi
    rcases (hw i hi).eq_or_lt with hz | hp
    · simp [← hz]
    · rw [ht i hi hp, mul_left_comm (16/7:ℝ)]

/-- Equality allows weight at the constant mode and at sharp quartic points only. -/
theorem calibration (s : Finset ℕ) (w y z : ℕ → ℝ) (x : ℝ)
    (hw : ∀ k ∈ s, 0 ≤ w k)
    (hm : ∀ k ∈ s, Mode x k (y k) (z k)) :
    (∑ k ∈ s, w k*(1-y k)) ≤ (16/7)*∑ k ∈ s, w k*(1-z k) ∧
    ((∑ k ∈ s, w k*(1-y k)) = (16/7)*∑ k ∈ s, w k*(1-z k) ↔
      ∀ k ∈ s, 0 < w k → k=0 ∨ (k=2 ∧ 7*x^2=3)) := by
  have h := weighted s w (fun k => 1-y k) (fun k => 1-z k) hw
    (fun k hk => (modeBound x k _ _ (hm k hk)).1)
  refine ⟨h.1, h.2.trans ?_⟩
  exact forall_congr' fun k => forall_congr' fun hk => forall_congr' fun _ =>
    (modeBound x k _ _ (hm k hk)).2

/-- The total slack bounds the contribution away from the equality modes. -/
theorem weightedDeficit (s : Finset ℕ) (w y z : ℕ → ℝ) (x : ℝ)
    (hw : ∀ k ∈ s, 0 ≤ w k)
    (hm : ∀ k ∈ s, Mode x k (y k) (z k)) :
    (∑ k ∈ s, w k * (if k=0 then 0 else
        if k=2 then (5/56)*(7*x^2-3)^2 else 9/56)) ≤
      16/7*(∑ k ∈ s, w k*(1-z k)) - ∑ k ∈ s, w k*(1-y k) := by
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
  apply Finset.sum_le_sum
  intro k hk
  rw [mul_left_comm (16/7:ℝ), ← mul_sub]
  apply mul_le_mul_of_nonneg_left _ (hw k hk)
  rcases hm k hk with ⟨h,hy,hz⟩ | ⟨h,hy,hz⟩ | ⟨hp,hn,hy,hz⟩
  · rw [hy, hz, h]
    norm_num
  · rw [hy, hz, h, quarticGap]
    norm_num
  · rw [ite_eq_right hp.ne', ite_eq_right hn, hz]
    exact otherGap _ _ hy (cBound k hp hn)

#print axioms quarticGap
#print axioms quartic
#print axioms quarticEquality
#print axioms attained
#print axioms optimal
#print axioms otherGap
#print axioms otherStrict
#print axioms cPositive
#print axioms cRecurrence
#print axioms cDecreasing
#print axioms cFour
#print axioms cBound
#print axioms moment
#print axioms modeBound
#print axioms weighted
#print axioms calibration
#print axioms weightedDeficit

end
end Sharp333
