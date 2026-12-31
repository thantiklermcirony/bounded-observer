import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Untimed access. Off-diagonal interference and finite-window estimates. -/
namespace Time477

theorem exchange (x y s : ℝ)
    (h : x=s*y) (u : s^2=1) :
    x^2=y^2 := by rw [h,mul_pow,u,one_mul]

theorem vanishing (x : ℝ) (opposite : x = -x) : x=0 := by linarith

theorem mixed (a b : ℝ) :
    ((a+b)/2)^2+((a-b)/2)^2=(a^2+b^2)/2 := by ring

theorem telescope {R : Type*} [CommRing R] (z : R) (n : ℕ) :
    (z-1)*(∑ j ∈ Finset.range n, z^j) = z^n-1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ,mul_add,ih,pow_succ]
    ring

theorem weighted {ι : Type*} [Fintype ι] (x : ι → ℝ)
    (h : ∑ i, x i ^ 2 = 1) (n : Fintype.card ι ≤ 12) :
    (∑ i, x i)^2 - 1 ≤ 11 := by
  have a := Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset ι)
    (fun _ => (1:ℝ)) x
  simp only [one_mul,one_pow,h,Finset.sum_const,Finset.card_univ,nsmul_eq_mul,mul_one] at a
  have b : (Fintype.card ι : ℝ) ≤ 12 := by exact_mod_cast n
  linarith

theorem finite_window (p q r n : ℝ)
    (lo : p-r ≤ 220/n) (hi : r-q ≤ 220/n) :
    (p+(1-q))/2 ≤ 1/2+220/n := by linarith

theorem numerical : 1/2 + 220/(1000000:ℚ)=50022/100000 := by norm_num

theorem separation (a b c d : ℝ)
    (gap : 1/20 ≤ a-c) :
    (1/20)^2 ≤ (a-c)^2+(b-d)^2 := by
  have k : (1/20:ℝ)^2 ≤ (a-c)^2 := by
    apply sq_le_sq' <;> linarith
  nlinarith [sq_nonneg (b-d)]

theorem exact_loss (u v : ℝ)
    (a : u=v) : (u+(1-v))/2 = 1/2 := by linarith

theorem product (a b : ℝ) (h : a+b=1) : a-a^2=a*b := by
  rw [show b=1-a by linarith]
  ring

end Time477

#print axioms Time477.exchange
#print axioms Time477.vanishing
#print axioms Time477.mixed
#print axioms Time477.telescope
#print axioms Time477.weighted
#print axioms Time477.finite_window
#print axioms Time477.numerical
#print axioms Time477.separation
#print axioms Time477.exact_loss
#print axioms Time477.product
