import Mathlib.Analysis.Real.Sqrt
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R358. The determinant obstruction and completion after the physical reduction.
Factors from the source and reader have magnitude at most one. The signs are
fixed separately at each endpoint. The channel bound is for a trace-preserving
qubit channel after filtering. Its signed singular-value proof is in Loop.md.
-/
namespace Loop358

theorem three_axes {x y z : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z)
    (h : x+y+z ≤ 1) : x*y*z ≤ 1/27 := by
  have h₁ : 4*x*y ≤ (1-z)^2 := by
    nlinarith [sq_nonneg (x-y),
      mul_nonneg (show 0 ≤ 1-z-x-y by linarith) (show 0 ≤ 1-z+x+y by linarith)]
  have h₂ := mul_le_mul_of_nonneg_right h₁ hz
  have h₃ := mul_nonneg (sq_nonneg (1-3*z)) (show 0 ≤ 4-3*z by linarith)
  nlinarith only [h₂,h₃]

theorem negative_channel {x y z : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z)
    (bell : 0 ≤ (1-x-y-z)/4) : -(1/27) ≤ -(x*y*z) := by
  linarith [three_axes hx hy hz (by linarith)]

theorem cube {v : ℝ} (h : v ∈ Set.Icc (-(1/27)) 1) :
    ∃ r ∈ Set.Icc (-(1/3):ℝ) 1, r^3 = v := by
  have hc : ContinuousOn (fun r : ℝ => r^3) (Set.Icc (-(1/3):ℝ) 1) :=
    (continuous_id.pow 3).continuousOn
  exact intermediate_value_Icc (by norm_num : (-(1/3):ℝ) ≤ 1) hc (by norm_num; exact h)

theorem weights {r : ℝ} (hr : r ∈ Set.Icc (-(1/3):ℝ) 1) :
    0 ≤ (1+3*r)/4 ∧ 0 ≤ (1-r)/4 ∧
      (1+3*r)/4+3*((1-r)/4)=1 ∧ (1+3*r)/4-(1-r)/4=r := by
  obtain ⟨lo,hi⟩ := hr
  exact ⟨by linarith,by linarith,by ring,by ring⟩

theorem attenuate {a b c : ℝ} (ha : a ∈ Set.Icc (0:ℝ) 1)
    (hb : b ∈ Set.Icc (0:ℝ) 1) (hc : c ∈ Set.Icc (-(1/27):ℝ) 1) :
    a*b*c ∈ Set.Icc (-(1/27):ℝ) 1 := by
  have pos := mul_nonneg ha.1 hb.1
  have top : a*b ≤ 1 := by nlinarith [mul_le_mul_of_nonneg_left hb.2 ha.1,ha.2]
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left hc.1 pos]
  · nlinarith [mul_le_mul_of_nonneg_left hc.2 pos]

def Sign (s : ℝ) : Prop := s=1 ∨ s= -1

theorem sign_mul {a b : ℝ} (ha : Sign a) (hb : Sign b) : Sign (a*b) := by
  rcases ha with rfl|rfl <;> rcases hb with rfl|rfl <;> norm_num [Sign]

theorem signed_bounds {s v : ℝ} (hs : Sign s) :
    s*v ∈ Set.Icc (-(1/27):ℝ) 1 ↔
      |v| ≤ 1 ∧ (1/27 < |v| → 0 < s*v) := by
  rw [Set.mem_Icc]
  rcases hs with rfl|rfl <;> rcases le_total 0 v with h|h
  all_goals
    first | rw [abs_of_nonneg h] | rw [abs_of_nonpos h]
    constructor
    · rintro ⟨l,u⟩
      exact ⟨by linarith, fun H => by linarith⟩
    · rintro ⟨l,u⟩
      by_cases e : (1:ℝ)/27 < v <;> by_cases k : (1:ℝ)/27 < -v
      all_goals
        try first | specialize u e | specialize u k
        constructor <;> linarith

variable {A B E : Type*} (src : E → A) (dst : E → B) (val : E → ℝ)
    (a : A → ℝ) (b : B → ℝ)

def Fits : Prop :=
  ∀ e, a (src e)*b (dst e)*val e ∈ Set.Icc (-(1/27):ℝ) 1

def Pass : Prop :=
  ∀ e, |val e| ≤ 1 ∧ (1/27 < |val e| → 0 < a (src e)*b (dst e)*val e)

theorem all_links (ha : ∀ i, Sign (a i)) (hb : ∀ j, Sign (b j)) :
    Fits src dst val a b ↔ Pass src dst val a b := by
  exact forall_congr' fun e => signed_bounds (sign_mul (ha (src e)) (hb (dst e)))

theorem complete (ha : ∀ i, Sign (a i)) (hb : ∀ j, Sign (b j))
    (h : Pass src dst val a b) :
    ∃ r : E → ℝ, ∀ e, r e ∈ Set.Icc (-(1/3):ℝ) 1 ∧
      val e = a (src e)*b (dst e)*(r e)^3 := by
  have ok := (all_links src dst val a b ha hb).mpr h
  choose r hr eq using fun e => cube (ok e)
  refine ⟨r, fun e => ⟨hr e, ?_⟩⟩
  rw [eq e]
  rcases sign_mul (ha (src e)) (hb (dst e)) with z|z <;> rw [z] <;> ring

theorem four_links {p q r s u v w x : ℝ}
    (hp : Sign p) (hq : Sign q) (hr : Sign r) (hs : Sign s)
    (h₁ : 0 < p*r*u) (h₂ : 0 < p*s*v)
    (h₃ : 0 < q*r*w) (h₄ : 0 < q*s*x) : 0 < u*v*w*x := by
  have sq : ∀ {z : ℝ}, Sign z → z^2=1 := by
    intro z hz
    rcases hz with rfl|rfl <;> norm_num
  have h := mul_pos (mul_pos h₁ h₂) (mul_pos h₃ h₄)
  rw [show (p*r*u*(p*s*v))*(q*r*w*(q*s*x)) =
    p^2*q^2*r^2*s^2*(u*v*w*x) by ring,sq hp,sq hq,sq hr,sq hs] at h
  simpa using h

end Loop358

#print axioms Loop358.three_axes
#print axioms Loop358.negative_channel
#print axioms Loop358.cube
#print axioms Loop358.weights
#print axioms Loop358.attenuate
#print axioms Loop358.sign_mul
#print axioms Loop358.signed_bounds
#print axioms Loop358.all_links
#print axioms Loop358.complete
#print axioms Loop358.four_links
