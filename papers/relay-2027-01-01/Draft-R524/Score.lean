import Entropy

namespace Inside524.Score

open Real Finset

variable {Ω : Type*} [Fintype Ω]

theorem bit (a y : ℝ) (h : a = 0 ∨ a = 1) :
    Real.log (1 + a * (y - 1)) = a * Real.log y := by
  rcases h with rfl|rfl <;> simp

theorem logScore (a b y M : ℝ) (ha : a = 0 ∨ a = 1) (hb : b = 0 ∨ b = 1)
    (lo : 1 ≤ y) (pos : 0 < M) :
    log ((1+a*(y-1))*(1+b*(y-1))/M) = (a+b)*log y - log M := by
  have p : 0 < 1+a*(y-1) := by rcases ha with rfl|rfl <;> linarith
  have q : 0 < 1+b*(y-1) := by rcases hb with rfl|rfl <;> linarith
  rw [Real.log_div (by positivity) pos.ne',Real.log_mul p.ne' q.ne',bit a y ha,bit b y hb,add_mul]

theorem mgf (π f r : Ω → ℝ) (total : ∑ i, π i = 1)
    (q y : ℝ) (a : ∑ i, π i*f i = q) (b : ∑ i, π i*r i = q) :
    (∑ i, π i * ((1+f i*(y-1))*(1+r i*(y-1)))) =
    1+2*q*(y-1)+(∑ i, π i*(f i*r i))*(y-1)^2 := by
  have point (i : Ω) :
      π i * ((1+f i*(y-1))*(1+r i*(y-1))) =
      π i + π i*f i*(y-1) + π i*r i*(y-1) + π i*(f i*r i)*(y-1)^2 := by ring
  simp only [point,sum_add_distrib,← sum_mul,total,a,b]
  ring

theorem dual (μ π f r : Ω → ℝ) (nonneg : ∀ i, 0 ≤ μ i) (pos : ∀ i, 0 < π i)
    (total : ∑ i, μ i = 1) (norm : ∑ i, π i = 1)
    (hf : ∀ i, f i = 0 ∨ f i = 1) (hr : ∀ i, r i = 0 ∨ r i = 1)
    (p q y M : ℝ) (lo : 1 ≤ y) (good : 0 < M)
    (a : ∑ i, μ i*f i = p) (b : ∑ i, μ i*r i = p)
    (c : ∑ i, π i*f i = q) (d : ∑ i, π i*r i = q)
    (bound : 1+2*q*(y-1)+(∑ i, π i*(f i*r i))*(y-1)^2 ≤ M) :
    2*p*log y - log M ≤ ∑ i, μ i * log (μ i / π i) := by
  let z := fun i => (1+f i*(y-1))*(1+r i*(y-1))/M
  have safe (i : Ω) : 0 < z i := by
    have fpos : 0 < 1+f i*(y-1) := by rcases hf i with h|h <;> rw [h] <;> linarith
    have rpos : 0 < 1+r i*(y-1) := by rcases hr i with h|h <;> rw [h] <;> linarith
    unfold z
    positivity
  have budget : ∑ i, π i*z i ≤ 1 := by
    simp only [z,← mul_div_assoc]
    simp only [div_eq_mul_inv,← sum_mul]
    rw [← div_eq_mul_inv,div_le_iff₀ good,one_mul]
    rwa [mgf π f r norm q y c d]
  have h := Entropy.witness μ π z nonneg pos (fun i => (safe i).le)
    (fun i _ => safe i) total budget
  have score (i : Ω) : μ i * log (z i) =
      μ i*f i*log y + μ i*r i*log y - μ i*log M := by
    unfold z
    rw [logScore _ _ y M (hf i) (hr i) lo good]
    ring
  simp only [score,sum_sub_distrib,sum_add_distrib,← sum_mul,total,a,b] at h
  linarith only [h]

end Inside524.Score

#print axioms Inside524.Score.bit
#print axioms Inside524.Score.logScore
#print axioms Inside524.Score.mgf
#print axioms Inside524.Score.dual
