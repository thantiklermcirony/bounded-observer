import BandEdge
noncomputable section
open Real LapPrice FiniteBill ClockFrame ReadingTime BandEdge
namespace Occupied

variable {n h R : ℕ} {ι : Type*} [Fintype ι] {X : ι → Space n}
  {q : ι → ℝ} {p : Fin n → ℝ} {t : ℝ}

def share (X : ι → Space n) (K : ℕ) (j : Fin n) :=
  (K:ℝ) * (∑ i, weight X i j)

theorem below (a : Device p X q h R t) (j : Fin n) :
    share X (h*R) j ≤ 1 := by
  have b := CyclicReads.bessel a.read (EuclideanSpace.single j 1)
  simp only [capture,Finset.sum_const,Finset.card_univ,Fintype.card_prod,
    Fintype.card_fin,nsmul_eq_mul] at b
  simpa only [share,PiLp.norm_single,norm_one,one_pow] using b

theorem norm (a : Device p X q h R t) (i : ι) :
    ∑ j, weight X i j = 1 :=
  probability X (by have z := a.read.start; rwa [ClockFrame.start] at z) i

theorem empty (a : Device p X q h R t) :
    ∑ j, (1 - share X (h*R) j) = (n:ℝ) - (↑(h*R : ℕ):ℝ)*Fintype.card ι := by
  rw [Finset.sum_sub_distrib]
  unfold share
  rw [← Finset.mul_sum,Finset.sum_comm]
  simp [norm a]

def domain (X : ι → Space n) (p : Fin n → ℝ) := ∑ i, exp (-average p X i)

theorem used (a : Device p X q h R t) :
    exp (price (h*R) t) * domain X p ≤ ∑ j, p j * share X (h*R) j := by
  have k := Nat.mul_pos a.read.period_pos a.read.turns_pos
  have kp : 0 < (↑(h*R : ℕ):ℝ) := by exact_mod_cast k
  have row (i : ι) : exp (price (h*R) t) * exp (-average p X i) ≤
      (↑(h*R : ℕ):ℝ) * ∑ j, p j * weight X i j := by
    have m := PhaseRead.moment a.read (weight X) _ t (spectrum _ _ _) i (average p X i)
    have l := applyCert _ _ _ (energy p X i) (weight X i) (Envelope.allSpectra k a.time _)
      (fun j => sq_nonneg _) (norm a i) (centered _ _ (norm a i)) m
    have z := mul_le_mul_of_nonneg_left (scale p (weight X i) a.pos (average p X i) _ l) kp.le
    rwa [PeriodCut.A,← mul_assoc,mul_div_cancel₀ _ kp.ne'] at z
  have sum := Finset.sum_le_sum (s:=Finset.univ) (fun i _ => row i)
  rw [← Finset.mul_sum,← Finset.mul_sum,Finset.sum_comm] at sum
  unfold domain share
  simp only [Finset.mul_sum,mul_left_comm (p _) (↑(h*R : ℕ):ℝ)]
  simp only [Finset.mul_sum] at sum
  exact sum

theorem reserve (a : Device p X q h R t) (u : ℝ) (hi : ∀ j, cost p j ≤ u) :
    exp (price (h*R) t) * domain X p +
      ((n:ℝ) - (↑(h*R : ℕ):ℝ)*Fintype.card ι) * exp (-u) ≤ 1 := by
  rw [← empty a,Finset.sum_mul]
  refine le_trans (add_le_add (used a) (le_refl _)) ?_
  rw [← Finset.sum_add_distrib]
  apply le_trans _ a.unit.le
  refine Finset.sum_le_sum fun j _ => ?_
  have l : exp (-u) ≤ p j := by
    have b := hi j
    unfold cost at b
    exact le_trans (exp_le_exp.mpr (show -u ≤ log (p j) by linarith)) (exp_log (a.pos j)).le
  linarith [mul_le_mul_of_nonneg_left l (sub_nonneg.mpr (below a j))]

end Occupied

#print axioms Occupied.below
#print axioms Occupied.norm
#print axioms Occupied.empty
#print axioms Occupied.used
#print axioms Occupied.reserve
