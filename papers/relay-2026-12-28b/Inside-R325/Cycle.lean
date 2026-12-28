import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Module

namespace Cycle325
open Finset
noncomputable section

variable {ι : Type} [Fintype ι]

def floorSum (t : ι → ℝ) (c l : ℝ) :=
  ∑ i, (t i - l) * (t i - c)^2

theorem floor_nonneg (t : ι → ℝ) (c l : ℝ) (h : ∀ i, l ≤ t i) :
    0 ≤ floorSum t c l :=
  sum_nonneg fun i _ => mul_nonneg (sub_nonneg.mpr (h i)) (sq_nonneg _)

theorem expansion (t : ι → ℝ) (a b c l : ℝ)
    (h1 : ∑ i, t i = (Fintype.card ι : ℝ))
    (h2 : ∑ i, (t i)^2 = Fintype.card ι * a)
    (h3 : ∑ i, (t i)^3 = Fintype.card ι * b) :
    floorSum t c l = (Fintype.card ι : ℝ) *
      (b - (2*c + l)*a + (c^2 + 2*l*c) - l*c^2) := by
  have hp (i : ι) : (t i-l) * (t i-c)^2 =
      (t i)^3 - (2*c+l)*(t i)^2 + (c^2+2*l*c)*t i - l*c^2 := by ring
  simp only [floorSum,hp,sum_sub_distrib,sum_add_distrib,← mul_sum,h1,h2,h3]
  simp
  ring

theorem variance_identity (t : ι → ℝ) (a b : ℝ)
    (h1 : ∑ i, t i = (Fintype.card ι : ℝ))
    (h2 : ∑ i, (t i)^2 = Fintype.card ι * a)
    (h3 : ∑ i, (t i)^3 = Fintype.card ι * b) :
    ∑ i, t i * (t i-a)^2 = Fintype.card ι * (b-a^2) := by
  have h := expansion t a b a 0 h1 h2 h3
  simp only [floorSum, sub_zero] at h
  rw [h]
  ring

theorem three_lengths (t : ι → ℝ) (a : ℝ) (h : ∀ i, 0 ≤ t i)
    (h1 : ∑ i, t i = (Fintype.card ι : ℝ))
    (h2 : ∑ i, (t i)^2 = Fintype.card ι * a)
    (h3 : ∑ i, (t i)^3 = Fintype.card ι * a^2) :
    ∀ i, t i = 0 ∨ t i = a := by
  have hz := variance_identity t a (a^2) h1 h2 h3
  rw [sub_self,mul_zero] at hz
  intro i
  have e := (sum_eq_zero_iff_of_nonneg (s:=univ)
    (f:=fun j => t j * (t j-a)^2)
    (fun j _ => mul_nonneg (h j) (sq_nonneg _))).mp hz i (mem_univ i)
  rcases mul_eq_zero.mp e with hi | hi
  · exact Or.inl hi
  · right
    nlinarith

theorem full_returns [Nonempty ι] (t : ι → ℝ) (a : ℝ) (h : ∀ i, 0 < t i)
    (h1 : ∑ i, t i = (Fintype.card ι : ℝ))
    (h2 : ∑ i, (t i)^2 = Fintype.card ι * a)
    (h3 : ∑ i, (t i)^3 = Fintype.card ι * a^2) :
    a=1 ∧ ∀ i, t i = 1 := by
  have e (i : ι) := (three_lengths t a (fun j => (h j).le) h1 h2 h3 i).resolve_left (h i).ne'
  have hn : (0:ℝ)<Fintype.card ι := by positivity
  have hf : (Fintype.card ι : ℝ) * a = Fintype.card ι := by simpa [e] using h1
  have ha : a=1 := by nlinarith
  exact ⟨ha,fun i => (e i).trans ha⟩

theorem bounded_floor [Nonempty ι] (t : ι → ℝ) (a b l : ℝ)
    (h : ∀ i, l ≤ t i) (hl : l<1)
    (h1 : ∑ i, t i = (Fintype.card ι : ℝ))
    (h2 : ∑ i, (t i)^2 = Fintype.card ι * a)
    (h3 : ∑ i, (t i)^3 = Fintype.card ι * b) :
    l*(a-1)*(a-l) ≤ (1-l)*(b-a^2) := by
  let c := (a-l)/(1-l)
  have hn : (0:ℝ)<Fintype.card ι := by positivity
  have hh := floor_nonneg t c l h
  rw [expansion t a b c l h1 h2 h3] at hh
  have hz := nonneg_of_mul_nonneg_right hh hn
  have hp : 0<1-l := by linarith
  apply sub_nonneg.mp
  have hid : (1-l)*(b-a^2)-l*(a-1)*(a-l) =
      (1-l)*(b-(2*c+l)*a+(c^2+2*l*c)-l*c^2) := by
    unfold c
    field_simp
    ring
  rw [hid]
  exact mul_nonneg hp.le hz

theorem small_label (y : ℝ) (hy : 0 ≤ y) (hs : y ≤ 1/3) :
    |2*y-y^2| ≤ 4*y*(y-1)^2 := by
  rw [abs_of_nonneg (by nlinarith : 0 ≤ 2*y-y^2)]
  have h : 0 ≤ 4*y^2-7*y+2 := by nlinarith [sq_nonneg (y-1/3)]
  nlinarith [mul_nonneg hy h]

theorem large_label (y : ℝ) (hs : 1/3 ≤ y) :
    |2*y-y^2-1| ≤ 4*y*(y-1)^2 := by
  rw [abs_of_nonpos (by nlinarith [sq_nonneg (y-1)] : 2*y-y^2-1 ≤ 0)]
  nlinarith [mul_nonneg (by linarith : 0 ≤ 4*y-1) (sq_nonneg (y-1))]

theorem matched (N r a : ℝ) (hr : 0 < r) (h : N=r*a) :
    a=r ↔ N=r^2 := by
  rw [h, sq]
  exact (mul_left_cancel_iff_of_pos hr).symm

theorem normalize_frame (r a z : ℝ) (ha : 0 < a) (n : ℕ) (hz : z=r*a^n) :
    z/a^n=r := by
  rw [hz]
  exact mul_div_cancel_right₀ _ (pow_ne_zero n ha.ne')

end

#print axioms floor_nonneg
#print axioms expansion
#print axioms variance_identity
#print axioms three_lengths
#print axioms full_returns
#print axioms bounded_floor
#print axioms small_label
#print axioms large_label
#print axioms matched
#print axioms normalize_frame

end Cycle325
