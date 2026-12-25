import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset Real

namespace Balance

noncomputable def loss (x y : ℝ) := y*(log y-log x)-y+x

theorem strict {x y : ℝ} (hx : 0<x) (hy : 0<y) (hne : x ≠ y) :
    0 < loss x y := by
  have neq : x/y ≠ 1 := by
    intro h
    exact hne ((div_eq_one_iff_eq hy.ne').mp h)
  have lt := Real.log_lt_sub_one_of_pos (div_pos hx hy) neq
  rw [Real.log_div hx.ne' hy.ne'] at lt
  have h := mul_lt_mul_of_pos_right lt hy
  rw [sub_mul (x/y),div_mul_cancel₀ _ hy.ne',one_mul] at h
  unfold loss
  linarith

theorem nonneg {x y : ℝ} (hx : 0<x) (hy : 0<y) : 0 ≤ loss x y := by
  by_cases e : x=y
  · simp [loss,e]
  · exact (strict hx hy e).le

variable {ι : Type*} [Fintype ι]

noncomputable def output (T : ι → ι → ℝ) (p : ι → ℝ) (i : ι) := ∑ j, T i j*p j

theorem account (T : ι → ι → ℝ) (p : ι → ℝ)
    (row : ∀ i, ∑ j, T i j=1) (col : ∀ j, ∑ i, T i j=1) :
    (∑ i, ∑ j, T i j * loss (p i) (p j)) =
      (∑ j, p j*log (p j)) - ∑ i, output T p i*log (p i) := by
  have expand (i j : ι) :
      T i j*loss (p i) (p j) =
      T i j*(p j*log (p j)-p j)+T i j*p i - T i j*p j*log (p i) := by
    unfold loss
    ring
  have one : (∑ i, ∑ j, T i j*(p j*log (p j)-p j)) =
      ∑ j, (p j*log (p j)-p j) := by
    rw [sum_comm]
    simp only [← sum_mul,col,one_mul]
  have two : (∑ i, ∑ j, T i j*p i) = ∑ i,p i := by
    simp only [← sum_mul,row,one_mul]
  simp only [expand,sum_sub_distrib,sum_add_distrib]
  rw [one,two,sum_sub_distrib,sub_add_cancel]
  simp only [output,sum_mul]

theorem equality (T : ι → ι → ℝ) (p : ι → ℝ)
    (pos : ∀ i j, 0 ≤ T i j)
    (row : ∀ i, ∑ j, T i j=1) (col : ∀ j, ∑ i, T i j=1)
    (full : ∀ i, 0<p i)
    (test : ∑ i, output T p i*log (p i) = ∑ i, p i*log (p i)) :
    ∀ i j, p i ≠ p j → T i j=0 := by
  have h := account T p row col
  rw [test,sub_self] at h
  have nn (i j : ι) : 0 ≤ T i j*loss (p i) (p j) :=
    mul_nonneg (pos i j) (nonneg (full i) (full j))
  intro i j ne
  have a := (sum_eq_zero_iff_of_nonneg
    (fun i _ => sum_nonneg (fun j _ => nn i j))).mp h i (mem_univ _)
  have b := (sum_eq_zero_iff_of_nonneg (fun j _ => nn i j)).mp a j (mem_univ _)
  exact (mul_eq_zero.mp b).resolve_right (strict (full i) (full j) ne).ne'

theorem localTest {κ : Type*} [Fintype κ] (T : ι → ι → ℝ) (p : ι → ℝ)
    (score : κ → ι → ℝ)
    (add : ∀ i, log (p i) = ∑ a, score a i)
    (localMean : ∀ a, ∑ i, output T p i*score a i = ∑ i,p i*score a i) :
    ∑ i, output T p i*log (p i) = ∑ i,p i*log (p i) := by
  simp only [add, mul_sum]
  rw [sum_comm]
  simp_rw [localMean]
  rw [sum_comm]

omit [Fintype ι] in
theorem productLog {κ : Type*} [Fintype κ] (p : κ → ι → ℝ)
    (live : ∀ a i, 0<p a i) (i : ι) :
    log (∏ a, p a i) = ∑ a, log (p a i) := by
  exact Real.log_prod (fun a _ => (live a i).ne')

end Balance
#print axioms Balance.strict
#print axioms Balance.nonneg
#print axioms Balance.account
#print axioms Balance.equality
#print axioms Balance.localTest
#print axioms Balance.productLog
