import Protocol
noncomputable section
open Real Matrix WordClock ClockFrame WeightTest PhaseBudget ClockRisk VisibleGap WindowRead Protocol
namespace DurationTest

theorem boundedPhase (s a b L : ℝ) (hl : |b-a| ≤ L) :
    ‖phase 1 s a - phase 1 s b‖^2 ≤ s^2*(2+L)*defect (b-a) := by
  rw [chord]
  have h : |sin (s*(b-a)/2)| ≤ |s*(b-a)/2| := Real.abs_sin_le_abs
  rw [abs_div,abs_of_pos (by norm_num : (0:ℝ)<2)] at h
  have z : 2*|sin (s*(b-a)/2)| ≤ |s*(b-a)| := by linarith
  apply (pow_le_pow_left₀ (by positivity) z 2).trans
  rw [sq_abs,mul_pow,mul_assoc]
  exact mul_le_mul_of_nonneg_left ((PhaseBudget.width _).trans
    (mul_le_mul_of_nonneg_right (by linarith) (good _))) (sq_nonneg _)

variable {n : ℕ} {p q H : Fin n → ℝ} {U : Mat n} {c d L : ℝ}

theorem boundedRisk (hp : ∀ i, 0 < p i) (law : ∀ i, H i = d - c*log (p i))
    (cap : ∀ i j, |cost q j - cost p i| ≤ L) (t : ℝ) :
    risk p H q U c d t ≤ ((c*t)^2*(2+L)) * mismatch p q U := by
  simp only [risk,mismatch,Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  apply Finset.sum_le_sum
  intro j _
  rw [entry law,norm_mul,norm_mul,normPhase,one_mul,mul_pow,← mul_assoc]
  rw [mul_left_comm ((c*t)^2*(2+L)),w]
  exact mul_le_mul_of_nonneg_left (boundedPhase _ _ _ _ (cap i j))
    (mul_nonneg (hp i).le (sq_nonneg _))

theorem linear (hp : ∀ i, 0 < p i) (law : ∀ i, H i = d - c*log (p i))
    (cap : ∀ i j, |cost q j - cost p i| ≤ L) {r e t : ℝ}
    (hr : 0 ≤ r) (hl : 0 ≤ L)
    (h : (max 0 e)^2 ≤ r * risk p H q U c d t) :
    e ≤ (|c*t| * √(r*(2+L))) * √(mismatch p q U) := by
  have a := h.trans (mul_le_mul_of_nonneg_left (boundedRisk hp law cap t) hr)
  have v := Real.le_sqrt_of_sq_le a
  rw [show r * ((c*t)^2*(2+L)*mismatch p q U) =
      ((c*t)^2*(r*(2+L)))*mismatch p q U by ring,
      Real.sqrt_mul (by positivity),Real.sqrt_mul (by positivity),Real.sqrt_sq_eq_abs] at v
  exact (le_max_right _ _).trans v

/-- The bound depends on total duration even for a very fine schedule. -/
theorem duration {m : ℕ} {w G : Fin m → ℝ} {Y : Mat m} {h d' a r : ℝ}
    (hp : ∀ i, 0 < p i) (hc : 0 < c) (law : ∀ i, H i = d - c*log (p i))
    (hw : ∀ i, 0 < w i) (hg : ∀ i, G i = d' - c*log (w i))
    (y : Y ≠ 0) (hh : 0 < h) (width : safe G h)
    (id : sumRate w Y c = 4*c*(a+mismatch p q U))
    (hl : 0 ≤ L) (cap : ∀ i j, |cost q j - cost p i| ≤ L)
    (err t : ℕ → ℝ) (hr : 0 ≤ r) (init : 2*(err 0)^2 ≤ a)
    (steps : ∀ i, (max 0 (err (i+1) - err i))^2 ≤ r * risk p H q U c d (t i))
    (k : ℕ) (nonneg : 0 ≤ err k) :
    (err k)^2 ≤ (1/2+(∑ i ∈ Finset.range k, |c*t i|)^2*(r*(2+L))) *
      (π * score w G Y h / (8*c*h)) := by
  have b : ∀ j : ℕ, err j ≤ err 0 + ((∑ i ∈ Finset.range j, |c*t i|) *
      √(r*(2+L))) * √(mismatch p q U) := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      rw [Finset.sum_range_succ]
      linarith only [ih, linear hp law cap hr hl (steps j)]
  have e := combine (WeightTest.nonneg hp q U) init nonneg (b k)
  rw [mul_pow,Real.sq_sqrt (by positivity : 0 ≤ r*(2+L))] at e
  exact e.trans (mul_le_mul_of_nonneg_left (budget hw hc hg y hh width id) (by positivity))

end DurationTest

#print axioms DurationTest.boundedPhase
#print axioms DurationTest.boundedRisk
#print axioms DurationTest.linear
#print axioms DurationTest.duration
