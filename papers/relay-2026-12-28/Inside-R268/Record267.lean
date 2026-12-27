import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.NoncommRing
import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.LinearAlgebra.Matrix.Rank
import InsideKernel.Law
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.InnerProductSpace.PiL2
open Set
open scoped RealInnerProductSpace
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record267
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000

/- R267. Link weights, two-step readout, relative orientation and rate algebra.
The walk assumptions and asymptotic arguments are stated separately. -/
section Local
universe s v
variable {V : Type s} [Fintype V] {L : Links.{s,v} V}
variable {W : ∀ x, L.Hom x x → ℂ}

theorem local_trace (h : Law (anyStep W)) (two : ∀ x, W x (L.id x)=2) :
    ∃ (n : V → ℕ) (Q : RecordWeb L n),
      (∀ x, n x=2) ∧
      (∀ x g, (Q.act g).trace = W x g) ∧
      (∀ x y (g f : L.Hom x y),
        W x (L.comp (L.echo g) f) = trace ((Q.act g)ᴴ * Q.act f)) := by
  obtain ⟨n,Q,r⟩ := (one_law_for_a_web L W).mp h
  refine ⟨n,Q,?_,r,?_⟩
  · intro x
    have e := r x (L.id x)
    rw [Q.act_id,Matrix.trace_one,Fintype.card_fin,two] at e
    exact_mod_cast e
  · intro x y g f
    rw [← r,Q.act_comp,Q.act_echo]

theorem encounter_columns {ι κ : Type*} [Fintype ι] [Fintype κ]
    (A B : Matrix ι κ ℂ) :
    trace ((A+B)ᴴ * (A+B)) =
      trace (Aᴴ*A)+trace (Aᴴ*B)+trace (Bᴴ*A)+trace (Bᴴ*B) := by
  rw [conjTranspose_add,Matrix.add_mul,Matrix.mul_add,Matrix.mul_add]
  simp only [trace_add]
  ring
end Local

section Blocks
abbrev M := Matrix (Fin 2) (Fin 2) ℂ
def R (c s u : ℂ) : M := !![u*c,u*s;0,0]
def D (c s u : ℂ) : M := !![0,0;u*s,-u*c]
def E (c s t z : ℂ) : M := !![t*s*z,-t*c*z;t*c*(starRingEnd ℂ) z,t*s*(starRingEnd ℂ) z]
variable {c s u t z : ℂ}
theorem inner_R (hc : (starRingEnd ℂ) c=c) (hs : (starRingEnd ℂ) s=s) (hu : (starRingEnd ℂ) u=u) (ht : (starRingEnd ℂ) t=t)
    (h : c^2+s^2=1) :
    trace ((E c s t z * R c s u)ᴴ * (R c s u * E c s t z)) =
      t^2*u^2*s^2*((starRingEnd ℂ) z)^2 := by
  simp [E,R,trace,Matrix.mul_apply,Fin.sum_univ_succ,hc,hs,hu,ht]
  linear_combination t^2*u^2*s^2*((starRingEnd ℂ) z)^2 * h

theorem inner_L (hc : (starRingEnd ℂ) c=c) (hs : (starRingEnd ℂ) s=s) (hu : (starRingEnd ℂ) u=u) (ht : (starRingEnd ℂ) t=t)
    (h : c^2+s^2=1) :
    trace ((E c s t z * D c s u)ᴴ * (D c s u * E c s t z)) =
      t^2*u^2*s^2*z^2 := by
  simp [E,D,trace,Matrix.mul_apply,Fin.sum_univ_succ,hc,hs,hu,ht]
  linear_combination t^2*u^2*s^2*z^2 * h

theorem reach_R (hc : (starRingEnd ℂ) c=c) (hs : (starRingEnd ℂ) s=s) (hu : (starRingEnd ℂ) u=u)
    (h : c^2+s^2=1) :
    trace ((R c s u * R c s u)ᴴ * (R c s u * R c s u)) =
      u^4*c^2 := by
  simp [R,trace,Matrix.mul_apply,Fin.sum_univ_succ,hc,hs,hu]
  linear_combination u^4*c^2 * h

theorem reach_L (hc : (starRingEnd ℂ) c=c) (hs : (starRingEnd ℂ) s=s) (hu : (starRingEnd ℂ) u=u)
    (h : c^2+s^2=1) :
    trace ((D c s u * D c s u)ᴴ * (D c s u * D c s u)) =
      u^4*c^2 := by
  simp [D,trace,Matrix.mul_apply,Fin.sum_univ_succ,hc,hs,hu]
  linear_combination u^4*c^2 * h

theorem short_return (c s t z : ℂ) :
    trace (E c s t z)=t*s*(z+(starRingEnd ℂ) z) := by
  simp [E,trace,Fin.sum_univ_succ]
  ring
end Blocks

section Inference

theorem odd_mass (p q x : ℝ) :
    2*(p*q/2+p*q/2+2*(p*q/2)*x)=2*p*q*(1+x) := by ring

theorem two_endpoints {q c f : ℝ} (hq : q≠0) (hf : f=q^2*c^2) :
    f/q^2=c^2 := by rw [hf]; field_simp

theorem odd_recover {q p x o : ℝ} (hq : q≠0) (hp : p≠0) (ho : o=2*p*q*(1+x)) :
    o/(2*p*q)-1=x := by rw [ho]; field_simp; ring

theorem dial {p q c s z : ℝ} (hq : q≠0) (h : c^2+s^2=1) :
    (2*p*q*(1+s^2*(2*z^2-1)))/(4*q)-p*c^2/2=p*s^2*z^2 := by
  rw [show c^2=1-s^2 by linarith]
  field_simp
  ring

theorem cross_recover {x y a b k m : ℝ} (hk : k≠0)
    (obs : m=k*(3+2*(x+a+x*a-y*b))) :
    (3+2*(x+a+x*a)-m/k)/2=y*b := by
  rw [obs]
  field_simp
  ring

theorem orientation {x y z u s : ℝ} (h : z^2+u^2=1)
    (ex : x=s*(z^2-u^2)) (ey : y=s*(2*z*u)) :
    x^2+y^2=s^2 := by
  rw [ex,ey]
  linear_combination s^2*(z^2+u^2+1)*h

theorem pair_separates {x y b a k : ℝ} (hk : k≠0) (hy : y≠0) (hb : b≠0) :
    k*(3+2*(x+a+x*a-y*b)) ≠ k*(3+2*(x+a+x*a-y*(-b))) := by
  intro e
  have he : k*y*b=0 := by linear_combination -e/4
  exact (mul_ne_zero (mul_ne_zero hk hy) hb) he

theorem through_middle {x x' y y' z z' : ℝ}
    (hy : y≠0) (a : x*y=x'*y') (b : y*z=y'*z') (c : y^2=y'^2) :
    x*z=x'*z' := by
  apply mul_right_cancel₀ (pow_ne_zero 2 hy)
  calc
    _ = (x*y)*(y*z) := by ring
    _ = (x'*y')*(y'*z') := by rw [a,b]
    _ = x'*z'*y^2 := by rw [c]; ring
end Inference

section Graph
def dot (x y : ℂ × ℂ) : ℂ := star x.1*y.1 + star x.2*y.2

theorem capacity_two (x y z : ℂ × ℂ)
    (hx : dot x x ≠ 0) (hy : dot y y ≠ 0) (hz : dot z z ≠ 0)
    (a : dot x y=0) (b : dot x z=0) (c : dot y x=0)
    (d : dot y z=0) (e : dot z x=0) (f : dot z y=0) : False := by
  have m : dot x x * (dot y y * dot z z - dot y z * dot z y) -
      dot x y * (dot y x * dot z z - dot y z * dot z x) +
      dot x z * (dot y x * dot z y - dot y y * dot z x) = 0 := by
    unfold dot
    ring
  rw [a,b,c,d,e,f] at m
  simp only [mul_zero,zero_mul,sub_zero,add_zero] at m
  exact (mul_ne_zero hx (mul_ne_zero hy hz)) m

theorem all_pairs {ι : Type*} {edge : ι → ι → Prop} (x y : ι → ℝ)
    (nz : ∀ j, x j≠0) (self : ∀ j, x j^2=y j^2)
    (test : ∀ i j, edge i j → x i*x j=y i*y j)
    {i k : ι} (path : Relation.ReflTransGen edge i k) :
    x i*x k=y i*y k := by
  induction path with
  | refl => simpa only [sq] using self i
  | @tail j k _ h ih =>
    exact through_middle (nz j) ih (test j k h) (self j)

theorem one_orientation {ι : Type*} {edge : ι → ι → Prop} (x y : ι → ℝ)
    (nz : ∀ j, x j≠0) (self : ∀ j, x j^2=y j^2)
    (test : ∀ i j, edge i j → x i*x j=y i*y j) (i : ι)
    (connected : ∀ j, Relation.ReflTransGen edge i j) :
    y=x ∨ y=fun j => -x j := by
  have h (j) := all_pairs x y nz self test (connected j)
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp (self i) with g|g
  · left
    funext j
    have p := h j
    rw [← g] at p
    exact mul_left_cancel₀ (nz i) p.symm
  · right
    funext j
    have p := h j
    have gg : y i = -x i := by linarith
    rw [gg] at p
    apply mul_left_cancel₀ (nz i)
    linarith
end Graph

section Limit
theorem parity_flip {a b : ℂ} (s : ℂ) (h : s^2=1) :
    (a+s*b)+(a-s*b)=2*a ∧ s*((a+s*b)-(a-s*b))=2*b := by
  constructor
  · ring
  · linear_combination 2*b*h

theorem exposure {L d h s t D r : ℝ} (hs : 2*L*d=h*s) (hr : r*D=s)
    (hd : D≠0) : L*t*d/D=h*t*r/2 := by
  field_simp
  linear_combination t*hs - h*t*hr

theorem phase_from_counts {u k : ℝ} (hu : 0≤u) (hk : k=2*u/(1+u)) :
    (1-u^2)*(2-k)^2=4*(1-k) := by
  rw [hk]
  have n : 1+u≠0 := by linarith
  field_simp
  ring

theorem interval {X T r v : ℝ} (hv : T*v=X) (h : r^2=1-v^2) :
    (T*r)^2=T^2-X^2 := by rw [← hv,mul_pow,h];ring
end Limit

section Twins
open scoped Kronecker
def ab (X Y : M) := trace (Xᴴ*Y)
theorem three_branches (A B C D : M)
    (u v x y z w : ℂ)
    (h1 : ab A A=u) (h2 : ab B B=u) (h3 : ab C C=v) (h4 : ab D D=v)
    (h5 : ab A B=u*(x-Complex.I*y)) (h6 : ab B A=u*(x+Complex.I*y))
    (h7 : ab C D=v*(z+Complex.I*w)) (h8 : ab D C=v*(z-Complex.I*w)) :
    let H := B ⊗ₖ C + A ⊗ₖ D + B ⊗ₖ D
    trace (Hᴴ * H)=u*v*(3+2*(x+z+x*z-y*w)) := by
  simp only [ab] at h1 h2 h3 h4 h5 h6 h7 h8
  dsimp only
  simp only [conjTranspose_add,conjTranspose_kronecker,Matrix.add_mul,
    Matrix.mul_add,trace_add,← Matrix.mul_kronecker_mul,trace_kronecker,
    h1,h2,h3,h4,h5,h6,h7,h8]
  linear_combination 2*u*v*y*w*Complex.I_sq

theorem calibrated_sign {x y z s t : ℝ} (hx : x=s^2*(z^2-t^2))
    (hy : y=2*s^2*z*t) (hz : z^2+t^2=1) : x^2+y^2=s^4 := by
  rw [hx,hy]
  linear_combination s^4*(z^2+t^2+1)*hz

theorem tree_signs {ι : Type*} {edge : ι → ι → Prop} (x y a k : ι → ℝ)
    (nz : ∀ j, x j≠0) (self : ∀ j, x j^2=y j^2)
    (hk : ∀ j, k j≠0)
    (read : ∀ i j, edge i j →
      k i*k j*(3+2*(a i+a j+a i*a j-x i*x j))=
      k i*k j*(3+2*(a i+a j+a i*a j-y i*y j))) (i : ι)
    (connected : ∀ j, Relation.ReflTransGen edge i j) :
    y=x ∨ y=fun j => -x j := by
  apply one_orientation x y nz self _ i connected
  intro j m e
  have p := mul_left_cancel₀ (mul_ne_zero (hk j) (hk m)) (read j m e)
  linarith

theorem two_controls (x y : ℝ) :
    (1+x)*(1+y)/4+(1-x)*(1-y)/4=(1+x*y)/2 := by ring

theorem observed_rate {u k : ℝ} (hu : 0≤u) (hk : k=2*u/(1+u)) :
    (1-u^2)=4*(1-k)/(2-k)^2 := by
  have w : 2-k≠0 := by
    rw [hk]
    intro h
    have : 1+u≠0 := by linarith
    field_simp at h
    linarith
  exact (eq_div_iff (pow_ne_zero 2 w)).mpr (phase_from_counts hu hk)

theorem reference_bound {D F b x : ℝ} (h : D^2-F^2=b^2)
    (a : 0 < D+F*x) (p : 0 < D+b) :
    (1-x^2)/(D+F*x) ≤ 2/(D+b) := by
  rw [div_le_div_iff₀ a p]
  apply le_of_mul_le_mul_left _ p
  nlinarith [sq_nonneg ((D+b)*x+F)]
end Twins

end

#print axioms local_trace
#print axioms encounter_columns
#print axioms inner_R
#print axioms inner_L
#print axioms reach_R
#print axioms reach_L
#print axioms short_return
#print axioms odd_mass
#print axioms two_endpoints
#print axioms odd_recover
#print axioms dial
#print axioms cross_recover
#print axioms orientation
#print axioms pair_separates
#print axioms through_middle
#print axioms capacity_two
#print axioms all_pairs
#print axioms one_orientation
#print axioms parity_flip
#print axioms exposure
#print axioms phase_from_counts
#print axioms interval
#print axioms three_branches
#print axioms calibrated_sign
#print axioms tree_signs
#print axioms two_controls
#print axioms observed_rate
#print axioms reference_bound
end Record267
