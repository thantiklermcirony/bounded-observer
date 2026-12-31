import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside528.Archive

open Finset

theorem seats {n : ℕ} {R : Type} [Fintype R]
    (encode : (Fin n → Bool) → R)
    (read : R → Fin n → Bool)
    (works : ∀ x i, read (encode x) i=x i) :
    2^n ≤ Fintype.card R := by
  have hi : Function.Injective encode := by
    intro x y h
    funext i
    exact (works x i).symm.trans ((congrArg (fun z => read z i) h).trans (works y i))
  simpa using Fintype.card_le_of_injective encode hi

theorem split {I : Type} [Fintype I] (s w : I → ℝ) (joint cond : ℝ) :
    (∑ i, s i) - joint =
    ((∑ i, w i) - cond) + (∑ i, (s i-w i)) - (joint-cond) := by
  rw [sum_sub_distrib]
  ring

theorem redundancy {I : Type} [Fintype I] (r c : I → ℝ)
    (n h x y : ℝ) (chain : h=y+(∑ i, r i)-x)
    (nn : 0 ≤ y) (cap : x ≤ n) (lower : ∀ i, n-c i ≤ r i) :
    ((Fintype.card I : ℝ)-1)*n-(∑ i, c i) ≤ h := by
  have hu : (∑ i, (n-c i)) ≤ ∑ i, r i := sum_le_sum (fun i _ => lower i)
  rw [sum_sub_distrib,sum_const,card_univ,nsmul_eq_mul] at hu
  linarith

theorem reference {I : Type} [Fintype I] (d : I → ℝ)
    (n k f h : ℝ) (cost : f=k*(h+∑ i, d i))
    (nn : ∀ i, 0 ≤ d i) (pk : 0 ≤ k) (lo : n ≤ h) :
    k*n ≤ f := by
  rw [cost]
  exact mul_le_mul_of_nonneg_left (lo.trans (le_add_of_nonneg_right
    (sum_nonneg (fun i _ => nn i)))) pk

theorem leading (x z r a : ℝ) (root : z^2=4*(1-x)+x^2/4) :
    2*r*a*x*(1-(x/2+z)/2)*(2-x/2+z)=2*r*a*x^2 := by
  linear_combination -r*a*x*root

theorem ratio (x d z e r a : ℝ) (he : e=a*x)
    (gap : d*(2-x/2+z)=2*r*a*x^2) :
    2*r*e^2=a*d*(2-x/2+z) := by
  rw [he]
  linear_combination -a*gap

end Inside528.Archive

#print axioms Inside528.Archive.seats
#print axioms Inside528.Archive.split
#print axioms Inside528.Archive.redundancy
#print axioms Inside528.Archive.reference
#print axioms Inside528.Archive.leading
#print axioms Inside528.Archive.ratio
