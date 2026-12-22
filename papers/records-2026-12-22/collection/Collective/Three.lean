import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
Three readings of a fair hidden sign.

The one-reading law is μ and z is the posterior sign mean. Given the
sign ±1, a reading i has mass μ i * (1 ± z i). The fixed model keeps
the initial sign. The redraw model samples a new sign using only the
last reading. Both use conditionally independent draws.
-/

namespace Three

open Finset

noncomputable section

def fixed (x y z : ℝ) : ℝ := 1 + x*y + y*z + x*z

def redraw (x y z : ℝ) : ℝ := (1 + x*y) * (1 + y*z)

theorem fair_sign (x y z : ℝ) :
    ((1+x)*(1+y)*(1+z) + (1-x)*(1-y)*(1-z))/2 = fixed x y z := by
  unfold fixed
  ring

theorem one_redraw (x y : ℝ) :
    ((1+x)/2*(1+y) + (1-x)/2*(1-y)) = 1 + x*y := by ring

theorem difference (x y z : ℝ) :
    fixed x y z - redraw x y z = x*z*(1-y^2) := by
  unfold fixed redraw
  ring

theorem density_nonneg {x y z : ℝ} (hx : |x| ≤ 1) (hy : |y| ≤ 1) (hz : |z| ≤ 1) :
    0 ≤ fixed x y z ∧ 0 ≤ redraw x y z := by
  have h (t : ℝ) (ht : |t| ≤ 1) : 0 ≤ 1+t ∧ 0 ≤ 1-t := by
    obtain ⟨hl, hu⟩ := abs_le.mp ht
    constructor <;> linarith
  obtain ⟨a,b⟩ := h x hx
  obtain ⟨c,d⟩ := h y hy
  obtain ⟨e,f⟩ := h z hz
  rw [← fair_sign, redraw, ← one_redraw x y, ← one_redraw y z]
  constructor <;> positivity

variable {X : Type*} [Fintype X]

def law (μ z : X → ℝ) (F : ℝ → ℝ → ℝ → ℝ) (i j k : X) : ℝ :=
  μ i * μ j * μ k * F (z i) (z j) (z k)

def total (P : X → X → X → ℝ) : ℝ := ∑ i, ∑ j, ∑ k, P i j k

def gap (P Q : X → X → X → ℝ) : ℝ := total (fun i j k => |P i j k - Q i j k|)

def first (μ z : X → ℝ) : ℝ := ∑ i, μ i * |z i|

def second (μ z : X → ℝ) : ℝ := ∑ i, μ i * (z i)^2

variable {μ z : X → ℝ}

theorem linear_average (hμ : ∑ i, μ i = 1) (hz : ∑ i, μ i * z i = 0) (a b : ℝ) :
    (∑ i, μ i * (a + b*z i)) = a := by
  calc
    _ = ∑ i, (μ i * a + μ i * z i * b) := by
      exact sum_congr rfl (fun i _ => by ring)
    _ = a := by
      rw [sum_add_distrib, ← sum_mul, ← sum_mul, hμ, hz]
      ring

/-- The third reading sums out to the same pair distribution. -/
theorem pair_marginal (hμ : ∑ i, μ i = 1) (hz : ∑ i, μ i * z i = 0)
    (F : ℝ → ℝ → ℝ → ℝ) (hF : F = fixed ∨ F = redraw) (i j : X) :
    (∑ k, law μ z F i j k) = μ i * μ j * (1 + z i * z j) := by
  have lin : ∃ b : ℝ, ∀ t : ℝ, F (z i) (z j) t = 1 + z i*z j + b*t := by
    rcases hF with rfl | rfl
    · exact ⟨z i + z j, fun t => by unfold fixed; ring⟩
    · exact ⟨(1 + z i*z j)*z j, fun t => by unfold redraw; ring⟩
  obtain ⟨u, hu⟩ := lin
  simp only [law, hu, mul_assoc, ← mul_sum, linear_average hμ hz]

theorem normalized (hμ : ∑ i, μ i = 1) (hz : ∑ i, μ i * z i = 0)
    (F : ℝ → ℝ → ℝ → ℝ) (hF : F = fixed ∨ F = redraw) :
    total (law μ z F) = 1 := by
  simp only [total, pair_marginal hμ hz F hF, mul_assoc, ← mul_sum,
    linear_average hμ hz, mul_one, hμ]

theorem factor_gap (hμ : ∑ i, μ i = 1) (hp : ∀ i, 0 ≤ μ i)
    (hb : ∀ i, |z i| ≤ 1) :
    gap (law μ z fixed) (law μ z redraw) = first μ z ^ 2 * (1 - second μ z) := by
  have point (i j k : X) :
      |law μ z fixed i j k - law μ z redraw i j k| =
        (μ i * |z i|) * ((μ j - μ j * (z j)^2) * (μ k * |z k|)) := by
    have hy := sub_nonneg.mpr ((sq_le_one_iff_abs_le_one (z j)).mpr (hb j))
    unfold law
    rw [← mul_sub, difference]
    simp only [abs_mul, abs_of_nonneg (hp i), abs_of_nonneg (hp j), abs_of_nonneg (hp k),
      abs_of_nonneg hy]
    ring
  unfold gap total first second
  simp only [point, ← mul_sum, ← sum_mul, sum_sub_distrib, hμ]
  ring

theorem variance_bound (hμ : ∑ i, μ i = 1) (hp : ∀ i, 0 ≤ μ i) (z : X → ℝ) :
    first μ z ^ 2 ≤ second μ z := by
  have hv : 0 ≤ ∑ i, μ i * (|z i| - first μ z)^2 :=
    sum_nonneg fun i _ => mul_nonneg (hp i) (sq_nonneg _)
  have he : (∑ i, μ i * (|z i| - first μ z)^2) =
      second μ z - first μ z ^ 2 := by
    calc
      _ = ∑ i, (μ i * (z i)^2 - μ i * |z i| * (2*first μ z) + μ i * first μ z ^ 2) := by
        refine sum_congr rfl (fun i _ => ?_)
        rw [sub_sq, sq_abs]
        ring
      _ = _ := by
        rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, ← sum_mul, hμ]
        unfold first second
        ring
  exact sub_nonneg.mp (he ▸ hv)

theorem gap_bound (hμ : ∑ i, μ i = 1) (hp : ∀ i, 0 ≤ μ i) (hb : ∀ i, |z i| ≤ 1) :
    gap (law μ z fixed) (law μ z redraw) ≤ 1/4 := by
  rw [factor_gap hμ hp hb]
  have h := mul_le_mul_of_nonneg_left (variance_bound hμ hp z) (sq_nonneg (first μ z))
  nlinarith only [h, sq_nonneg (first μ z ^ 2 - 1/2)]

def score (P Q : X → X → X → ℝ) (pick : X → X → X → Bool) : ℝ :=
  total (fun i j k => if pick i j k then P i j k else Q i j k) / 2

def best (P Q : X → X → X → ℝ) : ℝ :=
  total (fun i j k => max (P i j k) (Q i j k)) / 2

theorem optimal (P Q : X → X → X → ℝ) :
    (∀ pick, score P Q pick ≤ best P Q) ∧ ∃ pick, score P Q pick = best P Q := by
  constructor
  · intro pick
    apply div_le_div_of_nonneg_right _ (by norm_num)
    unfold total
    refine sum_le_sum (fun i _ => sum_le_sum (fun j _ => sum_le_sum (fun k _ => ?_)))
    dsimp only
    split
    · exact le_max_left _ _
    · exact le_max_right _ _
  · refine ⟨fun i j k => decide (Q i j k ≤ P i j k), ?_⟩
    have pt (p q : ℝ) : (if decide (q ≤ p) then p else q) = max p q := by
      by_cases h : q ≤ p
      · simp [h]
      · simp [h, max_eq_right (le_of_not_ge h)]
    simp only [score, best, pt]

theorem best_formula {P Q : X → X → X → ℝ} (hp : total P = 1) (hq : total Q = 1) :
    best P Q = 1/2 + gap P Q / 4 := by
  have pt (p q : ℝ) : 2 * max p q = p + q + |p-q| := by
    rcases le_total p q with h | h
    · rw [max_eq_right h, abs_of_nonpos (sub_nonpos.mpr h)]
      ring
    · rw [max_eq_left h, abs_of_nonneg (sub_nonneg.mpr h)]
      ring
  have ht : 2 * total (fun i j k => max (P i j k) (Q i j k)) =
      total P + total Q + gap P Q := by
    simp only [gap, total, mul_sum, pt, sum_add_distrib]
  unfold best
  linarith only [hp, hq, ht]

/-- The Bayes success probability for two equally likely models on one
triple. The first-moment condition makes both laws normalized. -/
theorem success_bound (hμ : ∑ i, μ i = 1) (hp : ∀ i, 0 ≤ μ i)
    (hz : ∑ i, μ i * z i = 0) (hb : ∀ i, |z i| ≤ 1) :
    best (law μ z fixed) (law μ z redraw) ≤ 9/16 := by
  rw [best_formula (normalized hμ hz fixed (Or.inl rfl))
    (normalized hμ hz redraw (Or.inr rfl))]
  linarith only [gap_bound hμ hp hb]

def fair (_ : Bool) : ℝ := 1/2

def binary (b : Bool) : ℝ := if b then Real.sqrt (1/2) else -Real.sqrt (1/2)

/-- A binary channel attains the bound at constant posterior magnitude
one over the square root of two. -/
theorem sharp :
    (∑ i, fair i = 1) ∧ (∀ i, 0 ≤ fair i) ∧
    (∑ i, fair i * binary i = 0) ∧ (∀ i, |binary i| ≤ 1) ∧
    best (law fair binary fixed) (law fair binary redraw) = 9/16 := by
  have hμ : ∑ i, fair i = 1 := by norm_num [Fintype.sum_bool, fair]
  have hp : ∀ i, 0 ≤ fair i := fun _ => by norm_num [fair]
  have hz : ∑ i, fair i * binary i = 0 := by
    simp [fair, binary]
  have hs := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 1/2)
  have hb : ∀ i, |binary i| ≤ 1 := by
    intro i
    rw [← sq_le_one_iff_abs_le_one]
    cases i <;> simp only [binary, Bool.false_eq_true, ite_false, ite_true, neg_sq, hs] <;>
      norm_num
  refine ⟨hμ, hp, hz, hb, ?_⟩
  rw [best_formula (normalized hμ hz fixed (Or.inl rfl))
      (normalized hμ hz redraw (Or.inr rfl)), factor_gap hμ hp hb]
  have ha : first fair binary = Real.sqrt (1/2) := by
    simp [first, fair, binary, abs_of_nonneg (Real.sqrt_nonneg _)]
    ring
  have hq : second fair binary = 1/2 := by
    norm_num [second, Fintype.sum_bool, fair, binary, hs]
  rw [ha, hq, hs]
  norm_num

end

end Three

#print axioms Three.fair_sign
#print axioms Three.one_redraw
#print axioms Three.difference
#print axioms Three.density_nonneg
#print axioms Three.linear_average
#print axioms Three.pair_marginal
#print axioms Three.normalized
#print axioms Three.factor_gap
#print axioms Three.variance_bound
#print axioms Three.gap_bound
#print axioms Three.optimal
#print axioms Three.best_formula
#print axioms Three.success_bound
#print axioms Three.sharp
