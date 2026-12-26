import Mathlib.Analysis.Convex.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FinCases
import Mathlib.Algebra.BigOperators.Fin

namespace Record236
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


/- The lapse constraint and the sign of the longitudinal rate. -/
theorem lapse_constraint (t b h : ℝ) (hb : 0 < b) :
    b * (-(b/(4*t)+h/b)) + b^2/(4*t) + h = 0 := by
  by_cases ht : t = 0
  · subst t
    field_simp
    ring
  field_simp
  ring

theorem log_rate (t h b : ℝ) (hb : 0 < b) :
    HasDerivAt (fun z => z/(4*t)+h/z) (1/(4*t)-h/b^2) b := by
  have h₁ := (hasDerivAt_id' b).div_const (4*t)
  have h₂ := (hasDerivAt_const b h).div (hasDerivAt_id' b) hb.ne'
  convert h₁.add h₂ using 1
  ring

theorem stiff_positive (a b c : ℝ) (hc : 0 ≤ c) :
    0 < 1/4 + (a^2+b^2)/4 + c*a^2/2 := by
  nlinarith [mul_nonneg hc (sq_nonneg a)]

theorem quantum_of_action (n : ℝ) (h : 0 < n) :
    n^2*(1/n^2) = 1 := by field_simp

theorem scaled_commutator (n : ℝ) (h : 0 < n) :
    n*(1/n^2) = 1/n := by field_simp

/- Integrate a real overlap deficit relative to an energy primitive.
   The derivative bound and endpoint values are hypotheses. -/
theorem overlap_integral {f g : ℝ → ℝ} {a b c L : ℝ}
    (hab : a ≤ b) (hc : 0 ≤ c)
    (ha : f a = 0) (hg : g a = 0) (hb : g b ≤ L)
    (df : ∀ x, DifferentiableAt ℝ f x)
    (dg : ∀ x, DifferentiableAt ℝ g x)
    (bound : ∀ x ∈ Set.Icc a b, deriv f x ≤ c * deriv g x) :
    f b ≤ c * L := by
  let r := fun x => c * g x - f x
  have hd (x : ℝ) : HasDerivAt r (c * deriv g x - deriv f x) x :=
    ((dg x).hasDerivAt.const_mul c).sub (df x).hasDerivAt
  have mono := monotoneOn_of_deriv_nonneg (f:=r) (convex_Icc a b)
    (fun x _ => (hd x).continuousAt.continuousWithinAt)
    (fun x _ => (hd x).differentiableAt.differentiableWithinAt)
    (fun x hx => by rw [(hd x).deriv]; exact sub_nonneg.mpr (bound x (interior_subset hx)))
  have rr := mono (Set.left_mem_Icc.mpr hab) (Set.right_mem_Icc.mpr hab) hab
  dsimp [r] at rr
  rw [ha,hg] at rr
  linarith [mul_le_mul_of_nonneg_left hb hc]

theorem resource (budget k energy n gap success : ℝ)
    (hk : 0 < k) (he : 0 < energy) (hn : 0 < n)
    (h : gap^2 ≤ 2*k*energy*budget/n^2)
    (s : success ≤ 1/2 + gap) (good : 3/4 ≤ success) :
    n^2/(32*k*energy) ≤ budget := by
  have lo : 1/4 ≤ gap := by linarith
  have h2 : (1:ℝ)/16 ≤ gap^2 := by nlinarith
  have h3 := (le_div_iff₀ (pow_pos hn 2)).mp (h2.trans h)
  field_simp
  nlinarith

theorem passive_resource (budget k energy n : ℝ)
    (hk : 0 < k) (he : 0 < energy) (hn : 0 < n)
    (success : 3/4 ≤ 1/2 + k*energy*budget/(2*n^2)) :
    n^2/(2*k*energy) ≤ budget := by
  have h : 1/4 ≤ k*energy*budget/(2*n^2) := by linarith
  have hx := (le_div_iff₀ (show 0 < 2*n^2 by positivity)).mp h
  field_simp
  nlinarith

/- Norm estimates for quantum branch comparisons. -/
theorem joint_bound {X : Type*} [PseudoMetricSpace X] (x y z : X) (r : ℝ)
    (h₁ : dist x z ≤ 47*r) (h₂ : dist y z ≤ 6*r) :
    dist x y ≤ 53*r := by
  linarith [dist_triangle x z y,dist_comm y z]

theorem wrong_port {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
    (x y : X) (N : ℝ) (hN : 0 < N)
    (h : dist x y ≤ 53 / Real.sqrt N) :
    ‖(2:ℝ)⁻¹ • (x-y)‖^2 ≤ 2809 / (4*N) := by
  rw [norm_smul,Real.norm_eq_abs,abs_of_pos (by norm_num : (0:ℝ) < 2⁻¹)]
  rw [dist_eq_norm] at h
  have s := Real.sqrt_pos.mpr hN
  have h2 : ‖x-y‖^2 ≤ (53/Real.sqrt N)^2 := by
    gcongr
  rw [div_pow,Real.sq_sqrt hN.le] at h2
  field_simp at h2 ⊢
  nlinarith

theorem conditioning (q β p e bad : ℝ) (hβ : 0 < β) (hq : 0 ≤ q) (hu : q < 1)
    (gate : β*(1-q) ≤ p) (h : bad ≤ e*p+q) :
    bad/p ≤ e+q/(β*(1-q)) := by
  have pos : 0 < β*(1-q) := mul_pos hβ (sub_pos.mpr hu)
  have hp := pos.trans_le gate
  have m : q/p ≤ q/(β*(1-q)) := div_le_div_of_nonneg_left hq pos gate
  calc
    _ ≤ (e*p+q)/p := div_le_div_of_nonneg_right h hp.le
    _ = e + q/p := by field_simp
    _ ≤ _ := add_le_add_right m _

theorem signature (a : ℝ) (ha : a^2 = 1/2) :
    (16*Real.pi)*a^2/4*(1-1/2)=Real.pi := by rw [ha]; ring

theorem oscillation (z : ℝ) :
    Real.sin z ^ 4 = 3/8 - Real.cos (2*z)/2 + Real.cos (4*z)/8 := by
  rw [show 4*z = 2*(2*z) by ring,Real.cos_two_mul (2*z),Real.cos_two_mul z,
      show Real.sin z ^ 4 = (Real.sin z ^ 2)^2 by ring,Real.sin_sq]
  ring

theorem volume_cost (v : ℝ) (hv : 0 < v) (s d : ℝ)
    (hs : d/12 - 7/(16*v^2) ≤ -s)
    (hd : 1/15 ≤ d) (hn : 16 ≤ v) : 1/300 < -s := by
  have er : 7/(16*v^2) ≤ 7/(16*16^2 : ℝ) := by
    apply div_le_div_of_nonneg_left (by norm_num) (by norm_num)
    nlinarith
  linarith

theorem two_cycles (ω : ℝ) (h : 0 < ω) :
    (4*Real.pi/ω)*(ω/2)^2+(Real.pi/ω)*(2*ω)^2 =
      (5*Real.pi/ω)*ω^2 := by field_simp; ring

theorem faithful_return {𝕂 : Type*} [Field 𝕂] (overlap tag : 𝕂)
    (h : overlap=overlap*tag) (nonzero : overlap ≠ 0) : tag=1 := by
  apply mul_left_cancel₀ nonzero
  rw [mul_one,← h]

theorem frequency_budget (n : ℝ) (h : 256 ≤ n) :
    (1+ (51:ℝ)/(100*n))^2 * (1/(1-13/(100*n))) - 1 ≤ 2/n := by
  have hp : 0 < n := by linarith
  have hq : 0 < 1 - 13/(100*n) := by
    have : 13/(100*n) < 1 := by
      rw [div_lt_iff₀ (by positivity)]
      linarith
    linarith
  have hqq : 0 < 100*n-13 := by linarith
  field_simp
  nlinarith

theorem residual_budget (n b κ : ℝ) (hn : 16 ≤ n) (hb : 255/256 ≤ b)
    (hk : κ ≤ 16*(22/7)) :
    (6*(7/10)/n + 2/n^4 + (4/5)*κ/n)/b ≤ 46/n := by
  have pos : 0 < n := by linarith
  have pb : 0 < b := by linarith
  have h3 : 16^3 ≤ n^3 := by gcongr
  have ht : 2/n^4 ≤ (1/1000)/n := by
    field_simp
    linarith
  rw [div_le_iff₀ pb]
  apply le_trans (add_le_add_left (add_le_add_right ht _) _)
  field_simp
  linarith

theorem selected_gate : (53/(2*1024 : ℝ)+ (22/7)/38)^2 +
    ((320*(22/7)/2^20)^2)/((1/20)*(1-(320*(22/7)/2^20)^2)) < 12/1000 := by
  norm_num

theorem detector_demo : (53/(2*1024 : ℝ))^2 < 67/100000 ∧
    (8/(1/10 : ℝ)+47)^2/2^20 < 16/1000 ∧ 53/(2*1024 : ℝ) < 26/1000 := by
  norm_num

end

#print axioms lapse_constraint
#print axioms log_rate
#print axioms stiff_positive
#print axioms quantum_of_action
#print axioms scaled_commutator
#print axioms overlap_integral
#print axioms resource
#print axioms passive_resource
#print axioms joint_bound
#print axioms wrong_port
#print axioms conditioning
#print axioms signature
#print axioms oscillation
#print axioms volume_cost
#print axioms two_cycles
#print axioms faithful_return
#print axioms frequency_budget
#print axioms residual_budget
#print axioms selected_gate
#print axioms detector_demo
end Record236
