import OddsLaw
noncomputable section
open Real LapPrice FiniteBill NodeAverage ClockFrame ReadingTime
namespace BandEdge

def half (K : ℕ) (t : ℝ) := ((K:ℝ) - 1)*π/((K:ℝ)*t)

variable {K : ℕ} {t : ℝ} {κ : Type*} [Fintype κ]

def nulls (K : ℕ) (t : ℝ) (w x : κ → ℝ) :=
  ∀ m : ℕ, 0 < m → m < K →
    (∑ j, w j * cos ((m:ℝ)*t*x j)) = 0 ∧ (∑ j, w j * sin ((m:ℝ)*t*x j)) = 0

set_option maxHeartbeats 480000 in
theorem edge (hk : 0 < K) (ht : 0 < t) (w x : κ → ℝ)
    (hw : ∀ j, 0 ≤ w j) (hs : ∑ j, w j = 1) (hc : ∑ j, w j * x j = 0)
    (hm : nulls K t w x) (b : ℝ) (hb : ∀ j, w j ≠ 0 → -x j ≤ b) :
    half K t ≤ b := by
  have kp : 0 < (K:ℝ) := by exact_mod_cast hk
  by_contra! bad
  obtain ⟨s,g⟩ := exists_nat_gt ((|log (K:ℝ)|+1)/(half K t-b))
  have ps : 0 < (s:ℝ) := lt_trans (div_pos (by positivity) (by linarith)) g
  have key := (div_lt_iff₀ (by linarith : 0 < half K t-b)).mp g
  have vc : ∑ j, w j * (s*x j) = 0 := by
    simp only [mul_left_comm (w _) (s:ℝ), ← Finset.mul_sum, hc, mul_zero]
  have vm : nulls K (t/s) w (fun j => (s:ℝ)*x j) := by
    intro m l r
    have e (j : κ) : (m:ℝ)*(t/s)*(s*x j) = m*t*x j := by field_simp
    simpa only [e] using hm m l r
  have ht' : 0 < t/s := by positivity
  have z := applyCert _ _ _ _ w (Envelope.allSpectra hk ht' _) hw hs vc vm
  have upper : (∑ j, w j * exp (-(s*x j))) ≤ exp (s*b) := by
    calc
      _ ≤ ∑ j, w j * exp (s*b) := by
        refine Finset.sum_le_sum fun j _ => ?_
        by_cases u : w j = 0
        · simp [u]
        exact mul_le_mul_of_nonneg_left (exp_le_exp.mpr (by
          nlinarith only [mul_le_mul_of_nonneg_left (hb j u) ps.le])) (hw j)
      _ = _ := by rw [← Finset.sum_mul,hs,one_mul]
  have floor : exp (s * half K t) ≤ exp (price K (t/s)) := by
    rw [← Coefficients.total hk ht']
    let j : Fin K := ⟨0,hk⟩
    have eq : (s:ℝ)*half K t = -(1/(t/s))*node K j := by
      simp only [half,node,j,Nat.cast_zero]
      field_simp
      ring
    rw [eq]
    exact Finset.single_le_sum (f:=fun i => exp (-(1/(t/s))*node K i)) (fun i _ => (exp_pos _).le) (Finset.mem_univ j)
  have a := le_trans z upper
  unfold PeriodCut.A at a
  have e := le_trans floor ((div_le_iff₀ kp).mp a)
  have v : exp (s * half K t) ≤ exp (s*b + log K) := by
    rw [exp_add,exp_log kp]
    exact e
  linarith [exp_le_exp.mp v,le_abs_self (log (K:ℝ))]

theorem reflect (w x : κ → ℝ) (hm : nulls K t w x) :
    nulls K t w (fun j => -x j) := by
  intro m u v
  simp only [mul_neg,cos_neg,sin_neg,Finset.sum_neg_distrib,(hm m u v).1,(hm m u v).2,
    neg_zero,and_self]

variable {n h R : ℕ} {ι : Type*} [Fintype ι] {X : ι → Space n} {q : ι → ℝ} {p : Fin n → ℝ}

theorem bracket (a : Device p X q h R t) (i : ι) (b u : ℝ)
    (bounds : ∀ j, weight X i j ≠ 0 → b ≤ cost p j ∧ cost p j ≤ u) :
    b + half (h*R) t ≤ average p X i ∧ average p X i + half (h*R) t ≤ u := by
  have norm := probability X (by have z := a.read.start; rwa [ClockFrame.start] at z) i
  have hc : ∑ j, weight X i j * energy p X i j = 0 := centered _ _ norm
  have hm : nulls (h*R) t (weight X i) (energy p X i) :=
    PhaseRead.moment a.read (weight X) _ t (spectrum _ _ _) i (average p X i)
  have k := Nat.mul_pos a.read.period_pos a.read.turns_pos
  have lo := edge k a.time _ _ (fun j => sq_nonneg _) norm hc hm (average p X i - b)
    (by intro j jh; unfold energy; linarith [(bounds j jh).1])
  have hi := edge k a.time (weight X i) (fun j => -energy p X i j) (fun j => sq_nonneg _) norm
    (by simp only [mul_neg,Finset.sum_neg_distrib,hc,neg_zero]) (reflect _ _ hm) (u - average p X i)
    (by intro j jh; unfold energy; linarith [(bounds j jh).2])
  constructor <;> linarith

end BandEdge

#print axioms BandEdge.edge
#print axioms BandEdge.reflect
#print axioms BandEdge.bracket
