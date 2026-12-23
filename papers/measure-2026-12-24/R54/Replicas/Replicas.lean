import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-!
R54. From the marginal visibility of each receiver to the probability that
all receivers are right. No independence assumption is made.
-/

noncomputable section
namespace Replicas
open Real

def visibility (M : ℕ) (G p : ℝ) : ℝ :=
  exp (-G/M) * cos (4*p/M)^(M-1)

def lower (M : ℕ) (G p : ℝ) : ℝ :=
  (1-G/M) * (1-8*p^2/(M:ℝ)^2)^(M-1)

def failure (v e : ℝ) : ℝ := 1 - (1 + v*cos e)/2

variable {M : ℕ} {G p e v : ℝ}

theorem calibrated (v e : ℝ) :
    (1 - v * sin (-π/2+e))/2 = 1 - failure v e := by
  have h : -π/2 + e = e - π/2 := by ring
  rw [h, sin_sub, sin_pi_div_two, cos_pi_div_two]
  unfold failure
  ring

theorem interference_range (hm : 1 ≤ M) (hp : |p| ≤ 2/1000) :
    0 ≤ 1-8*p^2/(M:ℝ)^2 ∧ 1-8*p^2/(M:ℝ)^2 ≤ 1 := by
  have h : (1:ℝ) ≤ M := by exact_mod_cast hm
  have m : 0 < (M:ℝ) := by linarith
  have hs : p^2 ≤ (2/1000:ℝ)^2 := by
    simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg p) hp 2
  constructor
  · apply sub_nonneg.mpr
    rw [div_le_iff₀ (by positivity)]
    nlinarith
  · exact sub_le_self _ (by positivity)

theorem exact_visibility (hm : 1 ≤ M) (hg : 0 ≤ G) (hp : |p| ≤ 2/1000) :
    0 ≤ visibility M G p ∧ visibility M G p ≤ 1 ∧ lower M G p ≤ visibility M G p := by
  have hc := (interference_range hm hp).1
  have he : 1-G/M ≤ exp (-G/M) := by
    rw [neg_div]
    linarith only [add_one_le_exp (-(G/M))]
  have hb : 1-8*p^2/(M:ℝ)^2 ≤ cos (4*p/M) := by
    convert (one_sub_sq_div_two_le_cos (x := 4*p/M)) using 1
    rw [div_pow]
    ring
  have hcos := hc.trans hb
  have hx : exp (-G/M) ≤ 1 :=
    exp_le_one_iff.mpr (div_nonpos_of_nonpos_of_nonneg (by linarith) (by positivity))
  unfold visibility lower
  refine ⟨mul_nonneg (exp_pos _).le (pow_nonneg hcos _), ?_, ?_⟩
  · have hc' : cos (4*p/M)^(M-1) ≤ 1 := pow_le_one₀ hcos (cos_le_one _)
    exact (mul_le_mul_of_nonneg_right hx (pow_nonneg hcos _)).trans
      (by rw [one_mul]; exact hc')
  · exact mul_le_mul he (pow_le_pow_left₀ hc hb _) (pow_nonneg hc _) (exp_pos _).le

theorem power_loss {c : ℝ} (hc : 0 ≤ c) (hu : c ≤ 1) (n : ℕ) :
    1 - c^n ≤ (n:ℝ)*(1-c) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, Nat.cast_succ]
    have h := mul_le_mul_of_nonneg_right (pow_le_one₀ hc hu (n := n)) (sub_nonneg.mpr hu)
    linarith only [ih, h]

theorem visibility_loss (hm : 1 ≤ M) (hg : 0 ≤ G) (hp : |p| ≤ 2/1000)
    (hv : lower M G p ≤ v) :
    (M:ℝ) * (1-v) ≤ G + 8*p^2 := by
  let c := 1-8*p^2/(M:ℝ)^2
  have hi : 0 ≤ c ∧ c ≤ 1 := interference_range hm hp
  have h : (1:ℝ) ≤ M := by exact_mod_cast hm
  have m : 0 < (M:ℝ) := by linarith
  have n : ((M-1:ℕ):ℝ) ≤ M := by exact_mod_cast Nat.sub_le M 1
  have e₁ := (power_loss hi.1 hi.2 (M-1)).trans
    (mul_le_mul_of_nonneg_right n (sub_nonneg.mpr hi.2))
  have e₂ := mul_le_mul_of_nonneg_left
    (show c^(M-1) ≤ 1 from pow_le_one₀ hi.1 hi.2) (div_nonneg hg m.le)
  change (1-G/M)*c^(M-1) ≤ v at hv
  have e₃ : 1-v ≤ G/M + M*(1-c) := by linarith only [hv, e₁, e₂]
  refine (mul_le_mul_of_nonneg_left e₃ m.le).trans_eq ?_
  unfold c
  field_simp
  ring

theorem marginal_bound (hm : 1 ≤ M) (hg : 0 ≤ G) (hp : |p| ≤ 2/1000)
    (h₀ : 0 ≤ v) (h₁ : v ≤ 1) (hv : lower M G p ≤ v) (e : ℝ) :
    (M:ℝ) * failure v e ≤ G/2 + 4*p^2 + M*e^2/4 := by
  have h := mul_le_mul_of_nonneg_left (one_sub_sq_div_two_le_cos (x := e)) h₀
  have t := mul_le_mul_of_nonneg_right h₁ (sq_nonneg e)
  have h' : failure v e ≤ (1-v)/2 + e^2/4 := by
    unfold failure
    linarith only [h, t]
  linarith only [mul_le_mul_of_nonneg_left h' (Nat.cast_nonneg M : (0:ℝ) ≤ M),
    visibility_loss hm hg hp hv]

theorem exact_marginal_bound (hm : 1 ≤ M) (hg : 0 ≤ G) (hp : |p| ≤ 2/1000)
    (e : ℝ) : (M:ℝ) * failure (visibility M G p) e ≤ G/2 + 4*p^2 + M*e^2/4 := by
  obtain ⟨h₀,h₁,hv⟩ := exact_visibility hm hg hp
  exact marginal_bound hm hg hp h₀ h₁ hv e

section Outcomes
variable {Ω : Type*} [Fintype Ω]

def allRight (w : Ω → ℝ) (right : Ω → Fin M → Bool) : ℝ :=
  ∑ ω, if ∀ i, right ω i = true then w ω else 0

def wrong (w : Ω → ℝ) (right : Ω → Fin M → Bool) (i : Fin M) : ℝ :=
  ∑ ω, if right ω i = true then 0 else w ω

/-- A finite joint law suffices, including correlated errors. -/
theorem union_bound (w : Ω → ℝ) (right : Ω → Fin M → Bool)
    (hw : ∀ ω, 0 ≤ w ω) (hn : ∑ ω, w ω = 1) :
    1 - allRight w right ≤ ∑ i, wrong w right i := by
  unfold allRight wrong
  rw [← hn, ← Finset.sum_sub_distrib, Finset.sum_comm (f := fun i ω =>
    if right ω i = true then (0:ℝ) else w ω)]
  refine Finset.sum_le_sum ?_
  intro ω _
  have pos : ∀ j ∈ Finset.univ, (0:ℝ) ≤ if right ω j = true then 0 else w ω :=
    fun j _ => by split <;> simp [hw ω]
  by_cases h : ∀ i, right ω i = true
  · rw [ite_eq_left h, sub_self]
    exact Finset.sum_nonneg pos
  · rw [ite_eq_right h, sub_zero]
    obtain ⟨i, hi⟩ := not_forall.mp h
    have t := Finset.single_le_sum pos (Finset.mem_univ i)
    rwa [ite_eq_right hi] at t

theorem common_bound (w : Ω → ℝ) (right : Ω → Fin M → Bool)
    (hw : ∀ ω, 0 ≤ w ω) (hn : ∑ ω, w ω = 1)
    (hm : 1 ≤ M) (hg : 0 ≤ G) (hp : |p| ≤ 2/1000)
    (h₀ : 0 ≤ v) (h₁ : v ≤ 1) (hv : lower M G p ≤ v)
    (hr : ∀ i, wrong w right i ≤ failure v e) :
    1 - allRight w right ≤ G/2 + 4*p^2 + M*e^2/4 := by
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => hr i)
  rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at h
  exact (union_bound w right hw hn).trans
    (h.trans (marginal_bound hm hg hp h₀ h₁ hv e))

theorem numerical {q : ℝ} (hm : M ≤ 1000) (hg : G ≤ 34301/36000000)
    (hp : |p| ≤ 2/1000) (he : |e| ≤ 53/100000)
    (h : 1-q ≤ G/2 + 4*p^2 + M*e^2/4 + 2/10000000) :
    999437/1000000 < q := by
  have hs : p^2 ≤ (2/1000:ℝ)^2 := by
    simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg p) hp 2
  have ht : e^2 ≤ (53/100000:ℝ)^2 := by
    simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg e) he 2
  have m : (M:ℝ) ≤ 1000 := by exact_mod_cast hm
  linarith only [hg, h, hs, ht, mul_le_mul_of_nonneg_right m (sq_nonneg e)]

/-- q is the actual probability that all records are right. A single bound
on the loss for this joint event is applied after taking the union bound. -/
theorem all_records_from_lower {q : ℝ} (w : Ω → ℝ) (right : Ω → Fin M → Bool)
    (hw : ∀ ω, 0 ≤ w ω) (hn : ∑ ω, w ω = 1)
    (hm : 1 ≤ M) (hm' : M ≤ 1000) (hg : 0 ≤ G) (hg' : G ≤ 34301/36000000)
    (hp : |p| ≤ 2/1000) (he : |e| ≤ 53/100000)
    (h₀ : 0 ≤ v) (h₁ : v ≤ 1) (hv : lower M G p ≤ v)
    (hr : ∀ i, wrong w right i ≤ failure v e)
    (herr : allRight w right - q ≤ 2/10000000) :
    999437/1000000 < q := by
  have h := common_bound w right hw hn hm hg hp h₀ h₁ hv hr
  exact numerical hm' hg' hp he (by linarith only [herr, h])

theorem all_records {q : ℝ} (w : Ω → ℝ) (right : Ω → Fin M → Bool)
    (hw : ∀ ω, 0 ≤ w ω) (hn : ∑ ω, w ω = 1)
    (hm : 1 ≤ M) (hm' : M ≤ 1000) (hg : 0 ≤ G) (hg' : G ≤ 34301/36000000)
    (hp : |p| ≤ 2/1000) (he : |e| ≤ 53/100000)
    (hr : ∀ i, wrong w right i ≤ failure (visibility M G p) e)
    (herr : allRight w right - q ≤ 2/10000000) :
    999437/1000000 < q := by
  obtain ⟨h₀,h₁,hv⟩ := exact_visibility hm hg hp
  exact all_records_from_lower w right hw hn hm hm' hg hg' hp he h₀ h₁ hv hr herr

end Outcomes

#print axioms calibrated
#print axioms interference_range
#print axioms exact_visibility
#print axioms power_loss
#print axioms visibility_loss
#print axioms marginal_bound
#print axioms exact_marginal_bound
#print axioms union_bound
#print axioms common_bound
#print axioms numerical
#print axioms all_records_from_lower
#print axioms all_records

end Replicas
end
