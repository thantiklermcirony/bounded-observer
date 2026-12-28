import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! R357. A one-or-two-tick clock with an unknown mixing probability.

The complex phase z lies on the unit circle. The observed complex
number is (1-q) z + q z². Theorems below concern exact numbers and a
fixed phase convention. No bound on measurement precision is assumed.
The comparison of two possible mixing probabilities is algebraic and
covers the limiting value q = 1/3 without any derivative argument. -/

namespace Calibrate357
noncomputable section
open Complex

def response (q : ℝ) (z : ℂ) : ℂ := (1-q:ℂ)*z + (q:ℂ)*z^2
def allowed (q : ℝ) := 0 ≤ q ∧ q ≤ 1/3
def positive (q : ℝ) := 0 < q ∧ q ≤ 1/3
def level (w : ℂ) := ‖w‖^2
def reading (w : ℂ) := (2-2*w.re)/(1-level w)
def model (μ q : ℝ) := (1+3*q)/(q*(1-q)) - (1-μ)/(q*(1-q)^2)

variable {q p μ a b : ℝ} {x y z w : ℂ}

theorem positive.allowed (h : positive q) : allowed q := ⟨h.1.le,h.2⟩

theorem allowed.room (h : allowed q) : 0 < 1-q := by linarith [h.2]

theorem zero (z : ℂ) : response 0 z = z := by simp [response]

theorem fixed (q : ℝ) : response q 1 = 1 := by simp [response]

theorem circle (h : ‖z‖ = 1) : z.re^2 + z.im^2 = 1 := by
  have e := Complex.normSq_eq_norm_sq z
  rw [Complex.normSq_apply,h] at e
  nlinarith

theorem bounds (h : ‖z‖ = 1) : -1 ≤ z.re ∧ z.re ≤ 1 :=
  abs_le.mp ((Complex.abs_re_le_norm z).trans_eq h)

theorem pole (h : ‖z‖ = 1) (e : z.re = 1) : z = 1 := by
  apply Complex.ext e
  rw [Complex.one_im]
  nlinarith [circle h]

theorem antipode (h : ‖z‖ = 1) (e : z.re = -1) : z = -1 := by
  apply Complex.ext
  · simpa using e
  · simp
    nlinarith [circle h]

theorem real_part (q : ℝ) (h : ‖z‖ = 1) :
    (response q z).re = (1-q)*z.re + q*(2*z.re^2-1) := by
  have r : z.im^2 = 1-z.re^2 := by linarith [circle h]
  simp only [response,pow_two,Complex.add_re,Complex.mul_re,Complex.mul_im,
    Complex.sub_re,Complex.sub_im,Complex.one_re,Complex.one_im,
    Complex.ofReal_re,Complex.ofReal_im]
  linear_combination -q*r

theorem level_eq (q : ℝ) (h : ‖z‖ = 1) :
    level (response q z) = 1 - 2*q*(1-q)*(1-z.re) := by
  have e : response q z = ((1-q:ℂ)+q*z) * z := by unfold response; ring
  rw [level,e,norm_mul,h,mul_one,←Complex.normSq_eq_norm_sq,Complex.normSq_apply]
  simp only [Complex.add_re,Complex.add_im,Complex.sub_re,Complex.sub_im,Complex.one_re,
    Complex.one_im,Complex.ofReal_re,Complex.ofReal_im,Complex.mul_re,Complex.mul_im]
  linear_combination q^2 * circle h

theorem floor_exact (hq : allowed q) (h : ‖z‖ = 1) :
    (1-2*q)^2 ≤ level (response q z) := by
  have e := mul_nonneg (mul_nonneg hq.1 hq.room.le)
    (show 0 ≤ 1+z.re by linarith [(bounds h).1])
  rw [level_eq q h]
  linarith

theorem floor_ninth (hq : allowed q) (h : ‖z‖ = 1) : 1/9 ≤ level (response q z) := by
  apply le_trans _ (floor_exact hq h)
  nlinarith [hq.2]

theorem inside (hq : positive q) (h : ‖z‖ = 1) (ne : z ≠ 1) :
    level (response q z) < 1 := by
  have d : 0 < 1-z.re :=
    sub_pos.mpr (lt_of_le_of_ne (bounds h).2 (mt (pole h) ne))
  rw [level_eq q h]
  exact sub_lt_self _ (mul_pos (mul_pos (mul_pos (by norm_num) hq.1) hq.allowed.room) d)

theorem detect_one (hq : allowed q) (h : ‖z‖ = 1) : response q z = 1 ↔ z = 1 := by
  constructor
  · intro e
    rcases hq.1.eq_or_lt with a|a
    · rwa [←a,zero] at e
    by_contra ne
    have b := inside ⟨a,hq.2⟩ h ne
    simp [e,level] at b
  · rintro rfl
    exact fixed _

theorem unit_response (hq : allowed q) (h : ‖z‖ = 1) (ne : z ≠ 1) :
    level (response q z) = 1 ↔ q = 0 := by
  constructor
  · intro e
    exact hq.1.eq_or_lt.elim Eq.symm (fun a => False.elim ((inside ⟨a,hq.2⟩ h ne).ne e))
  · rintro rfl
    simp [level,h,zero]


/-- The measured real part and squared modulus yield a scalar
    equation in q alone. The excluded phase is exactly z = 1. -/
theorem identity (hq : positive q) (h : ‖z‖ = 1) (ne : z ≠ 1) :
    reading (response q z) = model (level (response q z)) q := by
  have v : 0 < 1-z.re :=
    sub_pos.mpr (lt_of_le_of_ne (bounds h).2 (mt (pole h) ne))
  have u := hq.1
  have d := hq.allowed.room
  rw [reading,model,real_part q h,level_eq q h,sub_sub_cancel]
  field_simp
  ring

def den (q : ℝ) := q*(1-q)^2
def num (μ q : ℝ) := μ + 2*q - 3*q^2

theorem den_pos (h : positive q) : 0 < den q :=
  mul_pos h.1 (sq_pos_of_pos h.allowed.room)

theorem rational_form (μ : ℝ) (h : positive q) : model μ q = num μ q / den q := by
  have u := h.1
  have v := h.allowed.room
  unfold model num den
  field_simp
  ring

theorem increasing (s : a < b) (h : b ≤ 1/3) : den a < den b := by
  have v : 0 < 2-a-2*b := by linarith
  have g : 0 ≤ (1-b)*(1-3*b) := mul_nonneg (by linarith) (by linarith)
  have u := sub_pos.mpr s
  have d : den b - den a =
      (b-a)*((1-b)*(1-3*b) + (b-a)*(2-a-2*b)) := by unfold den; ring
  exact sub_pos.mp (d.symm ▸ mul_pos u (add_pos_of_nonneg_of_pos g (mul_pos u v)))

/-- Comparison identity. At the limiting upper rate the second
    summand stays strictly positive for every a < b. -/
theorem comparison (μ a b : ℝ) :
    num μ a * den b - num μ b * den a =
      (μ-b^2)*(den b - den a) + b*(1-b)*(b-a)^2*(1-2*a-b) := by
  unfold num den
  ring

theorem decreases (ha : positive a) (hb : positive b) (s : a < b) (m : 1/9 ≤ μ) :
    model μ b < model μ a := by
  have c : 0 ≤ μ-b^2 := by nlinarith [hb.1,hb.2]
  have v := mul_nonneg c (sub_nonneg.mpr (increasing s hb.2).le)
  have g := mul_pos (mul_pos (mul_pos hb.1 hb.allowed.room) (sq_pos_of_pos (sub_pos.mpr s)))
    (show 0 < 1-2*a-b by linarith [hb.2])
  rw [rational_form μ ha,rational_form μ hb,div_lt_div_iff₀ (den_pos hb) (den_pos ha)]
  apply sub_pos.mp
  rw [comparison]
  exact add_pos_of_nonneg_of_pos v g

theorem unique_rate (ha : positive a) (hb : positive b) (m : 1/9 ≤ μ)
    (e : model μ a = model μ b) : a = b := by
  rcases lt_trichotomy a b with s|s|s
  · exact False.elim ((decreases ha hb s m).ne e.symm)
  · exact s
  · exact False.elim ((decreases hb ha s m).ne e)

theorem solve_rate (hq : positive q) (h : ‖z‖ = 1) (ne : z ≠ 1) :
    ∃! r, positive r ∧ reading (response q z) = model (level (response q z)) r := by
  have e := identity hq h ne
  exact ⟨q,⟨hq,e⟩,fun r g => unique_rate g.1 hq (floor_ninth hq.allowed h)
    (g.2.symm.trans e)⟩


def scale (q : ℝ) (z : ℂ) := 1-q+2*q*z.re
def recover (q : ℝ) (w : ℂ) : ℂ :=
  if w+q=0 then -1 else (w+q)/(‖w+q‖:ℂ)

theorem translated (q : ℝ) (h : ‖z‖ = 1) :
    response q z + q = (scale q z : ℂ) * z := by
  have e : z^2+1 = 2*(z.re : ℂ)*z := by
    apply Complex.ext
    · simp [pow_two,Complex.mul_re]
      nlinarith [circle h]
    · simp [pow_two,Complex.mul_im]
      ring
  unfold response scale
  push_cast
  linear_combination (q:ℂ)*e

theorem scale_lb (hq : allowed q) (h : ‖z‖ = 1) : 1-3*q ≤ scale q z := by
  unfold scale
  nlinarith [hq.1,(bounds h).1]

theorem scale_nonneg (hq : allowed q) (h : ‖z‖ = 1) : 0 ≤ scale q z :=
  le_trans (by linarith [hq.2]) (scale_lb hq h)

theorem singular (hq : allowed q) (h : ‖z‖ = 1) :
    response q z + q = 0 ↔ q = 1/3 ∧ z = -1 := by
  rw [translated q h]
  constructor
  · intro e
    have nz : z ≠ 0 := by intro g; simp [g] at h
    have r := Complex.ofReal_eq_zero.mp ((mul_eq_zero.mp e).resolve_right nz)
    have a : q = 1/3 := by linarith [scale_lb hq h,hq.2]
    refine ⟨a,antipode h ?_⟩
    rw [scale,a] at r
    linarith
  · rintro ⟨rfl,rfl⟩
    norm_num [scale]

theorem radius (hq : allowed q) (h : ‖z‖ = 1) :
    ‖response q z+q‖ = scale q z := by
  rw [translated q h,norm_mul,h,mul_one,norm_real,Real.norm_of_nonneg (scale_nonneg hq h)]

/-- Explicit reconstruction, including the exceptional zero of
    w + q. No division by zero is required. -/
theorem decode (hq : allowed q) (h : ‖z‖ = 1) : recover q (response q z) = z := by
  unfold recover
  split
  · rename_i e
    exact ((singular hq h).mp e).2.symm
  · rename_i e
    rw [radius hq h,translated q h]
    rw [translated q h] at e
    exact mul_div_cancel_left₀ _ (left_ne_zero_of_mul e)

theorem fixed_injective (hq : allowed q) (hx : ‖x‖ = 1) (hy : ‖y‖ = 1)
    (e : response q x = response q y) : x = y := by
  calc
    x = recover q (response q x) := (decode hq hx).symm
    _ = recover q (response q y) := congrArg (recover q) e
    _ = y := decode hq hy

theorem known_rate (hq : allowed q) : Set.InjOn (response q) {z : ℂ | ‖z‖ = 1} :=
  fun _ hx _ hy e => fixed_injective hq hx hy e

theorem nontrivial_rate (ha : allowed a) (hb : allowed b)
    (hx : ‖x‖ = 1) (hy : ‖y‖ = 1)
    (e : response a x = response b y) (ne : response a x ≠ 1) : a = b := by
  have u : x ≠ 1 := mt (detect_one ha hx).mpr ne
  have v : y ≠ 1 := mt (detect_one hb hy).mpr (e.symm.trans_ne ne)
  have z : a = 0 ↔ b = 0 := by
    rw [←unit_response ha hx u,←unit_response hb hy v,e]
  rcases ha.1.eq_or_lt with i|i
  · exact i.symm.trans (z.mp i.symm).symm
  have pa : positive a := ⟨i,ha.2⟩
  have pb : positive b := ⟨lt_of_le_of_ne hb.1 (fun t => i.ne (z.mpr t.symm).symm),hb.2⟩
  apply unique_rate pa pb (floor_ninth ha hx)
  rw [←identity pa hx u,e,identity pb hy v]

theorem identifies (ha : allowed a) (hb : allowed b)
    (hx : ‖x‖ = 1) (hy : ‖y‖ = 1)
    (e : response a x = response b y) (ne : response a x ≠ 1) : a = b ∧ x = y := by
  have same := nontrivial_rate ha hb hx hy e ne
  subst b
  exact ⟨rfl,fixed_injective ha hx hy e⟩

/-- Complete equality criterion within the allowed family. A reading
    of one fixes the phase but carries no information about q. -/
theorem same_observation (ha : allowed a) (hb : allowed b)
    (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) :
    response a x = response b y ↔ x = y ∧ (a = b ∨ x = 1) := by
  constructor
  · intro e
    by_cases d : response a x = 1
    · have u := (detect_one ha hx).mp d
      have v := (detect_one hb hy).mp (e.symm.trans d)
      exact ⟨u.trans v.symm,Or.inr u⟩
    · obtain ⟨a',x'⟩ := identifies ha hb hx hy e d
      exact ⟨x',Or.inl a'⟩
  · rintro ⟨rfl,rfl|rfl⟩
    · rfl
    · rw [fixed,fixed]


/- Sharpness. Above one third a nonreal conjugate pair coalesces at
   the negative real reading -q. The same reading can also come from
   a smaller probability and the phase -1. -/
theorem collapse (h : 1/3 < q) :
    ∃ z : ℂ, ‖z‖ = 1 ∧ z.im > 0 ∧ response q z = -(q:ℂ) ∧
      response q (star z) = -(q:ℂ) := by
  have pos : 0 < q := by linarith
  let u := (q-1)/(2*q)
  have l : -1 < u := (lt_div_iff₀ (by positivity : 0 < 2*q)).mpr (by linarith)
  have r : u < 1 := (div_lt_iff₀ (by positivity : 0 < 2*q)).mpr (by linarith)
  have t : 0 < 1-u^2 := by nlinarith
  let z : ℂ := ⟨u,Real.sqrt (1-u^2)⟩
  have unit : ‖z‖ = 1 := by
    have d : ‖z‖^2 = 1 := by
      rw [←Complex.normSq_eq_norm_sq,Complex.normSq_apply]
      change u*u + Real.sqrt (1-u^2)*Real.sqrt (1-u^2) = 1
      rw [Real.mul_self_sqrt t.le]
      ring
    nlinarith [norm_nonneg z]
  have e : response q z = -(q:ℂ) := by
    have a : scale q z = 0 := by
      change 1-q+2*q*((q-1)/(2*q))=0
      field_simp
      ring
    apply eq_neg_of_add_eq_zero_left
    rw [translated q unit,a,Complex.ofReal_zero,zero_mul]
  refine ⟨z,unit,Real.sqrt_pos_of_pos t,e,?_⟩
  rw [←starRingEnd_apply]
  have c := congrArg (starRingEnd ℂ) e
  simpa only [response,map_add,map_mul,map_sub,map_one,map_pow,map_neg,Complex.conj_ofReal]
    using c

theorem fails_above (h : 1/3 < q) : ¬ Set.InjOn (response q) {z : ℂ | ‖z‖ = 1} := by
  obtain ⟨z,u,pos,a,b⟩ := collapse h
  intro inj
  have nz : ‖star z‖ = 1 := by rw [←starRingEnd_apply,Complex.norm_conj,u]
  have e := congrArg Complex.im (inj u nz (a.trans b.symm))
  rw [←starRingEnd_apply,Complex.conj_im] at e
  linarith

theorem threshold (h : 0 ≤ q) :
    Set.InjOn (response q) {z : ℂ | ‖z‖ = 1} ↔ q ≤ 1/3 := by
  exact ⟨fun e => le_of_not_gt (fun a => fails_above a e),
    fun a => known_rate ⟨h,a⟩⟩

theorem ambiguous_rate (h : 1/3 < q) (prob : q ≤ 1) :
    ∃ p : ℝ, ∃ z : ℂ, allowed p ∧ p < q ∧ ‖z‖ = 1 ∧
      response q z = response p (-1) ∧ response q z ≠ 1 := by
  obtain ⟨z,u,_,a,_⟩ := collapse h
  refine ⟨(1-q)/2,z,⟨by linarith,by linarith⟩,by linarith,u,?_,?_⟩
  · rw [a,response]
    push_cast
    ring
  · rw [a]
    intro e
    have v := congrArg Complex.re e
    rw [Complex.neg_re,Complex.ofReal_re,Complex.one_re] at v
    linarith

theorem factored (q : ℝ) (x y : ℂ) :
    response q x - response q y = (x-y)*((1-q:ℂ)+q*(x+y)) := by
  unfold response
  ring

/-- A uniform linear estimate for a known rate below the threshold.
    The factor vanishes at one third even though injectivity holds. -/
theorem phase_stability (hq : allowed q) (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) :
    (1-3*q)*‖x-y‖ ≤ ‖response q x - response q y‖ := by
  rw [factored,norm_mul,mul_comm (1-3*q)]
  apply mul_le_mul_of_nonneg_left _ (norm_nonneg _)
  apply le_trans _ (Complex.re_le_norm _)
  simp only [Complex.add_re,Complex.sub_re,Complex.mul_re,Complex.ofReal_re,
    Complex.ofReal_im,Complex.one_re]
  nlinarith [hq.1,(bounds hx).1,(bounds hy).1]


/- Stability in the original observed number, without dividing by
   its distance from the unit circle. This estimate degenerates as a
   reading approaches that circle. -/
def residual (q : ℝ) (w : ℂ) :=
  (2-2*w.re)*den q - (1-level w)*num (level w) q

theorem vanishes (q : ℝ) (h : ‖z‖ = 1) : residual q (response q z) = 0 := by
  rw [residual,real_part q h,level_eq q h,num,den]
  ring

theorem level_upper (hq : allowed q) (h : ‖z‖ = 1) : level (response q z) ≤ 1 := by
  rw [level_eq q h]
  have e := mul_nonneg (mul_nonneg (mul_nonneg (by norm_num : 0 ≤ (2:ℝ))
    hq.1) hq.room.le) (sub_nonneg.mpr (bounds h).2)
  linarith

theorem norm_upper (hq : allowed q) (h : ‖z‖ = 1) : ‖response q z‖ ≤ 1 := by
  have e := level_upper hq h
  unfold level at e
  nlinarith

theorem den_cap (hq : allowed q) : den q ≤ 4/27 := by
  rw [show (4/27:ℝ) = den (1/3) by norm_num [den]]
  rcases hq.2.lt_or_eq with e|e
  · exact (increasing e le_rfl).le
  · rw [e]

theorem level_lipschitz (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1) :
    |level x - level y| ≤ 2 * ‖x-y‖ := by
  rw [level,level,show ‖x‖^2-‖y‖^2=(‖x‖+‖y‖)*(‖x‖-‖y‖) by ring]
  have d := abs_norm_sub_norm_le x y
  have a := norm_nonneg x
  have b := norm_nonneg y
  rw [abs_mul]
  exact mul_le_mul (abs_le.mpr ⟨by linarith,by linarith⟩) d (abs_nonneg _) (by norm_num)

theorem residual_diff (q : ℝ) (x y : ℂ) :
    residual q x - residual q y =
      2 * den q * (y.re-x.re) + (level x + level y - 1 + 2*q - 3*q^2)*(level x-level y) := by
  unfold residual num
  ring

theorem residual_upper (hq : allowed q) (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1) :
    |residual q x - residual q y| ≤ (80/27) * ‖x-y‖ := by
  have d : 0 ≤ den q := mul_nonneg hq.1 (sq_nonneg _)
  have v : |y.re-x.re| ≤ ‖x-y‖ := by
    rw [abs_sub_comm,←Complex.sub_re]
    exact Complex.abs_re_le_norm _
  have e : |level x + level y - 1 + 2*q - 3*q^2| ≤ 4/3 := by
    have p : 0 ≤ 2*q - 3*q^2 := by nlinarith [hq.1,hq.2]
    have r : 2*q - 3*q^2 ≤ 1/3 := by nlinarith [sq_nonneg (1-3*q)]
    rw [level,level,abs_le]
    constructor
    · nlinarith [sq_nonneg ‖x‖,sq_nonneg ‖y‖]
    · nlinarith [norm_nonneg x,norm_nonneg y]
  rw [residual_diff]
  apply (abs_add_le _ _).trans
  rw [abs_mul,abs_mul _ (level x - level y),abs_of_nonneg (mul_nonneg (by norm_num) d)]
  have r := mul_le_mul (show 2*den q ≤ 8/27 by linarith [den_cap hq]) v
    (abs_nonneg _) (by norm_num)
  have s := mul_le_mul e (level_lipschitz hx hy) (abs_nonneg _) (by norm_num)
  linarith


theorem compare_lower (ha : allowed a) (hb : allowed b) (s : a < b) (m : 1/9 ≤ μ) :
    den a * (2*(b-a)^3) ≤ num μ a * den b - num μ b * den a := by
  have c : 0 ≤ μ-b^2 := by nlinarith [hb.1,hb.2]
  have v := mul_nonneg c (sub_nonneg.mpr (increasing s hb.2).le)
  have f : den a ≤ b*(1-b) := by
    refine (increasing s hb.2).le.trans ?_
    rw [den,sq,←mul_assoc]
    exact mul_le_of_le_one_right (mul_nonneg hb.1 hb.room.le) (by linarith [hb.1])
  have da : 0 ≤ den a := mul_nonneg ha.1 (sq_nonneg _)
  have t := mul_le_mul (mul_le_mul_of_nonneg_right f (sq_nonneg (b-a)))
    (show 2*(b-a) ≤ 1-2*a-b by linarith [hb.2]) (by linarith)
    (mul_nonneg (mul_nonneg hb.1 hb.room.le) (sq_nonneg _))
  rw [comparison]
  linarith

theorem residual_lower (ha : allowed a) (hb : allowed b) (s : a < b)
    (hx : ‖x‖ = 1) :
    (1-level (response a x)) * (2*(b-a)^3) ≤ residual b (response a x) := by
  rcases ha.1.eq_or_lt with h | h
  · rw [←h,zero,residual,level,hx]
    have d : 0 ≤ den b := mul_nonneg hb.1 (sq_nonneg _)
    nlinarith [(bounds hx).2]
  have e := compare_lower ha hb s (floor_ninth ha hx)
  have u := mul_le_mul_of_nonneg_left e (sub_nonneg.mpr (level_upper ha hx))
  have eq : den a * residual b (response a x) =
      (1-level (response a x)) * (num (level (response a x)) a * den b -
        num (level (response a x)) b * den a) := by
    have v := vanishes a hx
    unfold residual at *
    linear_combination den b * v
  rw [←eq,mul_left_comm] at u
  exact (mul_le_mul_iff_right₀ (den_pos (show positive a from ⟨h,ha.2⟩))).mp u

theorem ordered_stability (ha : allowed a) (hb : allowed b) (s : a < b)
    (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) :
    (1-level (response a x))*(b-a)^3 ≤ (40/27)*‖response a x - response b y‖ := by
  have d := residual_upper hb (norm_upper ha hx) (norm_upper hb hy)
  rw [vanishes b hy,sub_zero] at d
  linarith [(residual_lower ha hb s hx).trans ((le_abs_self _).trans d)]

/-- A cubic stability estimate for two feasible observations.
    It permits the endpoint rates. The left factor shows the loss
    of information near the unit circle. -/
theorem rate_stability (ha : allowed a) (hb : allowed b)
    (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) :
    min (1-level (response a x)) (1-level (response b y)) * |a-b|^3 ≤
      (40/27) * ‖response a x - response b y‖ := by
  rcases lt_trichotomy a b with s|s|s
  · rw [abs_sub_comm,abs_of_pos (sub_pos.mpr s)]
    exact (mul_le_mul_of_nonneg_right (min_le_left _ _)
      (pow_nonneg (sub_nonneg.mpr s.le) 3)).trans (ordered_stability ha hb s hx hy)
  · rw [s,sub_self,abs_zero,zero_pow (by decide : 3 ≠ 0),mul_zero]
    positivity
  · rw [abs_of_pos (sub_pos.mpr s),norm_sub_rev]
    exact (mul_le_mul_of_nonneg_right (min_le_right _ _)
      (pow_nonneg (sub_nonneg.mpr s.le) 3)).trans (ordered_stability hb ha s hy hx)


/- Fixed-rate phase control persists at one third with a cubic
   estimate. The loss of a linear bound need not destroy uniqueness. -/
theorem phase_cubic (hq : allowed q) (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) :
    ‖x-y‖^3 ≤ 12*‖response q x - response q y‖ := by
  have base : ‖x-y‖^2 ≤ 4*(2+x.re+y.re) := by
    rw [←Complex.normSq_eq_norm_sq,Complex.normSq_apply,Complex.sub_re,Complex.sub_im]
    nlinarith [circle hx,circle hy,sq_nonneg (x.re+y.re+2),sq_nonneg (x.im+y.im)]
  have z : ‖x-y‖^2 ≤ 12*(1-q+q*(x.re+y.re)) := by
    have d : ‖x-y‖ ≤ 2 := by linarith [norm_sub_le x y]
    have c : ‖x-y‖^2 ≤ 12 := by nlinarith [norm_nonneg (x-y)]
    linarith [mul_le_mul_of_nonneg_left base (show 0 ≤ 3*q by linarith [hq.1]),
      mul_le_mul_of_nonneg_left c (show 0 ≤ 1-3*q by linarith [hq.2])]
  have v : ‖x-y‖^2 ≤ 12*‖(1-q:ℂ)+q*(x+y)‖ := by
    have e := Complex.re_le_norm ((1-q:ℂ)+q*(x+y))
    simp only [Complex.add_re,Complex.sub_re,Complex.mul_re,Complex.ofReal_re,
      Complex.ofReal_im,Complex.one_re] at e
    linarith
  rw [factored,norm_mul,mul_left_comm,pow_succ _ 2,mul_comm (‖x-y‖^2)]
  exact mul_le_mul_of_nonneg_left v (norm_nonneg _)

/- Identification over the full open probability interval using
   two readings whose squared moduli differ. -/
def interior (q : ℝ) := 0 < q ∧ q < 1

theorem den_nonzero (h : interior q) : den q ≠ 0 :=
  (mul_pos h.1 (sq_pos_of_pos (sub_pos.mpr h.2))).ne'

theorem strict_level (h : interior q) (unit : ‖z‖ = 1) (ne : z ≠ 1) :
    level (response q z) < 1 := by
  have d : 0 < 1-z.re :=
    sub_pos.mpr (lt_of_le_of_ne (bounds unit).2 (mt (pole unit) ne))
  rw [level_eq q unit]
  exact sub_lt_self _ (mul_pos (mul_pos (mul_pos (by norm_num) h.1) (sub_pos.mpr h.2)) d)

theorem compare_lines (e : residual a w = 0) (g : residual b w = 0)
    (h : level w < 1) : num (level w) a * den b = num (level w) b * den a := by
  apply (mul_left_cancel₀ (sub_pos.mpr h).ne')
  unfold residual at e g
  linear_combination den a * g - den b * e

theorem two_lines (ha : interior a)
    {m n : ℝ} (ne : m ≠ n)
    (s : num m a * den b = num m b * den a)
    (t : num n a * den b = num n b * den a) : a = b := by
  have d : den a = den b := by
    apply (mul_left_cancel₀ (sub_ne_zero.mpr ne))
    unfold num at s t
    linear_combination t - s
  rw [← d] at s
  have e := mul_right_cancel₀ (den_nonzero ha) s
  by_contra notEq
  have a₁ : 2-3*(a+b) = 0 := by
    apply (mul_left_cancel₀ (sub_ne_zero.mpr notEq))
    unfold num at e
    linear_combination e
  have a₂ : (1-a-b)^2-a*b = 0 := by
    apply (mul_left_cancel₀ (sub_ne_zero.mpr notEq))
    unfold den at d
    linear_combination d
  have r : (a-b)^2 = 0 := by
    linear_combination 4*a₂ + (a+b-2)*a₁
  exact (pow_ne_zero 2 (sub_ne_zero.mpr notEq)) r

theorem two_observations {v : ℂ} (ha : interior a)
    (w1 : residual a w = 0) (w2 : residual b w = 0) (hw : level w < 1)
    (v1 : residual a v = 0) (v2 : residual b v = 0) (hv : level v < 1)
    (ne : level w ≠ level v) : a = b :=
  two_lines ha ne (compare_lines w1 w2 hw) (compare_lines v1 v2 hv)

theorem two_modes {x' y' : ℂ} (ha : interior a)
    (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) (hx' : ‖x'‖ = 1) (hy' : ‖y'‖ = 1)
    (u : x ≠ 1) (v : y ≠ 1)
    (e : response a x = response b x') (f : response a y = response b y')
    (ne : level (response a x) ≠ level (response a y)) : a = b :=
  two_observations ha (vanishes a hx) (by rw [e,vanishes b hx']) (strict_level ha hx u)
    (vanishes a hy) (by rw [f,vanishes b hy']) (strict_level ha hy v) ne

theorem same_phase_or_collision (h : interior q) (hx : ‖x‖ = 1) (hy : ‖y‖ = 1)
    (e : response q x = response q y) :
    x = y ∨ (response q x = -(q:ℂ) ∧ x = star y) := by
  have r := congrArg level e
  rw [level_eq q hx,level_eq q hy] at r
  have p := mul_pos (mul_pos (by norm_num : 0 < (2:ℝ)) h.1) (sub_pos.mpr h.2)
  have re : x.re = y.re := by
    apply (mul_left_cancel₀ p.ne')
    linarith
  by_cases k : x=y
  · exact Or.inl k
  right
  have d : x.im ≠ y.im := fun m => k (Complex.ext re m)
  have b := circle hx
  rw [re] at b
  have m : x.im = -y.im := by
    apply (mul_left_cancel₀ (sub_ne_zero.mpr d))
    nlinarith [circle hy]
  refine ⟨?_,?_⟩
  · have l : scale q x = scale q y := by rw [scale,scale,re]
    have s := congrArg (fun z => z+(q:ℂ)) e
    rw [translated q hx,translated q hy,←l] at s
    have g : (scale q x : ℂ) = 0 := by
      by_contra nz
      exact k (mul_left_cancel₀ nz s)
    apply eq_neg_of_add_eq_zero_left
    rw [translated q hx,g,zero_mul]
  · rw [←starRingEnd_apply]
    exact Complex.ext re m


/- Sharpness with both phases away from ±1. For each b in (1/3,1/2)
   take a halfway between (1-b)/2 and 1/3, then intersect the two
   lines at μ = crossNum a b / crossDen a b. -/
def crossDen (a b : ℝ) := a*b-(1-a-b)^2
def crossNum (a b : ℝ) := a*b*(2*(a+b)-1-3*a*b)

theorem cross_identity (a b μ : ℝ) :
    num μ a * den b - num μ b * den a =
    (b-a)*(crossNum a b - μ*crossDen a b) := by
  unfold num den crossNum crossDen
  ring

theorem crossing (hb : 1/3 < b) (hb' : b < 1/2)
    (mid : (1-b)/2 < a) (ha : a < 1/3) :
    ∃ μ : ℝ, (1-2*a)^2 < μ ∧ (1-2*b)^2 < μ ∧ μ < 1 ∧
      num μ a * den b = num μ b * den a := by
  have p : 0 < 1-a := by linarith
  have j : 0 < 1-b := by linarith
  have r : 0 < a+b+3*a*b-1 := by
    have u := mul_pos j (show 0 < 3*b-1 by linarith)
    have v := mul_pos (sub_pos.mpr mid) (show 0 < 1+3*b by linarith)
    linarith
  have low : (1-2*a)^2 * crossDen a b < crossNum a b := by
    have e : crossNum a b - (1-2*a)^2 * crossDen a b =
        (1-a)^2*(1-2*a-b)^2 := by unfold crossNum crossDen; ring
    exact sub_pos.mp (e.symm ▸ mul_pos (sq_pos_of_pos p)
      (sq_pos_of_ne_zero (show 1-2*a-b ≠ 0 by linarith)))
  have high : crossNum a b < crossDen a b := by
    have e : crossDen a b - crossNum a b = (1-a)*(1-b)*(a+b+3*a*b-1) := by
      unfold crossNum crossDen
      ring
    exact sub_pos.mp (e.symm ▸ mul_pos (mul_pos p j) r)
  have d : 0 < crossDen a b := by
    by_contra! h
    have m : (1-2*a)^2 ≤ 1 := by nlinarith [show 0 < a by linarith]
    have n := mul_le_mul_of_nonpos_right m h
    linarith
  have first := (lt_div_iff₀ d).mpr low
  refine ⟨crossNum a b / crossDen a b,first,?_,(div_lt_iff₀ d).mpr (by simpa),?_⟩
  · exact lt_trans (by nlinarith) first
  · apply sub_eq_zero.mp
    rw [cross_identity,div_mul_cancel₀ _ d.ne',sub_self,mul_zero]

theorem imaginary (q : ℝ) (h : ‖z‖ = 1) :
    (response q z).im = scale q z * z.im := by
  have e := congrArg Complex.im (translated q h)
  simpa only [Complex.add_im,Complex.ofReal_im,Complex.ofReal_re,Complex.mul_im,
    zero_mul,add_zero] using e

theorem open_level (h : interior q) (lo : (1-2*q)^2 < μ) (hi : μ < 1) :
    ∃ z : ℂ, ‖z‖ = 1 ∧ z.im ≠ 0 ∧ level (response q z) = μ ∧
      0 ≤ (response q z).im := by
  have m := mul_pos (mul_pos (by norm_num : (0:ℝ) < 2) h.1) (sub_pos.mpr h.2)
  let u := 1 - (1-μ)/(2*q*(1-q))
  have r : u < 1 := sub_lt_self _ (div_pos (sub_pos.mpr hi) m)
  have l : -1 < u := by
    have d : (1-μ)/(2*q*(1-q)) < 2 := (div_lt_iff₀ m).mpr (by nlinarith)
    unfold u
    linarith
  have t : 0 < 1-u^2 := by nlinarith
  let v := if 0 ≤ 1-q+2*q*u then Real.sqrt (1-u^2) else -Real.sqrt (1-u^2)
  have t' : v^2 = 1-u^2 := by
    unfold v
    split
    · exact Real.sq_sqrt t.le
    · rw [neg_sq,Real.sq_sqrt t.le]
  let z : ℂ := ⟨u,v⟩
  have unit : ‖z‖ = 1 := by
    have d : ‖z‖^2 = 1 := by
      rw [←Complex.normSq_eq_norm_sq,Complex.normSq_apply]
      change u*u + v*v = 1
      linarith
    nlinarith [norm_nonneg z]
  refine ⟨z,unit,?_,?_,?_⟩
  · change v ≠ 0
    intro e
    rw [e] at t'
    linarith
  · rw [level_eq q unit]
    change 1 - 2*q*(1-q)*(1-(1-(1-μ)/(2*q*(1-q)))) = μ
    rw [sub_sub_cancel,mul_div_cancel₀ _ m.ne',sub_sub_cancel]
  · rw [imaginary q unit]
    change 0 ≤ (1-q+2*q*u)*v
    unfold v
    split
    · exact mul_nonneg (by assumption) (Real.sqrt_nonneg _)
    · exact mul_nonneg_of_nonpos_of_nonpos (le_of_not_ge (by assumption))
        (neg_nonpos.mpr (Real.sqrt_nonneg _))

theorem meet {v : ℂ} (ha : interior a) (hb : interior b)
    (cross : num μ a * den b = num μ b * den a)
    (hw : residual a w = 0) (hv : residual b v = 0)
    (ew : level w = μ) (ev : level v = μ) (iw : 0 ≤ w.im) (iv : 0 ≤ v.im) :
    w = v := by
  have r : 2-2*w.re = 2-2*v.re := by
    apply (mul_left_cancel₀ (mul_ne_zero (den_nonzero ha) (den_nonzero hb)))
    rw [residual,ew] at hw
    rw [residual,ev] at hv
    linear_combination den b * hw - den a * hv + (1-μ)*cross
  have re : w.re = v.re := by linarith
  refine Complex.ext re ?_
  have h := ew.trans ev.symm
  rw [level,level,←Complex.normSq_eq_norm_sq,←Complex.normSq_eq_norm_sq,
    Complex.normSq_apply,Complex.normSq_apply,re] at h
  nlinarith

theorem different_cosines (ha : interior a) (h : a < b) (hb : b < 1/2)
    (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) (n : x.im ≠ 0)
    (e : level (response a x) = level (response b y)) : x.re < y.re := by
  rw [level_eq a hx,level_eq b hy] at e
  have nz : x ≠ 1 := fun p => n (by rw [p,Complex.one_im])
  have d : 0 < 1-x.re :=
    sub_pos.mpr (lt_of_le_of_ne (bounds hx).2 (mt (pole hx) nz))
  have f : 0 < b*(1-b)-a*(1-a) := by
    linarith [mul_pos (sub_pos.mpr h) (show 0 < 1-a-b by linarith)]
  have c : 0 < b*(1-b) := by linarith [mul_pos ha.1 (sub_pos.mpr ha.2)]
  apply lt_of_mul_lt_mul_left _ c.le
  linarith [mul_pos f d]

/-- Overlap at a nonreal reading, for every b in (1/3,1/2) and
    every a strictly between (1-b)/2 and 1/3. Both phases are nonreal,
    so both have principal angles strictly inside (-π,π). -/
theorem nonreal_overlap (hb : 1/3 < b) (hb' : b < 1/2)
    (mid : (1-b)/2 < a) (ha : a < 1/3) :
    ∃ x y : ℂ, ‖x‖ = 1 ∧ ‖y‖ = 1 ∧ x.im ≠ 0 ∧ y.im ≠ 0 ∧ x.re < y.re ∧
      response a x = response b y ∧ 0 < (response a x).im := by
  obtain ⟨μ,l,r,u,cross⟩ := crossing hb hb' mid ha
  have ia : interior a := ⟨by linarith,by linarith⟩
  have ib : interior b := ⟨by linarith,by linarith⟩
  obtain ⟨x,hx,nx,ex,ix⟩ := open_level ia l u
  obtain ⟨y,hy,ny,ey,iy⟩ := open_level ib r u
  have e := meet ia ib cross (vanishes a hx) (vanishes b hy) ex ey ix iy
  have d := different_cosines ia (show a < b by linarith) hb' hx hy nx (ex.trans ey.symm)
  refine ⟨x,y,hx,hy,nx,ny,d,e,lt_of_le_of_ne ix ?_⟩
  have a0 : 0 < scale a x := by linarith [scale_lb ⟨ia.1.le,ha.le⟩ hx]
  rw [imaginary a hx]
  exact (mul_ne_zero a0.ne' nx).symm

theorem beyond (hb : 1/3 < b) (hb' : b < 1/2) :
    ∃ a : ℝ, ∃ x y : ℂ, 0 < a ∧ a < 1/3 ∧ ‖x‖ = 1 ∧ ‖y‖ = 1 ∧
      x.im ≠ 0 ∧ y.im ≠ 0 ∧ x.re < y.re ∧
      response a x = response b y ∧ 0 < (response a x).im := by
  let a := (5-3*b)/12
  have mid : (1-b)/2 < a := by unfold a; linarith
  have ha : a < 1/3 := by unfold a; linarith
  obtain ⟨x,y,e⟩ := nonreal_overlap hb hb' mid ha
  exact ⟨a,x,y,by linarith,ha,e⟩


/- A finite route to the multiplier. The spectral decomposition itself
   is an input here. Equal bases are already merged, and coefficients
   are complex. The proof eliminates one exponential at a time. -/
open scoped BigOperators
def moment (s : Finset ℂ) (c : ℂ → ℂ) (k : ℕ) := ∑ u ∈ s, c u * u^k

def eliminate (c : ℂ → ℂ) (z : ℂ) (u : ℂ) := c u * (u-z)

theorem step (s : Finset ℂ) (c : ℂ → ℂ) (k : ℕ) (z : ℂ) :
    moment s (eliminate c z) k = moment s c (k+1) - moment s c k * z := by
  rw [moment,moment,moment,Finset.sum_mul,← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro u _
  rw [eliminate,pow_succ]
  ring

theorem remove_base (s : Finset ℂ) (c : ℂ → ℂ) (k : ℕ) (z : ℂ) (h : z ∉ s) :
    moment (insert z s) (eliminate c z) k = moment s (eliminate c z) k := by
  rw [moment,moment,Finset.sum_insert h]
  simp [eliminate]

theorem zero_moments (s : Finset ℂ) (c : ℂ → ℂ)
    (h : ∀ k < s.card, moment s c k = 0) : ∀ u ∈ s, c u = 0 := by
  induction s using Finset.induction_on generalizing c with
  | empty => simp
  | @insert z s hz ih =>
    have e : ∀ k < s.card, moment s (eliminate c z) k = 0 := by
      intro k hk
      have g : k+1 < (insert z s).card := by
        rw [Finset.card_insert_of_notMem hz]
        exact Nat.succ_lt_succ hk
      rw [← remove_base s c k z hz,step,h (k+1) g,h k (Nat.lt_trans (Nat.lt_succ_self _) g)]
      ring
    have zero : ∀ u ∈ s, c u = 0 := by
      intro u hu
      have nz : u ≠ z := by rintro rfl; exact hz hu
      exact (mul_eq_zero.mp (ih _ e u hu)).resolve_right (sub_ne_zero.mpr nz)
    intro u hu
    rcases Finset.mem_insert.mp hu with rfl|hu
    · have g := h 0 (by rw [Finset.card_insert_of_notMem hz]; exact Nat.zero_lt_succ _)
      rw [moment,Finset.sum_insert hz,Finset.sum_eq_zero
        (fun i hi => by rw [zero i hi,zero_mul])] at g
      simpa using g
    · exact zero u hu

theorem match_base (s t : Finset ℂ) (c d : ℂ → ℂ)
    (h : ∀ k < s.card+t.card, moment s c k = moment t d k)
    (hw : w ∈ s) (nw : c w ≠ 0) : w ∈ t := by
  induction t using Finset.induction_on generalizing c d with
  | empty =>
    have r : ∀ k < s.card, moment s c k = 0 := by
      intro k hk
      rw [h k (by simpa using hk)]
      simp [moment]
    exact False.elim (nw (zero_moments s c r w hw))
  | @insert z t hz ih =>
    by_cases e : w = z
    · exact Finset.mem_insert.mpr (Or.inl e)
    apply Finset.mem_insert.mpr
    right
    apply ih (eliminate c z) (eliminate d z) _
      (mul_ne_zero nw (sub_ne_zero.mpr e))
    intro k hk
    have g : k+1 < s.card+(insert z t).card := by
      rw [Finset.card_insert_of_notMem hz,←Nat.add_assoc]
      exact Nat.succ_lt_succ hk
    rw [←remove_base t d k z hz,step,step,h (k+1) g,h k (Nat.lt_trans (Nat.lt_succ_self _) g)]

theorem finite_base (s t : Finset ℂ) (c d : ℂ → ℂ) (A B : ℂ)
    (h : ∀ k ≤ s.card+t.card, A + moment s c k = B + moment t d k)
    (hw : w ∈ s) (nw : c w ≠ 0) (ne : w ≠ 1) : w ∈ t := by
  apply match_base s t (eliminate c 1) (eliminate d 1) _ hw
    (mul_ne_zero nw (sub_ne_zero.mpr ne))
  intro k hk
  rw [step,step]
  linear_combination h (k+1) hk - h k hk.le

/-- Finite calibration from two return sequences with at most m
    distinct nonconstant bases each. The launch reading is k = 0.
    The two constant terms may differ. A single nonzero coefficient
    for an admitted nonconstant mode on the first side suffices. -/
theorem calibrates_from_returns (m : ℕ) (s t : Finset ℂ)
    (ms : s.card ≤ m) (mt : t.card ≤ m) (c d : ℂ → ℂ) (A B : ℂ)
    (h : ∀ k ≤ 2*m, A + moment s c k = B + moment t d k)
    (ha : allowed a) (hb : allowed b)
    (hx : ‖x‖ = 1) (u : x ≠ 1) (hw : response a x ∈ s) (nw : c (response a x) ≠ 0)
    (rhs : ∀ v ∈ t, ∃ y : ℂ, ‖y‖ = 1 ∧ v = response b y) :
    a = b ∧ response a x ∈ t ∧
      ∀ y : ℂ, ‖y‖ = 1 → response a x = response b y → x = y := by
  have ne : response a x ≠ 1 := fun e => u ((detect_one ha hx).mp e)
  have cap : s.card+t.card ≤ 2*m := by rw [two_mul]; exact Nat.add_le_add ms mt
  have mem := finite_base s t c d A B (fun k hk => h k (hk.trans cap)) hw nw ne
  obtain ⟨y,hy,e⟩ := rhs _ mem
  exact ⟨(identifies ha hb hx hy e ne).1,mem,
    fun _ h' e' => (identifies ha hb hx h' e' ne).2⟩

end
end Calibrate357
#print axioms Calibrate357.positive.allowed
#print axioms Calibrate357.allowed.room
#print axioms Calibrate357.zero
#print axioms Calibrate357.fixed
#print axioms Calibrate357.circle
#print axioms Calibrate357.bounds
#print axioms Calibrate357.pole
#print axioms Calibrate357.antipode
#print axioms Calibrate357.real_part
#print axioms Calibrate357.level_eq
#print axioms Calibrate357.floor_exact
#print axioms Calibrate357.floor_ninth
#print axioms Calibrate357.inside
#print axioms Calibrate357.detect_one
#print axioms Calibrate357.unit_response
#print axioms Calibrate357.identity
#print axioms Calibrate357.den_pos
#print axioms Calibrate357.rational_form
#print axioms Calibrate357.increasing
#print axioms Calibrate357.comparison
#print axioms Calibrate357.decreases
#print axioms Calibrate357.unique_rate
#print axioms Calibrate357.solve_rate
#print axioms Calibrate357.translated
#print axioms Calibrate357.scale_lb
#print axioms Calibrate357.scale_nonneg
#print axioms Calibrate357.singular
#print axioms Calibrate357.radius
#print axioms Calibrate357.decode
#print axioms Calibrate357.fixed_injective
#print axioms Calibrate357.known_rate
#print axioms Calibrate357.nontrivial_rate
#print axioms Calibrate357.identifies
#print axioms Calibrate357.same_observation
#print axioms Calibrate357.collapse
#print axioms Calibrate357.fails_above
#print axioms Calibrate357.threshold
#print axioms Calibrate357.ambiguous_rate
#print axioms Calibrate357.factored
#print axioms Calibrate357.phase_stability
#print axioms Calibrate357.vanishes
#print axioms Calibrate357.level_upper
#print axioms Calibrate357.norm_upper
#print axioms Calibrate357.den_cap
#print axioms Calibrate357.level_lipschitz
#print axioms Calibrate357.residual_diff
#print axioms Calibrate357.residual_upper
#print axioms Calibrate357.compare_lower
#print axioms Calibrate357.residual_lower
#print axioms Calibrate357.ordered_stability
#print axioms Calibrate357.rate_stability
#print axioms Calibrate357.phase_cubic
#print axioms Calibrate357.den_nonzero
#print axioms Calibrate357.strict_level
#print axioms Calibrate357.compare_lines
#print axioms Calibrate357.two_lines
#print axioms Calibrate357.two_observations
#print axioms Calibrate357.two_modes
#print axioms Calibrate357.same_phase_or_collision
#print axioms Calibrate357.cross_identity
#print axioms Calibrate357.crossing
#print axioms Calibrate357.imaginary
#print axioms Calibrate357.open_level
#print axioms Calibrate357.meet
#print axioms Calibrate357.different_cosines
#print axioms Calibrate357.nonreal_overlap
#print axioms Calibrate357.beyond
#print axioms Calibrate357.step
#print axioms Calibrate357.remove_base
#print axioms Calibrate357.zero_moments
#print axioms Calibrate357.match_base
#print axioms Calibrate357.finite_base
#print axioms Calibrate357.calibrates_from_returns
