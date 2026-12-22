import SignalLaw
noncomputable section
open Matrix QuietLift
open scoped ComplexOrder
namespace LocalMeter

abbrev Vec (F : Type*) := Matrix F Unit ℂ
variable {F X : Type*} [Fintype F] [Fintype X] [DecidableEq F] [DecidableEq X]

def dot (v w : Vec F) : ℝ := (vᴴ * w) () () |>.re

omit [DecidableEq F] in
theorem pos (v : Vec F) : 0 ≤ dot v v := by
  simp only [dot,Matrix.mul_apply,conjTranspose_apply,Complex.re_sum]
  apply Finset.sum_nonneg
  intro i _
  simp
  nlinarith [sq_nonneg (v i ()).re,sq_nonneg (v i ()).im]

omit [DecidableEq F] in
theorem swap (v w : Vec F) : dot w v = dot v w := by
  have t : (vᴴ*w)ᴴ = wᴴ*v := by simp
  rw [dot,dot,← t]
  simp

omit [DecidableEq F] in
theorem scale (v w : Vec F) (s : ℝ) :
    dot (w - (s:ℂ) • v) (w - (s:ℂ) • v) =
    dot w w - s * dot v w - s * dot w v + s^2 * dot v v := by
  simp only [dot,conjTranspose_sub,conjTranspose_smul,Matrix.sub_mul,Matrix.mul_sub,
    Matrix.mul_smul,Matrix.smul_mul,Matrix.sub_apply,Matrix.smul_apply,smul_eq_mul,
    Complex.star_def,Complex.conj_ofReal,Complex.sub_re,Complex.re_ofReal_mul]
  ring

omit [DecidableEq F] in
theorem weight (v w : Vec F) (norm : dot v v = 2) :
    (dot v w / 2)^2 ≤ dot w w / 2 := by
  have h := pos (w - ((dot v w / 2:ℝ):ℂ) • v)
  rw [scale,swap v w,norm] at h
  linarith

omit [DecidableEq F] in
theorem iso {J : Matrix F X ℂ} (e : Jᴴ * J = 1) (v w : Vec X) :
    dot (J*v) (J*w) = dot v w := by
  rw [dot,dot,conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc Jᴴ J,e,Matrix.one_mul]

structure Meter (P : Sq F) : Prop where
  herm : Pᴴ = P
  idem : P * P = P

omit [DecidableEq F] in
theorem catches {P : Sq F} (e : Meter P) (v w : Vec F) (norm : dot v v = 2)
    (p : P*v = v) : (dot v w / 2)^2 ≤ dot (P*w) (P*w) / 2 := by
  have q := weight v (P*w) norm
  have f : dot v (P*w) = dot (P*v) w := by
    rw [dot,dot,conjTranspose_mul,e.herm,Matrix.mul_assoc]
  rwa [f,p] at q

theorem other {P : Sq F} (e : Meter P) : Meter (1-P) := by
  constructor
  · rw [conjTranspose_sub,conjTranspose_one,e.herm]
  · rw [Matrix.sub_mul,Matrix.one_mul,Matrix.mul_sub,Matrix.mul_one,e.idem,sub_self,sub_zero]

theorem split {P : Sq F} (e : Meter P) (w : Vec F) :
    dot ((1-P)*w) ((1-P)*w) = dot w w - dot (P*w) (P*w) := by
  have f (Q : Sq F) (h : Meter Q) : dot (Q*w) (Q*w) = dot w (Q*w) := by
    rw [dot,dot,conjTranspose_mul,h.herm,Matrix.mul_assoc,← Matrix.mul_assoc Q Q,h.idem]
  rw [f _ (other e),f _ e,Matrix.sub_mul,Matrix.one_mul,dot,dot,dot,Matrix.mul_sub,
    Matrix.sub_apply,Complex.sub_re]

end LocalMeter
#print axioms LocalMeter.pos
#print axioms LocalMeter.swap
#print axioms LocalMeter.scale
#print axioms LocalMeter.weight
#print axioms LocalMeter.iso
#print axioms LocalMeter.catches
#print axioms LocalMeter.other
#print axioms LocalMeter.split
