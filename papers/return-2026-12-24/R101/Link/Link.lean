import Port
import Choice
import Engine
import Delay

namespace BO101.Link
open Choice
noncomputable section

theorem variance {ι : Type*} [Fintype ι] (p f : ι → ℝ)
    (unit : ∑ i, p i = 1) (a : ℝ)
    (mean : ∑ i, p i * f i = a) :
    1 + (∑ i, p i*(2*(1-2*f i)^2-1)) - 2*(1-2*a)^2 =
    8*∑ i, p i*(f i-a)^2 := by
  have id : ∑ i, p i*(2*(1-2*f i)^2-1) =
      ∑ i, (8*(p i*(f i-a)^2)+(16*a-8)*(p i*f i)+(1-8*a^2)*p i) := by
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [id,Finset.sum_add_distrib,Finset.sum_add_distrib,← Finset.mul_sum,
    ← Finset.mul_sum,← Finset.mul_sum,mean,unit]
  ring

theorem choice_to_record {ι : Type*} [Fintype ι] (E : BO100.Delay.Meter ι)
    (t : ℕ → ℝ) (one : Port.One t) (edge : t 0 ≠ 0)
    (k q A B done : ℝ) (pos : 0 ≤ k) (ratio : q=t 1/t 0)
    (a : minor k (t 0) q (shift A B 1) (shift A B 2) (shift A B 3) = 0)
    (b : minor (k+1) (t 0) q (shift A B 1) (shift A B 2) (shift A B 3) = 0)
    (window : q=0 → 1-(7/200:ℝ)^2 ≤ done) :
    (∀ n, t (n+1)=0) ∧
    (1 + BO100.Delay.early 45 45 36 E / 125)/2 + 9073/12500000 ≤ (446/625)*done := by
  have z := stops k (t 0) q A B pos edge a b
  have eq : t 1/t 0=0 := ratio.symm.trans z
  refine ⟨Port.single t one edge ((div_eq_zero_iff.mp eq).resolve_right edge), ?_⟩
  exact le_trans (add_le_add (BO100.Delay.before E) le_rfl) (Engine.window done (window z))

#print axioms variance
#print axioms choice_to_record
end
end BO101.Link
