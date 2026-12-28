import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! An interferometer and a uniformly placed threshold. Indices run
    from 0 (highest energy) to N (lowest). The smaller-angle outcome
    uses cosine, the complementary one sine. The scalar calibration
    at sum and difference frequencies is an explicit hypothesis. -/
namespace Threshold355
noncomputable section

variable {I : Type*} [Fintype I] (w t : I → ℝ) (N : ℕ)

def phase (a : I) (j : ℕ) := t a * j / (N:ℝ)
def measured (j : ℕ) := ∑ a, w a * Real.cos (phase t N a j)
def calibrated := ∀ j : ℕ, j ≤ 2*N → measured w t N j = 1 - (j:ℝ)/N

def cosGram (i j : ℕ) :=
  ∑ a, w a * (Real.cos (phase t N a i) * Real.cos (phase t N a j))
def sinGram (i j : ℕ) :=
  ∑ a, w a * (Real.sin (phase t N a i) * Real.sin (phase t N a j))

theorem together (i j : ℕ) :
    cosGram w t N i j - sinGram w t N i j = measured w t N (i+j) := by
  unfold cosGram sinGram measured
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro a _
  have h : phase t N a (i+j) = phase t N a i + phase t N a j := by
    unfold phase
    rw [Nat.cast_add]
    ring
  rw [h,Real.cos_add,mul_sub]

theorem apart {i j : ℕ} (hij : i ≤ j) :
    cosGram w t N i j + sinGram w t N i j = measured w t N (j-i) := by
  unfold cosGram sinGram measured
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro a _
  have h : phase t N a (j-i) = phase t N a j - phase t N a i := by
    unfold phase
    rw [Nat.cast_sub hij]
    ring
  rw [h,Real.cos_sub]
  ring

theorem ordered (h : calibrated w t N) {i j : ℕ} (hij : i ≤ j) (hj : j ≤ N) :
    cosGram w t N i j = 1 - (j:ℝ)/N ∧ sinGram w t N i j = (i:ℝ)/N := by
  have a := together w t N i j
  rw [h _ (by omega),Nat.cast_add,add_div] at a
  have b := apart w t N hij
  rw [h _ (by omega),Nat.cast_sub hij,sub_div] at b
  constructor <;> linarith only [a,b]

theorem records (h : calibrated w t N) {i j : ℕ} (hi : i ≤ N) (hj : j ≤ N) :
    cosGram w t N i j = 1 - (↑(max i j):ℝ)/N ∧
    sinGram w t N i j = (↑(min i j):ℝ)/N := by
  rcases le_total i j with e|e
  · rw [max_eq_right e,min_eq_left e]
    exact ordered w t N h e hj
  · rw [max_eq_left e,min_eq_right e]
    have m := ordered w t N h e hi
    simpa only [cosGram,sinGram,mul_comm,mul_left_comm,mul_assoc] using m

def longBoth (i j : ℕ) :=
  (∑ r ∈ Finset.range N, if r < i ∧ r < j then (1:ℝ) else 0) / N
def shortBoth (i j : ℕ) :=
  (∑ r ∈ Finset.range N, if i ≤ r ∧ j ≤ r then (1:ℝ) else 0) / N

theorem counts {i j : ℕ} (hi : i ≤ N) (_hj : j ≤ N) :
    longBoth N i j = (↑(min i j):ℝ)/N := by
  have hf : {r ∈ Finset.range N | r < i ∧ r < j} = Finset.range (min i j) := by
    ext
    simp only [Finset.mem_filter, Finset.mem_range]
    omega
  rw [longBoth, Finset.sum_boole, hf, Finset.card_range]

theorem reverse_counts (hn : 0 < N) {i j : ℕ} (hi : i ≤ N) (hj : j ≤ N) :
    shortBoth N i j = 1 - (↑(max i j):ℝ)/N := by
  have hf : {r ∈ Finset.range N | i ≤ r ∧ j ≤ r} =
      Finset.range N \ Finset.range (max i j) := by
    ext
    simp only [Finset.mem_filter, Finset.mem_range,Finset.mem_sdiff]
    omega
  have sub : Finset.range (max i j) ⊆ Finset.range N :=
    Finset.range_mono (max_le hi hj)
  have ne : (N:ℝ) ≠ 0 := by exact_mod_cast hn.ne'
  rw [shortBoth, Finset.sum_boole, hf, Finset.card_sdiff_of_subset sub,
     Finset.card_range,Finset.card_range,Nat.cast_sub (max_le hi hj),
     sub_div,div_self ne]

theorem instrument (h : calibrated w t N) (hn : 0 < N)
    {i j : ℕ} (hi : i ≤ N) (hj : j ≤ N) :
    cosGram w t N i j = shortBoth N i j ∧ sinGram w t N i j = longBoth N i j := by
  rw [reverse_counts N hn hi hj,counts N hi hj]
  exact records w t N h hi hj

/-- Matrix entries include arbitrary unobserved or reference degrees of freedom. -/
def action {J : Type*} (level : J → ℕ) (g : ℕ → ℕ → ℝ) (rho : J → J → ℂ) :
    J → J → ℂ := fun x y => g (level x) (level y) * rho x y

theorem identical (h : calibrated w t N) (hn : 0 < N)
    {J : Type*} (level : J → ℕ) (valid : ∀ x, level x ≤ N) (rho : J → J → ℂ) :
    action level (cosGram w t N) rho = action level (shortBoth N) rho ∧
    action level (sinGram w t N) rho = action level (longBoth N) rho := by
  constructor
  · funext x y
    simp only [action,(instrument w t N h hn (valid x) (valid y)).1]
  · funext x y
    simp only [action,(instrument w t N h hn (valid x) (valid y)).2]

end
end Threshold355
#print axioms Threshold355.together
#print axioms Threshold355.apart
#print axioms Threshold355.ordered
#print axioms Threshold355.records
#print axioms Threshold355.counts
#print axioms Threshold355.reverse_counts
#print axioms Threshold355.instrument
#print axioms Threshold355.identical
