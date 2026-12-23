import Mathlib
import BoundedObserver.Tactics
import BoundedObserver.Law

/-!
# The two-horizon law on (-1, 1)

Capstone v2.1: Theorem 1 (the horizon theorem) and Theorem 9 (the present is the sum of the past)
for the Einstein composition `(x + y) / (1 + x y)`, with Proposition 6 (in one dimension, order is
forgotten). The rapidity is the inverse hyperbolic tangent, written with logarithms.

Main results:

* `eadd_lt_one`, `neg_one_lt_eadd`: two states inside (-1, 1) combine to a state inside (-1, 1).
* `rap_eadd`: rapidity is additive.
* `rap_surjective`, `rap_lt_rap`: every real number is the rapidity of a state strictly inside the
  interval, so both ends sit at infinite rapidity.
* `combine_mem_and_rap`: no finite sequence of changes reaches either end, and the rapidity of the
  result is the sum of the rapidities.
* `combine_perm`: the result does not depend on the order of the changes.
* `einstein_chart`: the law is an instance of `Chart`.
-/

open Real

noncomputable section

namespace BoundedObserver

/-- Einstein composition. -/
def eadd (x y : ℝ) : ℝ := (x + y) / (1 + x * y)

/-- Rapidity, the additive coordinate of `eadd` (the inverse hyperbolic tangent). -/
def rap (x : ℝ) : ℝ := (log (1 + x) - log (1 - x)) / 2

/-- The inverse of `rap` (the hyperbolic tangent, written with one exponential). -/
def unrap (θ : ℝ) : ℝ := (exp (2 * θ) - 1) / (exp (2 * θ) + 1)

theorem one_add_mul_pos {x y : ℝ} (hx1 : -1 < x) (hx2 : x < 1) (hy1 : -1 < y) (hy2 : y < 1) :
    0 < 1 + x * y := by
  nlinarith [mul_pos (by linarith : (0 : ℝ) < 1 + x) (by linarith : (0 : ℝ) < 1 + y),
    mul_pos (by linarith : (0 : ℝ) < 1 - x) (by linarith : (0 : ℝ) < 1 - y)]

theorem one_sub_eadd {x y : ℝ} (h : 1 + x * y ≠ 0) :
    1 - eadd x y = (1 - x) * (1 - y) / (1 + x * y) := by
  unfold eadd
  alg

theorem one_add_eadd {x y : ℝ} (h : 1 + x * y ≠ 0) :
    1 + eadd x y = (1 + x) * (1 + y) / (1 + x * y) := by
  unfold eadd
  alg

/-- The upper horizon is not reached by combining two states. -/
theorem eadd_lt_one {x y : ℝ} (hx1 : -1 < x) (hx2 : x < 1) (hy1 : -1 < y) (hy2 : y < 1) :
    eadd x y < 1 := by
  have h := one_add_mul_pos hx1 hx2 hy1 hy2
  have e := one_sub_eadd h.ne'
  have hpos : 0 < (1 - x) * (1 - y) / (1 + x * y) :=
    div_pos (mul_pos (by linarith) (by linarith)) h
  linarith

/-- The lower horizon is not reached by combining two states. -/
theorem neg_one_lt_eadd {x y : ℝ} (hx1 : -1 < x) (hx2 : x < 1) (hy1 : -1 < y) (hy2 : y < 1) :
    -1 < eadd x y := by
  have h := one_add_mul_pos hx1 hx2 hy1 hy2
  have e := one_add_eadd h.ne'
  have hpos : 0 < (1 + x) * (1 + y) / (1 + x * y) :=
    div_pos (mul_pos (by linarith) (by linarith)) h
  linarith

theorem eadd_comm (x y : ℝ) : eadd x y = eadd y x := by
  unfold eadd
  rw [add_comm x y, mul_comm x y]

/-- The state of rest is neutral (condition C4). -/
theorem eadd_zero (x : ℝ) : eadd x 0 = x := by
  unfold eadd
  alg

/-- Every change has an opposite change. -/
theorem eadd_neg (x : ℝ) : eadd x (-x) = 0 := by
  unfold eadd
  alg

/-- Rapidity is additive: Einstein composition is addition in the rapidity chart. -/
theorem rap_eadd {x y : ℝ} (hx1 : -1 < x) (hx2 : x < 1) (hy1 : -1 < y) (hy2 : y < 1) :
    rap (eadd x y) = rap x + rap y := by
  have h : 0 < 1 + x * y := one_add_mul_pos hx1 hx2 hy1 hy2
  have a1 : (0 : ℝ) < 1 + x := by linarith
  have a2 : (0 : ℝ) < 1 - x := by linarith
  have b1 : (0 : ℝ) < 1 + y := by linarith
  have b2 : (0 : ℝ) < 1 - y := by linarith
  have e1 : log (1 + eadd x y) = log (1 + x) + log (1 + y) - log (1 + x * y) := by
    rw [one_add_eadd h.ne', log_div (mul_pos a1 b1).ne' h.ne', log_mul a1.ne' b1.ne']
  have e2 : log (1 - eadd x y) = log (1 - x) + log (1 - y) - log (1 + x * y) := by
    rw [one_sub_eadd h.ne', log_div (mul_pos a2 b2).ne' h.ne', log_mul a2.ne' b2.ne']
  unfold rap
  rw [e1, e2]
  ring

theorem one_sub_unrap (θ : ℝ) : 1 - unrap θ = 2 / (exp (2 * θ) + 1) := by
  have h : exp (2 * θ) + 1 ≠ 0 := by positivity
  unfold unrap
  alg

theorem one_add_unrap (θ : ℝ) : 1 + unrap θ = 2 * exp (2 * θ) / (exp (2 * θ) + 1) := by
  have h : exp (2 * θ) + 1 ≠ 0 := by positivity
  unfold unrap
  alg

theorem unrap_lt_one (θ : ℝ) : unrap θ < 1 := by
  have e := one_sub_unrap θ
  have hpos : 0 < 2 / (exp (2 * θ) + 1) := by positivity
  linarith

theorem neg_one_lt_unrap (θ : ℝ) : -1 < unrap θ := by
  have e := one_add_unrap θ
  have hpos : 0 < 2 * exp (2 * θ) / (exp (2 * θ) + 1) := by positivity
  linarith

/-- `unrap` followed by `rap` is the identity. -/
theorem rap_unrap (θ : ℝ) : rap (unrap θ) = θ := by
  have hE : 0 < exp (2 * θ) := exp_pos _
  have hE1 : 0 < exp (2 * θ) + 1 := by linarith
  have n1 : 2 * exp (2 * θ) ≠ 0 := by positivity
  have n2 : (2 : ℝ) ≠ 0 := by norm_num
  unfold rap
  rw [one_add_unrap, one_sub_unrap, log_div n1 hE1.ne', log_div n2 hE1.ne', log_mul n2 hE.ne',
    log_exp]
  ring

/-- `rap` followed by `unrap` is the identity on (-1, 1). -/
theorem unrap_rap {x : ℝ} (hx1 : -1 < x) (hx2 : x < 1) : unrap (rap x) = x := by
  have a1 : (0 : ℝ) < 1 + x := by linarith
  have a2 : (0 : ℝ) < 1 - x := by linarith
  have h : 1 - x ≠ 0 := a2.ne'
  have e0 : 2 * rap x = log ((1 + x) / (1 - x)) := by
    unfold rap
    rw [log_div a1.ne' a2.ne']
    ring
  have e : exp (2 * rap x) = (1 + x) / (1 - x) := by
    rw [e0, exp_log (div_pos a1 a2)]
  have hE : exp (2 * rap x) + 1 ≠ 0 := by positivity
  unfold unrap
  rw [div_eq_iff hE, e]
  alg

/-- Two states in (-1, 1) with the same rapidity are the same state. -/
theorem rap_injOn {x y : ℝ} (hx1 : -1 < x) (hx2 : x < 1) (hy1 : -1 < y) (hy2 : y < 1)
    (h : rap x = rap y) : x = y := by
  calc x = unrap (rap x) := (unrap_rap hx1 hx2).symm
    _ = unrap (rap y) := by rw [h]
    _ = y := unrap_rap hy1 hy2

/-- Rapidity increases with the state. -/
theorem rap_lt_rap {x y : ℝ} (hx1 : -1 < x) (hy2 : y < 1) (h : x < y) : rap x < rap y := by
  have a1 : (0 : ℝ) < 1 + x := by linarith
  have b2 : (0 : ℝ) < 1 - y := by linarith
  have l1 : log (1 + x) < log (1 + y) := log_lt_log a1 (by linarith)
  have l2 : log (1 - y) < log (1 - x) := log_lt_log b2 (by linarith)
  unfold rap
  linarith

/-- The horizon theorem, concrete form: every real number, however large, is the rapidity of a
state strictly inside (-1, 1). Both ends of the interval sit at infinite rapidity. -/
theorem rap_surjective (θ : ℝ) : ∃ x : ℝ, -1 < x ∧ x < 1 ∧ rap x = θ :=
  ⟨unrap θ, neg_one_lt_unrap θ, unrap_lt_one θ, rap_unrap θ⟩

/-- Grouping does not matter (condition C2). -/
theorem eadd_assoc {x y z : ℝ} (hx1 : -1 < x) (hx2 : x < 1) (hy1 : -1 < y) (hy2 : y < 1)
    (hz1 : -1 < z) (hz2 : z < 1) : eadd (eadd x y) z = eadd x (eadd y z) := by
  have hxy1 := neg_one_lt_eadd hx1 hx2 hy1 hy2
  have hxy2 := eadd_lt_one hx1 hx2 hy1 hy2
  have hyz1 := neg_one_lt_eadd hy1 hy2 hz1 hz2
  have hyz2 := eadd_lt_one hy1 hy2 hz1 hz2
  apply rap_injOn (neg_one_lt_eadd hxy1 hxy2 hz1 hz2) (eadd_lt_one hxy1 hxy2 hz1 hz2)
    (neg_one_lt_eadd hx1 hx2 hyz1 hyz2) (eadd_lt_one hx1 hx2 hyz1 hyz2)
  rw [rap_eadd hxy1 hxy2 hz1 hz2, rap_eadd hx1 hx2 hy1 hy2, rap_eadd hx1 hx2 hyz1 hyz2,
    rap_eadd hy1 hy2 hz1 hz2]
  ring

/-- Combine a finite sequence of changes, starting from rest. -/
def combine (l : List ℝ) : ℝ := l.foldr eadd 0

theorem combine_nil : combine [] = 0 := rfl

theorem combine_cons (v : ℝ) (t : List ℝ) : combine (v :: t) = eadd v (combine t) := rfl

/-- Capstone Theorems 1 and 9. No finite sequence of changes, each strictly inside (-1, 1), reaches
either end, and the rapidity of the result is the sum of the rapidities of the changes: the present
is the sum of the past. -/
theorem combine_mem_and_rap (l : List ℝ) (hl : ∀ v ∈ l, -1 < v ∧ v < 1) :
    (-1 < combine l ∧ combine l < 1) ∧ rap (combine l) = (l.map rap).sum := by
  induction l with
  | nil =>
    rw [combine_nil]
    refine ⟨⟨by norm_num, by norm_num⟩, ?_⟩
    unfold rap
    norm_num
  | cons v t ih =>
    have hv := hl v (List.mem_cons.mpr (Or.inl rfl))
    have ht : ∀ w ∈ t, -1 < w ∧ w < 1 := fun w hw => hl w (List.mem_cons.mpr (Or.inr hw))
    obtain ⟨⟨h1, h2⟩, h3⟩ := ih ht
    rw [combine_cons]
    refine ⟨⟨neg_one_lt_eadd hv.1 hv.2 h1 h2, eadd_lt_one hv.1 hv.2 h1 h2⟩, ?_⟩
    rw [rap_eadd hv.1 hv.2 h1 h2, h3, List.map_cons, List.sum_cons]

/-- Capstone Proposition 6, one-dimensional case: the result of a sequence of changes does not
depend on their order. -/
theorem combine_perm {l₁ l₂ : List ℝ} (hp : l₁.Perm l₂) (h₁ : ∀ v ∈ l₁, -1 < v ∧ v < 1) :
    combine l₁ = combine l₂ := by
  have h₂ : ∀ v ∈ l₂, -1 < v ∧ v < 1 := fun v hv => h₁ v (hp.mem_iff.mpr hv)
  obtain ⟨⟨a1, a2⟩, a3⟩ := combine_mem_and_rap l₁ h₁
  obtain ⟨⟨b1, b2⟩, b3⟩ := combine_mem_and_rap l₂ h₂
  have hs : (l₁.map rap).sum = (l₂.map rap).sum := (hp.map rap).sum_eq
  apply rap_injOn a1 a2 b1 b2
  rw [a3, b3, hs]

/-- The Einstein law is a lawful bounded law in the sense of `Chart`. -/
theorem einstein_chart : Chart (Set.Ioo (-1 : ℝ) 1) eadd rap where
  closed := fun _ ha _ hb => ⟨neg_one_lt_eadd ha.1 ha.2 hb.1 hb.2, eadd_lt_one ha.1 ha.2 hb.1 hb.2⟩
  additive := fun _ ha _ hb => rap_eadd ha.1 ha.2 hb.1 hb.2
  strictMono := fun _ ha _ hb hab => rap_lt_rap ha.1 hb.2 hab
  onto := fun θ => ⟨unrap θ, ⟨neg_one_lt_unrap θ, unrap_lt_one θ⟩, rap_unrap θ⟩

end BoundedObserver
