import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

open Filter Topology
namespace ScaleCheck
noncomputable section

-- The smooth-edge current coefficient has a geometric ratio on dyadic grids.
theorem dyadicStep (h t c p : ℝ) (hh : 0<h) (ht : 0<t) :
    h/2*(c*(t/(h/2))^p) = 2^(p-1)*(h*(c*(t/h)^p)) := by
  rw [show t/(h/2) = 2*(t/h) by ring,
    Real.mul_rpow (by norm_num : (0:ℝ)≤2) (div_pos ht hh).le,
    Real.rpow_sub (by norm_num : (0:ℝ)<2),Real.rpow_one]
  ring

theorem forceOne (a : ℕ → ℝ) (p L : ℝ) (pos : L≠0)
    (lim : Tendsto a atTop (𝓝 L)) (h : ∀ n, a (n+1)=2^(p-1)*a n) : p=1 := by
  have u : Tendsto (fun n => a (n+1)) atTop (𝓝 L) :=
    lim.comp (tendsto_add_atTop_nat 1)
  have v : Tendsto (fun n => a (n+1)) atTop (𝓝 (2^(p-1)*L)) :=
    (lim.const_mul _).congr' (Eventually.of_forall fun n => (h n).symm)
  have x : (2:ℝ)^(p-1)=(2:ℝ)^(0:ℝ) := by
    apply mul_right_cancel₀ pos
    simpa using tendsto_nhds_unique v u
  have e := (Real.rpow_right_inj (by norm_num) (by norm_num)).mp x
  linarith

theorem running (h t c p : ℝ) (hh : 0<h) (ht : 0<t) :
    h*((c*h^(p-1))*(t/h)^p)=c*t^p := by
  rw [Real.rpow_sub hh,Real.rpow_one,Real.div_rpow ht.le hh.le]
  have hp := Real.rpow_pos_of_pos hh p
  field_simp

theorem rateClock (u p : ℝ) (hu : 0<u) (hne : u≠1) (h : u^(1-p)=1) : p=1 := by
  have a : u^(1-p)=u^(0:ℝ) := by simpa using h
  have b := (Real.rpow_right_inj hu hne).mp a
  linarith

theorem workRatio (D J s p : ℝ) (hs : s≠0) (hj : J≠0) (e : D=p*J*s) :
    D/(J*s)=p := by rw [e]; field_simp

theorem chordIdentity (q s c : ℝ) (h : c^2+q*s^2=1) :
    (2*s*c)^2 = 4*s^2*(1-q*(4*s^2)/4) := by
  linear_combination 4*s^2*h

theorem addition (a b q r : ℝ) (h : r*(1-q*a*b)=a+b) :
    r-(a+b)=q*a*b*r := by linarith

theorem fixedCurvatureFails (a b q r : ℝ) (ha : 0<a) (hb : 0<b)
    (hq : q≠0) (hr : 0<r) (h : r*(1-q*a*b)=a+b) : r ≠ a+b := by
  apply sub_ne_zero.mp
  rw [addition _ _ _ _ h]
  exact mul_ne_zero (mul_ne_zero (mul_ne_zero hq ha.ne') hb.ne') hr.ne'

theorem recoverCurvature (a b q r : ℝ) (ha : 0<a) (hb : 0<b)
    (hr : 0<r) (h : r*(1-q*a*b)=a+b) :
    (r-(a+b))/(a*b*r)=q := by
  rw [addition _ _ _ _ h]
  field_simp

theorem chargePrice (r x p q j : ℝ) (hr : 0<r)
    (h : (r*j)^2=x*(1-q*x/4)) :
    (p*j)^2=2*p*(p*x/(2*r))/r - q*(p*x/(2*r))^2 := by
  field_simp
  linear_combination 4*p^2*h

theorem equalResistance (q r : ℝ) :
    (q/4)*(2*r)^2=q*r^2 := by ring

theorem strictHarmonic (a b : ℝ) (ha : 0<a) (hb : 0<b) (h : a≠b) :
    2/(a+b) < (1/a+1/b)/2 := by
  have t := add_pos ha hb
  field_simp
  nlinarith [sq_pos_of_ne_zero (sub_ne_zero.mpr h)]

theorem sameResponse (j z a b : ℝ) :
    a/Real.sqrt (1-z*j^2)+b/Real.sqrt (1-z*j^2) =
      (a+b)/Real.sqrt (1-z*j^2) := by ring

theorem commonPower (p a b u v : ℝ) (ha : 0<a) (hb : 0<b)
    (h : p*(a+b)=u*a+v*b) (d : u=v) : p=v := by
  apply mul_right_cancel₀ (add_pos ha hb).ne'
  rw [h,d]
  ring

theorem variance {ι : Type} (s : Finset ι) (r z : ι → ℝ) (R u : ℝ)
    (hr : ∀ i ∈ s, 0 < r i) (h0 : ∑ i ∈ s, r i=R)
    (h1 : ∑ i ∈ s, r i*z i=R*u) (h2 : ∑ i ∈ s, r i*(z i)^2=R*u^2) :
    ∀ i ∈ s, z i=u := by
  have e : ∑ i ∈ s, r i*(z i-u)^2=0 := by
    calc
      _ = (∑ i ∈ s, r i*(z i)^2) - 2*(∑ i ∈ s, r i*z i)*u +
          (∑ i ∈ s, r i)*u^2 := by
            rw [Finset.mul_sum, Finset.sum_mul, Finset.sum_mul,
              ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
            apply Finset.sum_congr rfl
            intro i _
            ring
      _ = 0 := by rw [h0,h1,h2]; ring
  have a := (Finset.sum_eq_zero_iff_of_nonneg (fun i hi =>
    mul_nonneg (hr i hi).le (sq_nonneg (z i-u)))).mp e
  intro i hi
  exact sub_eq_zero.mp (sq_eq_zero_iff.mp ((mul_eq_zero.mp (a i hi)).resolve_left (hr i hi).ne'))

-- A finite polynomial witness for the number of distinct substep response laws.
open scoped Classical

def probe {ι : Type} (s : Finset ι) (r z : ι → ℝ) (T : Finset ℝ) (d : ℕ) :=
  ∑ i ∈ s, r i * z i ^ d * (∏ t ∈ T, (z i - t))^2

theorem probeInsert {ι : Type} (s : Finset ι) (r z : ι → ℝ)
    (T : Finset ℝ) (t : ℝ) (ht : t ∉ T) (d : ℕ) :
    probe s r z (insert t T) d =
    probe s r z T (d+2) - 2*t*probe s r z T (d+1) + t^2*probe s r z T d := by
  unfold probe
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib,
    ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [Finset.prod_insert ht, pow_add, pow_add]
  ring

theorem finiteProbe {ι κ : Type} (s : Finset ι) (r z : ι → ℝ)
    (b : Finset κ) (a x : κ → ℝ) (T : Finset ℝ) (d : ℕ)
    (mom : ∀ n, n ≤ d + 2*T.card →
       ∑ i ∈ s, r i * z i ^ n = ∑ j ∈ b, a j * x j ^ n) :
    probe s r z T d = probe b a x T d := by
  induction T using Finset.induction_on generalizing d with
  | empty =>
    simpa [probe] using mom d (by simp)
  | @insert t T ht ih =>
    rw [probeInsert _ _ _ T t ht,probeInsert _ _ _ T t ht]
    rw [Finset.card_insert_of_notMem ht] at mom
    rw [ih (d+2) (by intro n hn; exact mom n (by omega)),
        ih (d+1) (by intro n hn; exact mom n (by omega)),
        ih d (by intro n hn; exact mom n (by omega))]

theorem distinctScales {ι κ : Type} (s : Finset ι) (r z : ι → ℝ)
    (b : Finset κ) (a x : κ → ℝ) (T : Finset ℝ)
    (hr : ∀ i ∈ s, 0<r i)
    (cover : ∀ j ∈ b, x j ∈ T)
    (mom : ∀ n, n ≤ 2*T.card →
      ∑ i ∈ s, r i * z i ^ n = ∑ j ∈ b, a j * x j ^ n) :
    ∀ i ∈ s, z i ∈ T := by
  have hx : probe b a x T 0=0 := by
    apply Finset.sum_eq_zero
    intro j hj
    have ht : ∏ t ∈ T, (x j-t)=0 :=
      Finset.prod_eq_zero (cover j hj) (sub_self (x j))
    simp [ht]
  have e := (finiteProbe s r z b a x T 0 (by simpa using mom)).trans hx
  simp only [probe,pow_zero,mul_one] at e
  have h := (Finset.sum_eq_zero_iff_of_nonneg (fun i hi =>
    mul_nonneg (hr i hi).le (sq_nonneg (∏ t ∈ T, (z i-t))))).mp e
  intro i hi
  have hp := sq_eq_zero_iff.mp ((mul_eq_zero.mp (h i hi)).resolve_left (hr i hi).ne')
  by_contra hn
  apply (Finset.prod_ne_zero_iff.mpr _ ) hp
  intro t ht
  exact sub_ne_zero.mpr (fun he => hn (he.symm ▸ ht))

theorem linearLimit (R p θ J : ℝ) (hR : R≠0) (he : θ=R*J) :
    p*R*J^2/2=p*θ^2/(2*R) := by rw [he]; field_simp

theorem finiteScaleBound (J E p R ε : ℝ)
    (h : |E-p*R*J^2/2| ≤ ε)
    (ht : 0 < p) (hR : 0 < R) (hj : J ≠ 0) :
    |2*E/(p*R*J^2)-1| ≤ 2*ε/(p*R*J^2) := by
  have pos := mul_pos (mul_pos ht hR) (sq_pos_of_ne_zero hj)
  rw [show 2*E/(p*R*J^2)-1=2*(E-p*R*J^2/2)/(p*R*J^2) by field_simp,
    abs_div,abs_mul,abs_of_pos pos,abs_of_pos (by norm_num : (0:ℝ)<2)]
  exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left h (by norm_num)) pos.le

theorem countBound {ι κ : Type} (s : Finset ι) (r z : ι → ℝ)
    (b : Finset κ) (a x : κ → ℝ) (hr : ∀ i ∈ s, 0<r i)
    (inj : Set.InjOn z (s : Set ι))
    (mom : ∀ n, n ≤ 2*b.card →
      ∑ i ∈ s, r i * z i ^ n = ∑ j ∈ b, a j * x j ^ n) : s.card ≤ b.card := by
  have cover := distinctScales s r z b a x (b.image x) hr
    (fun j hj => Finset.mem_image_of_mem x hj)
    (fun n hn => mom n (le_trans hn (Nat.mul_le_mul_left _ Finset.card_image_le)))
  have h : s.image z ⊆ b.image x := by
    intro y hy
    obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp hy
    exact cover i hi
  rw [← Finset.card_image_of_injOn inj]
  exact le_trans (Finset.card_le_card h) Finset.card_image_le

theorem logClock (a b c : ℝ) (ha : 0<a) (hb : 0<b) (hc : 0<c) :
    Real.log (b/a)+Real.log (c/b) = Real.log (c/a) := by
  rw [Real.log_div hb.ne' ha.ne', Real.log_div hc.ne' hb.ne',
    Real.log_div hc.ne' ha.ne']
  ring

theorem thermometerIdentity (x y z B C R U : ℝ)
    (e0 : x=B+C*x^2) (e1 : y*R=B+C*y^2) (e2 : z*U=B+C*z^2) :
    (x^2-y^2)*z*U-(x^2-z^2)*y*R+(y^2-z^2)*x=0 := by
  linear_combination (x^2-y^2)*e2-(x^2-z^2)*e1+(y^2-z^2)*e0

theorem coefficientGap (x y z : ℝ) (h : x>y) (g : y>z) :
    (x^2-y^2)*z+(y^2-z^2)*x < (x^2-z^2)*y := by
  have h0 := mul_pos (mul_pos (sub_pos.mpr h) (sub_pos.mpr g))
    (sub_pos.mpr (lt_trans g h))
  linarith

theorem highRoot (a b c R u : ℝ) (ha : 0<a) (gap : a+c<b) (hr : 1<R)
    (factor : a*(1-R)*(1-u)=a-b+c) : u<1 := by
  by_contra! hn
  have h := mul_nonneg_of_nonpos_of_nonpos
    (mul_nonpos_of_nonneg_of_nonpos ha.le (sub_nonpos.mpr hr.le))
    (sub_nonpos.mpr hn)
  linarith

theorem rootBound (a b c R v w : ℝ) (ha : 0<a) (hr : 1<R) (hw : w<1)
    (e : a*(R-v)*(R-w)=a*R^2-b*R+c) :
    |R-v|≤ |a*R^2-b*R+c|/(a*(R-1)) := by
  rw [← e,abs_mul,abs_mul, abs_of_pos ha, abs_of_pos (sub_pos.mpr (lt_trans hw hr))]
  rw [le_div_iff₀ (mul_pos ha (sub_pos.mpr hr))]
  have g := mul_le_mul_of_nonneg_left (sub_le_sub_left hw.le R)
    (mul_nonneg ha.le (abs_nonneg (R-v)))
  linarith

theorem normalizationFreedom (a κ q J : ℝ) :
    (a*J)^2 = a^2*J^2 ∧ (a^2*q)*(a*J)^2*κ^2=q*J^2*(a^2*κ)^2 := by
  constructor <;> ring

theorem identifyCoefficient (x y R B C : ℝ) (hx : x^2≠y^2)
    (u : x=B+C*x^2) (v : y*R=B+C*y^2) :
    (x-y*R)/(x^2-y^2)=C := by
  rw [div_eq_iff (sub_ne_zero.mpr hx)]
  linear_combination u-v

theorem coefficientPerturbation (x y R C u v d : ℝ) (h : x-y*R=C*(x^2-y^2)) :
    (x+u)-(y+v)*(R+d)-C*((x+u)^2-(y+v)^2) =
    u-v*R-(y+v)*d-C*((2*x+u)*u-(2*y+v)*v) := by linear_combination h

theorem qPerturbation (p k C a b : ℝ) :
    2*(p+a)*k*(C+b)-2*p*k*C=2*k*(p*b+a*C+a*b) := by ring


theorem holdoutError (B C U y b c u z : ℝ) (a : U*y=B+C*y^2)
    (e : (U+u)*z=(B+b)+(C+c)*z^2) :
    ((U+u)-(C+c)*(z+y))*(z-y)=b+c*y^2-u*y := by
  linear_combination e-a

theorem rejectModel (z u y : ℝ) (hp : |z-y|<63/1000000)
    (ho : |u-y|≤1/1000000) : |z-u|<64/1000000 := by
  rw [abs_lt] at hp ⊢
  rw [abs_le] at ho
  constructor <;> linarith

end
end ScaleCheck

#print axioms ScaleCheck.dyadicStep
#print axioms ScaleCheck.forceOne
#print axioms ScaleCheck.running
#print axioms ScaleCheck.rateClock
#print axioms ScaleCheck.workRatio
#print axioms ScaleCheck.chordIdentity
#print axioms ScaleCheck.addition
#print axioms ScaleCheck.fixedCurvatureFails
#print axioms ScaleCheck.recoverCurvature
#print axioms ScaleCheck.chargePrice
#print axioms ScaleCheck.equalResistance
#print axioms ScaleCheck.strictHarmonic
#print axioms ScaleCheck.sameResponse
#print axioms ScaleCheck.commonPower
#print axioms ScaleCheck.variance
#print axioms ScaleCheck.probeInsert
#print axioms ScaleCheck.finiteProbe
#print axioms ScaleCheck.distinctScales
#print axioms ScaleCheck.linearLimit
#print axioms ScaleCheck.finiteScaleBound
#print axioms ScaleCheck.countBound
#print axioms ScaleCheck.logClock
#print axioms ScaleCheck.thermometerIdentity
#print axioms ScaleCheck.coefficientGap
#print axioms ScaleCheck.highRoot
#print axioms ScaleCheck.rootBound
#print axioms ScaleCheck.normalizationFreedom
#print axioms ScaleCheck.identifyCoefficient
#print axioms ScaleCheck.coefficientPerturbation
#print axioms ScaleCheck.qPerturbation
#print axioms ScaleCheck.holdoutError
#print axioms ScaleCheck.rejectModel
