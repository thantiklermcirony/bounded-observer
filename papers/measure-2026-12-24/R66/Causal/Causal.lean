import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace CausalRead

/-- A path in the backward circuit, indexing layers from the output. -/
inductive Reaches {X : Type*} (link : ℕ → X → X → Prop) (out : X) : ℕ → X → Prop where
  | start : Reaches link out 0 out
  | prior {n : ℕ} {x y : X} : Reaches link out n x → link n x y →
      Reaches link out (n+1) y

theorem radius {X : Type*} [PseudoMetricSpace X] {out : X}
    {link : ℕ → X → X → Prop} {r : ℝ}
    (hr : ∀ n x y, link n x y → dist x y ≤ r)
    {n : ℕ} {y : X} (p : Reaches link out n y) :
    dist out y ≤ n*r := by
  induction p with
  | start => simp
  | @prior n x y _ h ih =>
    push_cast
    linarith [dist_triangle out x y, hr n x y h]

/-- Assign each selected gate one distinct touched site in the previous cone. -/
theorem layer_count {X G : Type*} (sites : Finset X) (gates : Finset G)
    (pick : G → X) (in_ball : ∀ g ∈ gates, pick g ∈ sites)
    (disjoint : ∀ g ∈ gates, ∀ k ∈ gates, pick g = pick k → g = k) :
    gates.card ≤ sites.card :=
  Finset.card_le_card_of_injOn pick in_ball
    (fun g hg k hk eq => disjoint g hg k hk eq)

theorem gate_cost {G : Type*} (gates : Finset G) (cost : G → ℝ) (b : ℝ)
    (hb : ∀ g ∈ gates, cost g ≤ b) :
    ∑ g ∈ gates, cost g ≤ gates.card * b := by
  simpa using Finset.sum_le_sum hb

theorem accumulate (z cost : ℕ → ℝ) (start : z 0 = 1)
    (step : ∀ n, z n - z (n+1) ≤ cost n) (n : ℕ) :
    1 - z n ≤ ∑ i ∈ Finset.range n, cost i := by
  induction n with
  | zero => simp [start]
  | succ n ih =>
    rw [Finset.sum_range_succ]
    linarith [step n]

theorem square_gap {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {x y : E} (hx : ‖x‖=1) (hy : ‖y‖=1) :
    ‖x-y‖^2 = 2 * (1 - inner ℝ x y) := by
  rw [norm_sub_sq_real,hx,hy]
  ring

theorem event_mean {p q r f g h u v : ℝ}
    (sum : f+g+h=1) (first : p ≤ f+u) (middle : q=g) (last : r ≤ h+v) :
    (p+q+r)/3 ≤ (1+u+v)/3 := by linarith

theorem bounded_action (t x y : ℝ) (ht : 0 ≤ t) (h : 2*x*y ≤ x^2+y^2) :
    t*(x*y) ≤ t*(x^2+y^2)/2 := by
  linarith [mul_le_mul_of_nonneg_left h ht]

/-- A simultaneous recurrence for a low-spectrum vector increment and a
high-spectrum overlap increment. -/
theorem cutoff_recurrence (d l r : ℕ → ℝ)
    (hd : ∀ i, 0 ≤ d i) (hl : ∀ i, 0 ≤ l i) (hr : ∀ i, 0 ≤ r i)
    (start : d 0 = 0) (step : ∀ i, (d (i+1))^2 ≤ (d i + l i)^2 + r i)
    (n : ℕ) :
    d n ≤ (∑ i ∈ Finset.range n, l i) + Real.sqrt (∑ i ∈ Finset.range n, r i) := by
  induction n with
  | zero => simp [start]
  | succ n ih =>
    rw [Finset.sum_range_succ,Finset.sum_range_succ]
    let L := ∑ i ∈ Finset.range n, l i
    let R := ∑ i ∈ Finset.range n, r i
    have hL : 0 ≤ L := Finset.sum_nonneg fun i _ => hl i
    have hR : 0 ≤ R := Finset.sum_nonneg fun i _ => hr i
    have hR' := add_nonneg hR (hr n)
    have ha : d n + l n ≤ L + l n + Real.sqrt R := by
      change d n ≤ L + Real.sqrt R at ih
      linarith
    have hb := pow_le_pow_left₀ (add_nonneg (hd n) (hl n)) ha 2
    have hc := mul_le_mul_of_nonneg_left
      (Real.sqrt_le_sqrt (le_add_of_nonneg_right (hr n) : R ≤ R + r n))
      (add_nonneg hL (hl n))
    have hsq : (d (n+1))^2 ≤ (L + l n + Real.sqrt (R + r n))^2 := by
      linarith [step n, Real.sq_sqrt hR, Real.sq_sqrt hR']
    have hn : 0 ≤ L+l n+Real.sqrt (R+r n) :=
      add_nonneg (add_nonneg hL (hl n)) (Real.sqrt_nonneg _)
    change d (n+1) ≤ L+l n+Real.sqrt (R+r n)
    nlinarith [hd (n+1)]

/-- Point constraints on the periodic minorant. Here u*sqrt(3)=2*pi/3. -/
theorem minorant_nodes (u s A : ℝ) (h : u*s = A) :
    let b := -2*A/3
    let d := -A/3
    let c := (-2 - 2*u)/3
    let e := (u - 2)/3
    A + b + d = 0 ∧ c+2*e = -2 ∧
    A - (b+d)/2 + (c-e)*s/2 = A ∧
    A - (b+d)/2 - (c-e)*s/2 = 2*A ∧
    (-b/2+d)*s-c/2-e = 1 ∧ (b/2-d)*s-c/2-e = 1 := by
  dsimp
  constructor
  · ring
  constructor
  · ring
  constructor
  · linear_combination -h/2
  constructor
  · linear_combination h/2
  constructor <;> ring

theorem triad_gap (a b c : ℝ) (h : a^2+b^2+c^2=1) :
    (a+b+c)^2/3 - 1/3 = 2*(a*b+b*c+c*a)/3 := by
  linear_combination h/3

theorem cone_exponent (n : ℝ) :
    n*(n+1)^3 = n^4+3*n^3+3*n^2+n := by ring

/-- A consequence of the one-dimensional sublevel bound:
at most half of the mass lies within the spectral window. -/
theorem half_window (p v2 k r : ℝ) (hp : p^2 ≤ 8*r*v2*k)
    (hw : 32*r*v2*k=1) : p ≤ 1/2 := by
  nlinarith

theorem local_floor (A e k z : ℝ) (he : 0<e)
    (ha : A ≤ z*e^4) (hk : 0≤k) (hf : e^2 ≤ A*k) :
    1 ≤ z*k*e^2 := by
  apply le_of_mul_le_mul_left _ (pow_pos he 2)
  calc
    e^2*1 = e^2 := by ring
    _ ≤ A*k := hf
    _ ≤ (z*e^4)*k := mul_le_mul_of_nonneg_right ha hk
    _ = e^2*(z*k*e^2) := by ring

end CausalRead

#print axioms CausalRead.radius
#print axioms CausalRead.layer_count
#print axioms CausalRead.gate_cost
#print axioms CausalRead.accumulate
#print axioms CausalRead.square_gap
#print axioms CausalRead.event_mean
#print axioms CausalRead.bounded_action
#print axioms CausalRead.cutoff_recurrence
#print axioms CausalRead.minorant_nodes
#print axioms CausalRead.triad_gap
#print axioms CausalRead.cone_exponent
#print axioms CausalRead.half_window
#print axioms CausalRead.local_floor
