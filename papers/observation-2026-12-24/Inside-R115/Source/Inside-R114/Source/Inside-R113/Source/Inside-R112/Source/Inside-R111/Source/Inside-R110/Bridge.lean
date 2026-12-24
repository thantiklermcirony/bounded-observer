import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring


import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Real.Pi.Bounds

/- R110. Selected algebra, the response equivalence and decoder bounds.
The field dynamics and numerical enclosures are explicit written inputs. -/
namespace BO110
open Real
noncomputable section

theorem compact_seed (a b : ℝ) (h : a=1 ∨ b=1) : a+b-1=a*b := by
  rcases h with h|h <;> rw [h] <;> ring

theorem split_null (a b : ℝ) (h : a*b=0) :
    (a+b)^2-(-a+b)^2=0 := by linarith

theorem cubic (a b c d : ℝ)
    (hp : a+b+c+d=0) (hm : -a+b-c+d=0)
    (dp : 3*a+2*b+c=2) (dm : 3*a-2*b+c=2) :
    a=1 ∧ b=0 ∧ c= -1 ∧ d=0 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem pressure_identity (K H T Ed : ℝ) (ht : 0<T)
    (h : Ed= -2*K/T) : 2*T*(K+H)+T^2*Ed=2*T*H := by
  rw [h]
  field_simp
  ring

theorem selection (H h Hw T c : ℝ) (ht : 0<T) :
    2*T*(H-h)+c*(-T*Hw/2)=0 ↔ c*Hw=4*(H-h) := by
  constructor
  · intro e
    apply mul_left_cancel₀ ht.ne'
    linarith
  · intro e
    linarith [congrArg (fun x => T*x) e]

theorem integrated (t E h p : ℝ) (ht : t≠0)
    (law : t^2*(E-h)+4*p=1) :
    3*t*E/4-1/(4*t) = 1/(2*t)+3*h*t/4-3*p/t := by
  field_simp
  linarith

theorem loaded (A R H h Pdot : ℝ) (law : Pdot= -A*(H-h)/2) :
    2*A*R*(H-h) = -4*R*Pdot := by rw [law]; ring

theorem correction (Y Yd R Rd Pd : ℝ) (hr : 0<R) (law : Yd= -4*R*Pd) :
    -(Yd*R-Y*Rd)/(4*R^2)-Y*Rd/(4*R^2)=Pd := by
  rw [law]
  field_simp
  ring

theorem spatial_defect (u z Z h H f : ℝ) (link : f=H-h) :
    u+H*z+f*(Z-z) = u+h*z+(H-h)*Z := by rw [link]; ring

theorem loading (a s l : ℝ) :
    a*((1-s)/l+s) - a*(1-s)/l = a*s := by ring

theorem clock_pressure (s g l c : ℝ) (hg : 0 ≤ g) (h : g ≤ s)
    (hc : c ≤ 1) :
    (1-s)/l ≤ (1-s)/l+s-c*g := by
  linarith [mul_le_mul_of_nonneg_right hc hg]

theorem clock_limit (s g c l : ℝ)
    (hs : s ≤ 0.26) (hg : g ≤ 7500000000/8)
    (hc : 0 ≤ c) (hc' : c ≤ 7600/(2*10^14))
    (hl : 0.999 ≤ l) :
    4.01*0.8*s+c*g < 0.87 ∧ 0.9 < l-c := by
  have h := mul_le_mul_of_nonneg_left hg hc
  constructor <;> linarith

theorem collision_kernel (s y S : ℝ) (hs : 0≤s) (hs' : s≤1)
    (hy : 0<y) (hS : 0<S) : 0<3*(1-s)+s*y/S := by
  by_cases H : s=0
  · simp [H]
  have : 0 < s := lt_of_le_of_ne hs (Ne.symm H)
  exact add_pos_of_nonneg_of_pos (by linarith) (by positivity)

theorem collision_mixed (s y r : ℝ) :
    3*(1-s+s*y*r)-2*y*s*r = 3*(1-s)+s*y*r := by ring

def err (sample centre delta : ℝ) : ℝ :=
    sin (π*(sample-centre)/(2*delta))^2

theorem phase_error (v m d r : ℝ) (hd : 0<d) (hr : |v-m|≤r) :
    err v m d ≤ (3.15*r/(2*d))^2 := by
  unfold err
  apply le_trans Real.sin_sq_le_sq
  rw [← sq_abs (π*(v-m)/(2*d))]
  apply pow_le_pow_left₀ (abs_nonneg _)
  rw [abs_div,abs_of_pos (show 0<2*d by positivity),abs_mul,abs_of_pos Real.pi_pos]
  exact div_le_div_of_nonneg_right
    (mul_le_mul Real.pi_lt_d2.le hr (abs_nonneg _) (by norm_num)) (by positivity)

theorem clock_error (sample centre gated : ℝ)
    (enclosure : |sample-centre| ≤ 1/10^8)
    (window : |sample-gated| ≤ 6/10^8) :
    err gated centre (1.49332091282-1.49290518539) < 8/10^8 := by
  have h : |gated-centre|≤7/10^8 := by
    obtain ⟨a,b⟩ := abs_le.mp enclosure
    obtain ⟨c,d⟩ := abs_le.mp window
    rw [abs_le]
    constructor <;> linarith
  exact lt_of_le_of_lt (phase_error _ _ _ _ (by norm_num) h) (by norm_num)

theorem carrier_error (charge centre contact : ℝ)
    (enclosure : |charge-centre|≤1/10^9)
    (window : |contact-charge|≤0.0123*0.0001/4.9399) :
    err contact centre (0.012291827-0.009206600)<2/10^8 := by
  have h : |contact-centre| ≤ 1/10^9+0.0123*0.0001/4.9399 := by
    obtain ⟨a,b⟩ := abs_le.mp enclosure
    obtain ⟨c,d⟩ := abs_le.mp window
    rw [abs_le]
    constructor <;> linarith
  exact lt_of_le_of_lt (phase_error _ _ _ _ (by norm_num) h) (by norm_num)

theorem classify (a b noise : ℝ)
    (ha : a≤0.009206601) (hb : 0.012291826≤b) (hn : |noise|≤0.0015) :
    a+noise < 0.01075 ∧ 0.01075 < b+noise := by
  obtain ⟨l,u⟩ := abs_le.mp hn
  constructor <;> linarith
theorem raw_margin (a b r u : ℝ) (h : 0<a+b) :
    (1+u)*(a+r) < (1-u)*(b-r) ↔ u < (b-a-2*r)/(a+b) := by
  rw [lt_div_iff₀ h]
  constructor <;> intro e <;> linarith

theorem best_centre (a b h : ℝ) :
    (b-a)/2 ≤ max |a-h| |b-h| := by
  have ha := (neg_le_abs (a-h)).trans (le_max_left |a-h| |b-h|)
  have hb := (le_abs_self (b-h)).trans (le_max_right |a-h| |b-h|)
  linarith

theorem centre_attains (a b : ℝ) (h : a ≤ b) :
    max |a-(a+b)/2| |b-(a+b)/2| = (b-a)/2 := by
  rw [abs_of_nonpos (by linarith : a-(a+b)/2≤0),
      abs_of_nonneg (by linarith : 0≤b-(a+b)/2)]
  have hh : -(a-(a+b)/2)=b-(a+b)/2 := by ring
  rw [hh,max_self]
  ring

theorem centred_bound (x m d r u v gain ref noise : ℝ)
    (hm : 0≤m) (hx : |x-m|=d/2)
    (hg : |gain-1| ≤ u) (hv : |gain-ref|≤v) (he : |noise|≤r) :
    |gain*(x+noise)-ref*m-(x-m)| ≤ u*(d/2)+(1+u)*r+v*m := by
  have H : |gain| ≤ 1+u := by
    have e := abs_add_le (gain-1) 1
    rw [sub_add_cancel, abs_one] at e
    linarith
  rw [show gain*(x+noise)-ref*m-(x-m) =
          (gain-1)*(x-m)+gain*noise+(gain-ref)*m by ring]
  apply le_trans (abs_add_le _ _)
  apply add_le_add
  · apply le_trans (abs_add_le _ _)
    rw [abs_mul,abs_mul,hx]
    exact add_le_add (mul_le_mul_of_nonneg_right hg (hx ▸ abs_nonneg (x-m)))
      (mul_le_mul H he (abs_nonneg _) ((abs_nonneg _).trans H))
  · rw [abs_mul,abs_of_nonneg hm]
    exact mul_le_mul_of_nonneg_right hv hm

theorem common_gain_error (sample centre : ℝ)
    (e : |sample-centre|≤(0.15*((1.49332091282-1.49290518539)/2)
       +1.15*(7/10^8))) :
    err sample centre (1.49332091282-1.49290518539)<0.0141 := by
  exact lt_of_le_of_lt (phase_error _ _ _ _ (by norm_num) e) (by norm_num)

end
end BO110

#print axioms BO110.compact_seed
#print axioms BO110.split_null
#print axioms BO110.cubic
#print axioms BO110.pressure_identity
#print axioms BO110.selection
#print axioms BO110.integrated
#print axioms BO110.loaded
#print axioms BO110.correction
#print axioms BO110.spatial_defect
#print axioms BO110.loading
#print axioms BO110.clock_pressure
#print axioms BO110.clock_limit
#print axioms BO110.collision_kernel
#print axioms BO110.collision_mixed
#print axioms BO110.phase_error
#print axioms BO110.clock_error
#print axioms BO110.carrier_error
#print axioms BO110.classify
#print axioms BO110.raw_margin
#print axioms BO110.best_centre
#print axioms BO110.centre_attains
#print axioms BO110.centred_bound
#print axioms BO110.common_gain_error
