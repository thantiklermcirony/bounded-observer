import QuietOdds
import CyclicReads
noncomputable section
open Real
namespace FiniteBill

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

def mean (w y : κ → ℝ) := ∑ j, w j * y j

def bill (q μ : ι → ℝ) := ∑ i, q i * (log (q i) + μ i)

theorem centered (w y : κ → ℝ) (s : ∑ j, w j = 1) :
    ∑ j, w j * (y j - mean w y) = 0 := by
  simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, s, one_mul, mean, sub_self]

/-- A scalar dual witness need only majorize the requested intercept
    at the energy differences the device actually uses. -/
def cert (K : ℕ) (t A : ℝ) (x : κ → ℝ) : Prop :=
  ∃ (b : ℝ) (C S : ℕ → ℝ), ∀ j, A + b * x j +
    (∑ m ∈ Finset.Ico 1 K, (C m * cos ((m:ℝ)*t*x j) + S m * sin ((m:ℝ)*t*x j))) ≤ exp (-x j)

theorem applyCert (K : ℕ) (t A : ℝ) (x w : κ → ℝ) (cw : cert K t A x)
    (hw : ∀ j, 0 ≤ w j) (hs : ∑ j, w j = 1) (hc : ∑ j, w j * x j = 0)
    (hm : ∀ m : ℕ, 0 < m → m < K →
      (∑ j, w j * cos ((m:ℝ)*t*x j)) = 0 ∧ (∑ j, w j * sin ((m:ℝ)*t*x j)) = 0) :
    A ≤ ∑ j, w j * exp (-x j) := by
  obtain ⟨b,C,S,h⟩ := cw
  have z : ∑ j, w j * (∑ m ∈ Finset.Ico 1 K,
      (C m * cos ((m:ℝ)*t*x j) + S m * sin ((m:ℝ)*t*x j))) = 0 := by
    simp only [Finset.mul_sum]
    rw [Finset.sum_comm]
    apply Finset.sum_eq_zero
    intro m a
    obtain ⟨u,v⟩ := Finset.mem_Ico.mp a
    obtain ⟨c,s⟩ := hm m u v
    simp only [mul_add, Finset.sum_add_distrib, mul_left_comm (w _) (C m),
      mul_left_comm (w _) (S m), ← Finset.mul_sum, c, s, mul_zero, add_zero]
  have l := Finset.sum_le_sum (s := Finset.univ)
    (fun j _ => mul_le_mul_of_nonneg_left (h j) (hw j))
  simp only [mul_add, Finset.sum_add_distrib] at z
  simp only [mul_add, Finset.sum_add_distrib, mul_left_comm (w _) b,
    ← Finset.sum_mul, ← Finset.mul_sum, z, hs, hc, one_mul, mul_zero, add_zero] at l
  exact l

theorem scale (p w : κ → ℝ) (hp : ∀ j, 0 < p j) (μ A : ℝ)
    (h : A ≤ ∑ j, w j * exp (-(-log (p j)-μ))) :
    A * exp (-μ) ≤ ∑ j, p j * w j := by
  apply le_trans (mul_le_mul_of_nonneg_right h (exp_pos (-μ)).le)
  rw [Finset.sum_mul]
  apply le_of_eq
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [mul_assoc,← exp_add,show -(-log (p j)-μ) + -μ = log (p j) by ring,exp_log (hp j),mul_comm]

theorem logSum (q μ : ι → ℝ) (W : ℝ) (w : 0 < W)
    (hq : ∀ i, 0 < q i) (n : ∑ i, q i = 1) (cap : ∑ i, W * exp (-μ i) ≤ 1) :
    log W ≤ bill q μ := by
  have bound : ∀ i, q i * log W - q i * (log (q i) + μ i) ≤ W * exp (-μ i) - q i := by
    intro i
    have p := exp_pos (-μ i)
    have l := Real.log_le_sub_one_of_pos (div_pos (mul_pos w p) (hq i))
    rw [log_div (mul_pos w p).ne' (hq i).ne',log_mul w.ne' p.ne',log_exp] at l
    have z := mul_le_mul_of_nonneg_right l (hq i).le
    rw [sub_mul,sub_mul,div_mul_cancel₀ _ (hq i).ne'] at z
    linarith
  have l := Finset.sum_le_sum (s := Finset.univ) (fun i _ => bound i)
  rw [Finset.sum_sub_distrib,Finset.sum_sub_distrib,← Finset.sum_mul,n] at l
  unfold bill
  linarith

end FiniteBill

#print axioms FiniteBill.centered
#print axioms FiniteBill.applyCert
#print axioms FiniteBill.scale
#print axioms FiniteBill.logSum
