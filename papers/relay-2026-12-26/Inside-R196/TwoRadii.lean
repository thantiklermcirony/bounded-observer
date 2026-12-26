import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TwoRadii
open Finset Real
noncomputable section
variable {ι : Type*} [Fintype ι]

theorem between {w x : ℝ} (h : 0 < w) (k : w < 1) (a : 0 < x) (b : x ≠ 1) :
    w * log x < log (w*x + (1-w)) := by
  have l := strictConcaveOn_log_Ioi.2 (Set.mem_Ioi.mpr a)
    (Set.mem_Ioi.mpr zero_lt_one) b h (sub_pos.mpr k) (by ring)
  simpa [smul_eq_mul] using l

theorem strictProduct (x : ι → ℝ) {w : ℝ} (h : 0 < w) (k : w < 1)
    (a : ∀ i, 0 < x i) (prod : ∏ i, x i = 1)
    (mix : ∏ i, (w*x i + (1-w)) = 1) (j : ι) : x j = 1 := by
  by_contra ne
  have left : ∑ i, log (x i) = 0 := by
    rw [← log_prod (fun i _ => (a i).ne'), prod, log_one]
  have pos (i : ι) : 0 < w*x i + (1-w) :=
    add_pos (mul_pos h (a i)) (sub_pos.mpr k)
  have right : ∑ i, log (w*x i + (1-w)) = 0 := by
    rw [← log_prod (fun i _ => (pos i).ne'), mix, log_one]
  have weak (i : ι) (_ : i ∈ univ) : w * log (x i) ≤ log (w*x i + (1-w)) := by
    by_cases e : x i = 1
    · rw [e, mul_one, show w + (1-w) = 1 by ring, log_one, mul_zero]
    · exact (between h k (a i) e).le
  have s := sum_lt_sum weak ⟨j,mem_univ j,between h k (a j) ne⟩
  rw [← mul_sum,left,right,mul_zero] at s
  exact lt_irrefl _ s

def test (u : ι → ℝ) (q s : ℝ) : Prop :=
  0 < 1-s*q ∧ (∀ i, 0 < 1-s*u i) ∧
    (∏ i, (1-s*u i)) = (1-s*q)^Fintype.card ι

theorem normalized {u : ι → ℝ} {q s : ℝ} (t : test u q s) :
    ∏ i, ((1-s*u i)/(1-s*q)) = 1 := by
  rw [prod_div_distrib, t.2.2, prod_const, card_univ]
  exact div_self (pow_pos t.1 _).ne'

theorem recover {u : ι → ℝ} {q l r : ℝ} (lo : 0 < l) (lt : l < r)
    (small : test u q l) (large : test u q r) (i : ι) : u i = q := by
  let w := l * (1-r*q) / (r*(1-l*q))
  let x := fun j => (1-r*u j)/(1-r*q)
  have hr := lo.trans lt
  have den := mul_pos hr small.1
  have hw : 0 < w := div_pos (mul_pos lo large.1) den
  have kw : w < 1 := (div_lt_one den).mpr (by linarith)
  have hx (j : ι) : 0 < x j := div_pos (large.2.1 j) large.1
  have iden (j : ι) : w*x j + (1-w) = (1-l*u j)/(1-l*q) := by
    have h := large.1.ne'
    have k := small.1.ne'
    unfold x w
    field_simp
    ring
  have mix : ∏ j, (w*x j + (1-w)) = 1 := by
    simp_rw [iden]
    exact normalized small
  have e := strictProduct x hw kw hx (normalized large) mix i
  have v := (div_eq_one_iff_eq large.1.ne').mp e
  exact mul_left_cancel₀ hr.ne' (by linarith only [v])


def factored (a : ι → ℝ) (q t : ℝ) : Prop :=
  0 < 1-t^2*q ∧ (∀ i, 0 < 1+t*a i) ∧ (∀ i, 0 < 1-t*a i) ∧
    (∏ i, (1+t*a i)) * (∏ i, (1-t*a i)) = (1-t^2*q)^Fintype.card ι

theorem combine {a : ι → ℝ} {q t : ℝ} (h : factored a q t) :
    test (fun i => (a i)^2) q (t^2) := by
  have f (i : ι) : 1-t^2*(a i)^2 = (1+t*a i)*(1-t*a i) := by ring
  refine ⟨h.1,fun i => ?_,?_⟩
  · rw [f]
    exact mul_pos (h.2.1 i) (h.2.2.1 i)
  · simp_rw [f]
    rw [Finset.prod_mul_distrib]
    exact h.2.2.2

theorem support {a : ι → ℝ} {q : ℝ} (same : ∀ i, (a i)^2 = q)
    (w : ι × ι → ℝ) (pos : ∀ k, 0 ≤ w k) (norm : ∑ k, w k = 1)
    (trace : ∑ k, w k * (a k.1 * a k.2) = -q)
    (k : ι × ι) (p : 0 < w k) : a k.1 + a k.2 = 0 := by
  have sum : ∑ j, w j * (a j.1 + a j.2)^2 = 0 := by
    have iden (j : ι × ι) : w j * (a j.1 + a j.2)^2 =
        w j * (2*q) + 2 * (w j * (a j.1 * a j.2)) := by
      rw [add_sq,same,same]
      ring
    simp_rw [iden]
    rw [sum_add_distrib,← Finset.sum_mul,← Finset.mul_sum,norm,trace]
    ring
  have z := (sum_eq_zero_iff_of_nonneg
    (fun (j : ι × ι) _ => mul_nonneg (pos j) (sq_nonneg (a j.1 + a j.2)))).mp sum k (mem_univ k)
  exact sq_eq_zero_iff.mp ((mul_eq_zero.mp z).resolve_left p.ne')

theorem spectrum {a : ι → ℝ} {q t v : ℝ} (lo : 0 < t^2) (lt : t^2 < v^2)
    (s : factored a q t) (b : factored a q v)
    (w : ι × ι → ℝ) (pos : ∀ k, 0 ≤ w k) (norm : ∑ k, w k = 1)
    (trace : ∑ k, w k * (a k.1 * a k.2) = -q) :
    (∀ i, (a i)^2 = q) ∧ ∀ k, 0 < w k → a k.1 + a k.2 = 0 := by
  have a2 := recover lo lt (combine s) (combine b)
  exact ⟨a2,support a2 w pos norm trace⟩

end
end TwoRadii

#print axioms TwoRadii.between
#print axioms TwoRadii.strictProduct
#print axioms TwoRadii.normalized
#print axioms TwoRadii.recover
#print axioms TwoRadii.combine
#print axioms TwoRadii.support
#print axioms TwoRadii.spectrum
