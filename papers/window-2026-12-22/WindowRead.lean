import FiniteLag
noncomputable section
open Real TwoSlopes VisibleGap WordClock LocalEcho FiniteLag
namespace WindowRead

variable {n : ℕ} {p H : Fin n → ℝ} {c d h W : ℝ} {Y : Mat n}

def score (p H : Fin n → ℝ) (Y : Mat n) (h : ℝ) :=
  (start p H Y h * back p H Y h).im / ((start p H Y 0).re * (back p H Y 0).re)

theorem product (law : ∀ i, H i = d - c * log (p i)) (Y : Mat n) (h : ℝ) :
    score p H Y h = moment (F p Y) (R p Y) (Z p) (c*h) := by
  rw [score,(static law Y).1,(static law Y).2,first law,second law,moment]
  simp only [Finset.sum_mul,Finset.mul_sum,Complex.im_sum,Finset.sum_div]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  rw [mul_mul_mul_comm,← Complex.exp_add,← Complex.ofReal_mul]
  have g : (↑(c*Z p i*h) : ℂ)*Complex.I + ↑(c*(-Z p) j*h)*Complex.I =
      ↑(c*h*(Z p i-Z p j))*Complex.I := by
    rw [Pi.neg_apply]
    push_cast
    ring
  rw [g,Complex.mul_im,Complex.ofReal_im,zero_mul,add_zero,Complex.ofReal_re,
    Complex.exp_ofReal_mul_I_im,F,R,div_mul_div_comm,div_mul_eq_mul_div]

def safe (H : Fin n → ℝ) (h : ℝ) :=
  ∃ W : ℝ, (∀ i j, |H i - H j| ≤ W) ∧ 4*h*W ≤ π

theorem shortEnough (law : ∀ i, H i = d - c * log (p i)) (v : 0 < h) (r : safe H h) :
    short (Z p) (c*h) := by
  obtain ⟨w,m,k⟩ := r
  intro i j
  have e : c*h*(Z p i - Z p j) = h*((H i.1-H i.2)-(H j.1-H j.2)) := by
    rw [Z,Z,law,law,law,law]
    ring
  rw [e,abs_mul,abs_of_pos v]
  have l := (abs_sub (H i.1-H i.2) (H j.1-H j.2)).trans
    (add_le_add (m i.1 i.2) (m j.1 j.2))
  linarith [mul_le_mul_of_nonneg_left l v.le]

theorem interval (hp : ∀ i, 0 < p i) (hc : 0 < c) (law : ∀ i, H i = d - c * log (p i))
    (y : Y ≠ 0) (v : 0 < h) (r : safe H h) :
    2/π * (h * sumRate p Y c) ≤ score p H Y h ∧
    score p H Y h ≤ h * sumRate p Y c := by
  obtain ⟨a,b⟩ := both hp y
  have q := box a b (detailed hp y) (mul_pos hc v).le (shortEnough law v r)
  rw [product law]
  have e : h * sumRate p Y c = c*h*(drift (F p Y) (Z p) + drift (R p Y) (-Z p)) := by
    unfold sumRate
    ring
  rwa [e]

theorem check (hp : ∀ i, 0 < p i) (hc : 0 < c) (law : ∀ i, H i = d - c * log (p i))
    (y : Y ≠ 0) (v : 0 < h) (r : safe H h) :
    0 ≤ score p H Y h ∧ (score p H Y h = 0 ↔ pureGap p Y) := by
  obtain ⟨l,u⟩ := interval hp hc law y v r
  obtain ⟨a,b,_⟩ := VisibleGap.test hp y hc
  have m := mul_nonneg (show (0:ℝ) ≤ 2/π by positivity) (mul_nonneg v.le a)
  refine ⟨m.trans l,⟨fun z => b.mp ?_,fun x => le_antisymm ?_ (m.trans l)⟩⟩
  · have r := le_antisymm (l.trans z.le) m
    exact (mul_eq_zero.mp ((mul_eq_zero.mp r).resolve_left (by positivity))).resolve_left v.ne'
  · rw [b.mpr x,mul_zero] at u
    exact u

end WindowRead

#print axioms WindowRead.product
#print axioms WindowRead.shortEnough
#print axioms WindowRead.interval
#print axioms WindowRead.check
