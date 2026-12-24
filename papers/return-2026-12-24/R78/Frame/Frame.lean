import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Frame
open Real

-- Hermitian 2 x 2 matrix in Pauli coordinates.
structure Point where
  t : ℝ
  x : ℝ
  y : ℝ
  z : ℝ

noncomputable section

def q (p : Point) := p.t^2 - p.x^2 - p.y^2 - p.z^2

def delta (p r : Point) : Point := ⟨p.t-r.t,p.x-r.x,p.y-r.y,p.z-r.z⟩
def scale (a : ℝ) (p : Point) : Point := ⟨a*p.t,a*p.x,a*p.y,a*p.z⟩
def lx (g : ℝ) (p : Point) : Point := ⟨p.x,p.t,-g*p.z,g*p.y⟩
def ly (g : ℝ) (p : Point) : Point := ⟨p.y,g*p.z,p.t,-g*p.x⟩
def lz (g : ℝ) (p : Point) : Point := ⟨p.z,-g*p.y,g*p.x,p.t⟩
def jz (p : Point) : Point := ⟨0,-p.y,p.x,0⟩
def loop (g : ℝ) (p : Point) := delta (lx g (ly g p)) (ly g (lx g p))
def rest : Point := ⟨1,0,0,0⟩

theorem bracket (g : ℝ) (p : Point) :
    loop g p = delta (scale (2*g) (lz g p)) (scale (1+g^2) (jz p)) := by
  simp [loop, lx, ly, lz, jz, delta, scale]
  refine ⟨?_, ?_, ?_, ?_⟩ <;> ring

theorem restDrift (g : ℝ) : (loop g rest).z=2*g := by
  simp [rest,loop,delta,lx,ly]
  ring

theorem noDrift (g : ℝ) : (loop g rest).z=0 ↔ g=0 := by
  rw [restDrift]
  constructor <;> intro h <;> linarith

theorem unitConflict (g : ℝ) (h : g^2=1) : (loop g rest).z≠0 := by
  intro zero
  rw [noDrift] at zero
  rw [zero] at h
  norm_num at h

theorem compensated (g : ℝ) (p : Point) :
    delta (loop g p) (scale (2*g) (lz g p)) = scale (-(1+g^2)) (jz p) := by
  rw [bracket]
  simp [delta,scale,jz]
  constructor <;> ring

theorem angular (g : ℝ) : 0 < 1+g^2 := by positivity

-- Finite boost along y composed with an arbitrary rotation around y.
def shift (C S c s : ℝ) (p : Point) : Point :=
  ⟨C*p.t+S*p.y, c*p.x+s*p.z, S*p.t+C*p.y, c*p.z-s*p.x⟩

theorem isometry (C S c s : ℝ) (p : Point)
    (h : C^2-S^2=1) (u : c^2+s^2=1) : q (shift C S c s p)=q p := by
  unfold shift q
  dsimp
  linear_combination (p.t^2-p.y^2)*h - (p.x^2+p.z^2)*u

theorem inverseStep (C S c s : ℝ) (p : Point)
    (h : C^2-S^2=1) (u : c^2+s^2=1) : shift C (-S) c (-s) (shift C S c s p)=p := by
  cases p with
  | mk t x y z =>
    simp [shift]
    refine ⟨?_,?_,?_,?_⟩
    · linear_combination t*h
    · linear_combination x*u
    · linear_combination y*h
    · linear_combination z*u

-- The third leg is input in body coordinates (rightmost in the product).
def scalarX (C S : ℝ) (p : Point) := C*p.t+S*p.x

theorem twoBlind (A a C S c s : ℝ) :
    scalarX A a (shift C S c s rest)=A*C := by simp [scalarX,shift,rest]

theorem threeLegs (A a C S c s T x y z : ℝ) :
    scalarX A a (shift C S c s ⟨T,x,y,z⟩)=A*(C*T+S*y)+a*(c*x+s*z) := rfl

theorem returnNorm (e p r : ℝ) (sign : e^2=1) (unit : p^2+r^2=1) :
    q ⟨25/16,-3*p/4,-15*e/16,-3*r/4⟩=1 := by
  simp only [q]
  linear_combination -(225/256)*sign - (9/16)*unit

theorem returnScalar (e p r c s : ℝ) (sign : e^2=1) :
    scalarX (5/4) (3/4)
      (shift (5/4) (3*e/4) c s ⟨25/16,-3*p/4,-15*e/16,-3*r/4⟩)
      =1+(9/16)*(1-(p*c+r*s)) := by
  rw [threeLegs]
  linear_combination -(225/256)*sign

theorem returnSquare (p r c s : ℝ) (u : p^2+r^2=1) (v : c^2+s^2=1) :
    1+(9/16)*(1-(p*c+r*s))=1+(9/32)*((p-c)^2+(r-s)^2) := by
  linear_combination -(9/32)*u - (9/32)*v

theorem exactReturn (p r c s : ℝ) (u : p^2+r^2=1) (v : c^2+s^2=1) :
    1+(9/16)*(1-(p*c+r*s))=1 ↔ p=c ∧ r=s := by
  rw [returnSquare p r c s u v]
  constructor
  · intro h
    constructor <;> nlinarith [sq_nonneg (p-c),sq_nonneg (r-s)]
  · rintro ⟨h,k⟩
    rw [h,k]
    ring

-- One collinear control identifies b, using no absolute slope or intercept.
theorem collinear (a d b : ℝ) (h : a*cosh b+d≠a+d) :
    ((a*cosh (2*b)+d)-(a+d))/((a*cosh b+d)-(a+d))=2*(1+cosh b) := by
  apply (div_eq_iff (sub_ne_zero.mpr h)).mpr
  rw [cosh_two_mul]
  linear_combination -a*(cosh_sq_sub_sinh_sq b)

theorem lengthUnique (b c : ℝ) (hb : 0<b) (hc : 0<c)
    (h : 2*(1+cosh b)=2*(1+cosh c)) : b=c := by
  exact Real.cosh_strictMonoOn.injOn (show 0 ≤ b from hb.le)
    (show 0 ≤ c from hc.le) (by linarith)

-- The four commands use angles 0, pi, +pi/2 and -pi/2.
theorem quadrature (a d c s : ℝ) :
    (d+a*c)-(d-a*c)=2*a*c ∧ (d+a*s)-(d-a*s)=2*a*s := by
  constructor <;> ring

theorem samePair (a d u v : ℝ) (pa : 0<a) (pd : 0<d)
    (x : a*cos u=d*cos v) (y : a*sin u=d*sin v) :
    cos u=cos v ∧ sin u=sin v := by
  have h : a^2=d^2 := by
    calc
      a^2=(a*sin u)^2+(a*cos u)^2 := by
        linear_combination -a^2*(Real.sin_sq_add_cos_sq u)
      _=(d*sin v)^2+(d*cos v)^2 := by rw [x,y]
      _=d^2 := by linear_combination d^2*(Real.sin_sq_add_cos_sq v)
  have ha : a=d := by nlinarith
  rw [← ha] at x y
  exact ⟨mul_left_cancel₀ pa.ne' x,mul_left_cancel₀ pa.ne' y⟩

structure Record (X Y U V ratio : ℝ) where
  b : ℝ
  g : ℝ
  offset : ℝ
  k : ℝ
  l : ℝ
  pos : 0<b
  kp : 0<k
  lp : 0<l
  range : 2*b*g ∈ Set.Icc (-(π/2)) (π/2)
  direct : ratio=2*(1+cosh b)
  px : X=k*cos (offset+b*g)
  py : Y=k*sin (offset+b*g)
  mx : U=l*cos (offset-b*g)
  my : V=l*sin (offset-b*g)

theorem identified {X Y U V ratio : ℝ} (p q : Record X Y U V ratio) : p.b=q.b ∧ p.g=q.g := by
  have h := lengthUnique p.b q.b p.pos q.pos (p.direct.symm.trans q.direct)
  obtain ⟨a,b⟩ := samePair _ _ _ _ p.kp q.kp (p.px.symm.trans q.px) (p.py.symm.trans q.py)
  obtain ⟨c,d⟩ := samePair _ _ _ _ p.lp q.lp (p.mx.symm.trans q.mx) (p.my.symm.trans q.my)
  have same : sin (2*p.b*p.g)=sin (2*q.b*q.g) := by
    rw [show 2*p.b*p.g=p.offset+p.b*p.g-(p.offset-p.b*p.g) by ring,
        show 2*q.b*q.g=q.offset+q.b*q.g-(q.offset-q.b*q.g) by ring,
        sin_sub (p.offset+p.b*p.g) (p.offset-p.b*p.g),
        sin_sub (q.offset+q.b*q.g) (q.offset-q.b*q.g),a,b,c,d]
  have eq := Real.strictMonoOn_sin.injOn p.range q.range same
  rw [h] at eq
  exact ⟨h,mul_left_cancel₀ (by have := q.pos; positivity : 2*q.b≠0) eq⟩

theorem driftingReference (b g h o : ℝ) :
    o+b*g-b*h=o+b*(g-h) ∧ o-b*g+b*h=o-b*(g-h) := by
  constructor <;> ring

theorem angleError (g b b' t' e f : ℝ) (hb : 0<b')
    (turn : |t'-2*b*g| ≤ e) (len : |b-b'| ≤ f) :
    |t'/(2*b')-g| ≤ (e+2 * |g| * f)/(2*b') := by
  have id : t'/(2*b')-g=(t'-2*b'*g)/(2*b') := by field_simp
  rw [id, abs_div, abs_of_pos (by positivity : 0<2*b')]
  apply div_le_div_of_nonneg_right _ (by positivity)
  rw [show t'-2*b'*g=(t'-2*b*g)+2*g*(b-b') by ring]
  refine le_trans (abs_add_le _ _) (add_le_add turn ?_)
  rw [abs_mul,abs_mul,abs_of_pos (by norm_num : (0:ℝ)<2)]
  exact mul_le_mul_of_nonneg_left len (by positivity)


-- At a fixed basis direction n, a proper half-turn changes the sign of
-- two basis vectors p,q. Odd reversal accounts for the sign of n.
def flip {ι : Type} [DecidableEq ι] (p q k : ι) : ℝ :=
  if k=p ∨ k=q then -1 else 1

theorem dimension {ι : Type} [Fintype ι] [DecidableEq ι] (n i j : ι)
    (ij : i≠j) (w : ℝ) (nz : w≠0)
    (half : ∀ p q : ι, p≠q → flip p q n*w = flip p q i*flip p q j*w) :
    Fintype.card ι=3 := by
  have ni : n≠i := by
    intro e
    have h := half i j ij
    rw [e] at h
    simp [flip] at h
    exact nz (by linarith)
  have nj : n≠j := by
    intro e
    have h := half i j ij
    rw [e] at h
    simp [flip] at h
    exact nz (by linarith)
  have all : (Finset.univ : Finset ι) = {n,i,j} := by
    ext k
    simp only [Finset.mem_univ, Finset.mem_insert, Finset.mem_singleton, true_iff]
    by_contra bad
    push Not at bad
    obtain ⟨kn,ki,kj⟩ := bad
    have h := half i k ki.symm
    simp [flip,ni,kn.symm,ij.symm,kj.symm] at h
    exact nz (by linarith)
  rw [← Finset.card_univ, all]
  simp [ni,nj,ij]

theorem coneBound (g x u v : ℝ) (one : g^2≤1)
    (cap : u≤x) (other : x+u≤1) (rad : v^2+u^2≤(1-x)^2) :
    x^2+g^2*v^2≤(1-u)^2 := by
  have p : g^2*v^2≤v^2 := by nlinarith [mul_le_mul_of_nonneg_right one (sq_nonneg v)]
  nlinarith [mul_nonneg (sub_nonneg.mpr cap) (sub_nonneg.mpr (show u ≤ 1-x by linarith))]

theorem coneExcess (g e : ℝ) (high : 1<g^2)
    (h : 2*e*(g^2+1)=g^2-1) :
    0<e ∧ e<1/2 ∧ (1-(1/2-e))^2 < (1/2)^2 + g^2*(e*(1-e)) := by
  have pos : 0<e := by
    by_contra! notpos
    nlinarith [mul_nonpos_of_nonpos_of_nonneg notpos (sq_nonneg g)]
  have small : e<1/2 := by
    by_contra! large
    nlinarith [mul_le_mul_of_nonneg_right large (sq_nonneg g)]
  refine ⟨pos,small,?_⟩
  have eq := congrArg (fun a : ℝ => e*a) h
  nlinarith [mul_pos pos (sub_pos.mpr high)]

theorem twoWays (g h : ℝ) (inverse : g*h = -1)
    (f : g^2≤1) (b : h^2≤1) : g^2=1 := by
  have t : g^2*h^2=1 := by rw [← mul_pow,inverse];norm_num
  nlinarith [mul_le_mul_of_nonneg_left b (sq_nonneg g)]

theorem inverseAngular (g h : ℝ) (p : Point) (inverse : g*h= -1) :
    ly h (ly g p)=p := by
  cases p with
  | mk t x y z =>
    simp [ly]
    constructor
    · linear_combination -x*inverse
    · linear_combination -z*inverse


-- In a transverse complement to a,b,a×b, U,V,C denote cross products
-- by those three vectors. D is the infinitesimal rotation after restoring rest.
theorem transverseDefect {R : Type} [Ring R] (U V C D : R)
    (ab : U*V= -C) (ba : V*U=C) (ca : C*U= -V) (ac : U*C=V)
    (comp : D=U*V-V*U-2*C) : D*U-U*D-(-2*V)=10*V := by
  rw [comp,ab,ba]
  calc
    _ = -4*(C*U)+4*(U*C)+2*V := by noncomm_ring
    _ = _ := by rw [ca,ac]; noncomm_ring

theorem impossibleTransport {R : Type} [Ring R] (U V C D : R)
    (ab : U*V= -C) (ba : V*U=C) (ca : C*U= -V) (ac : U*C=V)
    (comp : D=U*V-V*U-2*C) (nz : 10*V ≠ 0) :
    D*U-U*D ≠ -2*V := by
  intro derivation
  have h := transverseDefect U V C D ab ba ca ac comp
  rw [derivation,sub_self] at h
  exact nz h.symm

#print axioms transverseDefect
#print axioms impossibleTransport

#print axioms dimension
#print axioms coneBound
#print axioms coneExcess
#print axioms twoWays
#print axioms inverseAngular
#print axioms bracket
#print axioms restDrift
#print axioms noDrift
#print axioms unitConflict
#print axioms compensated
#print axioms angular
#print axioms isometry
#print axioms inverseStep
#print axioms twoBlind
#print axioms threeLegs
#print axioms returnNorm
#print axioms returnScalar
#print axioms returnSquare
#print axioms exactReturn
#print axioms collinear
#print axioms lengthUnique
#print axioms quadrature
#print axioms samePair
#print axioms identified
#print axioms driftingReference
#print axioms angleError

end
end Frame
