import Occupied
noncomputable section
open Real LapPrice FiniteBill ClockFrame ReadingTime BandEdge Occupied
namespace BlankCost

variable {n h R F : ℕ} {ι : Type*} [Fintype ι] {X : ι → Space n}
  {q : ι → ℝ} {p : Fin n → ℝ} {t b W : ℝ}

def partition (K F : ℕ) (t W : ℝ) :=
  exp (price K t) + F * exp (half K t - W)
def minimum (K F : ℕ) (t W : ℝ) := log (partition K F t W)

theorem pos (K F : ℕ) (t W : ℝ) : 0 < partition K F t W := by
  unfold partition
  positivity

theorem strict (K : ℕ) (f : 0 < F) (t W : ℝ) : price K t < minimum K F t W := by
  rw [minimum,← Real.exp_lt_exp,exp_log (pos _ _ _ _)]
  unfold partition
  exact lt_add_of_pos_right _ (by positivity)

structure Room (p : Fin n → ℝ) (X : ι → Space n) (q : ι → ℝ)
    (h R F : ℕ) (t b W : ℝ) : Prop where
  device : Device p X q h R t
  size : (h*R+F)*Fintype.card ι ≤ n
  window : ∀ j, b ≤ cost p j ∧ cost p j ≤ b+W

theorem lowerMean (a : Room p X q h R F t b W) (i : ι) :
    b + half (h*R) t ≤ average p X i :=
  (bracket a.device i b (b+W) (fun j _ => a.window j)).1

theorem width (a : Room p X q h R F t b W) : 2 * half (h*R) t ≤ W := by
  have ne : Nonempty ι := by
    by_contra! e
    have z := a.device.total
    simp at z
  obtain ⟨i⟩ := ne
  obtain ⟨x,y⟩ := bracket a.device i b (b+W) (fun j _ => a.window j)
  linarith

theorem extra (a : Room p X q h R F t b W) :
    (F:ℝ) * exp (half (h*R) t - W) * domain X p ≤
      ((n:ℝ) - (↑(h*R : ℕ):ℝ)*Fintype.card ι) * exp (-(b+W)) := by
  have size : ((↑(h*R : ℕ):ℝ) + F)*Fintype.card ι ≤ (n:ℝ) := by exact_mod_cast a.size
  calc
    _ ≤ ∑ _i : ι, (F:ℝ) * exp (-(b+W)) := by
      unfold domain
      rw [Finset.mul_sum]
      refine Finset.sum_le_sum fun i _ => ?_
      rw [mul_assoc,← exp_add]
      exact mul_le_mul_of_nonneg_left (exp_le_exp.mpr (by linarith [lowerMean a i])) (by positivity)
    _ ≤ _ := by
      rw [Finset.sum_const,Finset.card_univ,nsmul_eq_mul,← mul_assoc]
      exact mul_le_mul_of_nonneg_right (by linarith) (exp_pos _).le

theorem account (a : Room p X q h R F t b W) :
    partition (h*R) F t W * domain X p ≤ 1 := by
  rw [partition,add_mul]
  exact (add_le_add (le_refl _) (extra a)).trans
    (reserve a.device (b+W) (fun j => (a.window j).2))

theorem bound (a : Room p X q h R F t b W) :
    minimum (h*R) F t W ≤ bill q (average p X) := by
  apply logSum _ _ _ (pos _ _ _ _) a.device.state a.device.total
  rw [← Finset.mul_sum]
  exact account a

theorem allUsed (a : Room p X q h R F t b W)
    (e : minimum (h*R) F t W = bill q (average p X)) :
    exp (price (h*R) t) * domain X p = ∑ j, p j * share X (h*R) j := by
  have v := ExactSpend.full q _ _ (pos _ _ _ _) a.device.state a.device.total e
  rw [← Finset.mul_sum] at v
  have full : 1 ≤ (exp (price (h*R) t) + F * exp (half (h*R) t-W)) * domain X p := by
    exact v
  have strictCap : (∑ j, p j * share X (h*R) j) +
      ((n:ℝ) - (↑(h*R : ℕ):ℝ)*Fintype.card ι) * exp (-(b+W)) ≤ 1 := by
    rw [← empty a.device,Finset.sum_mul,← Finset.sum_add_distrib]
    apply le_trans _ a.device.unit.le
    refine Finset.sum_le_sum fun j _ => ?_
    have l : exp (-(b+W)) ≤ p j := by
      have y := (a.window j).2
      unfold cost at y
      exact le_trans (exp_le_exp.mpr (show -(b+W) ≤ log (p j) by linarith)) (exp_log (a.device.pos j)).le
    linarith [mul_le_mul_of_nonneg_left l (sub_nonneg.mpr (below a.device j))]
  rw [add_mul] at full
  exact le_antisymm (used a.device) (by linarith only [strictCap,extra a,full])

end BlankCost

#print axioms BlankCost.pos
#print axioms BlankCost.strict
#print axioms BlankCost.lowerMean
#print axioms BlankCost.width
#print axioms BlankCost.extra
#print axioms BlankCost.account
#print axioms BlankCost.bound
#print axioms BlankCost.allUsed
