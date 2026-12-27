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
namespace Record266
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000

/- R266. Algebra of the absolute rate tests and first-contact selection.
The Laurent classification, spectral limit and physics live in the papers. -/
section Rate
def Rest (t a b : ℝ) : Prop :=
  (t+a+b)^2=1 ∧ (t+a-b)^2=1 ∧ (t-a+b)^2=1 ∧ (t-a-b)^2=1

theorem rest_products {t a b : ℝ} (h : Rest t a b) :
    t*a=0 ∧ t*b=0 ∧ a*b=0 ∧ t^2+a^2+b^2=1 := by
  rcases h with ⟨p,q,r,s⟩
  refine ⟨?_,?_,?_,?_⟩
  · linear_combination (p+q-r-s)/8
  · linear_combination (p-q+r-s)/8
  · linear_combination (p-q-r+s)/8
  · linear_combination (p+q+r+s)/4

inductive Law
| fixed | stay | angle
deriving DecidableEq

def Only (t a b : ℝ) : Law → Prop
  | .fixed => t^2=1 ∧ a=0 ∧ b=0
  | .stay => t=0 ∧ a^2=1 ∧ b=0
  | .angle => t=0 ∧ a=0 ∧ b^2=1

theorem three_laws {t a b : ℝ} (h : Rest t a b) : ∃ l, Only t a b l := by
  obtain ⟨e,f,g,n⟩ := rest_products h
  by_cases ht : t=0
  · by_cases ha : a=0
    · exact ⟨.angle, ht,ha,by simpa [ht,ha] using n⟩
    · have hb := (mul_eq_zero.mp g).resolve_left ha
      exact ⟨.stay, ht,by simpa [ht,hb] using n,hb⟩
  · have ha := (mul_eq_zero.mp e).resolve_left ht
    have hb := (mul_eq_zero.mp f).resolve_left ht
    exact ⟨.fixed,by simpa [ha,hb] using n,ha,hb⟩

theorem mirror_kills_drift {r w v : ℝ} (hr : r ≠ 0) (hv : v ≠ 0)
    (h : (r+w*v)^2=(r-w*v)^2) : w=0 := by
  have h0 : r*(w*v)=0 := by linear_combination h/4
  exact (mul_eq_zero.mp ((mul_eq_zero.mp h0).resolve_left hr)).resolve_right hv

def lawSq (a v : ℝ) : Law → ℝ
  | .fixed => 1
  | .stay => 1-v^2
  | .angle => 1-v^2/a^2

theorem model_sq {t a b d r c v : ℝ} {l : Law}
    (h : Only t a b l) (hd : d^2=1-v^2) (hr : r^2=1-v^2/c^2) :
    (t+a*d+b*r)^2=lawSq c v l := by
  cases l with
  | fixed =>
    obtain ⟨ht,ha,hb⟩ := h
    simpa [ha,hb,lawSq] using ht
  | stay =>
    obtain ⟨ht,ha,hb⟩ := h
    simp [ht,hb,mul_pow,ha,hd,lawSq]
  | angle =>
    obtain ⟨ht,ha,hb⟩ := h
    simp [ht,ha,mul_pow,hb,hr,lawSq]

theorem separated {a v : ℝ} (ha : 0 < a) (ha' : a < 1) (hv : 0 < v) :
    lawSq a v .angle < lawSq a v .stay ∧ lawSq a v .stay < lawSq a v .fixed := by
  simp only [lawSq]
  have H : a^2 < 1 := by nlinarith
  have P : v^2 < v^2/a^2 := by
    rw [lt_div_iff₀ (by positivity : 0 < a^2)]
    nlinarith [mul_lt_mul_of_pos_left H (by positivity : 0 < v^2)]
  constructor <;> nlinarith

theorem distinct_angles {a b v : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hab : a ≠ b) (hv : 0 < v) :
    lawSq a v .angle ≠ lawSq b v .angle := by
  intro h
  simp only [lawSq] at h
  have h1 : v^2/a^2=v^2/b^2 := by linarith
  field_simp at h1
  exact hab (by nlinarith)

theorem common_scale {a b v : ℝ} (ha : 0 < a) (ha' : a < 1)
    (hb : 0 < b) (hb' : b < 1) (hab : a ≠ b) (hv : 0 < v)
    {i j : Law} (eq : lawSq a v i = lawSq b v j) (changes : lawSq a v i ≠ 1) :
    i = .stay ∧ j = .stay := by
  obtain ⟨a1,a2⟩ := separated ha ha' hv
  obtain ⟨b1,b2⟩ := separated hb hb' hv
  have z := distinct_angles ha hb hab hv
  cases i <;> cases j <;> simp only [lawSq] at *
  all_goals first | exact ⟨True.intro,True.intro⟩ | exact False.elim (changes rfl) | exact False.elim (z eq) | exfalso; linarith

theorem two_carrier_classification {a b v : ℝ} (ha : 0 < a) (ha' : a < 1)
    (hb : 0 < b) (hb' : b < 1) (hab : a ≠ b) (hv : 0 < v)
    {t A B s C D x y z : ℝ} (p : Rest t A B) (q : Rest s C D)
    (hx : x^2=1-v^2) (hy : y^2=1-v^2/a^2) (hz : z^2=1-v^2/b^2)
    (agree : (t+A*x+B*y)^2=(s+C*x+D*z)^2) (different : (t+A*x+B*y)^2≠1) :
    Only t A B .stay ∧ Only s C D .stay := by
  obtain ⟨i,hi⟩ := three_laws p
  obtain ⟨j,hj⟩ := three_laws q
  rw [model_sq hi hx hy,model_sq hj hx hz] at agree
  rw [model_sq hi hx hy] at different
  obtain ⟨rfl,rfl⟩ := common_scale ha ha' hb hb' hab hv agree different
  exact ⟨hi,hj⟩

theorem no_strict_shift {t a b : ℝ} (h : Only t a b .stay) : a ≠ 0 := by
  obtain ⟨_,h1,_⟩ := h
  intro z
  simp [z] at h1
end Rate

section Outcomes
theorem calibrated_derivative {a s k m D v r : ℝ} (h : a^2+s^2=1)
    (u : k^2+m^2=1) (g : D^2=1-a^2*m^2) (hg : 0<D)
    (hv : v*D=a*k) (hr : r*D=s) : r^2+v^2=1 := by
  have z : (r^2+v^2)*D^2=1*D^2 := by
    rw [add_mul, ← mul_pow, ← mul_pow,hr,hv]
    linear_combination h + a^2*u - g
  exact mul_right_cancel₀ (by positivity : D^2 ≠ 0) z

theorem angle_derivative {a s k m D v r : ℝ} (h : a^2+s^2=1)
    (u : k^2+m^2=1) (g : D^2=1-a^2*m^2) (hg : 0<D)
    (hv : v*D=k) (hr : r*D=s*m) : r^2+v^2=1 := by
  have z : (r^2+v^2)*D^2=1*D^2 := by
    rw [add_mul, ← mul_pow, ← mul_pow,hr,hv]
    linear_combination m^2*h + u - g
  exact mul_right_cancel₀ (by positivity : D^2 ≠ 0) z

theorem both_lifts (x y : ℝ) : Real.cos (x+y) + Real.cos (x-y) =
    2*Real.cos x*Real.cos y := by rw [Real.cos_add,Real.cos_sub]; ring
theorem both_negative (x y : ℝ) : Real.cos (x+y) - Real.cos (x-y) =
    -2*Real.sin x*Real.sin y := by rw [Real.cos_add,Real.cos_sub]; ring
theorem first_negative (x y : ℝ) : Real.sin (x+y) + Real.sin (x-y) =
    2*Real.sin x*Real.cos y := by rw [Real.sin_add,Real.sin_sub]; ring
theorem second_negative (x y : ℝ) : Real.sin (x+y) - Real.sin (x-y) =
    2*Real.cos x*Real.sin y := by rw [Real.sin_add,Real.sin_sub]; ring

theorem vertex_fraction (p q : ℝ) :
    p*q+(1-p)*(1-q)=(1+(2*p-1)*(2*q-1))/2 := by ring
theorem all_fractions (p q : ℝ) :
    p*q+(1-p)*(1-q)+(p*(1-q)+(1-p)*q)=1 := by ring
theorem all_agree {p q : ℝ} (hp : p=1/2) (hq : q=1/2) :
    p*q+(1-p)*(1-q)=1/2 ∧ p*q=1/4 ∧ (1-p)*(1-q)=1/4 := by
  norm_num [hp,hq]
theorem one_clock (p : ℝ) : p*1+(1-p)*(1-1)=p := by ring

theorem rest_kernel {u : ℝ} (h : 0 < u) :
    4*(1-2*u/(1+u))/(2-2*u/(1+u))^2=1-u^2 := by
  have h1 : 1+u≠0 := by linarith
  have h2 : 2-2*u/(1+u)≠0 := by
    intro he
    field_simp at he
    linarith
  field_simp
  ring

theorem phase_count {T m L u r : ℝ} (h : T*u=m+L) (g : r^2+u^2=1) :
    (T*r)^2=T^2-(m+L)^2 := by
  rw [← h]
  linear_combination T^2*g
end Outcomes

section Transfer
def gap (a b c : ℝ) (n : ℕ) :=
  (b-a)*(c^n-a^n)-(c-a)*(b^n-a^n)

theorem gap_step (a b c : ℝ) (n : ℕ) :
    gap a b c (n+1)=a*gap a b c n+(b-a)*(c-a)*(c^n-b^n) := by
  simp only [gap,pow_succ]
  ring

theorem gap_positive {a b c : ℝ} (p : 0<a) (q : a<b) (r : b<c) (n : ℕ) :
    0 < gap a b c (n+2) := by
  have h : a<c := q.trans r
  induction n with
  | zero =>
    rw [show 0+2=1+1 by rfl, gap_step]
    have h1 : gap a b c 1 = 0 := by simp [gap]; ring
    rw [h1,mul_zero,zero_add,pow_one,pow_one]
    exact mul_pos (mul_pos (sub_pos.mpr q) (sub_pos.mpr h)) (sub_pos.mpr r)
  | succ n ih =>
    rw [show n.succ+2=n+2+1 by omega, gap_step]
    have w : b^(n+2)<c^(n+2) :=
      pow_lt_pow_left₀ r (p.trans q).le (by omega)
    exact add_pos (mul_pos p ih)
      (mul_pos (mul_pos (sub_pos.mpr q) (sub_pos.mpr h)) (sub_pos.mpr w))

theorem three_cancel {a b c T A B : ℝ} (p : 0<a) (q : a<b) (r : b<c) (n : ℕ)
    (e1 : T*a^(n+2)=A+a*B) (e2 : T*b^(n+2)=A+b*B)
    (e3 : T*c^(n+2)=A+c*B) : T=0 := by
  have h : T*gap a b c (n+2) = 0 := by
    unfold gap
    linear_combination (b-a)*(e3-e1) - (c-a)*(e2-e1)
  exact (mul_eq_zero.mp h).resolve_right (ne_of_gt (gap_positive p q r n))

theorem two_pass (a b x η : ℝ) :
    1-η*a*b*x^2+(a*x)*(η*(a+b)*x)=1+η*(a*x)^2 ∧
    1-η*a*b*x^2+(b*x)*(η*(a+b)*x)=1+η*(b*x)^2 := by
  constructor <;> ring

theorem third_breaks {a b c x η : ℝ} (ca : c ≠ a) (cb : c ≠ b)
    (he : η ≠ 0) (hx : x ≠ 0) :
    1-η*a*b*x^2+(c*x)*(η*(a+b)*x) ≠ 1+η*(c*x)^2 := by
  intro eq
  have h : η*(c-a)*(c-b)*x^2=0 := by linear_combination -eq
  exact (mul_ne_zero (mul_ne_zero (mul_ne_zero he (sub_ne_zero.mpr ca))
    (sub_ne_zero.mpr cb)) (pow_ne_zero 2 hx)) h

theorem finite_sample_count (m : ℕ) :
    2*(2*m+2) < 4*(m+2) ∧ m+1 < m+2 := by omega

theorem scalar_or_split {t r : ℝ} (h : (t+r)^2=(t-r)^2) :
    t=0 ∨ r=0 := by
  apply mul_eq_zero.mp
  linear_combination h/4

theorem weak_gap {x y x' y' E z g : ℝ}
    (hx : |x-x'| ≤ E) (hy : |y-y'| ≤ E)
    (hz : |x'-y'| ≤ z) (ht : 2*E+z<g) : |x-y|<g := by
  rw [abs_le] at hx hy hz
  rw [abs_lt]
  constructor <;> linarith
end Transfer

end

#print axioms rest_products
#print axioms three_laws
#print axioms mirror_kills_drift
#print axioms model_sq
#print axioms separated
#print axioms distinct_angles
#print axioms common_scale
#print axioms two_carrier_classification
#print axioms no_strict_shift
#print axioms calibrated_derivative
#print axioms angle_derivative
#print axioms both_lifts
#print axioms both_negative
#print axioms first_negative
#print axioms second_negative
#print axioms vertex_fraction
#print axioms all_fractions
#print axioms all_agree
#print axioms one_clock
#print axioms rest_kernel
#print axioms phase_count
#print axioms gap_step
#print axioms gap_positive
#print axioms three_cancel
#print axioms two_pass
#print axioms third_breaks
#print axioms finite_sample_count
#print axioms scalar_or_split
#print axioms weak_gap
end Record266
