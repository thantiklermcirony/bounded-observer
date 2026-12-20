import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/- Algebra in an orthonormal frame of signature (-,+,+,+).
   H is a symmetric covariant tensor at one event, e.g. G - κ T.
   No field equation, conservation law or entropy law is assumed in this file. -/
namespace Tilts

structure Table where
  tt : ℝ
  tx : ℝ
  ty : ℝ
  tz : ℝ
  xx : ℝ
  yy : ℝ
  zz : ℝ
  xy : ℝ
  xz : ℝ
  yz : ℝ

noncomputable def Q (H : Table) (t x y z : ℝ) : ℝ :=
  H.tt*t^2 + H.xx*x^2 + H.yy*y^2 + H.zz*z^2 +
    2*(H.tx*t*x + H.ty*t*y + H.tz*t*z + H.xy*x*y + H.xz*x*z + H.yz*y*z)

noncomputable def gap (H : Table) (x y z : ℝ) : ℝ :=
  Q H 1 x y z - (1-x^2-y^2-z^2)*H.tt

/-- Rest-subtracted unit-velocity contrast times the inverse Lorentz factor squared. -/
theorem normalization (H : Table) (x y z γ : ℝ)
    (h : γ^2 * (1-x^2-y^2-z^2) = 1) :
    Q H γ (γ*x) (γ*y) (γ*z) - H.tt = γ^2 * gap H x y z := by
  unfold gap Q
  linarith only [congrArg (fun r : ℝ => r * H.tt) h]

theorem timelike (s : ℝ) (h : 2*s^2 < 1) :
    0 < 1-s^2 ∧ 0 < 1-2*s^2 := by constructor <;> linarith

noncomputable def axial (s flux diagonal : ℝ) : ℝ :=
  2*s*flux + s^2*diagonal

/-- The six axial and three bisector readings include the same rest reading. -/
theorem readings (H : Table) (s : ℝ) :
    gap H s 0 0 = axial s H.tx (H.tt+H.xx) ∧
    gap H (-s) 0 0 = axial (-s) H.tx (H.tt+H.xx) ∧
    gap H 0 s 0 = axial s H.ty (H.tt+H.yy) ∧
    gap H 0 (-s) 0 = axial (-s) H.ty (H.tt+H.yy) ∧
    gap H 0 0 s = axial s H.tz (H.tt+H.zz) ∧
    gap H 0 0 (-s) = axial (-s) H.tz (H.tt+H.zz) ∧
    gap H s s 0 = gap H s 0 0 + gap H 0 s 0 + 2*s^2*H.xy ∧
    gap H s 0 s = gap H s 0 0 + gap H 0 0 s + 2*s^2*H.xz ∧
    gap H 0 s s = gap H 0 s 0 + gap H 0 0 s + 2*s^2*H.yz := by
  unfold gap Q axial
  repeat' constructor
  all_goals ring

theorem inversion (s a b : ℝ) :
    axial s a b - axial (-s) a b = 4*s*a ∧
    axial s a b + axial (-s) a b = 2*s^2*b := by
  unfold axial
  constructor <;> ring

theorem axis_zero {s a b : ℝ} (hs : 0 < s)
    (hp : axial s a b = 0) (hm : axial (-s) a b = 0) :
    a = 0 ∧ b = 0 := by
  obtain ⟨ha,hb⟩ := inversion s a b
  rw [hp,hm,sub_zero] at ha
  rw [hp,hm,add_zero] at hb
  exact ⟨(mul_eq_zero.mp ha.symm).resolve_left (by positivity),
    (mul_eq_zero.mp hb.symm).resolve_left (by positivity)⟩

def nine (H : Table) (s : ℝ) : Prop :=
  gap H s 0 0 = 0 ∧ gap H (-s) 0 0 = 0 ∧
  gap H 0 s 0 = 0 ∧ gap H 0 (-s) 0 = 0 ∧
  gap H 0 0 s = 0 ∧ gap H 0 0 (-s) = 0 ∧
  gap H s s 0 = 0 ∧ gap H s 0 s = 0 ∧ gap H 0 s s = 0

def metric (H : Table) : Prop :=
  H.tx = 0 ∧ H.ty = 0 ∧ H.tz = 0 ∧
  H.tt+H.xx = 0 ∧ H.tt+H.yy = 0 ∧ H.tt+H.zz = 0 ∧
  H.xy = 0 ∧ H.xz = 0 ∧ H.yz = 0

theorem nine_force_metric {H : Table} {s : ℝ} (hs : 0 < s)
    (h : nine H s) : metric H := by
  obtain ⟨p,q,r,u,v,w,i,j,k⟩ := h
  obtain ⟨a,b,c,d,e,f,l,m,n⟩ := readings H s
  obtain ⟨tx,xx⟩ := axis_zero hs (a.symm.trans p) (b.symm.trans q)
  obtain ⟨ty,yy⟩ := axis_zero hs (c.symm.trans r) (d.symm.trans u)
  obtain ⟨tz,zz⟩ := axis_zero hs (e.symm.trans v) (f.symm.trans w)
  rw [i,p,r,zero_add,zero_add] at l
  rw [j,p,v,zero_add,zero_add] at m
  rw [k,r,v,zero_add,zero_add] at n
  have nz : 2*s^2 ≠ 0 := by positivity
  exact ⟨tx,ty,tz,xx,yy,zz,(mul_eq_zero.mp l.symm).resolve_left nz,
    (mul_eq_zero.mp m.symm).resolve_left nz,(mul_eq_zero.mp n.symm).resolve_left nz⟩

/-- The unknown coefficient of g is -H.tt. -/
theorem nine_iff {H : Table} {s : ℝ} (hs : 0 < s) :
    nine H s ↔ ∀ (t x y z : ℝ), Q H t x y z = -H.tt*(-t^2+x^2+y^2+z^2) := by
  constructor
  · intro h t x y z
    obtain ⟨a,b,c,d,e,f,i,j,k⟩ := nine_force_metric hs h
    unfold Q
    rw [a,b,c,i,j,k,show H.xx = -H.tt by linarith only [d],
      show H.yy = -H.tt by linarith only [e], show H.zz = -H.tt by linarith only [f]]
    ring
  · intro h
    have all : ∀ x y z, gap H x y z = 0 := by
      intro x y z
      unfold gap
      rw [h]
      ring
    exact ⟨all _ _ _,all _ _ _,all _ _ _,all _ _ _,all _ _ _,all _ _ _,
      all _ _ _,all _ _ _,all _ _ _⟩

/-- Error bounds for the two axial coefficients, given unnormalized differences. -/
theorem axial_errors (s a b ε : ℝ)
    (hp : |axial s a b| ≤ ε) (hm : |axial (-s) a b| ≤ ε) :
    |4*s*a| ≤ 2*ε ∧ |2*s^2*b| ≤ 2*ε := by
  obtain ⟨ap,bp⟩ := abs_le.mp hp
  obtain ⟨am,bm⟩ := abs_le.mp hm
  obtain ⟨ha,hb⟩ := inversion s a b
  rw [←ha,←hb,abs_le,abs_le]
  constructor <;> constructor <;> linarith

theorem mixed_error (s p q r a ε : ℝ) (h : r = p+q+2*s^2*a)
    (hp : |p| ≤ ε) (hq : |q| ≤ ε) (hr : |r| ≤ ε) :
    |2*s^2*a| ≤ 3*ε := by
  obtain ⟨ap,bp⟩ := abs_le.mp hp
  obtain ⟨aq,bq⟩ := abs_le.mp hq
  obtain ⟨ar,br⟩ := abs_le.mp hr
  rw [abs_le]
  constructor <;> linarith

/-- Omitting the xy bisector leaves an undetectable shear. -/
theorem missing_xy (s : ℝ) (hs : 0 < s) :
    let H : Table := ⟨0,0,0,0,0,0,0,1,0,0⟩
    gap H s 0 0 = 0 ∧ gap H (-s) 0 0 = 0 ∧
    gap H 0 s 0 = 0 ∧ gap H 0 (-s) 0 = 0 ∧
    gap H 0 0 s = 0 ∧ gap H 0 0 (-s) = 0 ∧
    gap H s 0 s = 0 ∧ gap H 0 s s = 0 ∧ 0 < gap H s s 0 := by
  simp [gap,Q]
  positivity

#print axioms normalization
#print axioms timelike
#print axioms readings
#print axioms inversion
#print axioms axis_zero
#print axioms nine_force_metric
#print axioms nine_iff
#print axioms axial_errors
#print axioms mixed_error
#print axioms missing_xy
end Tilts
