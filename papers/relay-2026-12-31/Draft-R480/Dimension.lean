import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! The generic rank formula implies a sharp loss of all correction scalars. -/
namespace Dimension480

theorem positive_iff (d D N r h : ℕ) (qd : 2 ≤ d) (qn : 1 ≤ N)
    (launch : r = min (d*N) D)
    (cons : h = min ((d^2-1)*N) (d*D)) :
    0 < d*r-h ↔ (d^2-1)*N < d*D := by
  have hq : 1 ≤ d^2 := by nlinarith
  have key : (d^2-1)*N + N = d*(d*N) := by
    calc
      _ = (d^2-1+1)*N := by ring
      _ = d*(d*N) := by rw [Nat.sub_add_cancel hq]; ring
  have le := Nat.mul_le_mul_left d (show r ≤ D by rw [launch]; exact min_le_right _ _)
  constructor
  · intro p
    by_contra! ge
    rw [cons, min_eq_right ge] at p
    omega
  · intro p
    rw [cons, min_eq_left (le_of_lt p),launch]
    rcases le_total (d*N) D with h1|h2
    · rw [min_eq_left h1]
      omega
    · rw [min_eq_right h2]
      omega

theorem balanced (a b c N D : ℕ) (h : a+b+c=D)
    (ab : a ≤ b) (bc : b ≤ c) (gap : c ≤ a+1) :
    (N+a-D)+(N+b-D)+(N+c-D) = 3*N-2*D := by omega

theorem qubit (N D : ℕ) :
    2 * min (2*N) D - min (3*N) (2*D) = min N (2*D-3*N) := by omega

theorem cutoff (d D N : ℕ) :
    (d^2-1)*N < d*D ↔ (d^2-1)*N + 1 ≤ d*D := by omega

theorem system (N : ℕ) (h : 0 < N) :
    0 < 2*min (2*N) 20 - min (3*N) 40 ↔ N ≤ 13 := by omega

theorem generic_width (d D N : ℕ) (hd : 2 ≤ d) (hD : 0 < D) :
    (d^2-1)*N < d*D ↔ N ≤ (d*D-1)/(d^2-1) := by
  have g : 0 < d^2-1 := by
    have : 1 < d^2 := by nlinarith
    omega
  have p := Nat.mul_pos (show 0 < d by omega) hD
  rw [Nat.le_div_iff_mul_le g, Nat.mul_comm N]
  omega

theorem certainty (d m N : ℕ) (hd : 2 ≤ d) (hm : 0 < m)
    (rank : d * min N m ≤ m) : d*N ≤ m := by
  by_cases h : N ≤ m
  · rwa [min_eq_left h] at rank
  · rw [min_eq_right (by omega : m ≤ N)] at rank
    nlinarith

end Dimension480

#print axioms Dimension480.positive_iff
#print axioms Dimension480.balanced
#print axioms Dimension480.qubit
#print axioms Dimension480.cutoff
#print axioms Dimension480.system
#print axioms Dimension480.generic_width
#print axioms Dimension480.certainty
