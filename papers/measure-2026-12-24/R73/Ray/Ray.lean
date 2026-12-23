import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

open Set MeasureTheory
namespace EinsteinRay
noncomputable section

theorem nullDamping (a b t r : ℝ) (ht : 0<t)
    (h : 4*t*r= -(a+b)) :
    r+a/(4*t)= -b/(4*t) := by
  field_simp
  linarith

theorem nullMassFlux (p j c k m f : ℝ) :
    p*(-m*c-f*j*k)+j*((m+f*p)*k)= -m*(p*c-j*k) ∧
    c*(-m*p-f*j*k)+k*((m+f*c)*j)= -m*(p*c-j*k) := by
  constructor <;> ring

theorem areaConstraints (p j c k r : ℝ) (hr : 0<r) :
    (r^2*((p+c)^2+(p-c)^2+(j+k)^2+(j-k)^2)/2+
      r^2*(p^2+j^2-c^2-k^2))/(2*r^2)=p^2+j^2 ∧
    (r^2*((p+c)^2+(p-c)^2+(j+k)^2+(j-k)^2)/2-
      r^2*(p^2+j^2-c^2-k^2))/(2*r^2)=c^2+k^2 := by
  constructor <;> field_simp <;> ring

theorem gramIdentity (p j c k : ℝ) :
    (p^2+j^2)*(c^2+k^2)-(p*c-j*k)^2=(j*c+p*k)^2 := by ring

theorem advanceJump (J d : ℝ → ℝ) (a b : ℝ) (hab : a ≤ b)
    (law : ∀ t ∈ Icc a b, HasDerivAt J (d t) t)
    (quiet : ∀ t ∈ Icc a b, d t = 0) :
    J b=J a := by
  have zero : ∀ t ∈ uIcc a b, HasDerivAt J ((fun _ : ℝ => (0:ℝ)) t) t := by
    rw [uIcc_of_le hab]
    intro t ht
    exact (quiet t ht) ▸ law t ht
  have h := intervalIntegral.integral_eq_sub_of_hasDerivAt zero intervalIntegrable_const
  rw [intervalIntegral.integral_const,smul_zero] at h
  linarith

theorem ratioAtJump (a b J X Y : ℝ) (hb : 0<b) (hj : 0<J)
    (h₁ : a*X=J) (h₂ : b*Y=J) : Y/X=a/b := by
  have hx : X ≠ 0 := by intro h; rw [h,mul_zero] at h₁; linarith
  field_simp
  nlinarith

theorem jumpRate (r c J : ℝ) :
    r^2*(c^2+J^2+c^2)-r^2*(c^2+c^2)=r^2*J^2 := by ring

theorem finiteMass (N M : ℝ) (hm : 0≤M)
    (h : N ≤ M+1/250*(24*M+39*N)) :
    N≤13/10*M ∧ 24*M+39*N≤75*M := by
  constructor <;> linarith

theorem tailMass (M : ℝ) (hm : 0≤M) :
    (1/250-1/256)*(75*M) ≤ 8/1000*M := by linarith

/-- Endpoint control of a nondecreasing mass satisfying H' ≤ m H. -/
theorem transfer (l r : ℝ) (H D m : ℝ → ℝ) (hl : l ≤ r)
    (hd : ∀ t ∈ Icc l r, HasDerivAt H (D t) t)
    (hh : MonotoneOn H (Icc l r))
    (hm : ∀ t ∈ Icc l r, 0 ≤ m t)
    (bound : ∀ t ∈ Icc l r, D t ≤ m t * H t)
    (ci : ContinuousOn D (Icc l r)) (cm : ContinuousOn m (Icc l r)) :
    H r-H l ≤ (∫ t in l..r, m t)*H r := by
  have hn : 0 ≤ ∫ t in l..r, m t * H r-D t := by
    apply intervalIntegral.integral_nonneg hl
    intro t ht
    have h := hh ht (show r ∈ Icc l r from ⟨hl,le_rfl⟩) ht.2
    exact sub_nonneg.mpr ((bound t ht).trans (mul_le_mul_of_nonneg_left h (hm t ht)))
  have hi : IntervalIntegrable D volume l r := ci.intervalIntegrable_of_Icc hl
  have hj : IntervalIntegrable (fun t => m t * H r) volume l r :=
    (cm.mul_const (H r)).intervalIntegrable_of_Icc hl
  rw [intervalIntegral.integral_sub hj hi,intervalIntegral.integral_mul_const,
      intervalIntegral.integral_eq_sub_of_hasDerivAt (by rw [uIcc_of_le hl]; exact hd) hi] at hn
  exact sub_nonneg.mp hn

theorem longTransfer (a b e : ℝ) (hb : 0≤b) (he : e≤8/250)
    (h : b-a ≤ e*b) : b ≤ 1034/1000*a := by
  linarith [mul_le_mul_of_nonneg_right he hb]

theorem shortTransfer (a b e : ℝ) (hb : 0≤b) (he : e≤(1/250)^2*(62/10)^2)
    (h : b-a ≤ e*b) : 998/1000*b ≤ 999/1000*a := by
  linarith [mul_le_mul_of_nonneg_right he hb]

theorem paddedMass (a b x y M : ℝ)
    (ma : M≤a) (ab : a≤b) (rise : b≤1034/1000*a)
    (ax : a≤x) (byy : b≤y)
    (xt : x≤a+8/1000*M) (yt : y≤b+8/1000*M) :
    x≤1008/1000*y ∧ y≤1042/1000*x := by
  constructor <;> linarith

theorem gravProjection (p j c k n : ℝ) (hn : 0<n)
    (hp : 0≤p) (hj : 0≤j) (hk : 0≤k)
    (hc : 999/1000*n≤c) (hc' : c≤n) (hp' : p≤3/2*n) :
    999/1000*j≤(j*c+p*k)/n ∧ (j*c+p*k)/n ≤ j+3/2*k := by
  rw [le_div_iff₀ hn,div_le_iff₀ hn]
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left hc hj,mul_nonneg hp hk]
  · nlinarith [mul_le_mul_of_nonneg_left hc' hj,mul_le_mul_of_nonneg_right hp' hk]

theorem gravityTransfer (J B E H M : ℝ) (hm : 0≤M) (mh : M≤H)
    (a : 998/1000*H≤999/1000*B) (b : B≤H)
    (k : E≤1/250*(62/10)*(13/10)*M)
    (lo : 999/1000*B ≤ J) (hi : J ≤ B+3/2*E) :
    998/1000*H ≤ J ∧ J≤105/100*H := by
  constructor <;> linarith

/-- Integrating the angular feedback across the occupied slice. -/
theorem crossSection (d m H : ℝ) (hd : 0≤d) (hm : 0≤m)
    (V k : ℝ → ℝ)
    (upper : ∀ t ∈ Icc 0 d, V t ≤ m * k t)
    (maxk : ∀ t ∈ Icc 0 d, k t ≤ m * H)
    (cv : ContinuousOn V (Icc 0 d)) :
    (∫ a in (0:ℝ)..d, V a) ≤ d * m^2 * H := by
  have hn : 0 ≤ ∫ a in (0:ℝ)..d, m*(m*H)-V a := by
    apply intervalIntegral.integral_nonneg hd
    intro t ht
    exact sub_nonneg.mpr ((upper t ht).trans (mul_le_mul_of_nonneg_left (maxk t ht) hm))
  rw [intervalIntegral.integral_sub intervalIntegrable_const (cv.intervalIntegrable_of_Icc hd),
      intervalIntegral.integral_const,smul_eq_mul] at hn
  linarith

theorem turnBounds (y₁ y₂ g₁ g₂ G₁ G₂ H₁ H₂ a b : ℝ)
    (h₁ : 0<y₁) (hg : 0<g₂) (hG : 0<G₂)
    (l₁ : g₁*y₁≤H₁) (u₁ : H₁≤G₁*y₁) (l₂ : g₂*y₂≤H₂) (u₂ : H₂≤G₂*y₂)
    (ha : H₁≤a*H₂) (hb : H₂≤b*H₁) (pa : 0<a) (pb : 0<b) :
    g₁/(a*G₂) ≤ y₂/y₁ ∧ y₂/y₁ ≤ b*G₁/g₂ := by
  rw [div_le_div_iff₀ (mul_pos pa hG) h₁, div_le_div_iff₀ h₁ hg]
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left u₂ pa.le]
  · nlinarith [mul_le_mul_of_nonneg_left u₁ pb.le]

theorem calibrationBounds (y J g G H : ℝ) (hy : 0<y)
    (lo : 998/1000*H≤J) (hi : J≤105/100*H)
    (ly : g*y≤H) (uy : H≤G*y) :
    998/1000*g≤J/y ∧ J/y≤105/100*G := by
  rw [le_div_iff₀ hy,div_le_iff₀ hy]
  constructor <;> linarith

theorem noise (a b x y p q : ℝ) (ha : 0<a) (hb : 0<b)
    (hp' : p<1) (hq : 0≤q) (hq' : q<1)
    (hx : |x-a|≤p*a) (hy : |y-b|≤q*b) :
    0<y ∧ (1-p)/(1+q)*(a/b)≤x/y ∧ x/y≤(1+p)/(1-q)*(a/b) := by
  rw [abs_le] at hx hy
  have ypos : 0<y := by nlinarith [mul_lt_mul_of_pos_right hq' hb]
  have u : 0<1-q := by linarith
  have w : 0<1+q := by linarith
  have l : (1-p)*a≤x := by linarith
  have r : x≤(1+p)*a := by linarith
  have s : (1-q)*b≤y := by linarith
  have t : y≤(1+q)*b := by linarith
  have xp : 0<x := lt_of_lt_of_le (mul_pos (by linarith : 0<1-p) ha) l
  refine ⟨ypos,?_,?_⟩
  · rw [div_mul_div_comm,div_le_div_iff₀ (mul_pos w hb) ypos]
    exact (mul_le_mul_of_nonneg_right l ypos.le).trans (mul_le_mul_of_nonneg_left t xp.le)
  · rw [div_mul_div_comm,div_le_div_iff₀ ypos (mul_pos u hb)]
    exact (mul_le_mul_of_nonneg_left s xp.le).trans (mul_le_mul_of_nonneg_right r ypos.le)

/-- Matching one accumulated gravitational reading by varying the launch amplitude. -/
theorem commonGravity (F : ℝ → ℝ) (cf : ContinuousOn F (Icc (7/10) (13/10)))
    (low : F (7/10) ≤ 105/100*(13/10)*(152/1000)*(7/10)/512)
    (high : 998/1000*(149/1000)*(13/10)/512 ≤ F (13/10)) :
    ∃ a ∈ Icc (7/10:ℝ) (13/10), F a=33/100000 := by
  have h : (33/100000:ℝ) ∈ Icc (F (7/10)) (F (13/10)) := by
    constructor <;> linarith
  exact intermediate_value_Icc (by norm_num) cf h

/-- Clipping a noisy Gram residual at zero costs at most the square-root error. -/
theorem clipped (x y z e : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (he : |z-x^2|≤e) (hz : y^2 = max z 0) : (y-x)^2 ≤ e := by
  rw [abs_le] at he
  rw [max_def] at hz
  split at hz
  · nlinarith [mul_nonneg hx hy]
  · rcases le_total x y with h|h
    · nlinarith [mul_nonneg hx (sub_nonneg.mpr h)]
    · nlinarith [mul_nonneg hy (sub_nonneg.mpr h)]

theorem midpointBudget (m q r : ℝ) (hm : m≤45/100000000)
    (hq : q≤1100*(41/10000)^2/(2*32768))
    (hr : r≤2/10000000) : m+q+r < 1/1000000 := by linarith

theorem wronskian (S C h h' K q : ℝ) :
    (-K*S)*h+C*h'-(C*h'+S*(-q*h))=(q-K)*S*h := by ring

theorem transferOrder (a b x y : ℝ) (ha : 0<a) (hb : 0<b) (hy : 0<y)
    (h : y/b≤x/a) : a/b≤x/y := by
  rw [div_le_div_iff₀ hb ha] at h
  rw [div_le_div_iff₀ hb hy]
  exact (mul_comm a y).le.trans h

end
end EinsteinRay

#print axioms EinsteinRay.nullDamping
#print axioms EinsteinRay.nullMassFlux
#print axioms EinsteinRay.areaConstraints
#print axioms EinsteinRay.gramIdentity
#print axioms EinsteinRay.advanceJump
#print axioms EinsteinRay.ratioAtJump
#print axioms EinsteinRay.jumpRate
#print axioms EinsteinRay.finiteMass
#print axioms EinsteinRay.tailMass
#print axioms EinsteinRay.transfer
#print axioms EinsteinRay.longTransfer
#print axioms EinsteinRay.shortTransfer
#print axioms EinsteinRay.paddedMass
#print axioms EinsteinRay.gravProjection
#print axioms EinsteinRay.gravityTransfer
#print axioms EinsteinRay.crossSection
#print axioms EinsteinRay.turnBounds
#print axioms EinsteinRay.calibrationBounds
#print axioms EinsteinRay.noise
#print axioms EinsteinRay.commonGravity
#print axioms EinsteinRay.clipped
#print axioms EinsteinRay.midpointBudget
#print axioms EinsteinRay.wronskian
#print axioms EinsteinRay.transferOrder
