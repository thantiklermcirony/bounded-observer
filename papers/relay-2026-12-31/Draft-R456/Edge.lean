import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Edge456

open Finset

-- A bipartite edge after the two colour choices, in unnormalized variables.
theorem cancel (mixed left right joined : ℝ) :
    ((mixed + left - right - joined) + (mixed - left + right - joined))/2
      = mixed - joined := by ring

-- Positive endpoint signs. a and b can be different dimensions.
theorem signMass (a b C s t : ℝ) (ha : 1 ≤ a) (hb : 1 ≤ b)
    (edge : a*b ≤ C) (sc : 1 < C) (hs : -1 ≤ s) (ht : -1 ≤ t)
    (st : s*t ≤ 1) :
    0 ≤ (a+s)*(b+t)/(4*(C-1))*(C/(a*b)-s*t) := by
  have ab : 0 < a*b := mul_pos (by linarith) (by linarith)
  have p : 0 ≤ a+s := by linarith
  have q : 0 ≤ b+t := by linarith
  have r : 0 < C-1 := by linarith
  have v : 1 ≤ C/(a*b) := (le_div_iff₀ ab).mpr (by simpa)
  exact mul_nonneg (by positivity) (by linarith)

-- The edge sums do not depend on the other endpoint dimension.
theorem signMarginal (a b C s : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 1 < C) :
    (a+s)*(b+1)/(4*(C-1))*(C/(a*b)-s) +
    (a+s)*(b-1)/(4*(C-1))*(C/(a*b)+s) =
    (a+s)/(2*(C-1))*(C/a-s) := by
  have : 0 < C-1 := by linarith
  field_simp
  ring

-- Covariance propagated along the generating chain of signs.
theorem propagate (x y z : ℝ) (hy : 0 < y) :
    (z/y)*(-x*y) = -x*z := by field_simp

-- Conditional means in the sign coupling stay in the interval of a binary mean.
theorem transition (m n r s : ℝ) (hr : 0 ≤ r)
    (low : r*(1+m) ≤ 1+n) (high : r*(1-m) ≤ 1-n)
    (s0 : -1 ≤ s) (s1 : s ≤ 1) :
    -1 ≤ n+r*(s-m) ∧ n+r*(s-m) ≤ 1 := by
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left s0 hr]
  · nlinarith [mul_le_mul_of_nonneg_left s1 hr]

-- Both scalar consequences of the positive-state comparison.
theorem endpoints (C lo mu hi x y : ℝ) (hc : 1 < C)
    (hx : lo ≤ x) (hy : y ≤ hi)
    (reflectMax : (C-1)*x = C*mu-hi)
    (reflectMin : (C-1)*y = C*mu-lo) :
    hi-lo ≤ C*(mu-lo) ∧ hi-lo ≤ C*(hi-mu) := by
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left hx (sub_nonneg.mpr hc.le)]
  · nlinarith [mul_le_mul_of_nonneg_left hy (sub_nonneg.mpr hc.le)]

-- A local change that is too small to reach a set of output words.
theorem shortfall (x y mu top source input output final : ℝ)
    (a : source ≤ top) (b : input ≤ x) (c : y ≤ output)
    (eq : input+source = output+final) :
    y-x-(top-mu) ≤ mu-final := by linarith

-- Dimension counts in the rare final energy sector.
theorem rareRank (p pi r m q t n : ℝ)
    (hn : 0 < n) (ht : 0 ≤ t)
    (initial : n*(p-pi) ≤ t*r) (rare : r ≤ m*q) :
    p ≤ pi + t*(m*q)/n := by
  have h : p-pi ≤ t*(m*q)/n := (le_div_iff₀ hn).mpr (by
    linarith [mul_le_mul_of_nonneg_left rare ht, mul_comm n (p-pi)])
  linarith

theorem certificate (lo hi mu delta fin start ground t c slack : ℝ)
    (endPt : c*(hi-lo) ≤ mu-lo)
    (spend : start = fin+delta)
    (energy : mu-t ≤ fin)
    (upper : start ≤ hi) (cost : ground ≤ lo+slack) :
    delta ≤ (1-c)*(hi-lo)+t ∧
    delta+c*(hi-lo)-t-slack ≤ start-ground := by
  constructor <;> linarith

theorem limitingCost (a w c fuel : ℝ) (hc : 0 ≤ c) (hl : c < 1)
    (span : a ≤ (1-c)*w) (spent : a+c*w ≤ fuel) :
    a/(1-c) ≤ w ∧ a/(1-c) ≤ fuel := by
  have h : 0 < 1-c := by linarith
  constructor
  · exact (div_le_iff₀ h).mpr (by linarith)
  · apply (div_le_iff₀ h).mpr
    nlinarith [mul_le_mul_of_nonneg_left span hc,
      mul_le_mul_of_nonneg_left spent h.le]

theorem qubits (w fuel : ℝ)
    (span : 1/4 ≤ (1-(1/4:ℝ))*w)
    (spent : 1/4+(1/4)*w ≤ fuel) :
    1/3 ≤ w ∧ 1/3 ≤ fuel := by constructor <;> linarith

-- Expected pair contraction for balanced sign assignments to colours.
theorem colour (r v x : ℝ) (hr : 1 < r)
    (choice : v^2=(r-1)*x*(1+x)) :
    x^2 - v^2/(r-1) = -x := by
  have h : 0 < r-1 := by linarith
  rw [choice]
  field_simp
  ring

-- The collective square depends on joint order only through pairs.
theorem squareStep (s a : ℝ) : (s+a)^2 = s^2+2*s*a+a^2 := by ring

theorem cellReserve (q l t g : ℕ)
    (ht : t*q ≤ l) (hl : l < (t+1)*q) :
    t*q ≤ l ∧ l - t*q < q ∧ t+g-t = g := by
  rw [Nat.add_mul, one_mul] at hl
  omega

-- Normalize one endpoint of the sign law after summing over the other sign.
theorem signTotal (a C : ℝ) (ha : 0 < a) (hc : 1 < C) :
    (a+1)/(2*(C-1))*(C/a-1) + (a-1)/(2*(C-1))*(C/a+1) = 1 := by
  have : 0 < C-1 := by linarith
  field_simp
  ring

theorem signCorrelation (a b C : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 1 < C) :
    (C/(a*b)-a*b)/(C-1)
    - (C/a-a)/(C-1)*((C/b-b)/(C-1)) =
    -C*(a-1/a)*(b-1/b)/(C-1)^2 := by
  have : 0 < C-1 := by linarith
  field_simp
  ring

-- Signed expansion of one matrix entry after cancelling the channel denominators.
theorem edgeEntry (u v l r z : ℝ) :
    (u-1)*(v+l+r+z) + (u+1)*(v+l-r-z) +
    (u+1)*(v-l+r-z) + (u-1)*(v-l-r+z) = 4*(u*v-z) := by ring

-- The final sector has exactly one uniform share of distinguished levels.
theorem equalShell (a h count q : ℝ) (hq : 1 < q)
    (eq : a = h*(count-count/q)) :
    h*count = q*a/(q-1) := by
  have h1 : 0 < q := by linarith
  have h2 : 0 < q-1 := by linarith
  rw [eq]
  field_simp

-- Tensorized transport from a local absolute energy/Pinsker estimate.
-- i indexes successive prefix states. f tracks expectations, s the entropy deficit.
theorem prefixTransport (n : ℕ) (f s b : ℕ → ℝ)
    (step : ∀ i < n, (f (i+1) - f i)^2 ≤ (b i)^2 * (s (i+1) - s i))
    (inc : ∀ i < n, s i ≤ s (i+1)) :
    (f n - f 0)^2 ≤ (∑ i ∈ range n, (b i)^2) * (s n - s 0) ∧ s 0 ≤ s n := by
  induction n with
  | zero => simp
  | succ n ih =>
    obtain ⟨hp,h0⟩ := ih (fun i hi => step i (Nat.lt_succ_of_lt hi))
      (fun i hi => inc i (Nat.lt_succ_of_lt hi))
    have hi := step n (Nat.lt_succ_self n)
    have hs := inc n (Nat.lt_succ_self n)
    refine ⟨?_,h0.trans hs⟩
    rw [sum_range_succ]
    have hu : 0 ≤ ∑ i ∈ range n, (b i)^2 := sum_nonneg fun i _ => sq_nonneg _
    generalize (∑ i ∈ range n, (b i)^2) = u at hp hu ⊢
    have prod := mul_le_mul hp hi (sq_nonneg _) (mul_nonneg hu (sub_nonneg.mpr h0))
    have ab : 0 ≤ u*(s (n+1)-s n) := mul_nonneg hu (sub_nonneg.mpr hs)
    have cd : 0 ≤ (b n)^2*(s n-s 0) := mul_nonneg (sq_nonneg _) (sub_nonneg.mpr h0)
    have cross : 2*(f n-f 0)*(f (n+1)-f n) ≤
        u*(s (n+1)-s n)+(b n)^2*(s n-s 0) := by
      have sublemma (a b c d : ℝ) (hc : 0 ≤ c) (hd : 0 ≤ d)
          (hh : (2*a*b)^2 ≤ (c+d)^2) : 2*a*b ≤ c+d := by
        nlinarith
      apply sublemma _ _ _ _ ab cd
      linarith only [prod, sq_nonneg (u*(s (n+1)-s n)-(b n)^2*(s n-s 0))]
    linarith only [cross,hp,hi]

end Edge456

#print axioms Edge456.cancel
#print axioms Edge456.signMass
#print axioms Edge456.signMarginal
#print axioms Edge456.propagate
#print axioms Edge456.transition
#print axioms Edge456.endpoints
#print axioms Edge456.shortfall
#print axioms Edge456.rareRank
#print axioms Edge456.certificate
#print axioms Edge456.limitingCost
#print axioms Edge456.qubits
#print axioms Edge456.colour
#print axioms Edge456.squareStep
#print axioms Edge456.cellReserve
#print axioms Edge456.signTotal
#print axioms Edge456.signCorrelation
#print axioms Edge456.edgeEntry
#print axioms Edge456.equalShell
#print axioms Edge456.prefixTransport
