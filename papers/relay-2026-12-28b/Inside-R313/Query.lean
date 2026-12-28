import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Finset
namespace Query313

noncomputable def response (w q : ℝ) : ℝ := q/(w+q)

/-- Removing a row x and a query y leaves a pure row factor and a pure
column factor multiplying the original response. -/
theorem pivot (a w q x y : ℝ) (hw : 0 < w) (hq : 0 < q)
    (hx : 0 < x) (hy : 0 < y) :
    a * response w q - ((x+y)*q/((x+q)*y)) * (a * response w y) =
      ((q-y)/(x+q)) * ((a*((w-x)/(w+y))) * response w q) := by
  unfold response
  field_simp
  ring

variable {ι : Type*}

/-- The two lists may be chosen independently. Each must consist of
distinct positive numbers. No order relation between the lists is assumed. -/
theorem kernel_zero (I : Finset ι) (w q : ι → ℝ)
    (hw : ∀ i, 0 < w i) (hq : ∀ i, 0 < q i)
    (iw : Function.Injective w) (iq : Function.Injective q)
    (a : ι → ℝ) (h : ∀ j ∈ I, (∑ i ∈ I, a i * response (w i) (q j)) = 0) :
    ∀ i ∈ I, a i = 0 := by
  classical
  induction I using Finset.induction_on generalizing a with
  | empty => simp
  | @insert t I ht ih =>
    let b := fun i => a i * ((w i - w t)/(w i + q t))
    have hz := h t (mem_insert_self t I)
    have reduced (j : ι) (hj : j ∈ I) : (∑ i ∈ I, b i * response (w i) (q j)) = 0 := by
      have n : q j ≠ q t := fun eq => ht ((iq eq) ▸ hj)
      have nz : (q j - q t)/(w t + q j) ≠ 0 :=
        div_ne_zero (sub_ne_zero.mpr n) (add_pos (hw t) (hq j)).ne'
      refine (mul_eq_zero.mp (show (q j - q t)/(w t + q j) *
          (∑ i ∈ I, b i * response (w i) (q j)) = 0 from ?_)).resolve_left nz
      calc
        _ = (q j - q t)/(w t + q j) *
            (∑ i ∈ insert t I, b i * response (w i) (q j)) := by
          rw [sum_insert ht]
          simp [b]
        _ = ∑ i ∈ insert t I, (a i * response (w i) (q j) -
            ((w t + q t)*q j/((w t+q j)*q t)) * (a i * response (w i) (q t))) := by
          rw [mul_sum]
          exact sum_congr rfl fun i _ => (pivot (a i) (w i) (q j) (w t) (q t)
            (hw i) (hq j) (hw t) (hq t)).symm
        _ = 0 := by
          rw [sum_sub_distrib, ← mul_sum, hz, h j (mem_insert_of_mem hj), mul_zero, sub_zero]
    have bz := ih b reduced
    have az (i : ι) (hi : i ∈ I) : a i = 0 := by
      have n : w i ≠ w t := fun eq => ht ((iw eq) ▸ hi)
      exact (mul_eq_zero.mp (bz i hi)).resolve_right
        (div_ne_zero (sub_ne_zero.mpr n) (add_pos (hw i) (hq t)).ne')
    intro i hi
    rcases mem_insert.mp hi with rfl | hi
    · rw [sum_insert ht, sum_eq_zero (fun j hj => by rw [az j hj, zero_mul]), add_zero] at hz
      exact (mul_eq_zero.mp hz).resolve_right
        (div_ne_zero (hq _).ne' (add_pos (hw _) (hq _)).ne')
    · exact az i hi

/-- Vanishing at all positive queries can be tested at the row weights. -/
theorem all_queries (I : Finset ι) (w : ι → ℝ)
    (hw : ∀ i, 0 < w i) (iw : Function.Injective w)
    (a : ι → ℝ) (h : ∀ x : ℝ, 0 < x → (∑ i ∈ I, a i * response (w i) x) = 0) :
    ∀ i ∈ I, a i = 0 :=
  kernel_zero I w w hw hw iw iw a (fun j _ => h (w j) (hw j))

noncomputable def table (w q : ι → ℝ) : Matrix ι ι ℝ :=
  Matrix.of fun i j => response (w i) (q j)

variable [Fintype ι]

theorem independent_rows (w q : ι → ℝ)
    (hw : ∀ i, 0 < w i) (hq : ∀ i, 0 < q i)
    (iw : Function.Injective w) (iq : Function.Injective q) :
    LinearIndependent ℝ (table w q).row := by
  rw [Fintype.linearIndependent_iff]
  intro a h i
  have hz (j : ι) (_ : j ∈ (univ : Finset ι)) :
      (∑ i, a i * response (w i) (q j)) = 0 := by
    have e := congrArg (LinearMap.proj j : (ι → ℝ) →ₗ[ℝ] ℝ) h
    rw [map_sum, map_zero] at e
    exact e
  exact kernel_zero univ w q hw hq iw iq a hz i (mem_univ i)

theorem full_rank (w q : ι → ℝ)
    (hw : ∀ i, 0 < w i) (hq : ∀ i, 0 < q i)
    (iw : Function.Injective w) (iq : Function.Injective q) :
    (table w q).rank = Fintype.card ι :=
  (independent_rows w q hw hq iw iq).rank_matrix

theorem shared_rank (w : ι → ℝ) (hw : ∀ i, 0 < w i) (iw : Function.Injective w) :
    (Matrix.of fun i j => w j / (w i + w j)).rank = Fintype.card ι :=
  full_rank w w hw hw iw iw

/-- Any real linear factorization must carry at least the full row rank. -/
theorem factor_size {κ : Type*} [Fintype κ] (w q : ι → ℝ)
    (hw : ∀ i, 0 < w i) (hq : ∀ i, 0 < q i)
    (iw : Function.Injective w) (iq : Function.Injective q)
    (A : Matrix ι κ ℝ) (B : Matrix κ ι ℝ) (h : table w q = A * B) :
    Fintype.card ι ≤ Fintype.card κ := by
  rw [← full_rank w q hw hq iw iq, h]
  exact (Matrix.rank_mul_le_left A B).trans (Matrix.rank_le_card_width A)

#print axioms pivot
#print axioms kernel_zero
#print axioms all_queries
#print axioms independent_rows
#print axioms full_rank
#print axioms shared_rank
#print axioms factor_size

end Query313
