import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Algebra.BigOperators.NatAntidiagonal
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Analysis.Complex.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

open Matrix
open scoped ComplexOrder
namespace Record288
noncomputable section
set_option maxHeartbeats 2000000
set_option maxRecDepth 12000


open Real
/- Numerical and scalar parts of the fixed-query bound. -/
theorem query_window : 314 * (1/100 : ℝ) < π ∧ π < 315 * (1/100 : ℝ) := by
  constructor <;> linarith [pi_gt_d2,pi_lt_d2]

theorem no_early_crossing (n : ℕ) (h : n ≤ 314) :
    n * (1/100 : ℝ) < π := by
  have u : (n:ℝ) ≤ 314 := by exact_mod_cast h
  linarith [query_window.1]

theorem cos_sixth_bound : (866:ℝ)/1000 < cos (π/6) := by
  rw [Real.cos_pi_div_six]
  have b := Real.sq_sqrt (show (0:ℝ) ≤ 3 by norm_num)
  nlinarith [Real.sqrt_nonneg (3:ℝ)]

theorem height_factor {S : ℝ} (h : 4 ≤ S) :
    1/2 ≤ 1 / √(2+2*cos (π/(S+2))) ∧
    1 / √(2+2*cos (π/(S+2))) ≤ 5177/10000 := by
  have hs : 0 < S+2 := by linarith
  have sm : π/(S+2) ≤ π/6 := by
    rw [div_le_div_iff₀ hs (by norm_num : (0:ℝ)<6)]
    nlinarith [pi_pos]
  have c := Real.cos_le_cos_of_nonneg_of_le_pi
    (show 0 ≤ π/(S+2) by positivity) (show π/6 ≤ π by linarith [pi_pos]) sm
  have low : 866/1000 ≤ cos (π/(S+2)) := cos_sixth_bound.le.trans c
  have hi := Real.cos_le_one (π/(S+2))
  have e : 0 < 2+2*cos (π/(S+2)) := by linarith
  have d := Real.sq_sqrt e.le
  have p := Real.sqrt_pos.mpr e
  constructor
  · rw [le_div_iff₀ p]
    nlinarith
  · rw [div_le_iff₀ p]
    nlinarith

theorem strength {t : ℝ} (l : 1/2 ≤ t) (h : t ≤ 5177/10000) :
    99745/100000 ≤ 2*t*(1-t)/(t^2+(1-t)^2) ∧
    2*t*(1-t)/(t^2+(1-t)^2) ≤ 1 := by
  have x : 0 < t^2+(1-t)^2 := by nlinarith [sq_nonneg (1-t)]
  rw [le_div_iff₀ x,div_le_iff₀ x]
  constructor <;> nlinarith [sq_nonneg (2*t-1)]

theorem echo_threshold {s : ℝ} (lo : 99745/100000 ≤ s) (hi : s ≤ 1) :
    π < 315*(2*arcsin (s*sin (1/200))) ∧
    2*arcsin (s*sin (1/200)) ≤ 1/100 := by
  have hb := Real.sin_gt_sub_cube (show (0:ℝ) < 1/200 by norm_num)
  have pos : 0 < sin (1/200) := by linarith
  have g := mul_le_mul_of_nonneg_right lo pos.le
  have l : 0 ≤ s*sin (1/200) := by linarith
  have u : s*sin (1/200) ≤ sin (1/200) := mul_le_of_le_one_left pos.le hi
  have a := Real.arcsin_nonneg.mpr l
  have b := Real.sin_le a
  rw [Real.sin_arcsin (by linarith) (u.trans (Real.sin_le_one _))] at b
  have v := Real.arcsin_le_arcsin u
  rw [Real.arcsin_sin (by linarith [pi_gt_three]) (by linarith [pi_gt_three])] at v
  constructor <;> linarith [pi_lt_d4]

theorem all_large_widths {S : ℝ} (h : 4 ≤ S) :
    let t := 1 / √(2+2*cos (π/(S+2)))
    let s := 2*t*(1-t)/(t^2+(1-t)^2)
    314*(2*arcsin (s*sin (1/200))) < π ∧ π < 315*(2*arcsin (s*sin (1/200))) := by
  obtain ⟨l,u⟩ := height_factor h
  obtain ⟨a,b⟩ := strength l u
  obtain ⟨p,q⟩ := echo_threshold a b
  exact ⟨by linarith [query_window.1],p⟩

theorem chord_factor (p x : ℝ) :
    (1-p+p*cos x)^2+(p*sin x)^2=1-4*p*(1-p)*sin (x/2)^2 := by
  have a := Real.sin_sq_add_cos_sq x
  have b := Real.cos_two_mul (x/2)
  rw [show 2*(x/2)=x by ring] at b
  have c := Real.sin_sq_add_cos_sq (x/2)
  linear_combination p^2*a+2*p*(1-p)*b+4*p*(1-p)*c

theorem equal_mixing_best (p x : ℝ) :
    cos (x/2)^2 ≤ (1-p+p*cos x)^2+(p*sin x)^2 := by
  rw [chord_factor]
  nlinarith [Real.sin_sq_add_cos_sq (x/2),sq_nonneg ((1-2*p)*sin (x/2))]

theorem remaining_overlap {c : ℝ} (u : 0 ≤ c)
    (f : ℕ → ℝ) (z : f 0=1) (step : ∀ n, f n*c ≤ f (n+1)) (m : ℕ) :
    c^m ≤ f m := by
  induction m with
  | zero => simp [z]
  | succ m ih =>
    rw [pow_succ]
    exact (mul_le_mul_of_nonneg_right ih u).trans (step m)

theorem positive_fresh (n : ℕ) :
    0 < (cos (1/200))^n := by
  apply pow_pos
  exact Real.cos_pos_of_mem_Ioo ⟨by linarith [pi_gt_three],by linarith [pi_gt_three]⟩

theorem split_margin {e s a : ℝ} (hi : e ≤ 37/10000)
    (p : a ≤ 8/100) (q : s ≤ 101*e) : 2*(a+s) < 1-e := by
  linarith

theorem narrow_tail : (60:ℕ)*9695^314*10000 ≤ 37*10000^314 := by
  decide +kernel

/- A phase on an answer can pass through any map carrying that answer.
No square-dimension or trace-preservation assumption is used here. -/
section Ports
variable {ι ο : Type} [Fintype ι] [Fintype ο] [DecidableEq ι] [DecidableEq ο]

theorem mismatch_identity (P : Matrix ι ι ℂ) (Q : Matrix ο ο ℂ) (V : Matrix ο ι ℂ) :
    Q * V - V * P = Q * V * (1-P) - (1-Q) * V * P := by
  simp only [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one, Matrix.one_mul]
  abel

theorem pass_phase (P : Matrix ι ι ℂ) (Q : Matrix ο ο ℂ) (V : Matrix ο ι ℂ)
    (z : ℂ) (h : Q*V=V*P) : (1+z • Q)*V=V*(1+z • P) := by
  simp only [Matrix.add_mul,Matrix.mul_add,Matrix.one_mul,Matrix.mul_one,Matrix.smul_mul,Matrix.mul_smul,h]

theorem wrong_ports (P : Matrix ι ι ℂ) (Q : Matrix ο ο ℂ) (V : Matrix ο ι ℂ)
    (z : ℂ) : (1+z • Q)*V-V*(1+z • P)=z • (Q*V*(1-P)-(1-Q)*V*P) := by
  rw [← mismatch_identity]
  simp only [Matrix.add_mul,Matrix.mul_add,Matrix.one_mul,Matrix.mul_one,Matrix.smul_mul,Matrix.mul_smul,smul_sub]
  abel

omit [Fintype ι] [DecidableEq ι] in
theorem wrong_orthogonal (Q : Matrix ο ο ℂ) (h : Q*Q=Q)
    (V : Matrix ο ι ℂ) : Q * ((1-Q)*V) = 0 := by
  rw [← Matrix.mul_assoc,Matrix.mul_sub,Matrix.mul_one,h,sub_self,Matrix.zero_mul]

omit [DecidableEq ι] [DecidableEq ο] in
theorem echo_branch (W U : Matrix ι ι ℂ) (V : Matrix ο ι ℂ) (T : Matrix ο ο ℂ)
    (x : ι → ℂ) (z : ℂ) (phase : W *ᵥ (U *ᵥ x) = z • x) (p : T*V=V*W) :
    T *ᵥ (V *ᵥ (U *ᵥ x))=z • (V *ᵥ x) := by
  rw [mulVec_mulVec,p,← mulVec_mulVec,phase,mulVec_smul]

omit [DecidableEq ι] in
theorem split_cancel (H K B C : Matrix ι ι ℂ) (g : ℂ)
    (h : (H-g • K)*B=H*C) : H*(C-B)+g • (K*B)=0 := by
  rw [sub_mul, Matrix.smul_mul] at h
  rw [mul_sub,← h]
  abel
end Ports

/- Angular loss on a reference trajectory and the worst pair. -/
theorem accumulate (d e : ℕ → ℝ) (h : d 0=0) (u : ∀ t, d (t+1) ≤ d t+e t)
    (n : ℕ) : d n ≤ ∑ t ∈ Finset.range n, e t := by
  induction n with
  | zero => simp [h]
  | succ n ih =>
    rw [Finset.sum_range_succ]
    exact (u n).trans (add_le_add_left ih _)

theorem smoothing_sign {a b : ℝ} (p : a ≤ b) (q : a+b ≤ 1) :
    a*(1-a) ≤ b*(1-b) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr p) (sub_nonneg.mpr q)]

theorem unit_disc {a x y : ℝ} (p : 0 ≤ cos a) (q : 0 ≤ sin a)
    (h : cos a ≤ x) (u : x^2+y^2 ≤ 1) : -sin a ≤ y := by
  nlinarith [Real.sin_sq_add_cos_sq a]

theorem decision_component {a b x y : ℝ} (ca : 0 ≤ cos a) (sa : 0 ≤ sin a)
    (cb : 0 ≤ cos b) (sb : 0 ≤ sin b) (h : cos b ≤ x) (u : x^2+y^2 ≤ 1) :
    sin (a-b) ≤ x*sin a+y*cos a := by
  rw [Real.sin_sub]
  nlinarith [mul_le_mul_of_nonneg_right (unit_disc cb sb h u) ca,
    mul_le_mul_of_nonneg_right h sa]

theorem mismatch_crossing (n : ℝ) (a b : ℝ) :
    n*a-2*(n*b)=n*(a-2*b) := by ring

theorem midpoint_limit {x e : ℝ} (q : x ≤ 2*e) (n : ℕ) :
    (1+sin (n*max (x-2*e) 0))/2=1/2 := by
  rw [max_eq_right (sub_nonpos.mpr q)]
  simp

theorem nonzero_noise (p : ℝ) (h : 0 < p) (n : ℕ) :
    1-p^n/2<1 := by linarith [pow_pos h n]

theorem early_denominator : (1:ℝ) < 101*sin (1/100) := by
  linarith [Real.sin_gt_sub_cube (show (0:ℝ) < 1/100 by norm_num)]

theorem late_phase : |cos (157/100)| ≤ 8/100*(2*sin (1/200)) := by
  rw [← Real.sin_pi_div_two_sub]
  have l : 0 < π/2-157/100 := by linarith [pi_gt_d4]
  have u : π/2-157/100 < π := by linarith [pi_pos]
  rw [abs_of_pos (Real.sin_pos_of_pos_of_lt_pi l u)]
  linarith [Real.sin_le l.le, Real.sin_gt_sub_cube (show (0:ℝ) < 1/200 by norm_num), pi_lt_d6]

theorem prefix_bound {a b c d : ℝ}
    (h : a ≤ b*c) (p : 0 ≤ b) (l : c ≤ d) : a ≤ b*d :=
  h.trans (mul_le_mul_of_nonneg_left l p)

theorem response_bound {a b r : ℝ} (p : 0 ≤ a) (q : a ≤ 1)
    (e : |a-b| ≤ r) (t : r ≤ 1) :
    |a^2-b^2| ≤ 3*r := by
  have y : |a+b| ≤ 3 := by
    rw [abs_le] at e ⊢
    constructor <;> linarith
  rw [sq_sub_sq,abs_mul]
  rw [mul_comm |a+b|]
  simpa only [mul_comm r] using mul_le_mul e y (abs_nonneg _) ((abs_nonneg _).trans e)

theorem phase_sum (z : ℂ) (n : ℕ) (w : ℕ → ℂ) (init : w 0=1)
    (step : ∀ t, w (t+1)=z*w t) : w n=z^n := by
  induction n with
  | zero => simpa using init
  | succ n ih => rw [step,ih,pow_succ']

theorem two_error_bound {x y a b : ℝ} (p : x^2+y^2 ≤ a)
    (h : b^2 ≤ 4) :
    (x*b)^2+(y*b)^2 ≤ 4*a := by
  nlinarith [mul_le_mul_of_nonneg_right p (sq_nonneg b),
    mul_le_mul_of_nonneg_left h (show 0 ≤ a by nlinarith [sq_nonneg x,sq_nonneg y])]

theorem net_angle {n : ℕ} {x z : ℝ}
    (a : 0 ≤ z) (b : 2*z ≤ x) (t : (n:ℝ)*x ≤ π/2) :
    0 ≤ (n:ℝ)*(x-2*z) ∧ (n:ℝ)*(x-2*z) ≤ π/2 := by
  constructor
  · exact mul_nonneg (by positivity) (by linarith)
  · nlinarith [mul_nonneg (show (0:ℝ) ≤ n by positivity) a]

theorem cut_gain {r d x a : ℝ} (h : x^2 ≤ d*a) :
    (r*x)^2 ≤ r^2*d*a := by
  nlinarith [mul_le_mul_of_nonneg_left h (sq_nonneg r)]

theorem margin_at_four :
    (5+√5)/(2*(2+√3)) < (9695:ℝ)/10000 := by
  have f := Real.sq_sqrt (by norm_num : (0:ℝ)≤5)
  have g := Real.sq_sqrt (by norm_num : (0:ℝ)≤3)
  have a : √5 < 22361/10000 := by nlinarith
  have b : 173205/100000 < √3 := by nlinarith [sqrt_nonneg (3:ℝ)]
  rw [div_lt_iff₀ (by positivity)]
  linarith

end

#print axioms query_window
#print axioms no_early_crossing
#print axioms cos_sixth_bound
#print axioms height_factor
#print axioms strength
#print axioms echo_threshold
#print axioms all_large_widths
#print axioms chord_factor
#print axioms equal_mixing_best
#print axioms remaining_overlap
#print axioms positive_fresh
#print axioms split_margin
#print axioms narrow_tail
#print axioms mismatch_identity
#print axioms pass_phase
#print axioms wrong_ports
#print axioms wrong_orthogonal
#print axioms echo_branch
#print axioms split_cancel
#print axioms accumulate
#print axioms smoothing_sign
#print axioms unit_disc
#print axioms decision_component
#print axioms mismatch_crossing
#print axioms midpoint_limit
#print axioms nonzero_noise
#print axioms early_denominator
#print axioms late_phase
#print axioms prefix_bound
#print axioms response_bound
#print axioms phase_sum
#print axioms two_error_bound
#print axioms net_angle
#print axioms cut_gain
#print axioms margin_at_four
end Record288
