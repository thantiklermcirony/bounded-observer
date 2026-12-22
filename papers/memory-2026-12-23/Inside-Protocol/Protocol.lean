import WindowLaw
noncomputable section
open Real WordClock WeightTest PhaseBudget ClockRisk VisibleGap WindowRead
namespace Protocol

/-- The full experiment is compared to its prediction without conditioning
    on any one branch. r is the ideal preparation overhead at each wait. -/
def burden (r t : ℕ → ℝ) (c : ℝ) (k : ℕ) :=
  ∑ i ∈ Finset.range k, √(r i * factor (c*t i))

theorem accumulate (err r t : ℕ → ℝ) (c b : ℝ) (hb : 0 ≤ b)
    (stepwise : ∀ i, err (i+1) ≤ err i + √(r i * factor (c*t i) * b))
    (k : ℕ) : err k ≤ err 0 + burden r t c k * √b := by
  induction k with
  | zero => simp [burden]
  | succ k ih =>
    have e : burden r t c (k+1) = burden r t c k + √(r k * factor (c*t k)) := by
      simp [burden, Finset.sum_range_succ]
    have x := stepwise k
    rw [Real.sqrt_mul' _ hb] at x
    rw [e,add_mul,← add_assoc]
    exact x.trans (add_le_add_left ih _)

theorem combine {a b x s z : ℝ} (hb : 0 ≤ b) (init : 2*x^2 ≤ a)
    (hz : 0 ≤ z) (h : z ≤ x + s*√b) :
    z^2 ≤ (1/2+s^2)*(a+b) := by
  apply (pow_le_pow_left₀ hz h 2).trans
  calc
    _ ≤ (1/2+s^2)*(2*x^2+b) := by
      have eq : (1/2+s^2)*(2*x^2+b) - (x+s*√b)^2 = (√b-2*x*s)^2/2 := by
        rw [show (x+s*√b)^2=x^2+2*x*s*√b+s^2*(√b)^2 by ring,
          show (√b-2*x*s)^2=(√b)^2-4*x*s*√b+4*x^2*s^2 by ring,Real.sq_sqrt hb]
        ring
      exact sub_nonneg.mp (eq.symm ▸ (by positivity : 0 ≤ (√b-2*x*s)^2/2))
    _ ≤ _ := mul_le_mul_of_nonneg_left (add_le_add_left init _) (by positivity)

variable {n : ℕ} {p q H : Fin n → ℝ} {U : Mat n} {c d : ℝ}

theorem transfer (hp : ∀ i, 0 < p i) (law : ∀ i, H i = d - c*log (p i))
    {t r e : ℝ} (hr : 0 ≤ r) (h : e^2 ≤ r * risk p H q U c d t) :
    e ≤ √(r * factor (c*t) * mismatch p q U) := by
  apply Real.le_sqrt_of_sq_le
  rw [mul_assoc]
  exact h.trans (mul_le_mul_of_nonneg_left (ClockRisk.stable hp law t) hr)

/-- A finite wait on the doubled system bounds the entropy budget,
    given the independently derived relation between its slope and that budget. -/
theorem budget {m : ℕ} {w G : Fin m → ℝ} {Y : Mat m} {h d' a b : ℝ}
    (hw : ∀ i, 0 < w i) (hc : 0 < c) (hg : ∀ i, G i = d' - c*log (w i))
    (y : Y ≠ 0) (hh : 0 < h) (width : safe G h)
    (id : sumRate w Y c = 4*c*(a+b)) :
    a+b ≤ π * score w G Y h / (8*c*h) := by
  have f := (WindowRead.interval hw hc hg y hh width).1
  rw [id,div_mul_eq_mul_div] at f
  have j := (div_le_iff₀ Real.pi_pos).mp f
  apply (le_div_iff₀ (by positivity : 0 < 8*c*h)).mpr
  linarith only [j]

/-- The probability-distance and preparation comparisons are explicit inputs.
    The proof combines them with the R14 and R15 scalar estimates. -/
theorem forecast {m : ℕ} {w G : Fin m → ℝ} {Y : Mat m} {h d' a : ℝ}
    (hp : ∀ i, 0 < p i) (hc : 0 < c) (law : ∀ i, H i = d - c*log (p i))
    (hw : ∀ i, 0 < w i) (hg : ∀ i, G i = d' - c*log (w i))
    (y : Y ≠ 0) (hh : 0 < h) (width : safe G h)
    (id : sumRate w Y c = 4*c*(a+mismatch p q U))
    (err r t : ℕ → ℝ) (hr : ∀ i, 0 ≤ r i) (init : 2*(err 0)^2 ≤ a)
    (steps : ∀ i, (max 0 (err (i+1) - err i))^2 ≤ r i * risk p H q U c d (t i))
    (k : ℕ) (nonneg : 0 ≤ err k) :
    (err k)^2 ≤ (1/2+(burden r t c k)^2)*(π * score w G Y h / (8*c*h)) := by
  have hb := WeightTest.nonneg hp q U
  have st : ∀ i, err (i+1) ≤ err i + √(r i * factor (c*t i) * mismatch p q U) := by
    intro i
    linarith only [transfer hp law (hr i) (steps i), le_max_right (0:ℝ) (err (i+1)-err i)]
  have e := combine hb init nonneg (accumulate err r t c _ hb st k)
  exact e.trans (mul_le_mul_of_nonneg_left (budget hw hc hg y hh width id) (by positivity))

end Protocol

#print axioms Protocol.accumulate
#print axioms Protocol.combine
#print axioms Protocol.transfer
#print axioms Protocol.budget
#print axioms Protocol.forecast
