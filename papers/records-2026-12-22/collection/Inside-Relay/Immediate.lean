import BlankCost
noncomputable section
open Real FitNodes PeriodCut FiniteBill ClockFrame ReadingTime LapPrice BlankCost Occupied
namespace Immediate
variable {n h R F : ℕ} {ι : Type*} [Fintype ι] {X : ι → Space n}
  {q : ι → ℝ} {p : Fin n → ℝ} {t b W : ℝ}

theorem contact (room : Room p X q h R F t b W)
    (sat : minimum (h*R) F t W = bill q (average p X)) :
    ∀ i j, 0 < weight X i j → t * energy p X i j ∈ nodes (h*R) := by
  have a := room.device
  have k := Nat.mul_pos a.read.period_pos a.read.turns_pos
  have kp : 0 < ((h*R : ℕ) : ℝ) := by exact_mod_cast k
  have norm := probability X (by have u := a.read.start; rwa [ClockFrame.start] at u)
  have moments (i : ι) := PhaseRead.moment a.read (weight X) _ t (spectrum _ _ _) i (average p X i)
  have l : ∀ i, A (h*R) t ≤ ∑ j, weight X i j * exp (-energy p X i j) := by
    intro i
    exact applyCert _ _ _ _ _ (Envelope.allSpectra k a.time _) (fun j => sq_nonneg _)
      (norm i) (centered _ _ (norm i)) (moments i)
  have d : ∀ i ∈ Finset.univ, A (h*R) t * exp (-average p X i) ≤ ∑ j, p j * weight X i j :=
    fun i _ => scale _ _ a.pos _ _ (l i)
  have z := allUsed room sat
  have e : ∑ i, A (h*R) t * exp (-average p X i) = ∑ i, ∑ j, p j * weight X i j := by
    apply mul_left_cancel₀ kp.ne'
    rw [← Finset.mul_sum,← mul_assoc, A,mul_div_cancel₀ _ kp.ne']
    change exp (price (h*R) t) * domain X p = _
    rw [z,Finset.sum_comm (s:=Finset.univ) (t:=Finset.univ)]
    unfold share
    simp only [Finset.mul_sum,mul_left_comm (p _) (↑(h*R : ℕ):ℝ)]
  intro i
  have u := (Finset.sum_eq_sum_iff_of_le d).mp e i (Finset.mem_univ _)
  rw [← ExactSpend.table a i] at u
  exact ExactSpend.support k a.time _ _ (fun j => sq_nonneg _) (norm i) (centered _ _ (norm i))
    (moments i) (mul_right_cancel₀ (exp_pos _).ne' u)


def Grid (p : Fin n → ℝ) (X : ι → Space n) (K : ℕ) (t : ℝ) :=
  ∀ i j, 0 < weight X i j → t * energy p X i j ∈ nodes K

theorem sign {x : ℝ} (a : -π < x) (c : x < π) (z : x ≠ 0) : 0 < x * sin x := by
  rcases lt_or_gt_of_ne z with l|r
  · have u := sin_pos_of_pos_of_lt_pi (neg_pos.mpr l) (by linarith)
    rw [sin_neg] at u
    exact mul_pos_of_neg_of_neg l (by linarith)
  · exact mul_pos r (sin_pos_of_pos_of_lt_pi r c)

def slopeTest (p : Fin n → ℝ) (t : ℝ) (X : ι → Space n) (i : ι) :=
  ∑ j, weight X i j * ((t*energy p X i j) * sin (t*energy p X i j))

theorem direct (room : Room p X q h R F t b W) (k : 1 < h*R)
    (sat : Grid p X (h*R) t) (i : ι) :
    0 < slopeTest p t X i := by
  have a := room.device
  have h1 := (PhaseRead.moment a.read (weight X) _ t (spectrum _ _ _)
    i (average p X i) 1 Nat.one_pos k).1
  rw [Nat.cast_one,one_mul] at h1
  have e : ∃ j, 0 < weight X i j ∧ t*energy p X i j ≠ 0 := by
    by_contra! z
    have c : ∑ j, weight X i j * cos (t * energy p X i j) = ∑ j, weight X i j := by
      refine Finset.sum_congr rfl fun j _ => ?_
      rcases (show 0 ≤ weight X i j from sq_nonneg _).eq_or_lt with u|v
      · rw [← u,zero_mul]
      · rw [z j v,cos_zero,mul_one]
    unfold energy at c
    rw [h1,norm a i] at c
    exact zero_ne_one c
  have pos (j : Fin n) (w : 0 < weight X i j) (u : t*energy p X i j ≠ 0) :
      0 < weight X i j * ((t*energy p X i j) * sin (t*energy p X i j)) := by
    obtain ⟨m,_,v⟩ := Finset.mem_image.mp (sat i j w)
    have y := NodeAverage.interior (h*R) m
    rw [v] at y
    exact mul_pos w (sign y.1 y.2 u)
  unfold slopeTest
  apply Finset.sum_pos'
  · intro j _
    rcases (show 0 ≤ weight X i j from sq_nonneg _).eq_or_lt with u|v
    · simp [← u]
    by_cases r : t*energy p X i j = 0
    · simp [r]
    exact (pos j v r).le
  · obtain ⟨j,w,u⟩ := e
    exact ⟨j,Finset.mem_univ _,pos j w u⟩

theorem excess (room : Room p X q h R F t b W) (k : 1 < h*R) (i : ι)
    (silent : slopeTest p t X i = 0) :
    minimum (h*R) F t W < bill q (average p X) :=
  lt_of_le_of_ne (bound room) fun sat => (direct room k (contact room sat) i).ne silent.symm

end Immediate

#print axioms Immediate.contact
#print axioms Immediate.sign
#print axioms Immediate.direct
#print axioms Immediate.excess
