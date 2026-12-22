import Mathlib
namespace PairedControl

-- Product tangency makes the two index reversals odd, hence the
-- swap of the two tensor coordinates even. Covariance makes it odd.
theorem missingBlock {I : Type} (M : I → I → I → I → ℝ)
    (left : ∀ i j k l, M i j k l = -M k j i l)
    (right : ∀ i j k l, M i j k l = -M i l k j)
    (cov : ∀ i j k l, M i j k l = -M k l i j)
    (i j k l : I) : M i j k l = 0 := by
  linarith [left i j k l, right k j i l, cov i j k l]

theorem forbidden (x y : ℝ) (a : 0 ≤ (x-y)/4) (b : 0 ≤ (y-x)/4) :
    x = y := by linarith

-- Second derivative bounds at the two zero probabilities.
theorem rates (a b : ℝ) (pa : 0 < a) (pb : 0 < b)
    (h₁ : 0 ≤ (b^2-a^2)/4) (h₂ : 0 ≤ (a^2-b^2)/4) : a = b := by
  have eq : a^2=b^2 := by linarith
  nlinarith

-- If the conditional spectator vectors have bounded norm, equality
-- of their projections with the probabilities holds outcome by outcome.
theorem saturation {ι : Type} [Fintype ι] (p v : ι → ℝ)
    (h : ∀ i, v i ≤ p i) (sum : ∑ i, v i = ∑ i, p i) :
    ∀ i, v i = p i := by
  intro i
  by_contra bad
  have strict : ∑ i, v i < ∑ i, p i := by
    apply Finset.sum_lt_sum (fun j _ => h j)
    exact ⟨i,Finset.mem_univ _, lt_of_le_of_ne (h i) bad⟩
  linarith

-- Use the three coordinate axes to test the even part of
-- the spectator output. (b·e_i)e_i must be constant.
theorem spectator (b₁ b₂ b₃ x y z : ℝ)
    (h₁ : (b₁,(0:ℝ),(0:ℝ))=(x,y,z))
    (h₂ : ((0:ℝ),b₂,(0:ℝ))=(x,y,z))
    (h₃ : ((0:ℝ),(0:ℝ),b₃)=(x,y,z)) :
    b₁=0 ∧ b₂=0 ∧ b₃=0 := by
  simp only [Prod.mk.injEq] at h₁ h₂ h₃
  exact ⟨h₁.1.trans h₂.1.symm,h₂.2.1.trans h₁.2.1.symm,h₃.2.2.trans h₁.2.2.symm⟩

#print axioms missingBlock
#print axioms forbidden
#print axioms rates
#print axioms saturation
#print axioms spectator
end PairedControl
