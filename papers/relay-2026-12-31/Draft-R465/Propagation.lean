import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-! R465. Two differences of a contractive exponential, and sequential distinguishability. -/
noncomputable section
namespace Propagation465
open NormedSpace Set

variable {A : Type} [NormedRing A] [NormedAlgebra ℝ A] [CompleteSpace A]

def flow (X : A) (t : ℝ) := exp (t • X)
def bounded (X : A) := ∀ t : ℝ, ‖flow X t‖ ≤ 1

def arc (X Y : A) (t s : ℝ) := flow X s * flow Y (t-s)
def velocity (X Y : A) (t s : ℝ) := flow X s * (X-Y) * flow Y (t-s)

theorem arc_velocity (X Y : A) (t s : ℝ) :
    HasDerivAt (arc X Y t) (velocity X Y t s) s := by
  have h := (hasDerivAt_exp_smul_const' Y (t-s)).scomp s
    ((hasDerivAt_id' s).const_sub t)
  have h' : HasDerivAt (fun u => flow Y (t-u)) (-(Y*flow Y (t-s))) s := by
    simpa [Function.comp_def, flow] using h
  have e : velocity X Y t s =
      flow X s*X*flow Y (t-s) + flow X s * (-(Y*flow Y (t-s))) := by
    unfold velocity
    rw [mul_sub, sub_mul, mul_neg, ← mul_assoc (flow X s) Y, sub_eq_add_neg]
  rw [e]
  exact (hasDerivAt_exp_smul_const X s).mul h'

omit [NormedAlgebra ℝ A] [CompleteSpace A] in
theorem left_contraction {U : A} (hu : ‖U‖ ≤ 1) (X : A) :
    ‖U * X‖ ≤ ‖X‖ :=
  (norm_mul_le _ _).trans (mul_le_of_le_one_left (norm_nonneg _) hu)

omit [NormedAlgebra ℝ A] [CompleteSpace A] in
theorem right_contraction {U : A} (hu : ‖U‖ ≤ 1) (X : A) :
    ‖X * U‖ ≤ ‖X‖ :=
  (norm_mul_le _ _).trans (mul_le_of_le_one_right (norm_nonneg _) hu)

theorem firstDifference {X Y : A} (hx : bounded X) (hy : bounded Y)
    {t : ℝ} (ht : 0 ≤ t) :
    ‖flow X t - flow Y t‖ ≤ ‖X-Y‖ * t := by
  have h : ∀ x ∈ Icc 0 t, HasDerivWithinAt (arc X Y t) (velocity X Y t x) (Icc 0 t) x :=
    fun x _ => (arc_velocity X Y t x).hasDerivWithinAt
  have b : ∀ x ∈ Ico 0 t, ‖velocity X Y t x‖ ≤ ‖X-Y‖ := by
    intro x _
    exact (right_contraction (hy _) _).trans (left_contraction (hx _) _)
  have g := norm_image_sub_le_of_norm_deriv_le_segment' h b t (right_mem_Icc.mpr ht)
  simpa [arc, flow] using g

theorem velocitySum {P M X : A} (hp : bounded P) (hm : bounded M) (hx : bounded X)
    (t : ℝ) {s : ℝ} (hs : 0 ≤ s) :
    ‖velocity P X t s + velocity M X t s‖ ≤
      ‖P+M-X-X‖ + (‖P-X‖^2+‖M-X‖^2)*s := by
  have e : velocity P X t s + velocity M X t s =
      (flow X s*(P+M-X-X) + ((flow P s-flow X s)*(P-X) +
      (flow M s-flow X s)*(M-X))) * flow X (t-s) := by
    unfold velocity
    noncomm_ring
  have g (Y : A) (hy : bounded Y) :
      ‖(flow Y s-flow X s)*(Y-X)‖ ≤ ‖Y-X‖^2*s := by
    apply le_trans (norm_mul_le _ _)
    apply le_trans (mul_le_mul_of_nonneg_right (firstDifference hy hx hs) (norm_nonneg _))
    exact le_of_eq (by ring)
  rw [e, add_mul (‖P-X‖^2)]
  exact (right_contraction (hx _) _).trans ((norm_add_le _ _).trans
    (add_le_add (left_contraction (hx _) _) ((norm_add_le _ _).trans
      (add_le_add (g P hp) (g M hm)))))

theorem secondDifference {P M X : A} (hp : bounded P) (hm : bounded M) (hx : bounded X)
    {t : ℝ} (ht : 0 ≤ t) :
    ‖flow P t + flow M t - flow X t - flow X t‖ ≤
      ‖P+M-X-X‖*t + (‖P-X‖^2+‖M-X‖^2)*t^2/2 := by
  let f := fun s => arc P X t s + arc M X t s - flow X t - flow X t
  let v := fun s => velocity P X t s + velocity M X t s
  have h : ∀ s, HasDerivAt f (v s) s :=
    fun s => (((arc_velocity P X t s).add
      (arc_velocity M X t s)).sub_const _).sub_const _
  let a := ‖P+M-X-X‖
  let b := ‖P-X‖^2+‖M-X‖^2
  let g := fun s => a*s + b*s^2/2
  have dg : ∀ s, HasDerivAt g (a+b*s) s := by
    intro s
    have e := ((hasDerivAt_id' s).const_mul a).add
      ((((hasDerivAt_id' s).pow 2).const_mul b).div_const 2)
    convert e using 1
    norm_num
    ring
  have h0 : ‖f 0‖ ≤ g 0 := by
    simp [f,g,arc,flow]
  have h1 := image_norm_le_of_norm_deriv_right_le_deriv_boundary
    (a:=0) (b:=t) (f:=f) (f':=v) (B:=g) (B':=fun s => a+b*s)
    (fun s _ => (h s).continuousAt.continuousWithinAt)
    (fun s _ => (h s).hasDerivWithinAt) h0 dg
    (fun s hs => velocitySum hp hm hx t hs.1) (right_mem_Icc.mpr ht)
  simpa [a,b,g,f,arc,flow] using h1

section Experiment
variable {E : Type} [NormedAddCommGroup E]

theorem sequential (x y : ℕ → E) (h0 : x 0 = y 0)
    (a : ℝ) (h : ∀ n, ‖x (n+1) - y (n+1)‖ ≤ ‖x n - y n‖ + a) (k : ℕ) :
    ‖x k - y k‖ ≤ k*a := by
  induction k with
  | zero => simp [h0]
  | succ k ih =>
    rw [Nat.cast_succ, add_mul, one_mul]
    exact (h k).trans (add_le_add_left ih _)

theorem distinguish (x y : ℕ → E) (h0 : x 0 = y 0)
    (a : ℝ) (h : ∀ n, ‖x (n+1) - y (n+1)‖ ≤ ‖x n - y n‖ + 2*a)
    (k : ℕ) (success : 1/3 ≤ ‖x k - y k‖) :
    1 ≤ 6*(k:ℝ)*a := by
  linarith [success.trans (sequential x y h0 (2*a) h k)]

theorem changed_step (U V : E → E)
    (hu : ∀ x y, ‖U x - U y‖ ≤ ‖x-y‖) (x y : E) (a : ℝ)
    (ha : ‖U y - V y‖ ≤ a) : ‖U x - V y‖ ≤ ‖x-y‖ + a := by
  calc
    _ = ‖(U x - U y)+(U y - V y)‖ := by rw [sub_add_sub_cancel]
    _ ≤ _ := (norm_add_le _ _).trans (add_le_add (hu x y) ha)

end Experiment

theorem invisible_link (N : ℕ) (hn : 0 < N) (k : ℕ) :
    ∃ (q : ℕ) (b : ℝ), 0 < q ∧ 0 < b ∧
      (((N:ℝ)*q)^2*b^2 = 1) ∧ (k:ℝ)*(2*b) < 1/3 := by
  let q := 6*k+1
  have h : 6*(k:ℝ) < (N:ℝ)*q := by
    have h1 : 6*k < N*q := lt_of_lt_of_le (by dsimp [q]; omega : 6*k < q)
      (by simpa using Nat.mul_le_mul_right q hn)
    exact_mod_cast h1
  have hnq : 0 < (N:ℝ)*q := lt_of_le_of_lt (by positivity) h
  refine ⟨q,1/((N:ℝ)*q), by dsimp [q]; omega, by positivity, ?_, ?_⟩
  · rw [div_pow, one_pow, mul_one_div, div_self (pow_ne_zero 2 hnq.ne')]
  · rw [mul_one_div, ← mul_div_assoc, div_lt_div_iff₀ hnq (by norm_num : (0:ℝ)<3)]
    linarith

theorem shortfall {N q : ℕ} (hn : 0 < N) (hq : 0 < q)
    (k : ℕ) (cost : 1 ≤ 6*(k:ℝ)*(1/((N:ℝ)*q))) :
    (N:ℝ)*q ≤ 6*(k:ℝ) := by
  rw [mul_one_div, le_div_iff₀ (by positivity : 0 < (N:ℝ)*q),one_mul] at cost
  exact cost

theorem fifth_site (a t : ℝ) (ha : 0 < a) (h : a^2 + 2*t + 2*(t/a)^2 ≤ 1) :
    2*t ≤ Real.sqrt 2 - 1 := by
  have g : a^2+2*(t/a)^2 ≥ 2*Real.sqrt 2*t := by
    have x := sq_nonneg (a-Real.sqrt 2*(t/a))
    rw [sub_sq, mul_pow (Real.sqrt 2), Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)] at x
    have e : 2*a*(Real.sqrt 2*(t/a)) = 2*Real.sqrt 2*t := by field_simp
    linarith
  have d := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)
  apply le_of_mul_le_mul_right _ (show 0 < 1+Real.sqrt 2 by positivity)
  nlinarith

theorem foldedOne (z x c : ℝ) (hc : 0 ≤ c) (hz : z^2 ≤ x^2)
    (w : ℝ) (hw : 0 ≤ w) (hcut : z^2 ≠ x^2 → 1 ≤ w) :
    (x^2-z^2)*c ≤ w*x^2*c ∧ 0 ≤ (x^2-z^2)*c := by
  refine ⟨mul_le_mul_of_nonneg_right ?_ hc, mul_nonneg (sub_nonneg.mpr hz) hc⟩
  by_cases eq : z^2 = x^2
  · rw [eq, sub_self]
    exact mul_nonneg hw (sq_nonneg _)
  exact le_trans (sub_le_self _ (sq_nonneg _))
    (le_mul_of_one_le_left (sq_nonneg _) (hcut eq))

theorem foldedSum {ι : Type} (s : Finset ι) (z x c w : ι → ℝ)
    (hc : ∀ i, 0 ≤ c i) (hz : ∀ i, (z i)^2 ≤ (x i)^2)
    (hw : ∀ i, 0 ≤ w i) (hcut : ∀ i, (z i)^2 ≠ (x i)^2 → 1 ≤ w i) :
    let diff := (∑ i ∈ s, (x i)^2*c i) - ∑ i ∈ s, (z i)^2*c i
    0 ≤ diff ∧ diff ≤ ∑ i ∈ s, w i*(x i)^2*c i := by
  dsimp only
  rw [← Finset.sum_sub_distrib]
  simp_rw [← sub_mul]
  exact ⟨Finset.sum_nonneg (fun i _ => (foldedOne _ _ _ (hc i) (hz i) _ (hw i) (hcut i)).2),
    Finset.sum_le_sum (fun i _ => (foldedOne _ _ _ (hc i) (hz i) _ (hw i) (hcut i)).1)⟩

theorem windingEnergy {ι : Type} (s : Finset ι) (w t : ι → ℝ)
    (hw : ∀ i, 0 < w i) (ht : ∀ i, 0 ≤ t i) :
    (∑ i ∈ s, w i*t i) = 0 ↔ ∀ i ∈ s, t i = 0 := by
  rw [Finset.sum_eq_zero_iff_of_nonneg (fun i _ => mul_nonneg (hw i).le (ht i))]
  simp [mul_eq_zero, fun i => (hw i).ne']

theorem allocation (a S e : ℝ) (hs : 0 ≤ S) (ha : 0 ≤ a) (he : 0 < e)
    (h : e < a*S) : (⌈a*S/e⌉₊:ℝ) ≤ 2*(a*S/e) := by
  have one : 1 < a*S/e := (lt_div_iff₀ he).mpr (by simpa)
  linarith [Nat.ceil_lt_add_one (div_nonneg (mul_nonneg ha hs) he.le)]

theorem positiveScale (y : ℝ) :
    (4*(y^2/4)-y^2*(4-y)^2/16)/3 = (4*y^3+(4-y)*y^3)/48 := by
  ring

theorem scale_nonnegative (y : ℝ) (hy : 0 ≤ y) (h : y ≤ 4) :
    0 ≤ (4*(y^2/4)-y^2*(4-y)^2/16)/3 := by
  rw [positiveScale]
  have h' : 0 ≤ 4-y := by linarith
  positivity

theorem alias_sector (k : ℕ) (w : ℝ) :
    Real.cos (2*k*(Real.pi-w)) = Real.cos (2*k*w) := by
  rw [show 2*(k:ℝ)*(Real.pi-w) = -(2*k*w)+k*(2*Real.pi) by ring,
      Real.cos_add_nat_mul_two_pi, Real.cos_neg]

theorem echo_bound (g a : ℝ) (m : ℕ) (p e : ℝ)
    (he : |e| ≤ g+(m:ℝ)*a*g)
    (hp : p = 1-e^2) : 1-(g+(m:ℝ)*a*g)^2 ≤ p := by
  rw [hp]
  have h := pow_le_pow_left₀ (abs_nonneg _) he 2
  rw [sq_abs] at h
  linarith

end Propagation465

#print axioms Propagation465.arc_velocity
#print axioms Propagation465.left_contraction
#print axioms Propagation465.right_contraction
#print axioms Propagation465.firstDifference
#print axioms Propagation465.velocitySum
#print axioms Propagation465.secondDifference
#print axioms Propagation465.sequential
#print axioms Propagation465.distinguish
#print axioms Propagation465.changed_step
#print axioms Propagation465.invisible_link
#print axioms Propagation465.shortfall
#print axioms Propagation465.fifth_site
#print axioms Propagation465.foldedOne
#print axioms Propagation465.foldedSum
#print axioms Propagation465.windingEnergy
#print axioms Propagation465.allocation
#print axioms Propagation465.positiveScale
#print axioms Propagation465.scale_nonnegative
#print axioms Propagation465.alias_sector
#print axioms Propagation465.echo_bound
