import Capacity

noncomputable section
open Metric RealInnerProductSpace

namespace Precision

variable (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]

/-- Every sufficiently long finite list of unit vectors in a fixed finite
space has a high-overlap pair, even when each list is newly designed. -/
theorem close_pair (c : ℝ) (hc : c < 1) :
    ∃ L : ℕ, ∀ u : Fin L → E, (∀ i, ‖u i‖ = 1) →
      ∃ i j, i < j ∧ c < ⟪u i, u j⟫ := by
  classical
  let _ := FiniteDimensional.proper ℝ E
  let d := Real.sqrt (2 - 2*c)
  have hd : 0 < d := Real.sqrt_pos.mpr (by linarith)
  have sq : d ^ 2 = 2 - 2*c := Real.sq_sqrt (by linarith)
  obtain ⟨t,_,fin,h⟩ := (isCompact_sphere (0 : E) 1).finite_cover_balls (half_pos hd)
  let _ := fin.fintype
  refine ⟨Fintype.card t + 1,?_⟩
  intro u hu
  have cover (i) : ∃ y : t, dist (u i) (y : E) < d/2 := by
    have inS : u i ∈ sphere (0 : E) 1 := by rw [mem_sphere,dist_zero_right,hu]
    obtain ⟨z,hz,a⟩ := Set.mem_iUnion₂.mp (h inS)
    exact ⟨⟨z,hz⟩,mem_ball.mp a⟩
  choose g hg using cover
  obtain ⟨i,j,diff,same⟩ := Fintype.exists_ne_map_eq_of_card_lt g (by simp)
  have high (i j) (e : g i = g j) : c < ⟪u i, u j⟫ := by
    have s := hg i
    rw [e] at s
    have a := dist_triangle_right (u i) (u j) (g j : E)
    have b : dist (u i) (u j) < d := by linarith [hg j]
    rw [dist_eq_norm] at b
    have p := pow_lt_pow_left₀ b (norm_nonneg _) (show 2 ≠ 0 by decide)
    rw [norm_sub_sq_real,hu,hu,sq] at p
    linarith
  rcases diff.lt_or_gt with a|a
  · exact ⟨i,j,a,high i j same⟩
  · exact ⟨j,i,a,high j i same.symm⟩

/-- An exponentially decaying overlap cannot be approximated to error
strictly below one on every interval of arbitrarily long histories. The
bound only needs the real overlap from one decaying input direction. -/
theorem eventually_fails (r ε : ℝ) (hr : 0 ≤ r) (hr' : r < 1) (he : ε < 1) :
    ∃ L : ℕ, ∀ u : ℕ → E, (∀ i ≤ L, ‖u i‖ = 1) →
      ∃ i j, i < j ∧ j ≤ L ∧ ε + r^(j-i) < ⟪u i, u j⟫ := by
  obtain ⟨k,hk⟩ := exists_pow_lt_of_lt_one (show 0 < 1-ε by linarith) hr'
  let s := k+1
  have hs : 0 < s := Nat.succ_pos _
  obtain ⟨N,b⟩ := close_pair E (ε + r^k) (by linarith)
  refine ⟨s*N,?_⟩
  intro u hu
  obtain ⟨i,j,lt,h⟩ := b (fun i => u (s*i.val)) (fun i =>
    hu _ (Nat.mul_le_mul_left s i.isLt.le))
  have step := Nat.mul_le_mul_left s (show i.val+1 ≤ j.val from lt)
  rw [Nat.mul_add,mul_one] at step
  refine ⟨s*i.val,s*j.val,by omega,Nat.mul_le_mul_left s j.isLt.le,?_⟩
  exact lt_of_le_of_lt (add_le_add_right
    (pow_le_pow_of_le_one hr hr'.le (show k ≤ s*j.val - s*i.val by omega)) _) h

end Precision

#print axioms Precision.close_pair
#print axioms Precision.eventually_fails
