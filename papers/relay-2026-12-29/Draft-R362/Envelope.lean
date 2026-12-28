import Mathlib

/-! A direct real-inner-product proof of the quantum score bound.
The four coordinates are unnormalised vectors at 00, 01, 10 and 11.
J = A0 B0, a = A0 A1, b = B0 B1. Complex systems can be realified. -/
namespace Envelope362
noncomputable section
open scoped RealInnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

structure Signs (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℝ E] where
  J : E →ₗᵢ[ℝ] E
  a : E →ₗᵢ[ℝ] E
  b : E →ₗᵢ[ℝ] E
  ab : ∀ x, a (b x) = b (a x)
  sym : ∀ x y, ⟪J x,y⟫ = ⟪x,J y⟫
  last : ∀ x y, ⟪J (a (b x)),y⟫ = ⟪x,J (a (b y))⟫

variable (s : Signs E) (x y z t : E)

def upper := y + s.a z + (s.b y + z)
def lower := s.b (y - s.a z) - s.a (s.b y - z)

theorem add_sq (u v : E) : ‖u+v‖^2 ≤ 2*(‖u‖^2+‖v‖^2) := by
  rw [norm_add_sq_real]
  have h := sq_nonneg ‖u-v‖
  rw [norm_sub_sq_real] at h
  linarith only [h]

theorem sub_sq (u v : E) : ‖u-v‖^2 ≤ 2*(‖u‖^2+‖v‖^2) := by
  simpa only [sub_eq_add_neg,norm_neg] using add_sq u (-v)

theorem rows : ‖s.J (upper s y z)‖^2 + ‖s.J (lower s y z)‖^2 ≤
    8*(‖y‖^2+‖z‖^2) := by
  unfold upper lower
  rw [s.J.norm_map,s.J.norm_map]
  apply le_trans (add_le_add (add_sq _ _) (sub_sq _ _))
  rw [s.b.norm_map,s.a.norm_map,norm_add_sq_real,norm_add_sq_real,
    norm_sub_sq_real,norm_sub_sq_real,s.b.norm_map,s.a.norm_map]
  linarith

def cross := ⟪s.J x,y+z⟫ + ⟪s.J (s.b y),x+t⟫ +
  ⟪s.J (s.a z),x+t⟫ + ⟪-s.J (s.a (s.b t)),y+z⟫

theorem collect : cross s x y z t =
    ⟪x,s.J (upper s y z)⟫ + ⟪t,s.J (lower s y z)⟫ := by
  unfold cross upper lower
  rw [s.sym,inner_neg_left,s.last,← real_inner_comm (s.J (s.b y)),
    ← real_inner_comm (s.J (s.a z))]
  simp only [map_add,map_sub,inner_add_left,inner_add_right,inner_sub_right,
    s.ab]
  ring

theorem interference (total : ‖x‖^2 + ‖y‖^2 + ‖z‖^2 + ‖t‖^2 = 1) :
    cross s x y z t ≤ Real.sqrt 2 := by
  let r := Real.sqrt 2
  have hr : 0 < r := Real.sqrt_pos.mpr (by norm_num)
  have square : (2*r)^2 = 8 := by
    unfold r
    rw [mul_pow, Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
    norm_num
  have a := sq_nonneg ‖(2*r) • x - s.J (upper s y z)‖
  have b := sq_nonneg ‖(2*r) • t - s.J (lower s y z)‖
  rw [norm_sub_sq_real,norm_smul,Real.norm_eq_abs,mul_pow,sq_abs,square,
      real_inner_smul_left] at a b
  rw [collect]
  change _ ≤ r
  apply le_of_mul_le_mul_left _ hr
  have r2 : r^2=2 := Real.sq_sqrt (by norm_num)
  nlinarith only [a,b,rows s y z,total,r2]

def score := ⟪s.J x,x⟫ + ⟪s.J (s.b y),y⟫ + ⟪s.J (s.a z),z⟫ +
    ⟪-s.J (s.a (s.b t)),t⟫
def visibility := ⟪x+t,y+z⟫

theorem col (u v w : E) (k p : ℝ) :
    2*p*(⟪u,w⟫ + k/2*⟪v,w⟫) ≤
    ‖u‖^2 + k*⟪u,v⟫ + k^2/4*‖v‖^2 + p^2*‖w‖^2 := by
  have h := sq_nonneg ‖(u + (k/2) • v) - p • w‖
  rw [norm_sub_sq_real,norm_add_sq_real,inner_add_left,
    real_inner_smul_right,real_inner_smul_right,real_inner_smul_right,
    real_inner_smul_left,norm_smul,norm_smul,Real.norm_eq_abs,
    Real.norm_eq_abs,mul_pow,mul_pow,sq_abs,sq_abs] at h
  linarith only [h]

theorem quantum (total : ‖x‖^2 + ‖y‖^2 + ‖z‖^2 + ‖t‖^2 = 1)
    {k : ℝ} (hk : 0 ≤ k) :
    (score s x y z t + k * visibility x y z t)^2 ≤ 1 + Real.sqrt 2*k + k^2 := by
  let p := score s x y z t + k*visibility x y z t
  have c := add_le_add (add_le_add
    (col (s.J x) (y+z) x k p)
    (col (s.J (s.b y)) (x+t) y k p)) (add_le_add
    (col (s.J (s.a z)) (x+t) z k p)
    (col (-s.J (s.a (s.b t))) (y+z) t k p))
  simp only [norm_neg,LinearIsometry.norm_map] at c
  have h : ⟪y+z,x⟫+⟪x+t,y⟫+⟪x+t,z⟫+⟪y+z,t⟫ =
      2*visibility x y z t := by
    rw [← real_inner_comm (y+z) x,← real_inner_comm (y+z) t]
    unfold visibility
    simp only [inner_add_left,inner_add_right]
    ring
  have bound : ‖x+t‖^2+‖y+z‖^2 ≤ 2 := by linarith only [total,add_sq x t,add_sq y z]
  have main : 2*p*(score s x y z t + k*visibility x y z t) ≤
      1+k*cross s x y z t+k^2+ p^2 := by
    unfold score cross
    linarith only [c,congrArg (fun a : ℝ => p*k*a) h,
      mul_le_mul_of_nonneg_left bound (sq_nonneg k),total,
      congrArg (fun a : ℝ => p^2*a) total]
  change p^2 ≤ _
  change 2*p*p ≤ _ at main
  linarith only [main,mul_le_mul_of_nonneg_left (interference s x y z t total) hk]

theorem for_trial (total : ‖x‖^2 + ‖y‖^2 + ‖z‖^2 + ‖t‖^2 = 1) :
    (256*score s x y z t+225*visibility x y z t)^2 ≤ 116161+57600*Real.sqrt 2 := by
  linarith only [quantum s x y z t total (k:=225/256) (by norm_num)]

end
end Envelope362

#print axioms Envelope362.add_sq
#print axioms Envelope362.sub_sq
#print axioms Envelope362.rows
#print axioms Envelope362.collect
#print axioms Envelope362.interference
#print axioms Envelope362.col
#print axioms Envelope362.quantum
#print axioms Envelope362.for_trial
