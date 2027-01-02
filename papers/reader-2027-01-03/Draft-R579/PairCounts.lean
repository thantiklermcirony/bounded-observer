import Mathlib

/-! A conservative paired sign test when only the two positive counts survive.
Table cells a,b,c,d are (++,+-,-+,--). Nat subtraction truncates at zero. -/
namespace PairCounts

def floorCell (N k l : ℕ) : ℕ := k + l - N

def Table (N k l a b c d : ℕ) : Prop :=
  a+b+c+d=N ∧ a+b=k ∧ a+c=l

def Feasible (N k l z : ℕ) : Prop :=
  floorCell N k l ≤ z ∧ z ≤ k ∧ z ≤ l

noncomputable def factor (r x y : ℝ) : ℝ := 1 + r*((x-y)/2)
noncomputable def product (r : ℝ) (k l z : ℕ) : ℝ :=
  (1+r)^(k-z) * (1-r)^(l-z)

theorem table_iff (N k l z : ℕ) :
    (∃ b c d : ℕ, Table N k l z b c d) ↔ Feasible N k l z := by
  unfold Table Feasible floorCell
  constructor
  · rintro ⟨b,c,d,_,_,_⟩
    omega
  · intro h
    exact ⟨k-z,l-z,N+z-(k+l),by omega⟩

theorem extreme_table {N k l : ℕ} (hk : k ≤ N) (hl : l ≤ N) :
    Table N k l (floorCell N k l) (k-floorCell N k l) (l-floorCell N k l) (N-(k+l)) := by
  unfold Table floorCell
  omega

theorem positive {r x y : ℝ} (hr : 0 ≤ r) (hr1 : r < 1)
    (hx : -1 ≤ x) (hy : y ≤ 1) : 0 < factor r x y := by
  unfold factor
  have hd : -1 ≤ (x-y)/2 := by linarith
  linarith [mul_le_mul_of_nonneg_left hd hr]

theorem table_product {N k l a b c d : ℕ} (h : Table N k l a b c d) (r : ℝ) :
    factor r 1 1 ^ a * factor r 1 (-1) ^ b * factor r (-1) 1 ^ c *
    factor r (-1) (-1) ^ d = product r k l a := by
  unfold Table at h
  unfold product
  rw [show k-a = b by omega, show l-a = c by omega,
    show factor r 1 1 = 1 by unfold factor; ring,
    show factor r 1 (-1) = 1+r by unfold factor; ring,
    show factor r (-1) 1 = 1-r by unfold factor; ring,
    show factor r (-1) (-1) = 1 by unfold factor; ring]
  simp

theorem ratio {N k l z : ℕ} (h : Feasible N k l z) (r : ℝ) :
    product r k l (floorCell N k l) =
    product r k l z * (1-r^2)^(z-floorCell N k l) := by
  unfold Feasible at h
  unfold product
  rw [show k-floorCell N k l = k-z+(z-floorCell N k l) by omega,
      show l-floorCell N k l = l-z+(z-floorCell N k l) by omega,
      pow_add,pow_add,show 1-r^2 = (1+r)*(1-r) by ring,mul_pow]
  ring

theorem lower {N k l z : ℕ} (h : Feasible N k l z)
    {r : ℝ} (hr : 0 ≤ r) (hr1 : r < 1) :
    product r k l (floorCell N k l) ≤ product r k l z := by
  rw [ratio h r]
  have hm : 0 ≤ 1-r := by linarith
  have hp : 0 ≤ product r k l z := by unfold product; positivity
  have hd : 0 ≤ 1-r^2 := by nlinarith
  have hu : 1-r^2 ≤ 1 := by nlinarith
  exact mul_le_of_le_one_right hp (pow_le_one₀ hd hu)

theorem attained {N k l : ℕ} (hk : k ≤ N) (hl : l ≤ N)
    {r : ℝ} (hr : 0 ≤ r) (hr1 : r < 1) :
    IsLeast {v : ℝ | ∃ z, Feasible N k l z ∧ v = product r k l z}
      (product r k l (floorCell N k l)) := by
  constructor
  · exact ⟨_,(table_iff _ _ _ _).mp ⟨_,_,_,extreme_table hk hl⟩,rfl⟩
  · rintro v ⟨z,h,rfl⟩
    exact lower h hr hr1

/-- Apply separately to the conditional outcome law at any history. -/
theorem one_step {Ω : Type*} [Fintype Ω] (p x y : Ω → ℝ)
    (hn : ∑ i, p i = 1) (h : (∑ i, p i*x i) ≤ ∑ i, p i*y i)
    {r : ℝ} (hr : 0 ≤ r) : (∑ i, p i*factor r (x i) (y i)) ≤ 1 := by
  calc
    _ = (∑ i, p i) + r/2*((∑ i, p i*x i) - ∑ i, p i*y i) := by
      rw [← Finset.sum_sub_distrib, Finset.mul_sum, ← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro i _
      unfold factor
      ring
    _ ≤ 1 := by
      rw [hn]
      exact add_le_of_nonpos_right
        (mul_nonpos_of_nonneg_of_nonpos (by positivity) (sub_nonpos.mpr h))

/-- A finite-horizon accounting step. A is expected wealth of paths still active.
B*e i is a lower bound on wealth first removed at step i+1. -/
theorem first_crossings (A e : ℕ → ℝ) (B : ℝ) (N : ℕ)
    (init : A 0 = 1) (last : 0 ≤ A N)
    (step : ∀ i < N, A (i+1) + B*e i ≤ A i) :
    B * ∑ i ∈ Finset.range N, e i ≤ 1 := by
  have h : ∀ m ≤ N, A m + B*(∑ i ∈ Finset.range m, e i) ≤ 1 := by
    intro m
    induction m with
    | zero => simp [init]
    | succ m ih =>
      intro hm
      rw [Finset.sum_range_succ,mul_add]
      linarith [step m hm, ih (by omega)]
  linarith [h N le_rfl]

end PairCounts

#print axioms PairCounts.table_iff
#print axioms PairCounts.extreme_table
#print axioms PairCounts.positive
#print axioms PairCounts.table_product
#print axioms PairCounts.ratio
#print axioms PairCounts.lower
#print axioms PairCounts.attained
#print axioms PairCounts.one_step
#print axioms PairCounts.first_crossings
