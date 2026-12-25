import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Resonance
noncomputable section

inductive Label where
  | r0 | l0 | r1 | l1 | r2 | l2 | a0 | a1 | a2 | h0 | h1
open Label
abbrev Reading := Label → ℝ

def Rows (q : Reading) : Prop :=
  q a0=q r0+q l0 ∧ q a1=q r1+q l1 ∧ q a2=q r2+q l2 ∧
  q h0=q r1+q l0 ∧ q h0=q a0+q r0 ∧ q h0=q a1+q l1 ∧
  q h1=q r2+q l1 ∧ q h1=q a1+q r1 ∧ q h1=q a2+q l2

def values (x y : ℝ) : Reading
  | r0 => x
  | l0 => y
  | r1 => 2*x
  | l1 => y/2
  | r2 => 4*x
  | l2 => y/4
  | a0 => x+y
  | a1 => 2*x+y/2
  | a2 => 4*x+y/4
  | h0 => 2*x+y
  | h1 => 4*x+y/2

theorem infer {q : Reading} {x y : ℝ} (h : Rows q) (r : q r0=x) (l : q l0=y) :
    q=values x y := by
  obtain ⟨_,_,_,_,_,_,_,_,_⟩ := h
  funext i
  cases i <;> simp only [values] <;> linarith

theorem possible (x y : ℝ) : Rows (values x y) := by
  simp only [Rows,values]
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> first | exact True.intro | ring

structure Cubic where
  a : ℝ
  b : ℝ
  c : ℝ
  d : ℝ
  e : ℝ
  f : ℝ
  g : ℝ
  h : ℝ
  i : ℝ

def D (p : Cubic) (s y : ℝ) := s^3+(p.a+p.b*y)*s^2+(p.c+p.d*y+p.e*y^2)*s+
    p.f+p.g*y+p.h*y^2+p.i*y^3

def fits (p : Cubic) (ω k : Reading) :=
  ∀ j, D p (ω j ^ 2-k j ^ 2) (k j ^ 2) = 0

def answer : Cubic := ⟨-12,0,32,0,0,0,0,0,0⟩

theorem forced {p : Cubic} (h : fits p (values 1 1) (values 1 (-1))) :
    p=answer := by
  have q0 := h r0
  have q1 := h r1
  have q2 := h r2
  have q3 := h l1
  have q4 := h a0
  have q5 := h a1
  have q6 := h a2
  have q7 := h h0
  have q8 := h h1
  clear h
  rcases p with ⟨a,b,c,d,e,f,g,h,i⟩
  norm_num [D,values] at *
  have hf : f=0 := by linarith only [q0,q1,q2,q3]
  have hg : g=0 := by linarith only [q0,q1,q2,q3]
  have hh : h=0 := by linarith only [q0,q1,q2,q3]
  have hi : i=0 := by linarith only [q0,q1,q2,q3]
  subst f g h i
  norm_num at *
  have ha : a= -12 := by linarith
  have hb : b=0 := by linarith
  have hc : c=32 := by linarith
  have hd : d=0 := by linarith
  have he : e=0 := by linarith
  subst a b c d e
  rfl

theorem compatible : fits answer (values 1 1) (values 1 (-1)) := by
  intro j
  cases j <;> norm_num [D,values,answer]

theorem roots (s y : ℝ) : D answer s y=s*(s-4)*(s-8) := by
  unfold D answer
  simp only
  ring

structure Sym where
  u : ℝ
  v : ℝ
  w : ℝ
  x : ℝ
  y : ℝ
  z : ℝ

def tr (a : Sym) := a.u+a.v+a.w
def pairs (a : Sym) := a.u*a.v+a.u*a.w+a.v*a.w-a.x^2-a.y^2-a.z^2
def det (a : Sym) := a.u*a.v*a.w+2*a.x*a.y*a.z-a.u*a.x^2-a.v*a.y^2-a.w*a.z^2
def mix (a b : Sym) := a.u*(b.v+b.w)+a.v*(b.u+b.w)+a.w*(b.u+b.v)
    - 2*(a.x*b.x+a.y*b.y+a.z*b.z)
def co (a b : Sym) := b.u*(a.v*a.w-a.x^2)+b.v*(a.u*a.w-a.y^2)+b.w*(a.u*a.v-a.z^2)
    +2*(b.x*(a.y*a.z-a.u*a.x)+b.y*(a.x*a.z-a.v*a.y)+b.z*(a.x*a.y-a.w*a.z))

-- b is the spatial matrix minus the identity. No diagonalization assumed.
def pencil (a b : Sym) : Cubic :=
  ⟨-tr a,-tr b,pairs a,mix a b,pairs b,-det a,-co a b,-co b a,-det b⟩

def raw (a b : Sym) (s t : ℝ) : Sym :=
  ⟨s-a.u-t*b.u,s-a.v-t*b.v,s-a.w-t*b.w,-a.x-t*b.x,-a.y-t*b.y,-a.z-t*b.z⟩

theorem expand (a b : Sym) (s t : ℝ) : det (raw a b s t)=D (pencil a b) s t := by
  simp only [det,raw,D,pencil,tr,pairs,mix,co]
  ring

def zero : Sym := ⟨0,0,0,0,0,0⟩

theorem common {a b : Sym} (h : pencil a b=answer) : b=zero := by
  have t := congrArg Cubic.b h
  have s := congrArg Cubic.e h
  rcases b with ⟨u,v,w,x,y,z⟩
  simp only [pencil,answer,tr,pairs] at t s
  have e : u^2+v^2+w^2+2*x^2+2*y^2+2*z^2=0 := by
    nlinarith [congrArg (fun q : ℝ => q^2) t]
  have hu : u=0 := by nlinarith [sq_nonneg v,sq_nonneg w,sq_nonneg x,sq_nonneg y,sq_nonneg z]
  have hv : v=0 := by nlinarith [sq_nonneg u,sq_nonneg w,sq_nonneg x,sq_nonneg y,sq_nonneg z]
  have hw : w=0 := by nlinarith [sq_nonneg u,sq_nonneg v,sq_nonneg x,sq_nonneg y,sq_nonneg z]
  subst u v w
  have hx : x=0 := by nlinarith [sq_nonneg y,sq_nonneg z]
  have hy : y=0 := by nlinarith [sq_nonneg x,sq_nonneg z]
  have hz : z=0 := by nlinarith [sq_nonneg x,sq_nonneg y]
  subst x y z
  rfl

theorem fromRows {a b : Sym} {ω k : Reading}
    (freq : Rows ω) (wave : Rows k)
    (e1 : ω r0=1) (e2 : ω l0=1) (p1 : k r0=1) (p2 : k l0= -1)
    (modes : ∀ j, det (raw a b (ω j^2-k j^2) (k j^2))=0) :
    b=zero ∧ ∀ s y, det (raw a b s y)=s*(s-4)*(s-8) := by
  have h : fits (pencil a b) ω k := by
    intro j
    rw [← expand]
    exact modes j
  rw [infer freq e1 e2,infer wave p1 p2] at h
  have f := forced h
  refine ⟨common f,fun s y => ?_⟩
  rw [expand,f,roots]

end
end Resonance

#print axioms Resonance.infer
#print axioms Resonance.possible
#print axioms Resonance.forced
#print axioms Resonance.compatible
#print axioms Resonance.roots
#print axioms Resonance.expand
#print axioms Resonance.common
#print axioms Resonance.fromRows
