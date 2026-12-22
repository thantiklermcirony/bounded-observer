import Envelope
noncomputable section
open Real TrigFit FitNodes PeriodCut FiniteBill ClockFrame ReadingTime LapPrice
namespace ExactSpend

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

theorem full (q μ : ι → ℝ) (W : ℝ) (w : 0 < W)
    (hq : ∀ i, 0 < q i) (n : ∑ i, q i = 1) (tight : log W = bill q μ) :
    1 ≤ ∑ i, W * exp (-μ i) := by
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
  unfold bill at tight
  linarith



theorem support {K : ℕ} {t : ℝ} (hk : 0 < K) (ht : 0 < t) (x w : κ → ℝ)
    (hw : ∀ j, 0 ≤ w j) (hs : ∑ j, w j = 1) (hc : ∑ j, w j * x j = 0)
    (hm : ∀ m : ℕ, 0 < m → m < K →
      (∑ j, w j * cos ((m:ℝ)*t*x j)) = 0 ∧ (∑ j, w j * sin ((m:ℝ)*t*x j)) = 0)
    (sat : A K t = ∑ j, w j * exp (-x j)) :
    ∀ j, 0 < w j → t*x j ∈ nodes K := by
  obtain ⟨p,u,v⟩ := Envelope.minorant hk ht
  have z : ∑ j, w j * wave K (re p) (im p) (t*x j) = 0 := by
    simp only [wave,Finset.mul_sum]
    rw [Finset.sum_comm]
    apply Finset.sum_eq_zero
    intro m a
    obtain ⟨l,r⟩ := Finset.mem_Ico.mp a
    obtain ⟨c,s⟩ := hm m l r
    simp only [← mul_assoc (m:ℝ) t, mul_add,Finset.sum_add_distrib, mul_left_comm (w _) (re p m),
      mul_left_comm (w _) (im p m), ← Finset.mul_sum,c,s,mul_zero,add_zero]
  have eq : ∑ j, w j * value p (t*x j) = ∑ j, w j * exp (-x j) := by
    rw [← sat]
    simp only [value,mul_add,Finset.sum_add_distrib,z,u,← mul_assoc (im p 0) t,
      mul_left_comm (w _) (im p 0 * t),← Finset.sum_mul,← Finset.mul_sum,hc,hs,one_mul,mul_zero,add_zero]
  have e (j : κ) : -(1/t)*(t*x j) = -x j := by field_simp
  have lower : ∀ j ∈ Finset.univ, w j * value p (t*x j) ≤ w j * exp (-x j) := by
    intro j _
    rw [← e j]
    exact mul_le_mul_of_nonneg_left (v _).1 (hw j)
  intro j hj
  apply (v _).2.mp
  rw [e]
  exact mul_left_cancel₀ hj.ne' ((Finset.sum_eq_sum_iff_of_le lower).mp eq j (Finset.mem_univ _))

variable {n h R : ℕ} {t : ℝ} {X : ι → Space n} {p : Fin n → ℝ} {q : ι → ℝ}

theorem table (a : Device p X q h R t) (i : ι) :
    (∑ j, weight X i j * exp (-energy p X i j)) * exp (-average p X i) =
      ∑ j, p j * weight X i j := by
  rw [Finset.sum_mul]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [mul_assoc,← exp_add,show -energy p X i j + -average p X i = log (p j) by
    unfold energy cost; ring,exp_log (a.pos j),mul_comm]

theorem tight (a : Device p X q h R t)
    (sat : price (h*R) t = bill q (average p X)) :
    ∀ i j, 0 < weight X i j → t * energy p X i j ∈ nodes (h*R) := by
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
  have w := full q (average p X) (exp (price (h*R) t)) (exp_pos _) a.state a.total
    (by rw [log_exp,sat])
  have e : ∑ i, A (h*R) t * exp (-average p X i) = ∑ i, ∑ j, p j * weight X i j := by
    refine le_antisymm (Finset.sum_le_sum d) (le_of_mul_le_mul_left ?_ kp)
    refine le_trans (packed _ _ _ a.read p a.pos a.unit) (le_trans w ?_)
    rw [Finset.mul_sum]
    simp only [A,← mul_assoc,mul_div_cancel₀ _ kp.ne',le_refl]
  intro i
  have u := (Finset.sum_eq_sum_iff_of_le d).mp e i (Finset.mem_univ _)
  rw [← table a i] at u
  exact support k a.time _ _ (fun j => sq_nonneg _) (norm i) (centered _ _ (norm i))
    (moments i) (mul_right_cancel₀ (exp_pos _).ne' u)

end ExactSpend

#print axioms ExactSpend.full
#print axioms ExactSpend.support
#print axioms ExactSpend.table
#print axioms ExactSpend.tight
