import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Slow
open Real
noncomputable section

variable {a q w W c v γ : ℝ}

def delay (a : ℝ) := 1/(64*a)
def speed (w q : ℝ) := w*q / (w * √(1+q^2) + 1)

theorem scale (ha : 32 ≤ a) (lo : 1/(a+1) < q) (hi : q < 1/a) :
    0 < q ∧ 32/33 < a*q ∧ a*q < 1 ∧ q < 1/32 := by
  have pos : 0 < a := by linarith
  have p := (div_lt_iff₀ (by positivity : 0 < a+1)).mp lo
  have b := (lt_div_iff₀ pos).mp hi
  have u : 0 < q := lt_trans (by positivity) lo
  have d := mul_le_mul_of_nonneg_right ha u.le
  exact ⟨u,by linarith,by linarith,by linarith⟩

theorem energy (ha : 32 ≤ a) (lo : 1/(a+1) < q) (hi : q < 1/a) :
    1 < √(1+q^2) ∧ √(1+q^2) < 1+1/64 := by
  obtain ⟨p,_,_,h⟩ := scale ha lo hi
  constructor
  · apply (Real.lt_sqrt (by norm_num : 0 ≤ (1:ℝ))).mpr
    nlinarith
  · apply (Real.sqrt_lt' (by norm_num : 0 < (1:ℝ)+1/64)).mpr
    nlinarith

-- W is the invariant mass of an active cluster and one spectator.
theorem total_mass (ha : 32 ≤ a) (lo : 1/(a+1) < q) (hi : q < 1/a)
    (hw : 2 ≤ w) (pw : 0 < W) (eq : W^2 = w^2+1+2*w*√(1+q^2)) :
    w+1 < W ∧ W < (w+1)*(1+1/64) := by
  obtain ⟨l,r⟩ := energy ha lo hi
  have p : 0 < w := by linarith
  constructor
  · nlinarith [mul_lt_mul_of_pos_left l p]
  · nlinarith [mul_lt_mul_of_pos_left r p]

theorem inner_speed (ha : 32 ≤ a) (lo : 1/(a+1) < q) (hi : q < 1/a)
    (hw : 2 ≤ w) (mass : w+1 ≤ W) : 0 < q/W ∧ q/W < 1/(3*a) := by
  obtain ⟨p,_,b,_⟩ := scale ha lo hi
  have h : 0 < W := by linarith
  have k : 0 < a := by linarith
  refine ⟨div_pos p h,?_⟩
  apply (div_lt_div_iff₀ h (by positivity : 0 < 3*a)).mpr
  linarith

theorem outer_speed (ha : 32 ≤ a) (lo : 1/(a+1) < q) (hi : q < 1/a)
    (hw : 2 ≤ w) : 3/(5*a) < speed w q ∧ speed w q < 1/a := by
  obtain ⟨_,b,g,_⟩ := scale ha lo hi
  obtain ⟨l,r⟩ := energy ha lo hi
  have h : 0 < w := by linarith
  have k : 0 < a := by linarith
  have m : 0 < w*√(1+q^2)+1 := by positivity
  unfold speed
  constructor
  · apply (div_lt_div_iff₀ (by positivity : 0 < 5*a) m).mpr
    linarith [mul_lt_mul_of_pos_left b h,mul_lt_mul_of_pos_left r h]
  · apply (div_lt_div_iff₀ m k).mpr
    linarith [mul_lt_mul_of_pos_left g h,mul_lt_mul_of_pos_left l h]

-- In the same normalization γ=(w+sqrt(1+q²))/W.
theorem rest (hw : 2 ≤ w) (pw : 0 < W)
    (eq : W^2 = w^2+1+2*w*√(1+q^2)) :
    1 ≤ (w+√(1+q^2))/W ∧ ((w+√(1+q^2))/W)^2 = 1+(q/W)^2 := by
  have h := Real.sq_sqrt (by positivity : 0 ≤ 1+q^2)
  constructor
  · rw [le_div_iff₀ pw]
    nlinarith [Real.sqrt_nonneg (1+q^2)]
  · rw [div_pow,div_pow]
    field_simp
    nlinarith

theorem shift (ha : 32 ≤ a) (pc : 0 < c) (cap : c ≤ 1/(3*a))
    (hg : 1 ≤ γ) (eq : γ^2 = 1+c^2) :
    0 ≤ γ-1 ∧ γ-1 < 1/(128*a) := by
  have p : 0 < a := by linarith
  have b := (le_div_iff₀ (by positivity : 0 < 3*a)).mp cap
  have d : c ≤ 1/96 := by linarith [mul_le_mul_of_nonneg_left ha pc.le]
  have e : 2*(γ-1) ≤ c^2 := by nlinarith [sq_nonneg (γ-1)]
  refine ⟨sub_nonneg.mpr hg,(lt_div_iff₀ (by positivity : 0 < 128*a)).mpr ?_⟩
  linarith [mul_le_mul_of_nonneg_right b pc.le,mul_le_mul_of_nonneg_right e p.le]

theorem bounds (ha : 32 ≤ a) (lo : 1/(a+1) < q) (hi : q < 1/a)
    (hw : 2 ≤ w) (pw : 0 < W) (eq : W^2 = w^2+1+2*w*√(1+q^2)) :
    q/W ≤ 1/(3*a) ∧ 3/(5*a) ≤ speed w q ∧ speed w q ≤ 1 ∧
      |(w+√(1+q^2))/W-1| ≤ delay a/2 := by
  obtain ⟨pc,ic⟩ := inner_speed ha lo hi hw (total_mass ha lo hi hw pw eq).1.le
  obtain ⟨os,ov⟩ := outer_speed ha lo hi hw
  obtain ⟨pg,tg⟩ := rest hw pw eq
  obtain ⟨lower,upper⟩ := shift ha pc ic.le pg tg
  have p : 0 < a := by linarith
  refine ⟨ic.le,os.le,ov.le.trans ((div_le_one p).mpr (by linarith)),?_⟩
  rw [abs_of_nonneg lower,delay]
  exact upper.le.trans_eq (by ring)

-- The two chosen slices bracket the cluster focus with uniform slack.
theorem slices (ha : 32 ≤ a) (g : |γ-1| ≤ delay a/2) :
    0 < 1-delay a ∧ 1-delay a ≤ γ-delay a/2 ∧ γ+delay a/2 ≤ 1+delay a := by
  have p : 0 < a := by linarith
  obtain ⟨l,h⟩ := abs_le.mp g
  refine ⟨?_,by linarith,by linarith⟩
  unfold delay
  exact sub_pos.mpr ((div_lt_one (by positivity : 0 < 64*a)).mpr (by linarith))

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
variable {t s : ℝ} {X Y U : V}

-- X is the cluster focus per T. U is any one constituent velocity.
theorem inner_radius (focus : ‖X‖ ≤ 1/(3*a)) (speed_bound : ‖U‖ ≤ 1)
    (g : |γ-1| ≤ delay a/2) (time : |t-1| ≤ delay a) :
    ‖X+(t-γ) • U‖ ≤ 1/(3*a)+2*delay a := by
  obtain ⟨l,h⟩ := abs_le.mp g
  obtain ⟨u,b⟩ := abs_le.mp time
  have offset : |t-γ| ≤ 2*delay a := abs_le.mpr ⟨by linarith,by linarith⟩
  apply (norm_add_le _ _).trans
  apply add_le_add focus
  rw [norm_smul,Real.norm_eq_abs]
  exact (mul_le_of_le_one_right (abs_nonneg _) speed_bound).trans offset

-- Y may be taken from a different packet, direction or slice.
theorem outer_radius (lower : 3/(5*a) ≤ ‖Y‖) (upper : ‖Y‖ ≤ 1)
    (time : |s-1| ≤ delay a) : 3/(5*a)-delay a ≤ ‖s • Y‖ := by
  have p := (abs_nonneg _).trans time
  have u : 1-|s| ≤ delay a := by linarith [le_abs_self s,neg_le_abs (s-1)]
  have b := mul_le_mul_of_nonneg_right u (norm_nonneg Y)
  rw [norm_smul,Real.norm_eq_abs]
  linarith [mul_le_of_le_one_right p upper]

theorem time_gap (ht : |t-1| ≤ delay a) (hs : |s-1| ≤ delay a) :
    |t-s| ≤ 2*delay a := by
  obtain ⟨l,h⟩ := abs_le.mp ht
  obtain ⟨u,b⟩ := abs_le.mp hs
  exact abs_le.mpr ⟨by linarith,by linarith⟩

theorem radial_margin (ha : 32 ≤ a) :
    2*delay a + 1/(8*a) + 4*delay a <
      (3/(5*a)-delay a) - (1/(3*a)+2*delay a) := by
  have p : 0 < a := by linarith
  unfold delay
  field_simp
  norm_num

-- Ambient points A,B may miss their centers by up to 2 delays each.
theorem spacelike (ha : 32 ≤ a)
    (focus : ‖X‖ ≤ 1/(3*a)) (speed_bound : ‖U‖ ≤ 1)
    (lower : 3/(5*a) ≤ ‖Y‖) (upper : ‖Y‖ ≤ 1)
    (g : |γ-1| ≤ delay a/2) (ht : |t-1| ≤ delay a) (hs : |s-1| ≤ delay a)
    {A B : V} (nearA : ‖A-(X+(t-γ) • U)‖ ≤ 2*delay a)
    (nearB : ‖s • Y-B‖ ≤ 2*delay a) :
    |t-s|+1/(8*a) < ‖B-A‖ := by
  linarith only [time_gap ht hs,radial_margin ha,
    inner_radius focus speed_bound g ht,outer_radius lower upper hs,
    nearA,nearB,norm_sub_norm_le A (X+(t-γ) • U),norm_sub_norm_le (s • Y) B,
    norm_sub_norm_le B A]

theorem scaled {T : ℝ} {A B : V} (hT : 0 < T)
    (sep : |t-s|+1/(8*a) < ‖B-A‖) :
    |T*t-T*s|+T/(8*a) < ‖T • B-T • A‖ := by
  rw [← mul_sub, abs_mul, ← smul_sub, norm_smul, Real.norm_eq_abs, abs_of_pos hT]
  convert mul_lt_mul_of_pos_left sep hT using 1
  ring

end
end Slow

#print axioms Slow.scale
#print axioms Slow.energy
#print axioms Slow.total_mass
#print axioms Slow.inner_speed
#print axioms Slow.outer_speed
#print axioms Slow.rest
#print axioms Slow.shift
#print axioms Slow.bounds
#print axioms Slow.slices
#print axioms Slow.inner_radius
#print axioms Slow.outer_radius
#print axioms Slow.time_gap
#print axioms Slow.radial_margin
#print axioms Slow.spacelike
#print axioms Slow.scaled
