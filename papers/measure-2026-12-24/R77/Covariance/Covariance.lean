import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Covariance

-- A single retained diagonal after one hidden site. C = |z|²,
-- W = 2 Re (conj z * dz). The output derivative agrees iff this test passes.
theorem firstElimination (x y c u v w a : ℝ) (hy : y ≠ 0) :
    u - w/y + c*v/y^2 = a*(x-c/y) ↔ y^2*u+c*v-y*w = a*y*(x*y-c) := by
  field_simp
  constructor <;> intro h <;> linear_combination h

-- d0,...,d15 is the real 4x4 response defect in row-major order.
-- Each line is one of the two numerators after subtracting the classical rule.
theorem eightTests (d0 d1 d2 d3 d4 d5 d6 d7 d8 d9 d10 d11 d12 d13 d14 d15 : ℝ)
    (h0 : 2*d0 + d1 + d3 + 2*d4 + d5 + d7 - 4*d12 - 2*d13 - 2*d15 = 0)
    (h1 : 2*d0 + d1 + d3 + 8*d4 + 4*d5 + 4*d7 - 8*d12 - 4*d13 - 4*d15 = 0)
    (h2 : 2*d0 + d1 - d3 + 2*d4 + d5 - d7 + 4*d12 + 2*d13 - 2*d15 = 0)
    (h3 : 2*d0 + d1 - d3 + 8*d4 + 4*d5 - 4*d7 + 8*d12 + 4*d13 - 4*d15 = 0)
    (h4 : 8*d0 + 8*d1 = 0)
    (h5 : 8*d4 + 8*d5 = 0)
    (h6 : 4*d0 + 8*d1 - 4*d3 + d4 + 2*d5 - d7 + 4*d12 + 8*d13 - 4*d15 = 0)
    (h7 : d0 + 2*d1 - d3 + d4 + 2*d5 - d7 + 2*d12 + 4*d13 - 2*d15 = 0)
    (h8 : 4*d0 + 8*d1 + 4*d2 + d4 + 2*d5 + d6 - 4*d8 - 8*d9 - 4*d10 = 0)
    (h9 : d0 + 2*d1 + d2 + d4 + 2*d5 + d6 - 2*d8 - 4*d9 - 2*d10 = 0)
    (h10 : 2*d0 + d1 + d2 + 2*d4 + d5 + d6 - 4*d8 - 2*d9 - 2*d10 = 0)
    (h11 : 2*d0 + d1 + d2 + 8*d4 + 4*d5 + 4*d6 - 8*d8 - 4*d9 - 4*d10 = 0)
    (h12 : 4*d0 + 8*d1 - 4*d2 + d4 + 2*d5 - d6 + 4*d8 + 8*d9 - 4*d10 = 0)
    (h13 : d0 + 2*d1 - d2 + d4 + 2*d5 - d6 + 2*d8 + 4*d9 - 2*d10 = 0)
    (h14 : 8*d0 + 8*d1 + 4*d2 - 4*d3 + 4*d4 + 4*d5 + 2*d6 - 2*d7 - 8*d8 - 8*d9 - 4*d10 + 4*d11 + 8*d12 + 8*d13 + 4*d14 - 4*d15 = 0) :
    d0=0 ∧ d1=0 ∧ d2=0 ∧ d3=0 ∧ d4=0 ∧ d5=0 ∧ d6=0 ∧ d7=0 ∧ d8=0 ∧ d9=0 ∧ d10=0 ∧ d11+d14=0 ∧ d12=0 ∧ d13=0 ∧ d15=0 := by
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_,?_,?_,?_,?_,?_,?_,?_⟩
  · linear_combination - (1/3)*h0 + (1/6)*h1 - (1/3)*h2 + (1/6)*h3 + (3/8)*h4 - (1/4)*h5 - (1/3)*h8 + (2/3)*h9 - (1/3)*h12 + (2/3)*h13
  · linear_combination (1/3)*h0 - (1/6)*h1 + (1/3)*h2 - (1/6)*h3 - (1/4)*h4 + (1/4)*h5 + (1/3)*h8 - (2/3)*h9 + (1/3)*h12 - (2/3)*h13
  · linear_combination (1/3)*h0 - (1/6)*h1 + (1/3)*h2 - (1/6)*h3 + (1/3)*h8 - (2/3)*h9 - (2/3)*h10 + (1/3)*h11 - (1/3)*h12 + (2/3)*h13
  · linear_combination - (1/3)*h0 + (1/6)*h1 + (1/3)*h2 - (1/6)*h3 - (2/3)*h6 + (4/3)*h7 + (1/3)*h8 - (2/3)*h9 + (1/3)*h12 - (2/3)*h13
  · linear_combination - (2/3)*h0 + (1/3)*h1 - (2/3)*h2 + (1/3)*h3 + (1/4)*h4 - (1/4)*h5 - (1/6)*h8 + (1/3)*h9 - (1/6)*h12 + (1/3)*h13
  · linear_combination (2/3)*h0 - (1/3)*h1 + (2/3)*h2 - (1/3)*h3 - (1/4)*h4 + (3/8)*h5 + (1/6)*h8 - (1/3)*h9 + (1/6)*h12 - (1/3)*h13
  · linear_combination (2/3)*h0 - (1/3)*h1 + (2/3)*h2 - (1/3)*h3 + (1/6)*h8 - (1/3)*h9 - (4/3)*h10 + (2/3)*h11 - (1/6)*h12 + (1/3)*h13
  · linear_combination - (2/3)*h0 + (1/3)*h1 + (2/3)*h2 - (1/3)*h3 - (1/3)*h6 + (2/3)*h7 + (1/6)*h8 - (1/3)*h9 + (1/6)*h12 - (1/3)*h13
  · linear_combination - (1/2)*h0 + (1/4)*h1 - (1/2)*h2 + (1/4)*h3 + (3/8)*h4 - (3/8)*h5 - (1/4)*h8 + (3/4)*h9 - (2/3)*h10 + (1/6)*h11 - (5/12)*h12 + (11/12)*h13
  · linear_combination (1/2)*h0 - (1/4)*h1 + (1/2)*h2 - (1/4)*h3 - (3/16)*h4 + (3/16)*h5 + (1/4)*h8 - (3/4)*h9 - (1/6)*h10 + (1/6)*h11 + (1/12)*h12 - (1/12)*h13
  · linear_combination (1/2)*h0 - (1/4)*h1 + (1/2)*h2 - (1/4)*h3 - (3/16)*h4 + (3/8)*h5 + (1/4)*h8 - (3/4)*h9 + (1/4)*h12 - (3/4)*h13
  · linear_combination (1/12)*h0 - (1/4)*h2 - (1/16)*h4 + (1/16)*h5 - (1/6)*h6 - (1/4)*h9 - (1/3)*h10 + (1/6)*h12 - (1/4)*h13 + (1/4)*h14
  · linear_combination (1/12)*h0 - (1/12)*h1 + (3/4)*h2 - (1/4)*h3 - (3/16)*h4 + (3/16)*h5 - (1/6)*h6 + (1/6)*h7 + (1/4)*h8 - (1/2)*h9 + (1/4)*h12 - (1/2)*h13
  · linear_combination - (11/12)*h0 + (5/12)*h1 - (3/4)*h2 + (1/4)*h3 + (3/8)*h4 - (3/8)*h5 - (1/6)*h6 + (2/3)*h7 - (1/4)*h8 + (1/2)*h9 - (1/4)*h12 + (1/2)*h13
  · linear_combination - (3/4)*h0 + (1/4)*h1 - (3/4)*h2 + (1/4)*h3 + (3/8)*h4 - (3/16)*h5 - (1/4)*h8 + (1/2)*h9 - (1/4)*h12 + (1/2)*h13

-- Complex coefficient forced by the single residual degree of freedom.
noncomputable def multiplier (a b k : ℝ) : ℂ :=
  ((a:ℂ)+b)/2+Complex.I*(k:ℂ)

theorem phaseDefect (a b k u v : ℝ) :
    (multiplier a b k * (↑u + Complex.I*(v:ℂ))).re=(a+b)/2*u-k*v ∧
    (multiplier a b k * (↑u + Complex.I*(v:ℂ))).im=(a+b)/2*v+k*u := by
  simp [multiplier,div_eq_mul_inv]

-- Differentiating the inverse K of H twice recovers the original response.
theorem byInverse {R : Type} [Ring R] (H K A B : R) (left : H*K=1) (right : K*H=1) :
    H * (A*K+K*B) * H = H*A+B*H := by
  calc
    _ = H*A*(K*H)+(H*K)*B*H := by noncomm_ring
    _ = _ := by rw [left,right];noncomm_ring

-- Exterior/hidden block Schur differential for a congruence.
theorem allBlocks {R : Type} [Ring R] (A B C D E L M N P : R)
    (left : D*E=1) (right : E*D=1) :
    L*A+A*M - (L*B+B*N)*E*C - B*E*(P*C+C*M) + B*E*(P*D+D*N)*E*C =
    L*(A-B*E*C)+(A-B*E*C)*M := by
  have h : E*(P*D+D*N)*E = E*P+N*E := by
    calc
      _ = E*P*(D*E)+(E*D)*N*E := by noncomm_ring
      _ = _ := by rw [left,right];noncomm_ring
  calc
    _ = L*A+A*M - (L*B+B*N)*E*C - B*E*(P*C+C*M) + B*(E*(P*D+D*N)*E)*C := by
      noncomm_ring
    _ = _ := by rw [h];noncomm_ring

-- When blocks have different dimensions, take the entries in the ambient
-- endomorphism ring and extend E,D by identity on the exterior coordinates.
noncomputable def through (t w u v : ℝ) :=
  2*t^2*w + t*(-2*t)*u + t*(-2*t)*v

theorem tripleLine (u v w d : ℝ) (zero : d=0)
    (affine : through (1/2) w u v + through (-1/2) w u v=2*d) :
    w=u+v := by
  unfold through at affine
  linear_combination affine + 2*zero

def Consistent {α : Type} (c : α → α → ℝ) :=
  ∀ a h b, c a b = c a h + c h b

theorem primitive {α : Type} (c : α → α → ℝ) (o : α) :
    Consistent c ↔ ∃ p : α → ℝ, ∀ a b, c a b=p b-p a := by
  constructor
  · intro h
    exact ⟨c o, fun a b => by linear_combination -(h o a b)⟩
  · rintro ⟨p,e⟩ a b d
    rw [e,e,e]
    ring

theorem potentialGauge {α : Type} (p q : α → ℝ) (o : α)
    (equal : ∀ a b, p b-p a=q b-q a) :
    ∃ k, ∀ a, p a=q a +k := by
  exact ⟨p o-q o, fun a => by linear_combination equal o a⟩

theorem eliminatedStep (a h b x y : ℝ) :
    multiplier a h x + multiplier h b y - h = multiplier a b (x+y) := by
  unfold multiplier
  rw [Complex.ofReal_add]
  ring

-- Independent positive-price calibration at each end of a centered pair.
-- Squaring 2*F = 1-2e+s, s ≥ 0, s²=1+4*k²*e*(1-e).
theorem upperTest (k e s : ℝ) (he : 0<e) (hs : 0≤s)
    (root : s^2=1+4*k^2*e*(1-e)) :
    (1-2*e+s)/2 ≤ 1 ↔ k^2*(1-e) ≤ 1+e := by
  have h : (1+2*e-s)*(1+2*e+s)=4*e*((1+e)-k^2*(1-e)) := by
    linear_combination -root
  have ha : 0<1+2*e+s := by linarith
  constructor
  · intro g
    by_contra! bad
    have hb := mul_nonneg (by linarith : 0≤1+2*e-s) ha.le
    have hc := mul_neg_of_pos_of_neg (by linarith : 0<4*e)
      (sub_neg.mpr bad)
    linarith
  · intro g
    by_contra! bad
    have hb := mul_neg_of_neg_of_pos (by linarith : 1+2*e-s<0) ha
    have hc := mul_nonneg (by linarith : 0≤4*e) (sub_nonneg.mpr g)
    linarith

def SmallTests (k : ℝ) := ∀ e : ℝ, 0<e → e<1 → k^2*(1-e)≤1+e

theorem contractive (k : ℝ) : SmallTests k ↔ k^2≤1 := by
  constructor
  · intro g
    by_contra! bad
    let e := (k^2-1)/(2*(k^2+1))
    have he : 0<e := div_pos (by linarith) (by positivity)
    have he' : e<1 := by
      apply (div_lt_iff₀ (by positivity : 0<2*(k^2+1))).mpr
      linarith
    have hx : e*(2*(k^2+1))=k^2-1 := div_mul_cancel₀ _ (by positivity)
    have hy := g e he he'
    linarith
  · intro g e he hf
    nlinarith [mul_nonneg (sq_nonneg k) he.le]

theorem reciprocal (k l : ℝ) (h : k*l= -1)
    (g : SmallTests k) (d : SmallTests l) :
    k^2=1 ∧ l= -k := by
  have hue := (contractive k).mp g
  have hve := (contractive l).mp d
  have p : k^2*l^2=1 := by rw [← mul_pow,h];norm_num
  have hk : k^2=1 := by nlinarith [mul_nonneg (sq_nonneg k) (sub_nonneg.mpr hve)]
  have hl : l^2=1 := by rw [hk,one_mul] at p;exact p
  have hx : (k+l)^2=0 := by nlinarith
  exact ⟨hk, by linarith [sq_eq_zero_iff.mp hx]⟩

theorem pairDistance (u v a b k l : ℝ) (gain : 2*(v-u)=k*(b-a))
    (inv : k*l= -1) (g : SmallTests k) (d : SmallTests l) :
    (2*v-2*u)^2=(b-a)^2 := by
  rw [← mul_sub,gain,mul_pow,(reciprocal k l inv g d).1,one_mul]

-- Distances to two points determine a point on a real line, up to common orientation.
theorem locked (F : ℝ → ℝ)
    (h : ∀ a b, (F b-F a)^2=(b-a)^2) :
    ∃ k : ℝ, (k=1 ∨ k= -1) ∧ ∀ a b, F b-F a=k*(b-a) := by
  have unit : (F 1-F 0)^2=1 := by simpa using h 0 1
  have ord : F 1-F 0=1 ∨ F 1-F 0= -1 := by
    have q : (F 1-F 0-1)*(F 1-F 0+1)=0 := by linear_combination unit
    exact (mul_eq_zero.mp q).imp (by intro h1; linarith) (by intro h1;linarith)
  refine ⟨F 1-F 0,ord,?_⟩
  intro a b
  have t : (F b-F a)*(F 1-F 0)=b-a := by
    linear_combination (h 0 b - h 1 b - h 0 a + h 1 a)/2
  linear_combination (F 1-F 0)*t - (F b-F a)*unit

theorem uniformSign (p : ℝ → ℝ)
    (h : ∀ a b : ℝ, a≠b → ∃ k l : ℝ,
      2*(p b-p a)=k*(b-a) ∧ k*l= -1 ∧ SmallTests k ∧ SmallTests l) :
    ∃ k : ℝ, (k=1 ∨ k= -1) ∧ ∀ a b, 2*p b-2*p a=k*(b-a) := by
  apply locked (fun x => 2*p x)
  intro a b
  by_cases hh : a=b
  · simp [hh]
  · obtain ⟨k,l,g,i,r,s⟩ := h a b hh
    exact pairDistance (p a) (p b) a b k l g i r s

theorem finiteBound (k e t s : ℝ) (h : 0≤e) (g : 0≤t)
    (root : s^2=1+4*k^2*e*(1-e)) (hp : 0≤s) (passed : (1-2*e+s)/2 ≤ 1+t) :
    k^2*e*(1-e) ≤ (e+t)*(1+e+t) := by
  have hy : 0 ≤ (1+2*(e+t)-s)*(1+2*(e+t)+s) :=
    mul_nonneg (by linarith) (by linarith)
  linarith

theorem varCriterion (m v u s : ℝ) (variance : 4*u≤v)
    (radius : m^2+v≤1) (root : s^2=m^2+v+4*u)
    (mu : m ≤ 1) :
    (m+s)/2 ≤ 1 := by
  by_contra! h
  have p : 0 < (s-(2-m))*(s+(2-m)) := mul_pos (by linarith) (by linarith)
  nlinarith [sq_nonneg (1-m)]

-- P is the kept projection, E is the generator and F its adjoint.
-- The test direction X leaves the kept inverse fixed.
theorem mixedHidden {R : Type} [Ring R] (P E F X : R)
    (proj : P*P=P) (choice : X=P*E*(1-P)+(1-P)*F*P) :
    P*X*P=0 ∧ P*(E*X+X*F)*P=2*(P*E*(1-P)*F*P) := by
  have h1 : X*P=(1-P)*F*P := by
    rw [choice]
    calc
      _ = P*E*(P-P*P)+(1-P)*F*(P*P) := by noncomm_ring
      _ = _ := by rw [proj];noncomm_ring
  have h2 : P*X=P*E*(1-P) := by
    rw [choice]
    calc
      _ = (P*P)*E*(1-P)+(P-P*P)*F*P := by noncomm_ring
      _ = _ := by rw [proj];noncomm_ring
  constructor
  · rw [h2,mul_assoc (P*E) (1-P) P,sub_mul,one_mul,proj,sub_self,mul_zero]
  · calc
      _ = P*E*(X*P)+(P*X)*F*P := by noncomm_ring
      _ = _ := by rw [h1,h2];noncomm_ring

theorem mixedBlind {R : Type} [Ring R] (P E F X : R)
    (proj : P*P=P) (choice : X=P*E*(1-P)+(1-P)*F*P)
    (nonzero : 2*(P*E*(1-P)*F*P) ≠ 0) :
    P*(1+X)*P=P*1*P ∧ P*(E*(1+X)+(1+X)*F)*P ≠ P*(E*1+1*F)*P := by
  obtain ⟨hz,hw⟩ := mixedHidden P E F X proj choice
  constructor
  · rw [mul_add,add_mul,hz,add_zero]
  · intro h
    apply nonzero
    rw [← hw]
    calc
      _ = P*(E*(1+X)+(1+X)*F)*P - P*(E*1+1*F)*P := by noncomm_ring
      _ = 0 := by rw [h,sub_self]

theorem phaseSlip (a b : ℝ) (hne : a ≠ b) : (a+3*b)/4 ≠ (3*a+b)/4 := by
  intro h
  apply hne
  linarith

#print axioms firstElimination
#print axioms eightTests
#print axioms phaseDefect
#print axioms byInverse
#print axioms allBlocks
#print axioms tripleLine
#print axioms primitive
#print axioms potentialGauge
#print axioms eliminatedStep
#print axioms upperTest
#print axioms contractive
#print axioms reciprocal
#print axioms pairDistance
#print axioms locked
#print axioms uniformSign
#print axioms finiteBound
#print axioms varCriterion
#print axioms mixedHidden
#print axioms mixedBlind
#print axioms phaseSlip
end Covariance
