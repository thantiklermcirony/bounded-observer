import Mathlib.Analysis.Complex.CauchyIntegral
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.LinearCombination

open Complex Set MeasureTheory intervalIntegral
open scoped Interval
noncomputable section
namespace Arc

def square (R : ℝ) := reProdIm (Icc 0 R) (Icc 0 R)
def K (G : ℂ → ℂ) (z : ℂ) : ℂ := G z / (z+I)^2

theorem edge (G : ℂ → ℂ) (R : ℝ) (hr : 0 < R)
    (hc : DifferentiableOn ℂ G (square R))
    (bound : ∀ z ∈ square R, ‖G z‖ ≤ 1) :
    ‖∫ x : ℝ in 0..R, K G x‖ ≤ 1+2/R := by
  have hd : DifferentiableOn ℂ (K G) (square R) := by
    apply hc.div (show DifferentiableOn ℂ (fun z : ℂ => (z+I)^2) (square R) by fun_prop)
    intro z hz
    have h : 0 ≤ z.im := hz.2.1
    apply pow_ne_zero
    intro he
    have e := congrArg Complex.im he
    simp at e
    linarith
  have g := Complex.integral_boundary_rect_eq_zero_of_differentiableOn (K G) 0
    (⟨R,R⟩ : ℂ) (by simpa [square,uIcc_of_le hr.le] using hd)
  simp only [zero_re,zero_im,ofReal_zero,zero_mul,add_zero,zero_add,smul_eq_mul] at g
  have nk (x y : ℝ) (hx : x ∈ Icc 0 R) (hy : y ∈ Icc 0 R) :
      ‖K G (x+y*I)‖ ≤ 1 / (x*x+(y+1)*(y+1)) := by
    have hz : (↑x+↑y*I : ℂ) ∈ square R := by
      exact ⟨by simpa using hx,by simpa using hy⟩
    unfold K
    rw [norm_div,norm_pow,Complex.sq_norm,Complex.normSq_apply]
    simp
    rw [← one_div]
    apply div_le_div_of_nonneg_right (bound _ hz)
    nlinarith [sq_nonneg x, sq_nonneg (y+1)]
  have ht : ‖∫ x : ℝ in 0..R, K G (x+R*I)‖ ≤ 1/R := by
    have t := intervalIntegral.norm_integral_le_of_norm_le_const (a:=0) (b:=R)
      (f:=fun x : ℝ => K G (x+R*I)) (C:=1/R^2) (by
        intro x hx
        rw [Set.uIoc_of_le hr.le] at hx
        apply (nk x R ⟨hx.1.le,hx.2⟩ ⟨hr.le,le_rfl⟩).trans
        exact one_div_le_one_div_of_le (by positivity) (by nlinarith [sq_nonneg x]))
    rw [sub_zero,abs_of_pos hr] at t
    exact t.trans (by apply le_of_eq; field_simp)
  have hw : ‖∫ y : ℝ in 0..R, K G (R+y*I)‖ ≤ 1/R := by
    have t := intervalIntegral.norm_integral_le_of_norm_le_const (a:=0) (b:=R)
      (f:=fun y : ℝ => K G (R+y*I)) (C:=1/R^2) (by
        intro y hy
        rw [Set.uIoc_of_le hr.le] at hy
        apply (nk R y ⟨hr.le,le_rfl⟩ ⟨hy.1.le,hy.2⟩).trans
        exact one_div_le_one_div_of_le (by positivity) (by nlinarith [sq_nonneg (y+1)]))
    rw [sub_zero,abs_of_pos hr] at t
    exact t.trans (by apply le_of_eq; field_simp)
  have hleft : ‖∫ y : ℝ in 0..R, K G (↑y*I)‖ ≤ 1 := by
    have nz (y : ℝ) (hy : y ∈ [[(0:ℝ),R]]) : y+1 ≠ 0 := by
      rw [Set.uIcc_of_le hr.le] at hy
      linarith [hy.1]
    have hint : IntervalIntegrable (fun y : ℝ => 1/(y+1)^2) volume 0 R :=
      (continuousOn_const.div (by fun_prop) (fun y hy => pow_ne_zero 2 (nz y hy))).intervalIntegrable
    have hn := intervalIntegral.norm_integral_le_of_norm_le (μ:=volume)
      (f:=fun y : ℝ => K G (↑y*I)) hr.le
      (Filter.Eventually.of_forall fun y hy => by
        simpa [sq] using nk 0 y ⟨le_rfl,hr.le⟩ ⟨hy.1.le,hy.2⟩) hint
    have eq := intervalIntegral.integral_eq_sub_of_hasDerivAt
      (f:=-((fun y : ℝ => y+1)⁻¹)) (fun y hy => by
        simpa only [neg_div,neg_neg] using ((((hasDerivAt_id' y).add_const 1).inv (nz y hy)).neg)) hint
    rw [eq] at hn
    norm_num at hn
    linarith [inv_pos.mpr (show 0 < R+1 by linarith)]
  have e : (∫ x : ℝ in 0..R, K G x) = (∫ x : ℝ in 0..R, K G (x+R*I)) -
      I*(∫ y : ℝ in 0..R, K G (R+y*I)) + I*(∫ y : ℝ in 0..R, K G (↑y*I)) := by
    linear_combination g
  rw [e]
  apply (norm_add_le _ _).trans
  apply (add_le_add (norm_sub_le _ _) le_rfl).trans
  · rw [norm_mul,norm_mul,norm_I, show (2:ℝ)/R = 1/R+1/R by ring]
    linarith only [ht,hw,hleft]

theorem window (G : ℂ → ℂ)
    (hc : DifferentiableOn ℂ G (square 32768))
    (bound : ∀ z ∈ square 32768, ‖G z‖ ≤ 1) :
    ‖∫ x : ℝ in 1/64..64, K G x‖ ≤
      67/100 * (∫ x : ℝ in 1/64..64, 1/(1+x^2)) := by
  have e := edge G 32768 (by norm_num) hc bound
  have mem (x : ℝ) (h : x ∈ Icc (0:ℝ) 32768) : (x:ℂ) ∈ square 32768 :=
    ⟨by simpa using h, by simp⟩
  have hf : ContinuousOn (fun x : ℝ => K G x) (Icc 0 32768) := by
    apply (hc.continuousOn.comp continuous_ofReal.continuousOn mem).div
    · fun_prop
    · intro x _
      apply pow_ne_zero
      intro b
      simpa using congrArg Complex.im b
  have localInt (a b : ℝ) (ha : 0 ≤ a) (hb : b ≤ 32768) (h : a ≤ b) :
      IntervalIntegrable (fun x : ℝ => K G x) volume a b := by
    apply ContinuousOn.intervalIntegrable
    rw [Set.uIcc_of_le h]
    exact hf.mono (Set.Icc_subset_Icc ha hb)
  have part (a b : ℝ) (ha : 0 ≤ a) (hb : b ≤ 32768) (h : a ≤ b) :
      ‖∫ x : ℝ in a..b, K G x‖ ≤ Real.arctan b - Real.arctan a := by
    rw [← integral_one_div_one_add_sq]
    apply intervalIntegral.norm_integral_le_of_norm_le h
    · apply Filter.Eventually.of_forall
      intro x hx
      unfold K
      rw [norm_div,norm_pow,Complex.sq_norm,Complex.normSq_apply]
      have bx := bound x (mem x ⟨ha.trans hx.1.le,hx.2.trans hb⟩)
      simp only [add_re, ofReal_re,I_re,add_zero,add_im,ofReal_im,I_im,zero_add,one_mul]
      rw [add_comm (x*x),← sq]
      exact div_le_div_of_nonneg_right bx (by positivity : 0 ≤ 1+x^2)
    · exact (show Continuous (fun x : ℝ => 1/(1+x^2)) from
        (continuous_const (y:=(1:ℝ))).div (show Continuous (fun x : ℝ => 1+x^2) by fun_prop) (fun x => by positivity)).intervalIntegrable a b
  have sm := part 0 (1/64) le_rfl (by norm_num) (by norm_num)
  have lg := part 64 32768 (by norm_num) le_rfl (by norm_num)
  have add1 := intervalIntegral.integral_add_adjacent_intervals
    (localInt 0 (1/64) le_rfl (by norm_num) (by norm_num))
    (localInt (1/64) 64 (by norm_num) (by norm_num) (by norm_num))
  have add2 := intervalIntegral.integral_add_adjacent_intervals
    (localInt 0 64 le_rfl (by norm_num) (by norm_num))
    (localInt 64 32768 (by norm_num) le_rfl (by norm_num))
  have eq : (∫ x : ℝ in 1/64..64, K G x) = (∫ x : ℝ in 0..32768, K G x) -
      (∫ x : ℝ in 64..32768, K G x) - (∫ x : ℝ in 0..1/64, K G x) := by
    rw [← add2,add_sub_cancel_right,← add1,add_sub_cancel_left]
  rw [eq,integral_one_div_one_add_sq]
  apply (norm_sub_le _ _).trans
  apply (add_le_add (norm_sub_le _ _) le_rfl).trans
  have rel := Real.arctan_inv_of_pos (show (0:ℝ) < 64 by norm_num)
  rw [← one_div] at rel
  have bot := Real.arctan_le_self (show 0 ≤ (1:ℝ)/64 by norm_num)
  rw [Real.arctan_zero] at sm
  linarith only [sm,lg,e,rel,bot,Real.arctan_lt_pi_div_two 32768,Real.pi_gt_d4]

def mass : ℝ := ∫ x : ℝ in 1/64..64, 1/(1+x^2)
def mean (G : ℂ → ℂ) : ℂ := (∫ x : ℝ in 1/64..64, K G x) / (mass : ℂ)
def mix (F : ℝ → ℂ → ℂ) : ℂ := 4 * ∫ y : ℝ in -(1/8)..1/8, mean (F y)
def agree (A : ℂ) : ℝ := (1+‖A‖^2)/2

theorem meanBound (G : ℂ → ℂ) (hc : DifferentiableOn ℂ G (square 32768))
    (h : ∀ z ∈ square 32768, ‖G z‖ ≤ 1) : ‖mean G‖ ≤ 67/100 := by
  have p : 0 < mass := by
    unfold mass
    rw [integral_one_div_one_add_sq]
    have rel := Real.arctan_inv_of_pos (show (0:ℝ) < 64 by norm_num)
    rw [← one_div] at rel
    linarith only [rel,Real.pi_gt_d4,Real.arctan_le_self (show 0 ≤ (1:ℝ)/64 by norm_num)]
  unfold mean
  rw [norm_div,Complex.norm_real,Real.norm_eq_abs,abs_of_pos p]
  exact (div_le_iff₀ p).mpr (window G hc h)

theorem mixedBound (F : ℝ → ℂ → ℂ)
    (hol : ∀ y ∈ Icc (-(1/8:ℝ)) (1/8), DifferentiableOn ℂ (F y) (square 32768))
    (bounded : ∀ y ∈ Icc (-(1/8:ℝ)) (1/8), ∀ z ∈ square 32768, ‖F y z‖ ≤ 1) :
    ‖mix F‖ ≤ 67/100 := by
  have a := intervalIntegral.norm_integral_le_of_norm_le_const
    (a:=-(1/8:ℝ)) (b:=1/8) (f:=fun y => mean (F y)) (C:=67/100) (by
      intro y hy
      rw [Set.uIoc_of_le (by norm_num : -(1/8:ℝ) ≤ 1/8)] at hy
      have h := Set.Ioc_subset_Icc_self hy
      exact meanBound _ (hol y h) (bounded y h))
  unfold mix
  rw [norm_mul]
  norm_num at a ⊢
  linarith

theorem passive (F : ℝ → ℂ → ℂ)
    (hol : ∀ y ∈ Icc (-(1/8:ℝ)) (1/8), DifferentiableOn ℂ (F y) (square 32768))
    (bounded : ∀ y ∈ Icc (-(1/8:ℝ)) (1/8), ∀ z ∈ square 32768, ‖F y z‖ ≤ 1) :
    agree (mix F) < 725/1000 := by
  have h := mixedBound F hol bounded
  unfold agree
  nlinarith [mul_self_le_mul_self (norm_nonneg _) h]

theorem target (A A₀ c : ℂ) (hc : ‖c‖ = 1)
    (certificate : 813/1000 ≤ -(c*A₀).re)
    (jitter : ‖A-A₀‖ ≤ 1/192) : 82/100 < agree A := by
  have ht : ‖A₀‖ ≤ ‖A-A₀‖ + ‖A‖ := by
    rw [norm_sub_rev]
    simpa using norm_add_le (A₀-A) A
  have e := Complex.abs_re_le_norm (c*A₀)
  rw [norm_mul,hc,one_mul] at e
  have j : 4/5 < ‖A‖ := by linarith [neg_le_abs (c*A₀).re]
  unfold agree
  nlinarith

theorem compare (F : ℝ → ℂ → ℂ)
    (hol : ∀ y ∈ Icc (-(1/8:ℝ)) (1/8), DifferentiableOn ℂ (F y) (square 32768))
    (bounded : ∀ y ∈ Icc (-(1/8:ℝ)) (1/8), ∀ z ∈ square 32768, ‖F y z‖ ≤ 1)
    (A A₀ c : ℂ) (hc : ‖c‖ = 1)
    (certificate : 813/1000 ≤ -(c*A₀).re) (jitter : ‖A-A₀‖ ≤ 1/192) :
    95/1000 < agree A - agree (mix F) := by
  linarith [passive F hol bounded,target A A₀ c hc certificate jitter]

end Arc
end
#print axioms Arc.edge
#print axioms Arc.window
#print axioms Arc.meanBound
#print axioms Arc.mixedBound
#print axioms Arc.passive
#print axioms Arc.target
#print axioms Arc.compare
