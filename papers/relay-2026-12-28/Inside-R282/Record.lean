import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Algebra.BigOperators.NatAntidiagonal
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Analysis.Complex.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

open Matrix
open scoped ComplexOrder
namespace Record282
noncomputable section
set_option maxHeartbeats 2000000
set_option maxRecDepth 12000


/- With the eight amplitudes ordered as empty, AA, four AB entries, BB,
   full, any pure Gaussian obeys empty * full = AA * BB - det AB.
   This section assumes that equation, linear columns, the three detected
   AB directions and the absence of AA. -/
theorem pair_support (a b c d e f p q r : ℂ)
    (h : ∀ x y z : ℂ, (a*x+b*y+c*z)*(d*x+e*y+f*z)=q^2*y^2-p*r*x*z) :
    p=0 ∨ q=0 ∨ r=0 := by
  by_cases hb0 : q = 0
  · exact Or.inr (Or.inl hb0)
  have h1 := h 1 0 0
  have h2 := h 0 1 0
  have h3 := h 0 0 1
  have h12 := h 1 1 0
  have h13 := h 1 0 1
  simp at h1 h2 h3 h12 h13
  have be : b*e ≠ 0 := by rw [h2]; exact pow_ne_zero 2 hb0
  have H : a = 0 ∧ d = 0 := by
    rcases h1 with ha | hd
    · refine ⟨ha, ?_⟩
      rw [ha, zero_add] at h12
      have eq : b*d = 0 := by linear_combination h12 - h2
      exact (mul_eq_zero.mp eq).resolve_left (left_ne_zero_of_mul be)
    · refine ⟨?_, hd⟩
      rw [hd, zero_add] at h12
      have eq : a*e = 0 := by linear_combination h12 - h2
      exact (mul_eq_zero.mp eq).resolve_right (right_ne_zero_of_mul be)
  rw [H.1,H.2,zero_add,zero_add,mul_eq_zero.mpr h3] at h13
  by_cases hp : p = 0
  · exact Or.inl hp
  right; right
  by_contra hr
  simp [hp,hr] at h13

theorem edge_xz (p r x z : ℂ) :
    (p*x/2)*(-r*z/2) = -((p*x/2)*(r*z/2)) := by ring

theorem edge_y {p q r : ℂ} (h : p=0 ∨ r=0) (x y z : ℂ) :
    (q*y/2)*(q*y/2) = -((p*x/2)*(r*z/2)-(q*y/2)*(q*y/2)) := by
  rcases h with hp|hr <;> simp [*]

/- a,b are the budgets used at vertices 1,2 by edge 12.
   d is the budget at vertex 3 used by edge 13. -/
def Packed (r s t : ℝ) := ∃ a b d : ℝ,
  0 ≤ a ∧ a ≤ 1 ∧ 0 ≤ b ∧ b ≤ 1 ∧ 0 ≤ d ∧ d ≤ 1 ∧
  r^2 ≤ a*b ∧ s^2 ≤ (1-a)*d ∧ t^2 ≤ (1-b)*(1-d)

def gap (r s t : ℝ) := 1-r^2-s^2-t^2-2*r*s*t

theorem packing_identity (a b d : ℝ) :
    1-a*b-(1-a)*d-(1-b)*(1-d)=a*(1-b)*d+b*(1-a)*(1-d) := by ring

theorem cross_bound {r s t x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h : (r*s*t)^2 ≤ x*y) : 2*r*s*t ≤ x+y := by
  by_contra! h'
  have h'' := mul_self_lt_mul_self (add_nonneg hx hy) h'
  nlinarith [sq_nonneg (x-y)]

theorem packing_necessary {r s t : ℝ} (h : Packed r s t) : 0 ≤ gap r s t := by
  obtain ⟨a,b,d,ha,ha',hb,hb',hd,hd',hr,hs,ht⟩ := h
  have hc := sub_nonneg.mpr ha'
  have he := sub_nonneg.mpr hb'
  have hf := sub_nonneg.mpr hd'
  have m : (r*s*t)^2 ≤ (a*(1-b)*d)*(b*(1-a)*(1-d)) := by
    calc
      _ = r^2*s^2*t^2 := by ring
      _ ≤ a*b*((1-a)*d)*((1-b)*(1-d)) := by
        exact mul_le_mul (mul_le_mul hr hs (sq_nonneg _) (by positivity)) ht
          (sq_nonneg _) (by positivity)
      _ = _ := by ring
  have p := cross_bound (by positivity) (by positivity) m
  unfold gap
  linarith [packing_identity a b d]

theorem packing_sufficient {r s t : ℝ} (hr : 0 ≤ r) (hs : 0 ≤ s) (ht : 0 ≤ t)
    (h : 0 ≤ gap r s t) : Packed r s t := by
  unfold gap at h
  rcases hr.eq_or_lt with hr0|hr'
  · rw [← hr0] at h ⊢
    exact ⟨0,0,s^2,by norm_num,by norm_num,by norm_num,by norm_num,
      by positivity,by nlinarith [sq_nonneg t],by norm_num,by norm_num,by nlinarith⟩
  by_cases hz : s=0 ∧ t=0
  · obtain ⟨rfl,rfl⟩ := hz
    exact ⟨1,1,0,by norm_num,by norm_num,by norm_num,by norm_num,by norm_num,
      by norm_num,by nlinarith,by norm_num,by norm_num⟩
  have pos : 0 < s^2+t^2 := by
    by_contra! n
    exact hz ⟨by nlinarith [sq_nonneg t],by nlinarith [sq_nonneg s]⟩
  have he : 0 < 1-r^2 := by nlinarith [show 0 ≤ 2*r*s*t by positivity]
  have hp : 0 < s+r*t := by
    rcases hs.eq_or_lt with heq|hsg
    · have ht' : 0 < t := lt_of_le_of_ne ht (by intro k; exact hz ⟨heq.symm,k.symm⟩)
      positivity
    · positivity
  have hq : 0 < t+r*s := by
    rcases ht.eq_or_lt with heq|htg
    · have hs' : 0 < s := lt_of_le_of_ne hs (by intro k; exact hz ⟨k.symm,heq.symm⟩)
      positivity
    · positivity
  let a := r*(t+r*s)/(s+r*t)
  let b := r*(s+r*t)/(t+r*s)
  let d := s*(s+r*t)/(1-r^2)
  let f := t*(t+r*s)/(1-r^2)
  have ha : a ≤ 1 := by
    apply (div_le_iff₀ hp).mpr
    nlinarith [mul_nonneg hs he.le]
  have hb : b ≤ 1 := by
    apply (div_le_iff₀ hq).mpr
    nlinarith [mul_nonneg ht he.le]
  have hdf : d+f ≤ 1 := by
    dsimp [d,f]
    rw [← add_div,div_le_iff₀ he]
    linarith
  have hf : 0 ≤ f := by unfold f; positivity
  refine ⟨a,b,d,by unfold a; positivity,ha,by unfold b; positivity,hb,
    by unfold d; positivity,by linarith,?_,?_,?_⟩
  · apply le_of_eq
    dsimp [a,b]
    field_simp
  · apply le_of_eq
    dsimp [a,d]
    field_simp
    ring
  · calc
      t^2 = (1-b)*f := by
        dsimp [b,f]
        field_simp
        ring
      _ ≤ (1-b)*(1-d) := mul_le_mul_of_nonneg_left (by linarith) (sub_nonneg.mpr hb)

theorem packed_iff {r s t : ℝ} (hr : 0 ≤ r) (hs : 0 ≤ s) (ht : 0 ≤ t) :
    Packed r s t ↔ 0 ≤ gap r s t :=
  ⟨packing_necessary,packing_sufficient hr hs ht⟩

theorem uniform (v : ℝ) (hv : 0 ≤ v) : Packed v v v ↔ v ≤ 1/2 := by
  rw [packed_iff hv hv hv,show gap v v v = (1+v)^2*(1-2*v) by unfold gap; ring,
    mul_nonneg_iff_of_pos_left (by positivity)]
  constructor <;> intro h <;> linarith

theorem threshold_ident (r s t : ℝ) :
    (1-r^2)*(1-s^2)-(t+r*s)^2 = gap r s t := by unfold gap; ring

theorem route_charge (v : ℝ) (n : ℕ) :
    gap (v^n) (v^n) (v^n) = (1+v^n)^2*(1-2*v^n) := by unfold gap; ring

theorem pair_sum_bound {a b d : ℝ} (h : a=0 ∨ b=0 ∨ d=0) :
    2*(a*b+a*d+b*d) ≤ a^2+b^2+d^2 := by
  rcases h with rfl|rfl|rfl
  · nlinarith [sq_nonneg (b-d)]
  · nlinarith [sq_nonneg (a-d)]
  · nlinarith [sq_nonneg (a-b)]

theorem one_sided {a b d : ℝ} (h : a=0 ∨ b=0 ∨ d=0) :
    (a+b+d)^2 ≤ 2*(a^2+b^2+d^2) := by nlinarith [pair_sum_bound h]

theorem evolution {C S : ℝ} (u : C^2+S^2=1) :
    (C^2-S^2/2) - 1/2 = (1-3*S^2)/2 := by linarith

theorem readout {C S k : ℝ} (u : C^2+S^2=1) :
    (C+k*S)^2 + (k*C-S)^2 = 1+k^2 := by
  linear_combination (1+k^2)*u

theorem resource {C S k : ℝ} (u : C^2+S^2=1) (hc : 0 ≤ C)
    (hs : 0 ≤ S) (hk : 0 ≤ k) :
    C ≤ k*S ↔ 1 ≤ (1+k^2)*S^2 := by
  constructor
  · intro h
    nlinarith [mul_self_le_mul_self hc h]
  · intro h
    by_contra! n
    nlinarith [mul_self_lt_mul_self (mul_nonneg hk hs) n]

theorem error_budget {k C S a b e : ℝ} (he : 0 ≤ e)
    (h : C ≤ a+b) (ha : a ≤ e) (hb : b ≤ k*S) :
    (max 0 (C-k*S))^2 ≤ e^2 := by
  apply pow_le_pow_left₀ (le_max_left _ _)
  exact max_le he (by linarith)

theorem young_weight (a b x y : ℝ) :
    (a^2+b^2)*(x^2+y^2) - (a*x+b*y)^2 = (a*y-b*x)^2 := by ring

theorem cap_comparison {a b C S l m : ℝ} (hl : m ≤ l)
    (h : a^2+b^2=C^2+S^2) (hb : b^2 ≤ S^2) :
    m*a^2+l*b^2 ≤ m*C^2+l*S^2 := by
  have h' : m*(a^2+b^2)=m*(C^2+S^2) := congrArg (m*·) h
  nlinarith [mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hb)]

theorem dual_budget {k C S l m : ℝ}
    (h : l = C*(C+k*S)) (g : k*m = S*(C+k*S)) :
    m*C^2+l*S^2=l*m ∧ l+k^2*m=(C+k*S)^2 := by
  rw [h]
  constructor
  · linear_combination -C*S*g
  · linear_combination k*g

theorem corner_rate (p : ℝ) : p/4+p/2+p/4=p := by ring

theorem odd_fill {p : ℝ} (hp : 0 ≤ p) (h : p ≤ 1) :
    0 ≤ (1+p)/4 ∧ (1+p)/4 ≤ 1/2 := by constructor <;> linarith

/- Tight hidden tail and the additional one-particle count. -/
theorem first_tail {p q : ℝ} (hp : 0 < p)
    (h : (p/4)^2 ≤ p/4 * q) : p/4 ≤ q := by
  nlinarith

theorem last_tail {p q s : ℝ} (hp : 0 < p)
    (h : (p*s/4)^2 ≤ p/4 * q) : p*s^2/4 ≤ q := by
  by_contra! n
  nlinarith [mul_lt_mul_of_pos_left n hp]

theorem scale_middle {p o : ℝ} (h : o ≥ p/4) (t : p+o ≤ 1) :
    p ≤ 4/5 := by linarith

theorem scale_sufficient {p s : ℝ} (hp : 0 ≤ p) (h : p ≤ 4/5)
    (hs : s^2 ≤ 1) :
    p/2+p/2 ≤ 1 ∧ p+p/4 ≤ 1 ∧ p*(1+s^2)/4+3*p/4 ≤ 1 := by
  have ht : p*s^2 ≤ p*1 := mul_le_mul_of_nonneg_left hs hp
  constructor
  · linarith
  · constructor <;> linarith

theorem bell_amplitude (x y : ℝ) :
    2*(x^2+y^2)-(x+y)^2 = (x-y)^2 := by ring

theorem test_score {r f k a b c d o : ℝ}
    (hk : r - 3*f ≤ 2*k) (hh : k ≤ a*b+c*d)
    (budget : a^2+b^2+c^2+d^2+r+o ≤ 1) :
    2*r - 3*f + o ≤ 1 := by
  nlinarith [sq_nonneg (a-b),sq_nonneg (c-d)]

theorem flagged_score {g f o h : ℝ}
    (hb : 2*(g+f)-3*f+o ≤ 1) (n : g+f+o+h=1) :
    (4/3)*g + (1/3)*f + o + (2/3)*h ≤ 1 := by linarith

theorem corrected_score {g f o h e : ℝ} (he : 0 ≤ e)
    (hb : 2*(g+f)-3*f+o ≤ 1+3*e) (n : g+f+o+h=1) :
    ((4/3)*g+(1/3)*f+o+(2/3)*h)/(1+e) ≤ 1 := by
  rw [div_le_iff₀ (by positivity : 0 < 1+e)]
  linarith

theorem boundary_score (p : ℝ) :
    (4/3)*(p/2)+p/4+(2/3)*(1-3*p/4) ≤ 1 ↔ p ≤ 4/5 := by
  constructor <;> intro h <;> linarith

theorem any_bet {g f o h b : ℝ} (hb : 0 ≤ b)
    (hs : 2*(g+f)-3*f+o ≤ 1) (n : g+f+o+h=1) :
    (1+b)*g+(1-2*b)*f+o+(1-b)*h ≤ 1 := by
  nlinarith [mul_le_mul_of_nonneg_left hs hb]

theorem normalizer (a b c : ℝ) :
    (a-b)+(b-c)+c+(1-a) = 1 := by ring

theorem rail_effect (a b c : ℝ) :
    b+(a-b) = a ∧ b-(b-c) = c := by constructor <;> ring

theorem phase_score (v : ℝ) : (1+2*v)/16 ≤ 1/8 ↔ v ≤ 1/2 := by
  constructor <;> intro h <;> linarith

theorem sharing_bound {x y z : ℝ} :
    x*y+x*z+y*z ≤ x^2+y^2+z^2 := by
  nlinarith [sq_nonneg (x-y),sq_nonneg (x-z),sq_nonneg (y-z)]

theorem guess_cost (p : ℝ) :
    (p-1/2)^2+2*p*(1-p)=1/4+p*(1-p) := by ring

theorem erase_point : (2:ℝ)*(8/9)*(1-8/9)=(4/9)^2 ∧
    (4:ℝ)/9+(1-8/9)/2=1/2 ∧ 3*(1-(8:ℝ)/9)/2=1/6 := by norm_num

/- Dimension bound. u is the common-state measurement amplitude, v the
   square root of the remaining trace and e the actual amplitude. -/
theorem exclusion_dual {C S k u v e : ℝ} (hc : 0 < C) (hs : 0 ≤ S)
    (hk : 0 ≤ k) (h : 0 ≤ C-k*S) (bound : (C*u)^2 ≤ (e+S*v)^2) :
    (C-k*S)*(k*C*u^2-S*v^2) ≤ k*e^2 := by
  apply le_of_mul_le_mul_left _ hc
  have x := mul_le_mul_of_nonneg_left bound (mul_nonneg hk h)
  nlinarith [mul_nonneg hs (sq_nonneg (k*e-(C-k*S)*v))]

theorem cap_error {ι : Type} [Fintype ι] {C S k : ℝ}
    (hc : 0 < C) (hs : 0 ≤ S) (hk : 0 < k) (h : 0 ≤ C-k*S)
    (u v e : ι → ℝ) (hu : ∑ i, (u i)^2 = 1)
    (hv : ∑ i, (v i)^2 ≤ k^2)
    (bound : ∀ i, (C*u i)^2 ≤ (e i+S*v i)^2) :
    (C-k*S)^2 ≤ ∑ i, (e i)^2 := by
  apply le_of_mul_le_mul_left _ hk
  have a := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => exclusion_dual hc hs hk.le h (bound i))
  rw [← Finset.mul_sum, Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum,
    ← Finset.mul_sum,hu] at a
  nlinarith [mul_le_mul_of_nonneg_left hv (mul_nonneg h hs)]

theorem spectral_cost (a b d : ℝ) :
    (a+b*d)^2+(b-a*d)^2=(1+d^2)*(a^2+b^2) := by ring

/- Direct complex-amplitude bound for the single-input test.
The plus Bell projection is |b+c|^2/2 on the two middle amplitudes. -/
def mass (a b c d u v w z : ℂ) : ℝ :=
  ‖a‖^2+‖b‖^2+‖c‖^2+‖d‖^2+‖u‖^2+‖v‖^2+‖w‖^2+‖z‖^2

theorem bell_direct {a b c d u v w z : ℂ}
    (h : w*z=u*v-(a*d-b*c)) :
    ‖b+c‖^2 ≤ mass a b c d u v w z := by
  have H : b*c = a*d + w*z - u*v := by linear_combination -h
  have r : ‖b‖*‖c‖ ≤ ‖a‖*‖d‖+‖w‖*‖z‖+‖u‖*‖v‖ := by
    simp only [← norm_mul,H]
    exact (norm_sub_le _ _).trans (add_le_add (norm_add_le _ _) le_rfl)
  have p := pow_le_pow_left₀ (norm_nonneg _) (norm_add_le b c) 2
  unfold mass
  nlinarith [sq_nonneg (‖a‖-‖d‖), sq_nonneg (‖u‖-‖v‖), sq_nonneg (‖w‖-‖z‖)]

theorem branch_score {ι : Type} [Fintype ι] (a b c d u v w z : ι → ℂ)
    (h : ∀ i, w i*z i=u i*v i-(a i*d i-b i*c i))
    (r f o : ℝ)
    (detector : 2*r-3*f = ∑ i, ‖b i+c i‖^2)
    (budget : (∑ i, mass (a i) (b i) (c i) (d i) (u i) (v i) (w i) (z i))+o ≤ 1) :
    2*r-3*f+o ≤ 1 := by
  rw [detector]
  exact (add_le_add (Finset.sum_le_sum (fun i _ => bell_direct (h i))) le_rfl).trans budget

theorem note_threshold (eta : ℝ) :
    2*(eta/2)-3*0+eta/4 ≤ 1 ↔ eta ≤ 4/5 := by
  constructor <;> intro h <;> linarith

end

#print axioms pair_support
#print axioms edge_xz
#print axioms edge_y
#print axioms packing_identity
#print axioms cross_bound
#print axioms packing_necessary
#print axioms packing_sufficient
#print axioms packed_iff
#print axioms uniform
#print axioms threshold_ident
#print axioms route_charge
#print axioms pair_sum_bound
#print axioms one_sided
#print axioms evolution
#print axioms readout
#print axioms resource
#print axioms error_budget
#print axioms young_weight
#print axioms cap_comparison
#print axioms dual_budget
#print axioms corner_rate
#print axioms odd_fill
#print axioms first_tail
#print axioms last_tail
#print axioms scale_middle
#print axioms scale_sufficient
#print axioms bell_amplitude
#print axioms test_score
#print axioms flagged_score
#print axioms corrected_score
#print axioms boundary_score
#print axioms any_bet
#print axioms normalizer
#print axioms rail_effect
#print axioms phase_score
#print axioms sharing_bound
#print axioms guess_cost
#print axioms erase_point
#print axioms exclusion_dual
#print axioms cap_error
#print axioms spectral_cost
#print axioms bell_direct
#print axioms branch_score
#print axioms note_threshold
end Record282
