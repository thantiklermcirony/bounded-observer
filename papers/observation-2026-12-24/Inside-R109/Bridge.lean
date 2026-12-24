import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring


/- Selected algebra in the Einstein wave-map calculation and inverse question.
The differential equations, convergence and physical hypotheses remain in the text. -/
namespace BO109
noncomputable section

theorem warp (c d : ℝ) (hd : d ≠ 0) (h : c*d=0) : c=0 :=
  (mul_eq_zero.mp h).resolve_right hd

theorem one_side (u v : ℝ) (h : 0 ≤ u+v) : 0 ≤ u ∨ 0 ≤ v := by
  by_cases hu : 0 ≤ u
  · exact Or.inl hu
  · right; linarith

theorem seed (x y : ℝ) (h : x=1 ∨ y=1) : x+y-1=x*y := by
  rcases h with h | h <;> rw [h] <;> ring

theorem null (a b : ℝ) (h : a*b=0) : (a+b)^2-(-a+b)^2 = 0 := by
  linarith

theorem intrinsic (x : ℝ) : -(x+(x^2/2)^2) = -x-x^4/4 := by ring

theorem blanks (t : ℝ) (h : 0 < t) : 2*t*(-1-1/4)<0 ∧ 0<2*t*(1-1/4) := by
  constructor <;> linarith

theorem load_bound (D E d l : ℝ) (h0 : 0 ≤ d) (h1 : d ≤ l) (h2 : l^2 ≤ D*E) :
    d^2 ≤ D*E := (pow_le_pow_left₀ h0 h1 2).trans h2

theorem cost_identity (x : ℝ) : x*(1-x)=1/4-(x-1/2)^2 := by ring

theorem nonunique_energy (x : ℝ) : x*(1-x)=(1-x)*(1-(1-x)) := by ring

theorem recover_load (v x : ℝ) (hv : v ≠ 0) (h : x=v^2) :
    x/v^2=1 := by rw [h,div_self (pow_ne_zero 2 hv)]

theorem compatibility (k t vx sx dotVS : ℝ) (ht : t ≠ 0) :
    k*dotVS + k*t*(sx-dotVS/t+vx) = k*t*(vx+sx) := by field_simp; ring

theorem longitudinal (k t u v : ℝ) (ht : t ≠ 0) :
    k/2*(v-u)+1/(4*t^2)+(k*t/2*(u+v)-1/(4*t))/t = k*v := by
  field_simp
  ring

theorem jet (C g v K : ℝ) (hc : C ≠ 0) :
    (-1/(2*C))^2 + (-g+2/C^2-v*K)/3 =
    11/(12*C^2)-g/3-v*K/3 := by field_simp; ring

def quartic (k A C g v K : ℝ) := k*A*(11/(12*C^2)-g/3-v*K/3)

theorem difference (k A C g v K L : ℝ) :
    quartic k A C g v K - quartic k A C g v L = k*A*v*(L-K)/3 := by
  unfold quartic
  ring

theorem contrast (k V w b r a C : ℝ) :
    quartic k (V^2*w^2*b^2) C (w^2) (V^2) (-a^2/4+b^2*r*(-5/4)) -
    quartic k (V^2*w^2*b^2) C (w^2) (V^2) (-a^2/4+b^2*r*(3/4)) =
    2*k/3*V^4*w^2*r*b^4 := by rw [difference]; ring

theorem visible (k V w b r : ℝ) (hk : 0 < k) (hv : 0 < V) (hw : w ≠ 0)
    (hb : b ≠ 0) (hr : 0 < r) : 0 < 2*k/3*V^4*w^2*r*b^4 := by positivity

theorem reconstruct (k A C g v K : ℝ) (hk : k ≠ 0) (ha : A ≠ 0) (hv : v ≠ 0)
    (hc : C ≠ 0) :
    3/v*(11/(12*C^2)-g/3-quartic k A C g v K/(k*A)) = K := by
  unfold quartic
  field_simp
  ring

theorem polarize (a b c : ℝ) : ((a+2*b+c)-(a-2*b+c))/4=b := by ring

theorem mixed (a b c d : ℝ) : ((a+b+c+d)-(a-b-c+d))/2=b+c := by ring

theorem bianchi (A B C : ℝ) (h : A+B+C=0) :
    ((A-C)-(-A+B))/3=A := by linarith

theorem signed_wall (b x : ℝ) (h : b^2=1) : -x+b*(b*x)=0 := by
  rw [← mul_assoc,← pow_two,h,one_mul,neg_add_cancel]

theorem crossing (d c : ℝ) (h : 0<d-2*c) :
    (d-2*c)*(2/(d-2*c))=2 := by field_simp

end
end BO109

#print axioms BO109.warp
#print axioms BO109.one_side
#print axioms BO109.seed
#print axioms BO109.null
#print axioms BO109.intrinsic
#print axioms BO109.blanks
#print axioms BO109.load_bound
#print axioms BO109.cost_identity
#print axioms BO109.nonunique_energy
#print axioms BO109.recover_load
#print axioms BO109.compatibility
#print axioms BO109.longitudinal
#print axioms BO109.jet
#print axioms BO109.difference
#print axioms BO109.contrast
#print axioms BO109.visible
#print axioms BO109.reconstruct
#print axioms BO109.polarize
#print axioms BO109.mixed
#print axioms BO109.bianchi
#print axioms BO109.signed_wall
#print axioms BO109.crossing
