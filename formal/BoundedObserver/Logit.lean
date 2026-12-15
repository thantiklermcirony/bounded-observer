import Mathlib
import BoundedObserver.Tactics
import BoundedObserver.Einstein
import BoundedObserver.Verdict

/-!
# The logit law on (0, 1)

Capstone v2.1, Theorem 7. On (0, 1), with the resting state at one half, the two-horizon law is
`p q / (p q + (1 - p)(1 - q))`: odds multiply, log-odds add. Read through `s = 2 p - 1` it is
Einstein composition. This is also how two independent pieces of evidence combine.

Main results:

* `padd_eq_eadd`: the logit law is Einstein composition in the chart `s = 2 p - 1`.
* `odds_padd`, `logit_padd`: odds multiply and log-odds add.
* `logit_chart`: the law is an instance of `Chart`, so it is lawful.
* `pcombine_mem`: no finite sequence of beliefs strictly between 0 and 1 combines to 0 or to 1.
  Certainty is not reached in finitely many steps.
-/

open Real

noncomputable section

namespace BoundedObserver

/-- The logit law: combine two beliefs, or two effects, on (0, 1). -/
def padd (p q : ℝ) : ℝ := p * q / (p * q + (1 - p) * (1 - q))

theorem padd_den_pos {p q : ℝ} (hp1 : 0 < p) (hp2 : p < 1) (hq1 : 0 < q) (hq2 : q < 1) :
    0 < p * q + (1 - p) * (1 - q) := by
  have h1 := mul_pos hp1 hq1
  have h2 := mul_pos (sub_pos.mpr hp2) (sub_pos.mpr hq2)
  linarith

theorem one_sub_padd {p q : ℝ} (h : p * q + (1 - p) * (1 - q) ≠ 0) :
    1 - padd p q = (1 - p) * (1 - q) / (p * q + (1 - p) * (1 - q)) := by
  unfold padd
  alg

theorem padd_pos {p q : ℝ} (hp1 : 0 < p) (hp2 : p < 1) (hq1 : 0 < q) (hq2 : q < 1) :
    0 < padd p q := by
  unfold padd
  exact div_pos (mul_pos hp1 hq1) (padd_den_pos hp1 hp2 hq1 hq2)

/-- Two beliefs short of certainty combine to a belief short of certainty. -/
theorem padd_lt_one {p q : ℝ} (hp1 : 0 < p) (hp2 : p < 1) (hq1 : 0 < q) (hq2 : q < 1) :
    padd p q < 1 := by
  have h := padd_den_pos hp1 hp2 hq1 hq2
  have e := one_sub_padd h.ne'
  have hpos : 0 < (1 - p) * (1 - q) / (p * q + (1 - p) * (1 - q)) :=
    div_pos (mul_pos (sub_pos.mpr hp2) (sub_pos.mpr hq2)) h
  linarith

/-- Capstone Theorem 7: the logit law is Einstein composition read through `s = 2 p - 1`. -/
theorem padd_eq_eadd {p q : ℝ} (hp1 : 0 < p) (hp2 : p < 1) (hq1 : 0 < q) (hq2 : q < 1) :
    2 * padd p q - 1 = eadd (2 * p - 1) (2 * q - 1) := by
  have h : p * q + (1 - p) * (1 - q) ≠ 0 := (padd_den_pos hp1 hp2 hq1 hq2).ne'
  have e : 1 + (2 * p - 1) * (2 * q - 1) = 2 * (p * q + (1 - p) * (1 - q)) := by ring
  have h2 : 1 + (2 * p - 1) * (2 * q - 1) ≠ 0 := by
    rw [e]
    exact mul_ne_zero two_ne_zero h
  unfold padd eadd
  alg

/-- Odds multiply. -/
theorem odds_padd {p q : ℝ} (hp1 : 0 < p) (hp2 : p < 1) (hq1 : 0 < q) (hq2 : q < 1) :
    padd p q / (1 - padd p q) = p / (1 - p) * (q / (1 - q)) := by
  have hD : p * q + (1 - p) * (1 - q) ≠ 0 := (padd_den_pos hp1 hp2 hq1 hq2).ne'
  have a : 1 - p ≠ 0 := (sub_pos.mpr hp2).ne'
  have b : 1 - q ≠ 0 := (sub_pos.mpr hq2).ne'
  rw [one_sub_padd hD]
  unfold padd
  alg

/-- Log-odds add: the logit is the rapidity of the logit law. -/
theorem logit_padd {p q : ℝ} (hp1 : 0 < p) (hp2 : p < 1) (hq1 : 0 < q) (hq2 : q < 1) :
    log (padd p q / (1 - padd p q)) = log (p / (1 - p)) + log (q / (1 - q)) := by
  have a : 0 < p / (1 - p) := div_pos hp1 (sub_pos.mpr hp2)
  have b : 0 < q / (1 - q) := div_pos hq1 (sub_pos.mpr hq2)
  rw [odds_padd hp1 hp2 hq1 hq2, log_mul a.ne' b.ne']

/-- The rapidity of the logit law is half the log-odds. -/
theorem rap_two_mul_sub_one {p : ℝ} (hp1 : 0 < p) (hp2 : p < 1) :
    rap (2 * p - 1) = log (p / (1 - p)) / 2 := by
  have h1 : (1 : ℝ) + (2 * p - 1) = 2 * p := by ring
  have h2 : (1 : ℝ) - (2 * p - 1) = 2 * (1 - p) := by ring
  have hq : (0 : ℝ) < 1 - p := sub_pos.mpr hp2
  unfold rap
  rw [h1, h2, log_mul two_ne_zero hp1.ne', log_mul two_ne_zero hq.ne', log_div hp1.ne' hq.ne']
  ring

/-- Capstone Theorem 7 as a verdict: the logit law on (0, 1) is lawful. Its chart is the Einstein
chart read through `s = 2 p - 1`. -/
theorem logit_chart : Chart (Set.Ioo (0 : ℝ) 1) padd (fun p => rap (2 * p - 1)) := by
  refine einstein_chart.transport (g := fun p => 2 * p - 1) ?_ ?_ ?_ ?_ ?_
  · intro a ha b hb
    exact ⟨padd_pos ha.1 ha.2 hb.1 hb.2, padd_lt_one ha.1 ha.2 hb.1 hb.2⟩
  · intro a ha
    have h1 : (0 : ℝ) < a := ha.1
    have h2 : a < 1 := ha.2
    show -1 < 2 * a - 1 ∧ 2 * a - 1 < 1
    constructor <;> linarith
  · intro a _ b _ hab
    show 2 * a - 1 < 2 * b - 1
    linarith
  · intro x hx
    have h1 : (-1 : ℝ) < x := hx.1
    have h2 : x < 1 := hx.2
    refine ⟨(x + 1) / 2, ⟨by linarith, by linarith⟩, ?_⟩
    show 2 * ((x + 1) / 2) - 1 = x
    ring
  · intro a ha b hb
    exact padd_eq_eadd ha.1 ha.2 hb.1 hb.2

/-- Combine a finite sequence of beliefs, starting from one half. -/
def pcombine (l : List ℝ) : ℝ := l.foldr padd (1 / 2)

theorem pcombine_nil : pcombine [] = 1 / 2 := rfl

theorem pcombine_cons (p : ℝ) (t : List ℝ) : pcombine (p :: t) = padd p (pcombine t) := rfl

/-- The saturation statement: no finite sequence of beliefs, each strictly between 0 and 1,
combines to 0 or to 1. -/
theorem pcombine_mem (l : List ℝ) (hl : ∀ p ∈ l, 0 < p ∧ p < 1) :
    0 < pcombine l ∧ pcombine l < 1 := by
  induction l with
  | nil =>
    rw [pcombine_nil]
    exact ⟨by norm_num, by norm_num⟩
  | cons p t ih =>
    have hp := hl p (List.mem_cons.mpr (Or.inl rfl))
    have ht : ∀ w ∈ t, 0 < w ∧ w < 1 := fun w hw => hl w (List.mem_cons.mpr (Or.inr hw))
    obtain ⟨h1, h2⟩ := ih ht
    rw [pcombine_cons]
    exact ⟨padd_pos hp.1 hp.2 h1 h2, padd_lt_one hp.1 hp.2 h1 h2⟩

end BoundedObserver
