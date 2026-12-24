import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Wall
open Real Set
noncomputable section

def gap (K x : ℝ) := cosh x + K*cos x

structure Contact (d K : ℝ) : Prop where
  lo : π/2 < d
  hi : d < π
  pos : 0 < K
  value : cosh d + K*cos d = 0
  slope : sinh d - K*sin d = 0

-- Existence uses no numerical estimate. The first stationary contact
-- lies between the first zero and the first minimum of cosine.
theorem existsContact : ∃ d K, Contact d K := by
  let f : ℝ → ℝ := fun x => sinh x*cos x + cosh x*sin x
  have cont : Continuous f :=
    (continuous_sinh.mul continuous_cos).add (continuous_cosh.mul continuous_sin)
  have low : f π < 0 := by
    simpa [f] using Real.sinh_pos_iff.mpr Real.pi_pos
  have high : 0 < f (π/2) := by
    simpa [f] using Real.cosh_pos (π/2)
  obtain ⟨d,hd,root⟩ := intermediate_value_Ioo' (by linarith [Real.pi_pos] : π/2 ≤ π)
    cont.continuousOn (show (0:ℝ) ∈ Ioo (f π) (f (π/2)) from ⟨low,high⟩)
  have hd0 := lt_trans pi_div_two_pos hd.1
  have sn := sin_pos_of_pos_of_lt_pi hd0 hd.2
  have sh := sinh_pos_iff.mpr hd0
  refine ⟨d,sinh d / sin d,hd.1,hd.2,div_pos sh sn,?_,?_⟩
  · change sinh d*cos d + cosh d*sin d=0 at root
    field_simp
    linarith
  · rw [div_mul_cancel₀ _ sn.ne',sub_self]

theorem gapDerivative (K x : ℝ) : deriv (gap K) x = sinh x - K*sin x := by
  have h := ((Real.hasDerivAt_cosh x).add ((Real.hasDerivAt_cos x).const_mul K)).deriv
  simpa only [mul_neg, ← sub_eq_add_neg] using! h

theorem sineFalls {x y : ℝ} (lo : π/2 ≤ x) (xy : x≤y) (hi : y≤π) :
    sin y ≤ sin x := by
  have hy : π-y ∈ Icc (-(π/2)) (π/2) := by constructor <;> linarith [Real.pi_pos]
  have hx : π-x ∈ Icc (-(π/2)) (π/2) := by constructor <;> linarith [Real.pi_pos]
  simpa only [sin_pi_sub] using
    Real.strictMonoOn_sin.monotoneOn hy hx (sub_le_sub_left xy π)

theorem steeper {K x y : ℝ} (pos : 0<K) (lo : π/2 ≤ x) (xy : x<y) (hi : y≤π) :
    deriv (gap K) x < deriv (gap K) y := by
  rw [gapDerivative, gapDerivative]
  linarith only [sinh_strictMono xy,
    mul_le_mul_of_nonneg_left (sineFalls lo xy.le hi) pos.le]

variable {d K : ℝ}

theorem leftOfContact (h : Contact d K) : StrictAntiOn (gap K) (Icc (π/2) d) := by
  apply strictAntiOn_of_deriv_neg (convex_Icc _ _)
    (continuous_cosh.add (continuous_const.mul continuous_cos)).continuousOn
  intro x hx
  rw [interior_Icc] at hx
  have eq : deriv (gap K) d = 0 := (gapDerivative _ _).trans h.slope
  exact (steeper h.pos hx.1.le hx.2 h.hi.le).trans_eq eq

theorem rightOfContact (h : Contact d K) : StrictMonoOn (gap K) (Icc d π) := by
  apply strictMonoOn_of_deriv_pos (convex_Icc _ _)
    (continuous_cosh.add (continuous_const.mul continuous_cos)).continuousOn
  intro x hx
  rw [interior_Icc] at hx
  have eq : deriv (gap K) d = 0 := (gapDerivative _ _).trans h.slope
  exact eq.symm.trans_lt (steeper h.pos h.lo.le hx.1 hx.2.le)

-- The tail estimate follows at pi from the preceding interval itself.
theorem tailBound (h : Contact d K) : K < cosh π := by
  have hπ := rightOfContact h (left_mem_Icc.mpr h.hi.le)
    (right_mem_Icc.mpr h.hi.le) h.hi
  unfold gap at hπ
  rw [h.value,cos_pi] at hπ
  linarith

theorem positiveAway (h : Contact d K) (x : ℝ) (away : |x|≠d) :
    0 < gap K x := by
  have zero : gap K d=0 := h.value
  have even : gap K |x|=gap K x := by simp [gap]
  rw [← even]
  by_cases low : |x|≤π/2
  · have c := cos_nonneg_of_mem_Icc (show |x| ∈ Icc (-(π/2)) (π/2) from
      ⟨(neg_nonpos.mpr pi_div_two_pos.le).trans (abs_nonneg _),low⟩)
    exact add_pos_of_pos_of_nonneg (cosh_pos _) (mul_nonneg h.pos.le c)
  by_cases high : π≤|x|
  · have hh : cosh π ≤ cosh |x| := cosh_le_cosh.mpr (by
      rw [abs_of_pos pi_pos,abs_abs]; exact high)
    have hc := mul_le_mul_of_nonneg_left (neg_one_le_cos |x|) h.pos.le
    unfold gap
    linarith only [tailBound h,hh,hc]
  rcases lt_or_gt_of_ne away with l|r
  · exact zero.symm.trans_lt (leftOfContact h ⟨(not_le.mp low).le,l.le⟩
      (right_mem_Icc.mpr h.lo.le) l)
  · exact zero.symm.trans_lt (rightOfContact h (left_mem_Icc.mpr h.hi.le)
      ⟨r.le,(not_le.mp high).le⟩ r)

theorem exactZeros (h : Contact d K) (x : ℝ) : gap K x=0 ↔ |x|=d := by
  constructor
  · intro eq
    by_contra neq
    exact (positiveAway h x neq).ne' eq
  · intro eq
    have e := h.value
    rw [← eq, cosh_abs, cos_abs] at e
    exact e

theorem universal (h : Contact d K) (x : ℝ) : 0 ≤ cosh x + K*cos x := by
  by_cases eq : |x|=d
  · exact ((exactZeros h x).mpr eq).ge
  exact (positiveAway h x eq).le

theorem maximal (h : Contact d K) (k : ℝ) (ok : ∀ x, 0≤cosh x+k*cos x) : k≤K := by
  have neg : cos d < 0 := by
    by_contra! c
    exact (add_pos_of_pos_of_nonneg (cosh_pos d) (mul_nonneg h.pos.le c)).ne' h.value
  by_contra! lt
  linarith only [h.value,ok d,mul_lt_mul_of_neg_right lt neg]

theorem uniqueContact {e k : ℝ} (h : Contact d K) (p : Contact e k) :
    d=e ∧ K=k := by
  have eq := le_antisymm (maximal p K (universal h)) (maximal h k (universal p))
  subst k
  have dp := lt_trans pi_div_two_pos h.lo
  exact ⟨(abs_of_pos dp).symm.trans ((exactZeros p d).mp h.value),rfl⟩

theorem translated (h : Contact d K) (u m : ℝ) :
    0 ≤ cosh m*cosh u - sinh m*sinh u + K*(cos u*cos m + sin u*sin m) := by
  have w := universal h (u-m)
  rw [cosh_sub,cos_sub] at w
  linarith only [w]

-- The decimal cutoff can be proved without a numerical root finder.
-- Squaring the two contact equations gives a hyperbolic identity and
-- a small positive angle whose sine is exactly 1/K^2.
theorem contactSquares (h : Contact d K) :
    K^2=cosh (2*d) ∧ K^2*sin (2*d-3*π/2)=1 := by
  have c : cosh d= -(K*cos d) := by linarith only [h.value]
  have s : sinh d=K*sin d := by linarith only [h.slope]
  have delta : sin (2*d-3*π/2)=cos (2*d) := by
    rw [show 2*d-3*π/2=2*d-π/2-π by ring, sin_sub_pi, sin_sub_pi_div_two,neg_neg]
  have norm := cosh_sq_sub_sinh_sq d
  rw [c,s] at norm
  constructor
  · rw [cosh_two_mul,c,s]
    linear_combination -K^2*(sin_sq_add_cos_sq d)
  · rw [delta,cos_two_mul]
    linear_combination norm+K^2*(sin_sq_add_cos_sq d)

theorem expLower : (113.26:ℝ) ≤ exp (6*0.78833) := by
  have low : (2.19965:ℝ) ≤ exp 0.78833 := by
    refine le_trans ?_ (Real.sum_le_exp_of_nonneg (by norm_num : (0:ℝ)≤0.78833) 7)
    norm_num [Finset.sum_range_succ,Nat.factorial]
  rw [show (6:ℝ)=(↑(6:ℕ) : ℝ) by norm_num, Real.exp_natCast_mul]
  exact le_trans (by norm_num) (pow_le_pow_left₀ (by norm_num) low 6)

theorem gainLower (h : Contact d K) : 7.525 ≤ K := by
  by_contra! small
  have sq : K^2 ≤ 7.525^2 := pow_le_pow_left₀ h.pos.le small.le 2
  obtain ⟨sh,tr⟩ := contactSquares h
  have pos : 0 < sin (2*d-3*π/2) := by
    by_contra! nonpos
    linarith only [tr,mul_nonpos_of_nonneg_of_nonpos (sq_nonneg K) nonpos]
  have angle : 0≤2*d-3*π/2 := by
    by_contra! neg
    exact pos.not_ge (sin_nonpos_of_nonpos_of_neg_pi_le neg.le
      (by linarith only [h.lo,pi_pos]))
  have lower : 6*0.78833 ≤ 2*d := by
    linarith only [tr,mul_le_mul_of_nonneg_right sq pos.le, Real.sin_le angle,Real.pi_gt_d20]
  have ex := expLower.trans (Real.exp_le_exp.mpr lower)
  rw [cosh_eq] at sh
  linarith only [sq,sh,ex,exp_pos (-(2*d))]

theorem expHalf : 1 ≤ exp (π/2) ∧ exp (π/2) ≤ 4.811 := by
  have high : exp 0.7854 ≤ (2.19334:ℝ) := by
    refine le_trans (Real.exp_bound' (by norm_num : (0:ℝ)≤0.7854)
      (by norm_num) (by norm_num : 0<7)) ?_
    norm_num [Finset.sum_range_succ,Nat.factorial]
  constructor
  · exact one_le_exp_iff.mpr pi_div_two_pos.le
  · have h : exp (π/4) ≤ 2.19334 :=
      (Real.exp_le_exp.mpr (by linarith only [Real.pi_lt_d20] : π/4 ≤ 0.7854)).trans high
    rw [show π/2=π/4+π/4 by ring,exp_add,← sq]
    exact (pow_le_pow_left₀ (exp_pos _).le h 2).trans (by norm_num)

theorem halfBounds : sinh (π/2)≤2.302 ∧ cosh (π/2)≤2.510 := by
  obtain ⟨lo,hi⟩ := expHalf
  have hp := exp_pos (π/2)
  rw [sinh_eq,cosh_eq,exp_neg]
  constructor
  · field_simp
    nlinarith [mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hi)
      (show 0≤exp (π/2)+0.207 by linarith)]
  · field_simp
    nlinarith [mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hi)
      (show 0≤exp (π/2)-0.209 by linarith)]

-- Optional extension. Each phase can be independently displaced by up
-- to e while its hyperbolic argument stays fixed. Use the displaced
-- argument as the variable of differentiation on the critical interval.
structure ShiftContact (d K e : ℝ) : Prop where
  radius : 0 ≤ e
  lo : π/2 < d+e
  hi : d+e < π
  pos : 0 < K
  value : cosh d + K*cos (d+e)=0
  slope : sinh d - K*sin (d+e)=0

def offset (K e t : ℝ) := cosh (t-e)+K*cos t

theorem offsetDerivative (K e t : ℝ) :
    deriv (offset K e) t = sinh (t-e)-K*sin t := by
  have h := (((Real.hasDerivAt_cosh (t-e)).comp t ((hasDerivAt_id' t).sub_const e)).add
    ((Real.hasDerivAt_cos t).const_mul K)).deriv
  simpa only [mul_one,mul_neg,← sub_eq_add_neg] using! h

variable {e : ℝ}

theorem offsetInterval (h : ShiftContact d K e) (x : ℝ) (lo : π/2≤x) (hi : x≤π) :
    0 ≤ offset K e x := by
  have cont : Continuous (offset K e) :=
    (continuous_cosh.comp (continuous_id'.sub continuous_const)).add
        (continuous_const.mul continuous_cos)
  have eq : offset K e (d+e)=0 := by simpa [offset] using h.value
  rcases le_total x (d+e) with l|r
  · have left : StrictAntiOn (offset K e) (Icc (π/2) (d+e)) := by
      apply strictAntiOn_of_deriv_neg (convex_Icc _ _) cont.continuousOn
      intro y hy
      rw [interior_Icc] at hy
      rw [offsetDerivative]
      have lt : y-e < d := by linarith only [hy.2]
      linarith only [sinh_strictMono lt, h.slope,
        mul_le_mul_of_nonneg_left (sineFalls hy.1.le hy.2.le h.hi.le) h.pos.le]
    exact eq.symm.trans_le (left.antitoneOn ⟨lo,l⟩ (right_mem_Icc.mpr h.lo.le) l)
  · have right : StrictMonoOn (offset K e) (Icc (d+e) π) := by
      apply strictMonoOn_of_deriv_pos (convex_Icc _ _) cont.continuousOn
      intro y hy
      rw [interior_Icc] at hy
      rw [offsetDerivative]
      have lt : d < y-e := by linarith only [hy.1]
      linarith only [sinh_strictMono lt, h.slope,
        mul_le_mul_of_nonneg_left (sineFalls h.lo.le hy.1.le hy.2.le) h.pos.le]
    exact eq.symm.trans_le (right.monotoneOn (left_mem_Icc.mpr h.hi.le) ⟨r,hi⟩ r)

theorem perturbed (h : ShiftContact d K e) (x z : ℝ) (limit : |z|≤e) :
    0 ≤ cosh x+K*cos (x+z) := by
  have angle := (abs_add_le x z).trans (add_le_add_right limit |x|)
  by_cases tail : π ≤ |x|+e
  · have atPi := offsetInterval h π (by linarith [pi_pos]) le_rfl
    rw [offset, cos_pi] at atPi
    have centre : 0≤π-e := by
      have dp : 0<d := sinh_pos_iff.mp (by
        have hsin := sin_pos_of_pos_of_lt_pi (lt_trans pi_div_two_pos h.lo) h.hi
        linarith only [h.slope,mul_pos h.pos hsin])
      linarith only [dp,h.hi]
    have bound : cosh (π-e) ≤ cosh x :=
      cosh_le_cosh.mpr (by rw [abs_of_nonneg centre];linarith only [tail])
    linarith only [atPi,bound,mul_le_mul_of_nonneg_left (neg_one_le_cos (x+z)) h.pos.le]
  have hi := (not_le.mp tail).le
  have order := strictAntiOn_cos.antitoneOn
    (show |x+z| ∈ Icc 0 π from ⟨abs_nonneg _,angle.trans hi⟩)
    (show |x|+e ∈ Icc 0 π from ⟨add_nonneg (abs_nonneg _) h.radius,hi⟩) angle
  rw [cos_abs] at order
  rcases le_total (|x|+e) (π/2) with small|main
  · have c := cos_nonneg_of_mem_Icc (show |x|+e ∈ Icc (-(π/2)) (π/2) from
      ⟨(neg_nonpos.mpr pi_div_two_pos.le).trans (add_nonneg (abs_nonneg _) h.radius),small⟩)
    exact add_nonneg (cosh_pos _).le (mul_nonneg h.pos.le (c.trans order))
  · have bound := offsetInterval h (|x|+e) main hi
    rw [offset,add_sub_cancel_right,cosh_abs] at bound
    exact bound.trans (add_le_add_right (mul_le_mul_of_nonneg_left order h.pos.le) _)

-- Treat an arbitrary finite list, allowing zero weights and repeated points.
section Finite
variable {ι : Type*} (I : Finset ι) (w u : ι → ℝ)

structure Moments (a b v : ℝ) : Prop where
  nonneg : ∀ i ∈ I, 0 ≤ w i
  mass : (∑ i ∈ I, w i*cosh (u i))=1
  first : (∑ i ∈ I, w i*sinh (u i))=a
  second : (∑ i ∈ I, w i*sin (u i))=b
  third : (∑ i ∈ I, w i*cos (u i))=v

variable {a b v : ℝ}

theorem sumGap (p : Moments I w u a b v) (K m : ℝ) :
    (∑ i ∈ I, w i*gap K (u i-m)) =
    cosh m - sinh m*a + K*(v*cos m + b*sin m) := by
  calc
    _ = ∑ i ∈ I, (cosh m*(w i*cosh (u i)) - sinh m*(w i*sinh (u i)) +
        K*((w i*cos (u i))*cos m+(w i*sin (u i))*sin m)) := by
      apply Finset.sum_congr rfl
      intro i _
      unfold gap
      rw [cosh_sub,cos_sub]
      ring
    _ = _ := by
      rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,
        ← Finset.mul_sum,← Finset.mul_sum,← Finset.mul_sum,Finset.sum_add_distrib,
        ← Finset.sum_mul,← Finset.sum_mul,p.mass,p.first,p.third,p.second,mul_one]

theorem support (h : Contact d K) (p : Moments I w u a b v) (m : ℝ) :
    0 ≤ cosh m - sinh m*a + K*(v*cos m + b*sin m) := by
  rw [← sumGap I w u p]
  exact Finset.sum_nonneg fun i hi => mul_nonneg (p.nonneg i hi) (universal h _)

theorem perturbedSupport (h : ShiftContact d K e) (m : ℝ) (z : ι → ℝ)
    (limit : ∀ i ∈ I, |z i|≤e) (nonneg : ∀ i ∈ I, 0≤w i)
    (mass : (∑ i ∈ I, w i*cosh (u i))=1)
    (first : (∑ i ∈ I, w i*sinh (u i))=a)
    (second : (∑ i ∈ I, w i*sin (u i+z i))=b)
    (third : (∑ i ∈ I, w i*cos (u i+z i))=v) :
    0 ≤ cosh m - sinh m*a + K*(v*cos m + b*sin m) := by
  calc
    0 ≤ ∑ i ∈ I, w i*(cosh (u i-m)+K*cos (u i-m+z i)) :=
      Finset.sum_nonneg fun i hi => mul_nonneg (nonneg i hi) (perturbed h _ _ (limit i hi))
    _ = ∑ i ∈ I, (cosh m*(w i*cosh (u i)) - sinh m*(w i*sinh (u i)) +
        K*((w i*cos (u i+z i))*cos m+(w i*sin (u i+z i))*sin m)) := by
      apply Finset.sum_congr rfl
      intro i _
      rw [show u i-m+z i=u i+z i-m by ring,cosh_sub,cos_sub]
      ring
    _ = _ := by
      rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,
        ← Finset.mul_sum,← Finset.mul_sum,← Finset.mul_sum,Finset.sum_add_distrib,
        ← Finset.sum_mul,← Finset.sum_mul,mass,first,third,second,mul_one]

theorem equality (h : Contact d K) (p : Moments I w u a b v) (m : ℝ) :
    cosh m - sinh m*a + K*(v*cos m + b*sin m)=0 ↔
    ∀ i ∈ I, 0<w i → |u i-m|=d := by
  rw [← sumGap I w u p,Finset.sum_eq_zero_iff_of_nonneg
    (fun i hi => mul_nonneg (p.nonneg i hi) (show 0≤gap K (u i-m) from universal h _))]
  constructor
  · intro all i hi pos
    exact (exactZeros h _).mp ((mul_eq_zero.mp (all i hi)).resolve_left pos.ne')
  · intro all i hi
    rcases (p.nonneg i hi).eq_or_lt with z|pos
    · rw [← z,zero_mul]
    · rw [(exactZeros h _).mpr (all i hi pos),mul_zero]

theorem projected (h : Contact d K) (p : Moments I w u a b v) :
    K*b - sinh (π/2)*a ≤ cosh (π/2) := by
  have hit := support I w u h p (-(π/2))
  rw [cosh_neg,sinh_neg,cos_neg,sin_neg,cos_pi_div_two,sin_pi_div_two] at hit
  linarith only [hit]

theorem balanced (h : Contact d K) (q : ℝ) (p : Moments I w u q q v) :
    (K-sinh (π/2))*q ≤ cosh (π/2) := by
  rw [sub_mul]
  exact projected I w u h p

theorem cutoff (q : ℝ) (p : Moments I w u q q v) :
    q < 0.481 := by
  obtain ⟨D,k,h⟩ := existsContact
  obtain ⟨sh,ch⟩ := halfBounds
  have lo := gainLower h
  have pos : 0 < k-sinh (π/2) := by linarith
  apply lt_of_mul_lt_mul_left _ pos.le
  linarith only [lo,sh,ch,balanced I w u h q p]

end Finite

#print axioms existsContact
#print axioms gapDerivative
#print axioms sineFalls
#print axioms steeper
#print axioms leftOfContact
#print axioms rightOfContact
#print axioms tailBound
#print axioms positiveAway
#print axioms exactZeros
#print axioms universal
#print axioms maximal
#print axioms uniqueContact
#print axioms translated
#print axioms contactSquares
#print axioms expLower
#print axioms gainLower
#print axioms expHalf
#print axioms halfBounds
#print axioms offsetDerivative
#print axioms offsetInterval
#print axioms perturbed
#print axioms sumGap
#print axioms support
#print axioms perturbedSupport
#print axioms equality
#print axioms projected
#print axioms balanced
#print axioms cutoff

end
end Wall
