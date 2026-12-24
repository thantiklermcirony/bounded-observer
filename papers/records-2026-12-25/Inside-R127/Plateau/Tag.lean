import Mathlib.Analysis.InnerProductSpace.Orthonormal
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

namespace Tag
open Real Finset
open scoped InnerProductSpace
noncomputable section

/- A standing wave at the right wall. Squared norms of orthogonal
   components of its left incoming vector are p and 1-p. -/
def defect (t p : ℝ) := cos t ^ 2 * p + sin t ^ 2 * (1-p)

theorem selector (t p b : ℝ) (lo : 0 ≤ p) (hi : p ≤ 1)
    (h : defect t p ≤ b) :
    (1/2 ≤ sin t ^ 2 ∧ 1-p ≤ 2*b) ∨ (sin t ^ 2 < 1/2 ∧ p ≤ 2*b) := by
  unfold defect at h
  rcases le_or_gt (1/2 : ℝ) (sin t ^ 2) with big | small
  · left
    refine ⟨big, ?_⟩
    linarith [mul_nonneg (sq_nonneg (cos t)) lo,
      mul_le_mul_of_nonneg_right big (sub_nonneg.mpr hi)]
  · right
    refine ⟨small, ?_⟩
    have hc : 1/2 ≤ cos t ^ 2 := by linarith [sin_sq_add_cos_sq t]
    linarith [mul_le_mul_of_nonneg_right hc lo,
      mul_nonneg (sq_nonneg (sin t)) (sub_nonneg.mpr hi)]

theorem select_numeric (t p u : ℝ) (lo : 0 ≤ p) (hi : p ≤ 1)
    (h : defect t p ≤ (265*u/100000000)^2) :
    (1/2 ≤ sin t ^ 2 ∧ 1-p ≤ (4*u/1000000)^2) ∨
    (sin t ^ 2 < 1/2 ∧ p ≤ (4*u/1000000)^2) := by
  have d : 2*(265*u/100000000)^2 ≤ (4*u/1000000)^2 := by nlinarith [sq_nonneg u]
  rcases selector t p _ lo hi h with a|a
  · exact Or.inl ⟨a.1,a.2.trans d⟩
  · exact Or.inr ⟨a.1,a.2.trans d⟩

theorem phase_distance (p h u : ℝ) (hh : h^2=p) (hp : 0 ≤ h) (hu : h ≤ 1)
    (near : 1-p ≤ (4*u/1000000)^2) :
    2-2*h ≤ (57*u/10000000)^2 := by
  nlinarith [mul_nonneg hp (sub_nonneg.mpr hu),sq_nonneg u]

variable {E ι : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

theorem column_sum {v : ι → E} (hv : Orthonormal ℂ v)
    (s : Finset ι) {d : ℕ} (x : Fin d → E) (hx : ∀ j, ‖x j‖ = 1) :
    (∑ i ∈ s, ∑ j, ‖⟪v i,x j⟫_ℂ‖^2) ≤ (d:ℝ) := by
  rw [sum_comm]
  calc
    _ ≤ ∑ _ : Fin d, (1 : ℝ) := by
      apply sum_le_sum
      intro j _
      have q : ∑ i ∈ s, ‖⟪v i,x j⟫_ℂ‖ ^ 2 ≤ ‖x j‖ ^ 2 := hv.sum_inner_products_le (x j)
      simpa only [hx,one_pow] using q
    _ = _ := by simp

theorem bad_mass {v : ι → E} (hv : Orthonormal ℂ v)
    (s : Finset ι) {d : ℕ} (x : Fin d → E) (hx : ∀ j, ‖x j‖ = 1)
    (b : Fin d) (a : ℝ) (small : ∀ i ∈ s,
     ‖⟪v i,x b⟫_ℂ‖^2 ≤ a^2 * ∑ j, ‖⟪v i,x j⟫_ℂ‖^2) :
    (∑ i ∈ s, ‖⟪v i,x b⟫_ℂ‖^2) ≤ a^2 * d := by
  apply (sum_le_sum small).trans
  rw [← mul_sum]
  exact mul_le_mul_of_nonneg_left (column_sum hv s x hx) (sq_nonneg a)

theorem normalized_bad (w mass u : ℝ)
    (h : w ≤ (4*u/1000000)^2*306) (hm : 99/100 ≤ mass) :
    w/mass ≤ 5/1000000000*u^2 := by
  rw [div_le_iff₀ (by linarith : 0 < mass)]
  nlinarith only [h,mul_le_mul_of_nonneg_right hm (sq_nonneg u),sq_nonneg u]

omit [InnerProductSpace ℂ E] in
theorem clock_cost (s : Finset ι) (x : ι → E) :
    ‖∑ i ∈ s, x i‖^2 ≤ (s.card : ℝ) * ∑ i ∈ s, ‖x i‖^2 := by
  have c := Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul s
    (f:=fun _ => (1:ℝ)) (g:=fun i => ‖x i‖^2) (r:=fun i => ‖x i‖)
    (fun _ _ => zero_le_one) (fun _ _ => sq_nonneg _) (fun _ _ => by simp)
  have q := pow_le_pow_left₀ (norm_nonneg _) (norm_sum_le s x) 2
  simpa only [sum_const,nsmul_eq_mul,mul_one] using q.trans c

theorem pulse_symmetry (x : ℝ) :
    cos x ^ 2 + cos (π/2 - x) ^ 2 = 1 := by
  rw [Real.cos_pi_div_two_sub,add_comm,Real.sin_sq_add_cos_sq]


/- At a given mode let m be its unnormalised mass, n the mass of
   the event "blank or wrong", and w the wrong-only mass. -/
theorem integrated (n c u L : ℝ) (hu : 0 ≤ u) (hl : L*u ≤ 1048576)
    (inside outside : ℝ) (split : n = inside + outside)
    (exact : |inside-c| ≤ 35/10000*u)
    (tail : 0 ≤ outside) (leak : outside ≤ 3/10000000000*u^2*L) :
    |n-c| ≤ 39/10000*u := by
  obtain ⟨a,b⟩ := abs_le.mp exact
  rw [abs_le]
  constructor
  · linarith
  · linarith only [b,split,leak,hu,mul_le_mul_of_nonneg_right hl hu]

theorem mass_lower (m L u : ℝ) (hu : u ≤ 1) (hl : 0 < L)
    (hm : |m-L| ≤ 34/1000000*u*L) : 9999/10000*L ≤ m := by
  linarith only [(abs_le.mp hm).1, mul_le_mul_of_nonneg_right hu hl.le, hl]

theorem scaled (m n c u L : ℝ) (h0 : 0 ≤ u) (hu : u ≤ 1) (hl : 0 < L)
    (hc : 0 ≤ c) (hc' : c ≤ 120)
    (hm : |m-L| ≤ 34/1000000*u*L)
    (hn : |n-c| ≤ 39/10000*u) :
    |L*(n/m)-c| ≤ 8/1000*u := by
  have hp := mass_lower m L u hu hl hm
  have hpos : 0 < m := by linarith
  rw [← mul_div_assoc,div_sub' hpos.ne',abs_div,abs_of_pos hpos,div_le_iff₀ hpos]
  have b := mul_le_mul_of_nonneg_right hc' (show 0 ≤ u*L by positivity)
  have f := mul_le_mul_of_nonneg_right hp h0
  have l := (abs_le.mp hn)
  have k := (abs_le.mp hm)
  rw [abs_le]
  constructor
  · linarith only [mul_le_mul_of_nonneg_left l.1 hl.le,
      mul_le_mul_of_nonneg_left k.2 hc,b,f,mul_nonneg h0 hl.le]
  · linarith only [mul_le_mul_of_nonneg_left l.2 hl.le,
      mul_le_mul_of_nonneg_left k.1 hc,b,f,mul_nonneg h0 hl.le]

theorem wrong_mode (w m L u : ℝ) (hu : u ≤ 1) (hl : 0 < L)
    (hm : |m-L| ≤ 34/1000000*u*L)
    (hw : w ≤ 3/10000000000*u^2*L) :
    w/m ≤ 4/10000000000*u^2 := by
  have hp := mass_lower m L u hu hl hm
  rw [div_le_iff₀ (by linarith : 0 < m)]
  linarith only [hw,mul_le_mul_of_nonneg_right hp (sq_nonneg u),
    mul_nonneg (sq_nonneg u) hl.le]

theorem average (a b e : ℝ) (s : Finset ι) (p x : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (one : ∑ i ∈ s, p i = 1)
    (err : ∀ i ∈ s, |a*x i-b| ≤ e) :
    |a*(∑ i ∈ s, p i*x i)-b| ≤ e := by
  have q : a*(∑ i ∈ s, p i*x i)-b = ∑ i ∈ s, p i*(a*x i-b) := by
    simp_rw [mul_sub]
    rw [sum_sub_distrib, ← sum_mul, one, one_mul, mul_sum]
    exact congrArg (fun u => u - b) (sum_congr rfl (fun _ _ => by ring))
  rw [q]
  apply (abs_sum_le_sum_abs ..).trans
  calc
    _ ≤ ∑ i ∈ s, p i*e := by
      apply sum_le_sum
      intro i hi
      rw [abs_mul,abs_of_nonneg (hp i hi)]
      exact mul_le_mul_of_nonneg_left (err i hi) (hp i hi)
    _ = e := by rw [← sum_mul,one,one_mul]

theorem mixed (a b c u L p : ℝ) (hu : 0 ≤ u) (hl : 0 < L)
    (hc : 0 ≤ c) (hcl : c ≤ L) (hL : L*u ≤ 1048576)
    (ha : |L*a-c| ≤ 8/1000*u) (hb : 0 ≤ b) (hb' : b ≤ 1)
    (hp : 0 ≤ p) (hp' : p ≤ 1) (hsmall : p ≤ 5/1000000000*u^2) :
    |L*((1-p)*a+p*b)-c| ≤ 14/1000*u := by
  have g : |L*b-c| ≤ L := by
    rw [abs_le]
    constructor <;> nlinarith
  have h : p*L ≤ 6/1000*u := by
    linarith only [hu,mul_le_mul_of_nonneg_right hL hu,
      mul_le_mul_of_nonneg_right hsmall hl.le]
  rw [show L*((1-p)*a+p*b)-c = (1-p)*(L*a-c)+p*(L*b-c) by ring]
  apply (abs_add_le ..).trans
  rw [abs_mul,abs_mul,abs_of_nonneg hp,abs_of_nonneg (sub_nonneg.mpr hp')]
  linarith only [mul_le_mul_of_nonneg_left ha (sub_nonneg.mpr hp'),
    mul_le_mul_of_nonneg_left g hp,h,mul_nonneg hp hu]

theorem false_report (a b p u : ℝ)
    (ha : a ≤ 4/10000000000*u^2) (hb : b ≤ 1)
    (hp : 0 ≤ p) (hp' : p ≤ 1) (hsmall : p ≤ 5/1000000000*u^2) :
    (1-p)*a+p*b ≤ 54/10000000000*u^2 := by
  linarith only [mul_le_mul_of_nonneg_left ha (sub_nonneg.mpr hp'),
    mul_le_mul_of_nonneg_left hb hp,hsmall,mul_nonneg hp (sq_nonneg u)]

/- Combine the integrated packet assumptions over the whole band.
   "bad" contains orthonormal modes in the small-ready-overlap class.
   "good" uses conditional weights of the complementary class. -/
theorem residence {κ : Type*} (L c u mass : ℝ)
    (hu : 0 ≤ u) (hu' : u ≤ 1) (hl : 128 ≤ L)
    (hL : L*u ≤ 1048576) (hc : 0 ≤ c) (hc' : c ≤ 120)
    (hm : 99/100 ≤ mass)
    (bad : Finset ι) (v : ι → E) (hv : Orthonormal ℂ v)
    (x : Fin 306 → E) (hx : ∀ j, ‖x j‖ = 1) (b : Fin 306)
    (small : ∀ i ∈ bad, ‖⟪v i,x b⟫_ℂ‖^2 ≤
        (4*u/1000000)^2 * ∑ j, ‖⟪v i,x j⟫_ℂ‖^2)
    (good : Finset κ) (w inn out wrong m : κ → ℝ)
    (hw : ∀ i ∈ good, 0 ≤ w i) (one : ∑ i ∈ good, w i = 1)
    (intBound : ∀ i ∈ good, |inn i-c| ≤ 35/10000*u)
    (outBound : ∀ i ∈ good, 0 ≤ out i ∧ out i ≤ 3/10000000000*u^2*L)
    (wrongBound : ∀ i ∈ good, wrong i ≤ 3/10000000000*u^2*L)
    (massBound : ∀ i ∈ good, |m i-L| ≤ 34/1000000*u*L)
    (badFailure badWrong : ℝ)
    (hf : 0 ≤ badFailure) (hf' : badFailure ≤ 1) (hr : badWrong ≤ 1) :
    let p := (∑ i ∈ bad, ‖⟪v i,x b⟫_ℂ‖^2)/mass
    let fail := ∑ i ∈ good, w i*((inn i+out i)/m i)
    let other := ∑ i ∈ good, w i*(wrong i/m i)
    |L*((1-p)*fail+p*badFailure)-c| ≤ 14/1000*u ∧
    (1-p)*other+p*badWrong ≤ 54/10000000000*u^2 := by
  let p := (∑ i ∈ bad, ‖⟪v i,x b⟫_ℂ‖^2)/mass
  have mpos : 0 < mass := by linarith
  have lpos : 0 < L := by linarith
  have hp : 0 ≤ p := by
    exact div_nonneg (sum_nonneg (fun i _ => sq_nonneg _)) mpos.le
  have eps : p ≤ 5/1000000000*u^2 := by
    apply normalized_bad _ _ _ _ hm
    simpa using bad_mass hv bad x hx b (4*u/1000000) small
  have hp' : p ≤ 1 := by nlinarith
  constructor
  · apply mixed _ _ _ _ _ p hu lpos hc (by linarith) hL _ hf hf' hp hp' eps
    apply average L c _ good w (fun i => (inn i+out i)/m i) hw one
    intro i hi
    apply scaled _ _ c u L hu hu' lpos hc hc' (massBound i hi)
    exact integrated _ _ _ _ hu hL (inn i) (out i) rfl (intBound i hi)
      (outBound i hi).1 (outBound i hi).2
  · apply false_report _ _ p u _ hr hp hp' eps
    calc
      _ ≤ ∑ i ∈ good, w i * (4/10000000000*u^2) := by
          apply sum_le_sum
          intro i hi
          exact mul_le_mul_of_nonneg_left
            (wrong_mode _ _ _ _ hu' lpos (massBound i hi) (wrongBound i hi)) (hw i hi)
      _ = _ := by rw [← sum_mul,one,one_mul]

end
end Tag

#print axioms Tag.selector
#print axioms Tag.select_numeric
#print axioms Tag.phase_distance
#print axioms Tag.column_sum
#print axioms Tag.bad_mass
#print axioms Tag.normalized_bad
#print axioms Tag.clock_cost
#print axioms Tag.pulse_symmetry
#print axioms Tag.integrated
#print axioms Tag.mass_lower
#print axioms Tag.scaled
#print axioms Tag.wrong_mode
#print axioms Tag.average
#print axioms Tag.mixed
#print axioms Tag.false_report
#print axioms Tag.residence
