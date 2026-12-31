import InsideKernel.Law
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

open scoped RealInnerProductSpace
open Finset

namespace Inside537.Cap

noncomputable def b (j : ℕ) : ℝ :=
  if j = 2 then 343 else
  if j = 3 then 147 else
  if j = 4 then 168 else
  if j = 5 then 43 else
  if j = 6 then 24 else
  if j = 7 then 3 else
  if j = 8 then 1 else 0

noncomputable def diag (i : ℕ) : ℝ :=
  (b i)^2 / (2*(b (i-1)+b i)) + (b i)^2 / (2*(b i+b (i+1)))

noncomputable def cross (i : ℕ) : ℝ := b i * b (i+1) / (b i + b (i+1))

noncomputable def score (s : ℕ) (x y z : ℝ) : ℝ :=
  diag s*x^2 + diag (s+1)*y^2 + diag (s+2)*z^2 +
    cross s*x*y + cross (s+1)*y*z

noncomputable def bill (s : ℕ) (x y z : ℝ) : ℝ :=
  46321/43460 * (b s*x^2) + 77/80 * (b (s+1)*y^2) + 17/20 * (b (s+2)*z^2)

theorem pay (x y z a b' c d e : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c) (he : 0 ≤ e) :
    0 ≤ a * (x-b'*y)^2 + c * (y-d*z)^2 + e*z^2 := by
  exact add_nonneg (add_nonneg (mul_nonneg ha (sq_nonneg _))
    (mul_nonneg hc (sq_nonneg _))) (mul_nonneg he (sq_nonneg _))

set_option maxHeartbeats 1800000

theorem sector (s : Fin 9) (x y z : ℝ) :
    score s.val x y z ≤ bill s.val x y z := by
  fin_cases s
  · have h := pay x y z (0) (0) (0) (0) (0) (by norm_num) (by norm_num) (by norm_num)
    norm_num [score, bill, diag, cross, b]
    linarith only [h]
  · have h := pay x y z (0) (0) (3087/80) (4/3) (0) (by norm_num) (by norm_num) (by norm_num)
    norm_num [score, bill, diag, cross, b]
    linarith only [h]
  · have h := pay x y z (160867/2173) (6519/9380) (82712/1675) (335/422) (0) (by norm_num) (by norm_num) (by norm_num)
    norm_num [score, bill, diag, cross, b]
    linarith only [h]
  · have h := pay x y z (1090054/10865) (4346/11123) (3324261/95794) (546616/1108087) (14737714779/1484836580) (by norm_num) (by norm_num) (by norm_num)
    norm_num [score, bill, diag, cross, b]
    linarith only [h]
  · have h := pay x y z (30893030/458503) (560634/2206645) (95116473/5043760) (301120/737337) (565555298/247007895) (by norm_num) (by norm_num) (by norm_num)
    norm_num [score, bill, diag, cross, b]
    linarith only [h]
  · have h := pay x y z (16988420951/614394020) (110040720/395079557) (70992768521/11852386710) (15803182280/70992768521) (2730466293957/2839710740840) (by norm_num) (by norm_num) (by norm_num)
    norm_num [score, bill, diag, cross, b]
    linarith only [h]
  · have h := pay x y z (23181206/2183865) (1455910/11590603) (1324436583/927248240) (115906030/441478861) (2234719299/17659154440) (by norm_num) (by norm_num) (by norm_num)
    norm_num [score, bill, diag, cross, b]
    linarith only [h]
  · have h := pay x y z (496963/260760) (97785/496963) (10484451/39757040) (0) (0) (by norm_num) (by norm_num) (by norm_num)
    norm_num [score, bill, diag, cross, b]
    linarith only [h]
  · have h := pay x y z (38317/86920) (0) (0) (0) (0) (by norm_num) (by norm_num) (by norm_num)
    norm_num [score, bill, diag, cross, b]
    linarith only [h]

theorem allSectors {I : Type*} [Fintype I] (s : I → Fin 9) (x y z : I → ℝ)
    (one : (∑ i, b (s i).val * (x i)^2) ≤ 1/6)
    (two : (∑ i, b ((s i).val+1) * (y i)^2) ≤ 5/12)
    (three : (∑ i, b ((s i).val+2) * (z i)^2) ≤ 5/12) :
    (∑ i, score (s i).val (x i) (y i) (z i)) ≤ 1945993/2086080 := by
  have h : (∑ i, score (s i).val (x i) (y i) (z i)) ≤
      ∑ i, bill (s i).val (x i) (y i) (z i) :=
    sum_le_sum (fun i _ => sector (s i) (x i) (y i) (z i))
  simp only [bill, sum_add_distrib, ← mul_sum] at h
  linarith only [h, one, two, three]

theorem margin (a e : ℝ) (cap : a ≤ 1945993/2086080) (small : e < 1/50)
    (data : 953/1000 ≤ a+e) : False := by
  linarith

end Inside537.Cap

#print axioms Inside537.Cap.pay
#print axioms Inside537.Cap.sector
#print axioms Inside537.Cap.allSectors
#print axioms Inside537.Cap.margin
