import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

open Finset
namespace Record292
noncomputable section
set_option maxHeartbeats 1000000

section Instrument
variable {R : Type*} [Ring R]

theorem signed_operator (P X : R) :
    (1-P)*X*(1-P)-P*X*P = X - P*X - X*P := by
  noncomm_ring

theorem pool_operator {ι : Type*} (s : Finset ι) (P : ι → R) (X : R) :
    ∑ i ∈ s, ((1-P i)*X*(1-P i)-P i*X*P i) =
    s.card • X - (∑ i ∈ s, P i)*X - X*(∑ i ∈ s, P i) := by
  simp_rw [signed_operator]
  rw [sum_sub_distrib, sum_sub_distrib, sum_const, sum_mul, mul_sum]

theorem balanced_schedule {ι : Type*} (s : Finset ι) (P : ι → R) (X : R) (r : ℕ)
    (cover : ∑ i ∈ s, P i = r • (1:R)) :
    ∑ i ∈ s, ((1-P i)*X*(1-P i)-P i*X*P i) =
    s.card • X - r • X - r • X := by
  rw [pool_operator, cover, smul_mul_assoc, one_mul, mul_smul_comm, mul_one]

theorem singleton_schedule {ι : Type*} (s : Finset ι) (P : ι → R) (X : R)
    (complete : ∑ i ∈ s, P i = 1) :
    ∑ i ∈ s, ((1-P i)*X*(1-P i)-P i*X*P i) =
    s.card • X - X - X := by
  rw [pool_operator, complete, one_mul, mul_one]

end Instrument

theorem signed_coin (p η : ℝ) :
    p*((1+η)/2) + (1-p)*((1-η)/2) = (1+η*(2*p-1))/2 := by ring

theorem transfer_mean (p r Y : ℝ) (h : 2*Y-1 = r*(2*p-1)) :
    Y = (1+r*(2*p-1))/2 := by linarith

theorem compose_coin (x a b : ℝ) :
    ((1+a*x)/2)*((1+b)/2) + ((1-a*x)/2)*((1-b)/2) =
    (1+(a*b)*x)/2 := by ring

theorem reflection_bound (m k r : ℝ) (hm : 0 < m)
    (lo : r ≤ k) (hi : k ≤ m-r) :
    |2*k/m-1| ≤ 1-2*r/m := by
  rw [abs_le]
  constructor <;> field_simp <;> linarith

theorem coin_bound {ι : Type*} (s : Finset ι) (g e : ι → ℝ)
    (h : ∀ i ∈ s, |g i| ≤ e i) :
    |∏ i ∈ s, g i| ≤ ∏ i ∈ s, e i := by
  rw [Finset.abs_prod]
  exact Finset.prod_le_prod₀ (fun i _ => abs_nonneg _) h

theorem simulate_flip (b η : ℝ) (h : 0 < η) (hb : |b| ≤ η) :
    0 ≤ (1+b/η)/2 ∧ (1+b/η)/2 ≤ 1 := by
  rw [abs_le] at hb
  constructor <;> field_simp <;> linarith

theorem simulate_coin (x b η : ℝ) (h : 0 < η) :
    ((1+η*x)/2)*((1+b/η)/2) + ((1-η*x)/2)*((1-b/η)/2) = (1+b*x)/2 := by
  field_simp
  ring

theorem blind_coin (b : ℝ) (hb : |b| ≤ 0) : b = 0 := by simpa using hb

theorem distinguish (p q η : ℝ) (h : 0 ≤ η) :
    |(1+η*(2*p-1))/2-(1+η*(2*q-1))/2| = η*|p-q| := by
  rw [show (1+η*(2*p-1))/2-(1+η*(2*q-1))/2 = η*(p-q) by ring,
    abs_mul,abs_of_nonneg h]

theorem normalized_spread (x η : ℝ) (h : 0 < η) :
    (1-(η*x)^2)/η^2 = 1/η^2 - x^2 := by
  field_simp
  

theorem mix_sign (t p q : ℝ) :
    (t*p+(1-t)*q)-((1-t)*p+t*q)=(2*t-1)*(p-q) := by ring

theorem invert_two (t u p q : ℝ) (h : t ≠ u) :
    ((1-u)*(t*p+(1-t)*q)-(1-t)*(u*p+(1-u)*q))/(t-u) = p := by
  apply (div_eq_iff (sub_ne_zero.mpr h)).mpr
  ring

theorem weak_interval (t p q y : ℝ) (ht : 0 < t) (ht' : t ≤ 1)
    (hq : 0 ≤ q) (h : q ≤ 1) (mix : y=t*p+(1-t)*q) :
    (y-1+t)/t ≤ p ∧ p ≤ y/t := by
  rw [div_le_iff₀ ht, le_div_iff₀ ht]
  constructor <;> nlinarith

theorem weak_converse (t p y : ℝ) (ht : 0 < t) (ht' : t < 1)
    (lo : (y-1+t)/t ≤ p) (hi : p ≤ y/t) :
    ∃ q : ℝ, 0 ≤ q ∧ q ≤ 1 ∧ y=t*p+(1-t)*q := by
  refine ⟨(y-t*p)/(1-t), ?_, ?_, ?_⟩
  · exact div_nonneg (by linarith [(le_div_iff₀ ht).mp hi]) (by linarith)
  · rw [div_le_iff₀ (by linarith : 0 < 1-t)]
    linarith [(div_le_iff₀ ht).mp lo]
  · have : 0 < 1-t := by linarith
    field_simp
    ring

theorem hidden_extremes (t : ℝ) (ht : 0 ≤ t) (hu : t ≤ 1/2) :
    ∃ q : ℝ, 0 ≤ q ∧ q ≤ 1 ∧ t*0+(1-t)*q = t*1+(1-t)*0 := by
  refine ⟨t/(1-t), div_nonneg ht (by linarith), ?_, ?_⟩
  · rw [div_le_iff₀ (by linarith : 0 < 1-t)]
    linarith
  · have : 0 < 1-t := by linarith
    field_simp
    ring

theorem diameter_attained (t : ℝ) (ht : 1/2 ≤ t) (hu : t ≤ 1) :
    0 ≤ (1-t)/t ∧ (1-t)/t ≤ 1 ∧ t*((1-t)/t)+(1-t)*0 = t*0+(1-t)*1 := by
  have hp : 0 < t := by linarith
  refine ⟨div_nonneg (by linarith) hp.le, ?_, ?_⟩
  · rw [div_le_iff₀ hp]
    linarith
  · field_simp
    ring

theorem seven_cuts : (9/10:ℝ)^7 < 1/2 ∧ 1/2 < (9/10:ℝ)^6 := by norm_num

theorem projective_zero (m : ℝ) (hm : 0 < m) :
    1-2*(m/2)/m = 0 := by
  field_simp
  ring

theorem one_draw_risk (x η a : ℝ) :
    (1+η*x)/2*(a-x)^2+(1-η*x)/2*(-a-x)^2 = a^2+(1-2*a*η)*x^2 := by ring

theorem small_signal (x η : ℝ) (hx : |x| ≤ 1) (he : η^2 ≤ 1/2) :
    η^2+(1-2*η*η)*x^2 ≤ 1-η^2 := by
  rw [abs_le] at hx
  have h : 0 ≤ 1-x^2 := by nlinarith
  nlinarith [mul_nonneg h (show 0 ≤ 1-2*η^2 by linarith)]

theorem equal_risk (x η : ℝ) (h : 0 < η) :
    (1/(2*η))^2+(1-2*(1/(2*η))*η)*x^2 = 1/(4*η^2) := by
  field_simp
  ring


theorem rectangle (a b c d : ℝ) :
    (a+c)+(b+d)-(a+d)-(b+c)=0 := by ring

theorem patch_potential (a b c d : ℝ) (h : a+d=b+c) :
    a=b+(c-d) := by linarith

theorem rectangle_test (a b c d t : ℝ) (ht : 0 < t)
    (h : t*a+t*d-t*b-t*c=0) : a+d=b+c := by
  have hh : t*(a+d-b-c) = 0 := by linarith
  linarith [(mul_eq_zero.mp hh).resolve_left ht.ne']

theorem signed_path {ι : Type*} (s : Finset ι) (w f g h : ι → ℝ)
    (rule : ∀ i ∈ s, w i ≠ 0 → h i = f i+g i) :
    (∑ i ∈ s, w i*h i) = (∑ i ∈ s, w i*f i) + ∑ i ∈ s, w i*g i := by
  rw [← sum_add_distrib]
  refine sum_congr rfl fun i hi => ?_
  by_cases hw : w i=0
  · simp [hw]
  rw [rule i hi hw, mul_add]

theorem signed_ceiling (m c p e : ℝ) (hm : 0 ≤ m)
    (bound : p - m*(1-p) ≤ c+e) :
    p ≤ (m+c+e)/(m+1) := by
  rw [le_div_iff₀ (by linarith : 0 < m+1)]
  linarith

theorem linear_cost (b c M G : ℝ) (h : 0 ≤ M) (h' : 0 ≤ G) :
    M*((b+c)^2+4*b*c)+G*b*c ≤ (4*M+G/2)*(b^2+c^2) := by
  linarith [mul_nonneg h (sq_nonneg (b-c)),mul_nonneg h' (sq_nonneg (b-c))]

theorem classical_joint (p q t : ℝ) (hp : t ≤ p) (hq : t ≤ q) :
    t ≤ min p q := le_min hp hq

theorem sharp_uniform (m : ℝ) (hm : 0 < m) :
    (m/(m+1))*1+(1-m/(m+1))*(-m)=0 := by
  field_simp
  ring


theorem averaged_bound {ι κ : Type*} (s : Finset ι) (b : ι → Finset κ)
    (g : ι → κ → ℝ) (u : ι → ℝ) (h : ∀ i ∈ s, ∑ j ∈ b i, |g i j| ≤ u i) :
    |∑ i ∈ s, ∑ j ∈ b i, g i j| ≤ ∑ i ∈ s, u i := by
  refine (abs_sum_le_sum_abs _ _).trans ?_
  exact sum_le_sum fun i hi => (abs_sum_le_sum_abs _ _).trans (h i hi)

theorem score_gauge {ι : Type*} (s : Finset ι) (w f : ι → ℝ) (c : ℝ)
    (small : ∀ i ∈ s, |w i| ≤ c) :
    |∑ i ∈ s, w i*f i| ≤ c*∑ i ∈ s, |f i| := by
  rw [mul_sum]
  refine (abs_sum_le_sum_abs _ _).trans ?_
  apply sum_le_sum
  intro i hi
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_right (small i hi) (abs_nonneg _)

theorem adaptive_bound {ι : Type*} (s : Finset ι) (f u : ι → ℝ) (c : ℝ)
    (hc : 0 ≤ c) (h : ∑ i ∈ s, |f i| ≤ 1)
    (hh : ∀ i ∈ s, |u i| ≤ c) :
    ∑ i ∈ s, |f i*u i| ≤ c := by
  have k : ∑ i ∈ s, |f i*u i| ≤ ∑ i ∈ s, |f i| * c := by
    apply sum_le_sum
    intro i hi
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (hh i hi) (abs_nonneg _)
  rw [← sum_mul] at k
  exact k.trans (by simpa using mul_le_mul_of_nonneg_right h hc)

theorem bias_product (p η x e : ℝ) (hη : 0 < η)
    (h : |x-η*(2*p-1)| ≤ 2*e) :
    |(1+x/η)/2 - p| ≤ e/η := by
  rw [abs_le] at h ⊢
  constructor <;> field_simp <;> linarith

theorem endpoint_calibration (x η δ : ℝ) (he : 0 ≤ η) (hx : |x| ≤ 1)
    (p : ℝ) (h : |p-(1+η*x)/2| ≤ δ) :
    (1-η)/2-δ ≤ p ∧ p ≤ (1+η)/2+δ := by
  rw [abs_le] at h hx
  constructor <;> nlinarith

theorem single_trial_lower (a η : ℝ) :
    1-η^2 ≤ a^2+1-2*a*η := by
  linarith [sq_nonneg (a-η)]

theorem signed_stability (x ε η : ℝ) (h : 0 ≤ η)
    (hu : |x| ≤ 1) (p : ℝ) (hp : |p-η*x| ≤ ε) :
    |p| ≤ η+ε := by
  rw [abs_le] at hp hu ⊢
  constructor <;> nlinarith

theorem match_bound (c y : ℝ) (h : (1-c)^2 ≤ 1-y) :
    y ≤ 2*c-c^2 := by linarith

theorem gap_bound (c y : ℝ) (h : y ≤ 2*c-c^2) :
    y-c ≤ 1/4 := by linarith [sq_nonneg (c-1/2)]

theorem rotate_saturates (c : ℝ) :
    4*(c/2)*(1-c/2)=2*c-c^2 := by ring

theorem three_scores (c y : ℝ) (h : y-c ≤ 1/4) :
    (2-c+y)/3 ≤ 3/4 := by linarith

theorem effective_mean {ι : Type*} (s : Finset ι) (c w : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hu : ∑ i ∈ s, w i = 1) (a : ℝ)
    (ha : ∑ i ∈ s, w i*c i = a) :
    a^2 ≤ ∑ i ∈ s, w i*(c i)^2 := by
  have h : 0 ≤ ∑ i ∈ s, (w i*(c i)^2-2*a*(w i*c i)+a^2*w i) := by
    refine sum_nonneg fun i hi => ?_
    linarith [mul_nonneg (hw i hi) (sq_nonneg (c i-a))]
  rw [sum_add_distrib,sum_sub_distrib,← mul_sum,← mul_sum,ha,hu] at h
  linarith

end

#print axioms signed_operator
#print axioms pool_operator
#print axioms balanced_schedule
#print axioms singleton_schedule
#print axioms signed_coin
#print axioms transfer_mean
#print axioms compose_coin
#print axioms reflection_bound
#print axioms coin_bound
#print axioms simulate_flip
#print axioms simulate_coin
#print axioms blind_coin
#print axioms distinguish
#print axioms normalized_spread
#print axioms mix_sign
#print axioms invert_two
#print axioms weak_interval
#print axioms weak_converse
#print axioms hidden_extremes
#print axioms diameter_attained
#print axioms seven_cuts
#print axioms projective_zero
#print axioms one_draw_risk
#print axioms small_signal
#print axioms equal_risk
#print axioms rectangle
#print axioms patch_potential
#print axioms rectangle_test
#print axioms signed_path
#print axioms signed_ceiling
#print axioms linear_cost
#print axioms classical_joint
#print axioms sharp_uniform
#print axioms averaged_bound
#print axioms score_gauge
#print axioms adaptive_bound
#print axioms bias_product
#print axioms endpoint_calibration
#print axioms single_trial_lower
#print axioms signed_stability
#print axioms match_bound
#print axioms gap_bound
#print axioms rotate_saturates
#print axioms three_scores
#print axioms effective_mean
end Record292
