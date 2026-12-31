import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Branch labels, common changes of basis, restricted decisions
and consequences of a serial reflection bound. -/
namespace Relation475

theorem orientation (s q r : Bool) : (xor s q = xor s r) ↔ q = r := by
  cases s <;> cases q <;> cases r <;> decide

theorem sheet (s q r : Bool) : (xor q s = xor r s) ↔ q = r := by
  cases s <;> cases q <;> cases r <;> decide

theorem split (q : Bool) : (!q, !q) = ((!q), (!q)).swap := by rfl

theorem swap_commutes {α : Type*} (U : α → α) (x y : α) :
    Prod.swap (U x,U y) = Prod.map U U (Prod.swap (x,y)) := by rfl

theorem singlet {R : Type*} [CommRing R] (a b c d : R) :
    a*b-b*a = 0 ∧ c*d-d*c = 0 ∧ c*b-d*a = -(a*d-b*c) := by
  constructor
  · ring
  constructor <;> ring

theorem parity {R : Type*} [CommRing R] (x y : R) :
    (x+y)^2 + (x-y)^2 = 2*(x^2+y^2) := by ring

theorem coherence (p d v : ℝ) (h : d = 1/2) :
    v*p+(1-v)*d = 1/2+v*(p-1/2) := by rw [h]; ring

theorem cost_single (w a b : ℝ) (hw : 0 ≤ w) (h : a ≤ 1) (k : 0 ≤ b) :
    w*a - w*b ≤ w := by nlinarith

theorem coupling {ι : Type*} (S : Finset ι) (w a b m : ι → ℝ)
    (hw : ∀ i ∈ S, 0 ≤ w i)
    (ha : ∀ i ∈ S, a i ≤ 1) (hb : ∀ i ∈ S, 0 ≤ b i)
    (hm : ∀ i ∈ S, (a i = b i ∧ m i = 0) ∨ m i = 1) :
    ∑ i ∈ S, w i*a i - ∑ i ∈ S, w i*b i ≤ ∑ i ∈ S, w i*m i := by
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_le_sum
  intro i hi
  rcases hm i hi with ⟨e,f⟩|e
  · rw [e,f,sub_self,mul_zero]
  · rw [e,mul_one]
    exact cost_single _ _ _ (hw i hi) (ha i hi) (hb i hi)

theorem hidden (p q r e f : ℝ) (a : p-r ≤ e) (b : r-q ≤ f) :
    (p+(1-q))/2 ≤ (1+e+f)/2 := by linarith

theorem bound (p q r : ℝ) (a : p-r ≤ 1-0.99877666)
    (b : r-q ≤ 1-0.99801183) :
    (p+(1-q))/2 ≤ 0.501605755 := by linarith

theorem restoration (p q r : ℝ) (a : p-r ≤ 35715/10^10)
    (b : r-q ≤ 32343/10^10) :
    (p+(1-q))/2 ≤ 0.5000034029 := by linarith

theorem unbalanced (p x y : ℝ) :
    p*x^2+(1-p)*y^2-p*(1-p)*(x+y)^2 = (p*x-(1-p)*y)^2 := by ring

theorem shrinking (s a b : ℝ) (hs : 0 ≤ s) (hs' : s ≤ 1)
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hb' : b^2=1-s*(1-a^2)) :
    1-b ≤ s*(1-a) := by
  have : (1-s*(1-a))^2 ≤ b^2 := by
    rw [hb']
    have hh : 0 ≤ s*(1-s)*(1-a)^2 := by
      exact mul_nonneg (mul_nonneg hs (by linarith)) (sq_nonneg _)
    nlinarith
  have h0 : 0 ≤ 1-s*(1-a) := by nlinarith
  have h := (sq_le_sq₀ h0 hb).mp this
  linarith

theorem sharp (d c r : ℝ) (hd : 0 ≤ d) (hc : 0 ≤ c) (hr : 0 ≤ r)
    (hr' : r ≤ 1) (unit : d^2+c^2 = 1) (trade : 1-c ≤ r^2*(1+c)) :
    d ≤ 2*r/(1+r^2) := by
  have h : 1-r^2 ≤ c*(1+r^2) := by nlinarith
  have hh : (1-r^2)^2 ≤ (c*(1+r^2))^2 :=
    (sq_le_sq₀ (by nlinarith) (mul_nonneg hc (by positivity))).mpr h
  have ident : (d*(1+r^2))^2 + (c*(1+r^2))^2 =
      (2*r)^2+(1-r^2)^2 := by
    rw [mul_pow,mul_pow c,← add_mul, unit]
    ring
  rw [le_div_iff₀ (by positivity)]
  exact (sq_le_sq₀ (mul_nonneg hd (by positivity)) (by positivity)).mp (by linarith)

theorem paired_probability (r : ℝ) (hr : 0 ≤ r) (hr' : r < 1) :
    (1+2*r/(1+r^2))/2 = ((1+r)/(1-r))^2/(1+((1+r)/(1-r))^2) := by
  have h : 1-r ≠ 0 := by linarith
  field_simp
  ring

theorem cell_limit (k : ℝ) (hk : 1 ≤ k) (h : (k+1)^2 ≤ 4*k*(209/64)) :
    k < 11 := by
  by_contra! e
  nlinarith

theorem two_local (k : ℝ) (hk : 1 ≤ k) (h : k < 11) :
    k^2/(1+k^2) < 121/122 := by
  rw [div_lt_div_iff₀ (by positivity) (by norm_num)]
  nlinarith

end Relation475

#print axioms Relation475.orientation
#print axioms Relation475.sheet
#print axioms Relation475.split
#print axioms Relation475.swap_commutes
#print axioms Relation475.singlet
#print axioms Relation475.parity
#print axioms Relation475.coherence
#print axioms Relation475.cost_single
#print axioms Relation475.coupling
#print axioms Relation475.hidden
#print axioms Relation475.bound
#print axioms Relation475.restoration
#print axioms Relation475.unbalanced
#print axioms Relation475.shrinking
#print axioms Relation475.sharp
#print axioms Relation475.paired_probability
#print axioms Relation475.cell_limit
#print axioms Relation475.two_local
