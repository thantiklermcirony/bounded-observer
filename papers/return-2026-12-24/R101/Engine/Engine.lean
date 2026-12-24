import Mathlib

namespace BO101.Engine
open Finset
noncomputable section

theorem spectral (r : ℕ → ℝ) (s : ℝ) (gap : ∀ n, s ≤ r (n+1)-r n) (N : ℕ) :
    r 0+N*s ≤ r N := by
  induction N with
  | zero => simp
  | succ n ih => push_cast; linarith [gap n]

theorem tight (r : ℕ → ℝ) (s : ℝ) (gap : ∀ n, s ≤ r (n+1)-r n)
    (N : ℕ) (e : r N=r 0+N*s) (i : ℕ) (hi : i ≤ N) :
    r i=r 0+i*s := by
  have a := spectral r s gap i
  have b := spectral (fun j => r (i+j)) s (fun n => gap (i+n)) (N-i)
  rw [add_zero,Nat.add_sub_of_le hi,Nat.cast_sub hi] at b
  linarith

theorem spend (peak : ℝ) (load : 2+7 ≤ peak) : 81 ≤ peak^2 := by
  nlinarith

theorem read :
    ((2:ℝ)*(913/1250)+17/25)/3=446/625 := by norm_num

theorem window (done : ℝ) (ready : 1-(7/200:ℝ)^2 ≤ done) :
    89/125 + (9073/12500000:ℝ) ≤ (446/625)*done := by
  linarith

theorem no_two_local (K : Matrix (Fin 3) (Fin 3) ℝ)
    (a : K 0 1 ≠ 0) (b : K 1 2 ≠ 0) (z : K 0 2=0) :
    (K*K) 0 2 ≠ 0 := by
  simp [Matrix.mul_apply,Fin.sum_univ_succ,z,a,b]

#print axioms spectral
#print axioms tight
#print axioms spend
#print axioms read
#print axioms window
#print axioms no_two_local
end
end BO101.Engine
