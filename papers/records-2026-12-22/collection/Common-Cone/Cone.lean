import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Topology.Connected.LocallyConnected
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Cone
open Set

/-- The same tensor symmetry excludes a scalar Hessian coupling and a variable kinetic metric. -/
theorem noTensor {ι : Type*} (T : ι → ι → ι → ℝ)
    (s : ∀ i j k, T i j k = T j i k)
    (a : ∀ i j k, T i j k = -T k j i) (i j k : ι) :
    T i j k = 0 := by
  linarith [s i j k, a j i k, s k i j, a i k j, s j k i, a k j i]

theorem traceFreeProbe (T : Fin 3 → Fin 3 → Fin 3 → ℝ) (c : Fin 3 → ℝ)
    (s : ∀ i j k, T i j k = T j i k)
    (form : ∀ i j k, T i j k = if i = k then c j else 0) (i j k : Fin 3) :
    T i j k = 0 := by
  obtain ⟨l, hl⟩ := exists_ne j
  have hj := s l j l
  rw [form, form, ite_eq_left rfl, ite_eq_right (Ne.symm hl)] at hj
  simp [form, hj]

/-- Cancellation of the derivative of a common factor, for a symmetric bilinear product. -/
theorem normalization {E : Type*} [AddCommGroup E] [Module ℝ E]
    (C : E →ₗ[ℝ] E →ₗ[ℝ] E) (comm : ∀ a b, C a b = C b a)
    (a b da db : E) (r dr : ℝ) :
    C (r • b) (dr • a + r • da) - C (r • a) (dr • b + r • db) =
      r^2 • (C b da - C a db) := by
  simp only [map_smul, LinearMap.smul_apply, map_add, smul_sub, comm b a]
  module

theorem charge_clock (j v u divJ : ℝ) :
    -(2*j*v+u*divJ) + 2*(j*v+u*divJ) = u*divJ := by ring

theorem charge_rod (h t d : ℝ) (clock : d=0) (rod : 2*h+t*d=0) :
    h=0 := by rw [clock] at rod; linarith

/-- A two-by-two minor of the remainder vanishes without bounds on its factors. -/
theorem rankOneMinor (x y v w : ℝ) : x*v*(y*w)=x*w*(y*v) := by ring

/-- A component of nonzero response cannot end while a two-by-two minor survives.
The open component s is assumed to contain all nonzero points of its closure.
H is the momentum Hessian. The factors a,b need not have continuous extensions. -/
theorem noExit {X ι : Type*} [TopologicalSpace X] [PreconnectedSpace X]
    (s : Set X) (op : IsOpen s) (seed : s.Nonempty)
    (r : X → ℝ) (hr : Continuous r)
    (edge : ∀ x ∈ closure s, r x ≠ 0 → x ∈ s)
    (H : ι → ι → X → ℝ) (hH : ∀ i j, Continuous (H i j))
    (U : ι → ι → ℝ)
    (shape : ∀ x ∈ s, ∃ a b : ι → ℝ, ∀ i j, H i j x = r x * U i j + a i*b j)
    (two : ∀ x, ∃ i j k l, H i k x * H j l x ≠ H i l x * H j k x) :
    s = univ := by
  have cl : IsClosed s := by
    apply isClosed_of_closure_subset
    intro x hx
    apply edge x hx
    intro z
    obtain ⟨i,j,k,l,h⟩ := two x
    let R := fun i j y => H i j y - r y * U i j
    have cont : ∀ i j, Continuous (R i j) :=
      fun i j => (hH i j).sub (hr.mul continuous_const)
    have eq : EqOn (fun y => R i k y * R j l y) (fun y => R i l y * R j k y) s := by
      intro y hy
      obtain ⟨a,b,rep⟩ := shape y hy
      simp only [R, rep, add_sub_cancel_left]
      exact rankOneMinor _ _ _ _
    have e := eq.closure ((cont i k).mul (cont j l)) ((cont i l).mul (cont j k)) hx
    apply h
    simpa only [R, z, zero_mul, sub_zero] using e
  exact (show IsClopen s from ⟨cl,op⟩).eq_univ seed

theorem projection (t j H : ℝ) (hj : j ≠ 0) (bal : t/2*j+H=0) :
    -t/2 = (j*H)/j^2 := by
  apply (eq_div_iff (pow_ne_zero 2 hj)).mpr
  linear_combination -j * bal

theorem waveInstead (r k u : ℝ) :
    -(r*k)+r^2*u+r*(k-r*u)=0 := by ring

theorem mixedShift (e d q k v : ℝ) (bal : e/2*(q*k)+e*d*k+v=0) :
    2*v = -e*((q+2*d)*k) := by linarith

theorem completeSquare (n tr z e c d : ℝ) (hc : c ≠ 0) :
    -(e/c)*(n-tr^2/2)+(e*d/c)*tr+c*z =
    -(e/c)*((n+2*d*tr+3*d^2)-(tr+3*d)^2/2)+c*z-3*e*d^2/(2*c) := by
  field_simp
  ring

theorem preservedD (x q k d : ℝ) :
    -2*(x+d*k)+(q+2*d)*k = -2*x+q*k := by ring

theorem slopeImplicit (x r w s : ℝ) (hs : s ≠ 0) (h : s^2=1+r^2*w) :
    r*s+(1+x^2)*(2*r*w)/s =
      (r/s)*(1+(r^2+2*(1+x^2))*w) := by
  field_simp
  nlinarith only [congrArg (fun z => r*z) h]

theorem foldResidual (p r s : ℝ) (hs : s ≠ 0) :
    2*(p*r^2/(2*s)-(r/s)*p*r)+p*s*(r/s)^2=0 := by
  field_simp
  ring

theorem signExample (x : ℝ) (hx : x ≠ 0) : -2*(2*x)^2 < 0 := by
  have p := sq_pos_of_ne_zero hx
  linarith

theorem unequalSpeed (a v : ℝ) (ha : 0 < a) (hv : v ≠ 0) :
    0 < (1+a*v^2)/(1+3*a*v^2) ∧ (1+a*v^2)/(1+3*a*v^2)<1 := by
  have p : 0 < a*v^2 := mul_pos ha (sq_pos_of_ne_zero hv)
  constructor
  · positivity
  · apply (div_lt_one (by positivity : 0 < 1+3*a*v^2)).mpr
    linarith

/-- One nonzero seed and the separated Hessian on just that component suffice. -/
theorem twoDirections {X ι : Type*} [TopologicalSpace X] [PreconnectedSpace X]
    [LocallyConnectedSpace X] (r : X → ℝ) (hr : Continuous r)
    (p : X) (hp : r p ≠ 0)
    (H : ι → ι → X → ℝ) (hH : ∀ i j, Continuous (H i j))
    (U : ι → ι → ℝ)
    (shape : ∀ x ∈ connectedComponentIn {y | r y ≠ 0} p,
      ∃ a b : ι → ℝ, ∀ i j, H i j x = r x * U i j + a i*b j)
    (two : ∀ x, ∃ i j k l, H i k x * H j l x ≠ H i l x * H j k x) :
    ∀ x, r x ≠ 0 := by
  let g := {y | r y ≠ 0}
  have og : IsOpen g := isOpen_ne_fun hr continuous_const
  have p0 : p ∈ g := hp
  have edge : ∀ x ∈ closure (connectedComponentIn g p), r x ≠ 0 →
      x ∈ connectedComponentIn g p := by
    intro x hx h
    have x0 : x ∈ g := h
    obtain ⟨y,hy,hy'⟩ := mem_closure_iff.mp hx (connectedComponentIn g x)
      og.connectedComponentIn (mem_connectedComponentIn x0)
    rw [connectedComponentIn_eq hy', ← connectedComponentIn_eq hy]
    exact mem_connectedComponentIn x0
  have entire := noExit (connectedComponentIn g p) og.connectedComponentIn
    ⟨p,mem_connectedComponentIn p0⟩ r hr edge H hH U shape two
  intro x
  exact connectedComponentIn_subset g p (show x ∈ connectedComponentIn g p by
    rw [entire]; exact mem_univ x)

/-- A change of two-form changes the mid-point scalar term by exactly half its contraction. -/
theorem reverseShift (q r v omega : ℝ) :
    (q+r*(v+omega/2))-r*((v+omega)-omega/2)=q := by ring

theorem gaugeCross (a b c d e f : ℝ) :
    a*(b*f-c*e) + b*(c*d-a*f) + c*(a*e-b*d) = 0 := by ring

theorem areaSquared (a b c d e f : ℝ) :
    (b*f-c*e)^2+(c*d-a*f)^2+(a*e-b*d)^2 =
    (a^2+b^2+c^2)*(d^2+e^2+f^2) - (a*d+b*e+c*f)^2 := by ring

theorem angularCurve (l r a b c s : ℝ) (angle : c^2+s^2=1) :
    ((l*a*b*s)^2+(r*a*b*s)^2)/2 =
      (l^2+r^2)*a^2*b^2*(1-c^2)/2 := by
  linear_combination (l^2+r^2)*a^2*b^2/2 * angle

theorem quarter (r a b : ℝ) (hr : 0 < r) (ha : a ≠ 0) (hb : b ≠ 0) :
    0 < r/2*a^2*b^2 := by positivity

theorem opposingLoads (s t r : ℝ) :
    ((s+t)^2+(s-t)^2+r*(s+t)^2*(s-t)^2)/2 - (2*s^2+r*s^4)/2 =
       (1-r*s^2)*t^2 + r*t^4/2 := by ring

theorem convexityFailure (s t r : ℝ) (ht : t ≠ 0)
    (beyond : 1+r*t^2/2 < r*s^2) :
    ((s+t)^2+(s-t)^2+r*(s+t)^2*(s-t)^2)/2 < (2*s^2+r*s^4)/2 := by
  rw [← sub_neg, opposingLoads]
  have h := mul_lt_mul_of_pos_right beyond (sq_pos_of_ne_zero ht)
  linarith

theorem preserveCone {X : Type*} [Monoid X] (K P T S : X)
    (f : T*K*S=K) (g : S*K*T=K) (p : P*K*P=K) :
    (S*P*T)*K*(S*P*T)=K := by
  calc
    _ = S*P*(T*K*S)*P*T := by simp only [mul_assoc]
    _ = S*(P*K*P)*T := by rw [f]; simp only [mul_assoc]
    _ = K := by rw [p,g]

theorem relaxedMinimum (a b c : ℝ) :
    (a+b+c)^2/30 + ((a-b)^2+(a-c)^2+(b-c)^2)/30 =
       (a^2+b^2+c^2)/10 := by ring

theorem meanBound (a b c shear : ℝ) (h : 0 ≤ shear) :
    (a+b+c)^2/30 ≤ (a^2+b^2+c^2+shear)/10 := by
  linarith [relaxedMinimum a b c, sq_nonneg (a-b), sq_nonneg (a-c), sq_nonneg (b-c)]

theorem radialSplit (x y z v w u : ℝ) (h : x*v+y*w+z*u=0) :
    ((x+v)^2+(y+w)^2+(z+u)^2)/2 =
      (x^2+y^2+z^2)/2+(v^2+w^2+u^2)/2 := by
  linear_combination h

theorem radiusLaw (s R p : ℝ) :
    2*p*s^2*(2*R)^5/45 = 32*(2*p*s^2*R^5/45) ∧
    s^2*(2*R)^2/30 = 4*(s^2*R^2/30) := by constructor <;> ring

theorem curvatureTerms (k : ℝ) :
    (2*(-k/5)+k/3)*5/7 = -k/21 ∧ -k/21+k/5 = 16*k/105 := by
  constructor <;> ring

theorem hyperbolicFactor (k s : ℝ) (hk : k ≠ 0) :
    s^2/2*(1/(2*k))^2 = s^2/(8*k^2) := by
  field_simp
  ring

end Cone

#print axioms Cone.noTensor
#print axioms Cone.traceFreeProbe
#print axioms Cone.normalization
#print axioms Cone.charge_clock
#print axioms Cone.charge_rod
#print axioms Cone.rankOneMinor
#print axioms Cone.noExit
#print axioms Cone.projection
#print axioms Cone.waveInstead
#print axioms Cone.mixedShift
#print axioms Cone.completeSquare
#print axioms Cone.preservedD
#print axioms Cone.slopeImplicit
#print axioms Cone.foldResidual
#print axioms Cone.signExample
#print axioms Cone.unequalSpeed
#print axioms Cone.twoDirections
#print axioms Cone.reverseShift
#print axioms Cone.gaugeCross
#print axioms Cone.areaSquared
#print axioms Cone.angularCurve
#print axioms Cone.quarter
#print axioms Cone.opposingLoads
#print axioms Cone.convexityFailure
#print axioms Cone.preserveCone
#print axioms Cone.relaxedMinimum
#print axioms Cone.meanBound
#print axioms Cone.radialSplit
#print axioms Cone.radiusLaw
#print axioms Cone.curvatureTerms
#print axioms Cone.hyperbolicFactor
