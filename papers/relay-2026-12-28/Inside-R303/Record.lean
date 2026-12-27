import Mathlib.Basic.Complex.Basic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.GCongr
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

open Finset
open scoped RealInnerProductSpace
namespace Record303
noncomputable section
set_option maxHeartbeats 1200000

/- Finite likelihoods and the exceptional posterior mass in Uniform. -/
variable {ι κ : Type} [Fintype ι] [Fintype κ]

theorem channel_guess_bound (p : ι → κ → ℝ) (q : κ → ι → ℝ)
    (m : κ → ℝ) (hp : ∀ i j, p i j ≤ m j)
    (hq : ∀ j i, 0 ≤ q j i) (hs : ∀ j, ∑ i, q j i = 1) :
    ∑ i, ∑ j, p i j * q j i ≤ ∑ j, m j := by
  rw [sum_comm]
  refine sum_le_sum fun j _ => ?_
  calc
    _ ≤ ∑ i, m j * q j i := sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (hp i j) (hq j i)
    _ = m j := by rw [← mul_sum, hs, mul_one]

theorem ray_marginal (k a : ℝ) (z : ι → ℝ) :
    ∑ i, (a * z i / k) = a * (∑ i, z i) / k := by
  rw [← sum_div, ← mul_sum]

theorem ray_posterior {k a r z : ℝ} (hk : 0 < k) (ha : 0 < a) (hr : 0 < r) :
    (a * z / k) / (a * r / k) = z / r := by
  field_simp

theorem posterior_normalized (z : ι → ℝ) (hz : 0 < ∑ i, z i) :
    ∑ i, z i / (∑ j, z j) = 1 := by
  rw [← sum_div, div_self hz.ne']

theorem small_projection_budget (a r : ι → ℝ) (k t χ : ℝ) (hk : 0 < k)
    (ha : ∀ i, 0 ≤ a i) (hr : ∀ i, r i ≤ t^2)
    (hb : (∑ i, a i) * t^2 ≤ χ * k) :
    ∑ i, a i * r i / k ≤ χ := by
  rw [← sum_div, div_le_iff₀ hk]
  apply le_trans _ hb
  rw [sum_mul]
  exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hr i) (ha i)

theorem posterior_mean_bound (p f b : ι → ℝ) (c e χ d : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hs : ∑ i, p i = 1) (hd : 0 ≤ d)
    (he : ∀ i, f i - c ≤ 2 * e + b i * d)
    (hb : ∑ i, p i * b i ≤ χ) :
    ∑ i, p i * f i ≤ c + 2*e + χ*d := by
  calc
    _ ≤ ∑ i, p i * (c + 2*e + b i * d) :=
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (by linarith [he i]) (hp i)
    _ = c + 2*e + (∑ i, p i*b i)*d := by
      simp_rw [mul_add, ← mul_assoc, sum_add_distrib, ← sum_mul, hs, one_mul]
    _ ≤ _ := by gcongr

theorem posterior_mean_lower (p f b : ι → ℝ) (c e χ d : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hs : ∑ i, p i = 1) (hd : 0 ≤ d)
    (he : ∀ i, c - f i ≤ 2 * e + b i * d)
    (hb : ∑ i, p i * b i ≤ χ) :
    c - 2*e - χ*d ≤ ∑ i, p i * f i := by
  have h := posterior_mean_bound p (fun i => - f i) b (-c) e χ d hp hs hd
    (fun i => by linarith [he i]) hb
  simp only [mul_neg, sum_neg_distrib] at h
  linarith

theorem normalized_projection {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (x y : E) {t δ : ℝ} (ht : 0 < t) (hx : t ≤ ‖x‖)
    (hδ : δ < t) (hd : ‖x-y‖ ≤ δ) :
    ‖‖x‖⁻¹ • x - ‖y‖⁻¹ • y‖ ≤ 2 * δ / t := by
  have hn := abs_norm_sub_norm_le x y
  have h1 : 0 < ‖x‖ := lt_of_lt_of_le ht hx
  have h2 : 0 < ‖y‖ := by linarith [(abs_le.mp hn).2]
  have h3 : 0 ≤ δ := le_trans (norm_nonneg _) hd
  have hz : (‖x‖⁻¹ • x - ‖y‖⁻¹ • y) =
      ‖x‖⁻¹ • (x-y) + (‖x‖⁻¹ - ‖y‖⁻¹) • y := by rw [smul_sub,sub_smul]; abel
  rw [hz]
  apply le_trans (norm_add_le _ _)
  rw [norm_smul, norm_smul, Real.norm_eq_abs, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr h1)]
  have eq : ‖x‖⁻¹ - ‖y‖⁻¹ = -(‖x‖ - ‖y‖) / (‖x‖ * ‖y‖) := by field_simp; ring
  rw [eq,abs_div,abs_neg,abs_of_pos (mul_pos h1 h2)]
  calc
    _ = (‖x-y‖ + |‖x‖ - ‖y‖|) / ‖x‖ := by field_simp
    _ ≤ 2*δ/t := by
      rw [div_le_div_iff₀ h1 ht]
      exact mul_le_mul (by linarith) hx ht.le (by positivity)

theorem net_deviation {u v c D δ t ε : ℝ} (ht : 0 < t)
    (hg : |v-c| ≤ ε) (hl : |u-v| ≤ D * (2*δ/t))
    (hs : D * (2*δ) = ε*t) : |u-c| ≤ 2*ε := by
  rw [← mul_div_assoc, hs, mul_div_cancel_right₀ _ ht.ne'] at hl
  apply abs_le.mpr
  constructor <;> linarith [(abs_le.mp hg).1,(abs_le.mp hg).2,(abs_le.mp hl).1,(abs_le.mp hl).2]

/- Fixed-weight code, sign reads and the finite reference threshold. -/
theorem two_words_orthogonal (a b s : ℝ) (hs : s^2 = 1) :
    (s*a)*(s*b) + b*(-a) = 0 ∧ (s*b)*(s*(-a)) + a*b = 0 := by
  constructor
  · linear_combination a*b*hs
  · linear_combination -a*b*hs

theorem sign_preserves_norm (a b s : ℝ) (hs : s^2 = 1) (hu : a^2 + b^2 = 1) :
    (s*a)^2 + b^2 = 1 := by
  rw [mul_pow, hs, one_mul, hu]

theorem parity_filter (x y z : ℝ) (hx : x^2=1) (hy : y^2=1) (hz : z^2=1) :
    (x + z*y)^2 = 2*(1 + x*y*z) := by
  linear_combination hx + z^2*hy + hz

theorem sign_instrument_mass (v a b r c : ℝ) :
    ((v+a+b)/2+r^2*c) + ((v+a+b)/2-r^2*c) = v+a+b := by ring

theorem parity_degraded_by_flip (s z t : ℝ) :
    ((1+t)/2)*(s/2+z) + ((1-t)/2)*(s/2-z) = s/2+t*z := by ring

theorem seven_visibility_bound (v r : ℝ) (hv : 0 ≤ v) (hr : 0 ≤ r)
    (h : r^2 = 2) (he : v^2 = (2+r)/4) : v < 37/40 := by
  have : r < 71/50 := by nlinarith
  nlinarith

theorem eight_visibility : (1*2 + 2*3 + 3*4 + 4*4 + 4*3 + 3*2 + 2*1 : ℚ) /
    (1^2 + 2^2 + 3^2 + 4^2 + 4^2 + 3^2 + 2^2 + 1^2) = 56/60 := by norm_num

theorem missed_common_block {p q a b v : ℝ} (hp : v < p) (hq : v < q)
    (hv : 0 ≤ v) (ha : 0 ≤ a) (hb : 0 ≤ b) (hs : a+b ≤ 1) :
    v < p*(1-a) + q*(1-b) := by
  have h1 : 0 ≤ 1-a := by linarith
  have h2 : 0 ≤ 1-b := by linarith
  have hx : v < min p q := lt_min hp hq
  have hy : 0 ≤ min p q := hv.trans hx.le
  calc
    v < min p q := hx
    _ ≤ min p q * ((1-a)+(1-b)) := le_mul_of_one_le_right hy (by linarith)
    _ ≤ _ := by
      rw [mul_add]
      exact add_le_add (mul_le_mul_of_nonneg_right (min_le_left p q) h1)
        (mul_le_mul_of_nonneg_right (min_le_right p q) h2)

theorem vacuum_floor : (18 : ℚ)/10^16 < (13/10^14)/70 := by norm_num

theorem support_48 :
    (∑ j ∈ range 5, min (Nat.choose 47 j) (70*Nat.choose 7 (4-j))) = 1689 := by
  decide +kernel

theorem eleven_qubits : (2:ℕ)^10 < 1689 ∧ 1689 ≤ (2:ℕ)^11 := by decide

theorem signed_merge (x y : ℝ) : ((x+y)^2+(x-y)^2)/2 = x^2+y^2 := by ring

/- Body erasure versus reading error, Scalar steps in Pair.md. -/
theorem orthogonal_branch_loss {p q a b : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hs : a+b ≤ 1) :
    min p q ≤ p*(1-a) + q*(1-b) := by
  have h1 : 0 ≤ 1-a := by linarith
  have h2 : 0 ≤ 1-b := by linarith
  calc
    _ ≤ min p q * ((1-a)+(1-b)) :=
      le_mul_of_one_le_right (le_min hp hq) (by linarith)
    _ ≤ _ := by
      rw [mul_add]
      exact add_le_add (mul_le_mul_of_nonneg_right (min_le_left p q) h1)
        (mul_le_mul_of_nonneg_right (min_le_right p q) h2)

theorem entire_binary_record (p q a b : ι → ℝ) (hp : ∀ i, 0 ≤ p i)
    (hq : ∀ i, 0 ≤ q i) (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i)
    (hs : ∀ i, a i + b i ≤ 1) :
    (∑ i, min (p i) (q i)) ≤ ∑ i, (p i*(1-a i) + q i*(1-b i)) :=
  sum_le_sum fun i _ => orthogonal_branch_loss (hp i) (hq i) (ha i) (hb i) (hs i)

theorem polar_success {z t e : ℝ} (hz : t ≤ z) (ht : 0 ≤ t)
    (he : t^2 = 1-e) : 1-z^2 ≤ e := by nlinarith

theorem propagated_error (p : ℕ → ℝ) (r : ℝ) (hr : 0 ≤ r)
    (step : ∀ i, p (i+1) ≤ p i*r) (n : ℕ) : p n ≤ p 0*r^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, ← mul_assoc]
    exact (step n).trans (mul_le_mul_of_nonneg_right ih hr)

theorem no_exact_read (p : ℕ → ℝ) (r : ℝ) (hr : 0 < r) (h0 : 0 < p 0)
    (step : ∀ i, p i*r ≤ p (i+1)) (n : ℕ) : 0 < p n := by
  induction n with
  | zero => exact h0
  | succ n ih => exact (mul_pos ih hr).trans_le (step n)

theorem three_more_blocks : (112:ℚ)/1000 * (12/100)^3 = 193536/1000000000 ∧
    (14:ℚ)/1000 * (12/100)^3 < 25/1000000 := by norm_num

theorem fixed_lifetime_storage : 1 + 70 * (35 + 21 + 7 + 1) ≤ (2:ℕ)^13 ∧
    1 + 767 + 70 * (21 + 7 + 1) ≤ (2:ℕ)^12 := by decide

/- Classical transcript probabilities after tracing a coherent charge counter. -/
theorem same_number_terms (N : ι → ℕ) (rho f : ι → ι → ℂ)
    (h : ∀ i j, N i ≠ N j → rho i j = 0) :
    (∑ i, ∑ j, rho i j * (if N i = N j then f i j else 0)) =
      ∑ i, ∑ j, rho i j * f i j := by
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  by_cases e : N i = N j
  · simp [e]
  · simp [e, h i j e]

theorem shifted_charges_distinct (c : ℤ) (i j : ℕ) (h : i ≠ j) :
    c + (i:ℤ) ≠ c + (j:ℤ) := by
  intro hh
  exact h (Int.ofNat_inj.mp (add_left_cancel hh))

theorem fresh_reference_loss (p q a b : ℝ) (hp : 0 ≤ p) (hp' : p ≤ 1)
    (hb : 0 ≤ b) (hb' : b ≤ 1) (ha : a ≤ 1)
    (hm : q = a*p + (1-a)*b) : |q-p| ≤ 1-a := by
  rw [hm]
  apply abs_le.mpr
  constructor
  · nlinarith
  · nlinarith

theorem finite_reference_256 :
    1 - ((11050 : ℚ)/11051)^8 < 1/1000 := by norm_num

end

#print axioms channel_guess_bound
#print axioms ray_marginal
#print axioms ray_posterior
#print axioms posterior_normalized
#print axioms small_projection_budget
#print axioms posterior_mean_bound
#print axioms posterior_mean_lower
#print axioms normalized_projection
#print axioms net_deviation
#print axioms two_words_orthogonal
#print axioms sign_preserves_norm
#print axioms parity_filter
#print axioms sign_instrument_mass
#print axioms parity_degraded_by_flip
#print axioms seven_visibility_bound
#print axioms eight_visibility
#print axioms missed_common_block
#print axioms vacuum_floor
#print axioms support_48
#print axioms eleven_qubits
#print axioms signed_merge
#print axioms orthogonal_branch_loss
#print axioms entire_binary_record
#print axioms polar_success
#print axioms propagated_error
#print axioms no_exact_read
#print axioms three_more_blocks
#print axioms fixed_lifetime_storage
#print axioms same_number_terms
#print axioms shifted_charges_distinct
#print axioms fresh_reference_loss
#print axioms finite_reference_256
end Record303
