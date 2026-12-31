import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Local454

open Finset

-- Adding any element of the commutant has no effect on the distance.
theorem sameInfimum {V : Type*} [NormedAddCommGroup V] (S : AddSubgroup V)
    (c d : V) (hd : d ∈ S) :
    (Set.range fun k : S => ‖c + d - (k:V)‖) =
    (Set.range fun k : S => ‖c - (k:V)‖) := by
  ext r
  constructor
  · rintro ⟨k, rfl⟩
    refine ⟨⟨(k:V)-d, S.sub_mem k.property hd⟩, ?_⟩
    change ‖c - ((k:V)-d)‖ = _
    rw [sub_sub_eq_add_sub]
  · rintro ⟨k, rfl⟩
    refine ⟨⟨(k:V)+d, S.add_mem k.property hd⟩, ?_⟩
    change ‖c + d - ((k:V)+d)‖ = _
    rw [add_sub_add_right_eq_sub]

-- Convert a damped integral estimate and the boundary average into a scan test.
theorem scanBound (x y g h eta : ℝ) (hy : 1 ≤ y) (hg : 0 ≤ g)
    (hh : 0 ≤ h) (he : 0 ≤ eta) (gy : g ≤ y) (hyb : h ≤ y*g)
    (pin : eta/2 ≤ (1+2*y)*(2*g+h/y+g^3/y^2)^2/(x^2+y^2)) :
    eta*x^2 ≤ 96*g^2*y := by
  have yp : 0 < y := by linarith
  have ht : h/y ≤ g := (div_le_iff₀ yp).mpr (by nlinarith)
  have gt : g^3/y^2 ≤ g := by
    apply (div_le_iff₀ (by positivity : 0 < y^2)).mpr
    nlinarith [mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hg gy 2) hg]
  have d : 2*g+h/y+g^3/y^2 ≤ 4*g := by linarith
  have t := pow_le_pow_left₀ (by positivity) d 2
  have e := (le_div_iff₀ (by positivity : 0 < x^2+y^2)).mp pin
  have major := mul_le_mul (show 1+2*y ≤ 3*y by linarith) t
    (sq_nonneg _) (by positivity : 0 ≤ 3*y)
  nlinarith [mul_nonneg he (sq_nonneg y)]

-- A single-term budget gives a necessary speed, independent of the global spectrum.
theorem localDichotomy (W c y g eta : ℝ) (hg : 0 < g)
    (scan : y ≤ (W-c)/2 → eta*((W-c)/2)^2 ≤ 96*g^2*y) :
    min ((W-c)/2) (eta*(W-c)^2/(384*g^2)) ≤ y := by
  rcases le_total ((W-c)/2) y with left | right
  · exact (min_le_left _ _).trans left
  apply (min_le_right _ _).trans
  apply (div_le_iff₀ (by positivity : 0 < 384*g^2)).mpr
  nlinarith [scan right]

theorem midpoint (a b p q w : ℝ) (dist : |a-b| ≤ w/2)
    (lipschitz : |p-q| ≤ |a-b|/2) :
    q-w/4 ≤ p := by
  linarith [(abs_le.mp lipschitz).1]

-- Full width of a chain. The alternating bond sets are independent choices.
theorem widthCost (W even odd sq omega : ℝ) (ho : 0 < omega)
    (b0 : 2*even ≤ W) (b1 : 2*odd ≤ W)
    (moment : sq ≤ 2*omega*(even+odd)) :
    sq/(2*omega) ≤ W := by
  apply (div_le_iff₀ (by positivity : 0 < 2*omega)).mpr
  nlinarith [mul_le_mul_of_nonneg_left (show even+odd ≤ W by linarith) ho.le]

-- On a uniform pair grid, the double average factors without a correlation hypothesis
-- beyond using the product weights.
theorem pairBudget (n : ℕ) (r : ℕ → ℝ) (M : ℝ)
    (p : 0 ≤ ∑ i ∈ range n, r i) (budget : ∑ i ∈ range n, r i ≤ M) :
    (∑ i ∈ range n, ∑ j ∈ range n, r i * r j) ≤ M^2 := by
  have t := pow_le_pow_left₀ p budget 2
  simp_rw [← mul_sum, ← sum_mul]
  simpa only [sq] using t

-- Reflection of the packet return halves the integrated worst-case pair penalty.
theorem reflectedPair (x y c : ℝ) (p : 0 ≤ x) (q : 0 ≤ y) (reflection : x+y = c) :
    (x^2+y^2)/2 ≤ c^2/2 := by
  nlinarith [mul_nonneg p q, congrArg (fun z : ℝ => z^2) reflection]



-- A scalar shift doubles the usable positive detuning range.
theorem centredScan (W c y g eta : ℝ) (hg : 0 < g)
    (scan : y ≤ W-c → eta*(W-c)^2 ≤ 96*g^2*y) :
    min (W-c) (eta*(W-c)^2/(96*g^2)) ≤ y := by
  rcases le_total (W-c) y with left | right
  · exact (min_le_left _ _).trans left
  apply (min_le_right _ _).trans
  apply (div_le_iff₀ (by positivity : 0 < 96*g^2)).mpr
  nlinarith [scan right]

-- Force the part of the free-motion commutator crossing the detector cut.
theorem crossTerm (g h l cost a : ℝ) (hg : 0 < g)
    (large : a ≤ max 1 (max g (h/g))) (ha : 1 < a) (hga : g < a)
    (split : h ≤ cost + (l + 2*g)*g) :
    (a-l-2*g)*g ≤ cost := by
  have h1 : a ≤ h/g := by
    rcases le_max_iff.mp large with m | m
    · exact (not_le.mpr ha m).elim
    rcases le_max_iff.mp m with n | n
    · exact (not_le.mpr hga n).elim
    exact n
  nlinarith [(le_div_iff₀ hg).mp h1]

-- Adding any length list of digit complements telescopes the spectral shift.
theorem shiftSum (u : ℕ → ℤ) (n : ℕ) (one : u 0 = 1) :
    ∑ i ∈ range n, 2*(u (i+1)-u i) = 2*(u n - 1) := by
  induction n with
  | zero => simp [one]
  | succ n ih =>
    rw [sum_range_succ, ih]
    ring

-- The two-digit width proxy has optimal ratio at slow radix = fast radix squared.
-- For radices l,h the proxy is max(l^2,l*h^2), and its cube dominates (l*h)^4.
theorem twoDigit (l h : ℝ) (hl : 0 ≤ l) :
    (l*h)^4 ≤ (max (l^2) (l*h^2))^3 := by
  have a := le_max_left (l^2) (l*h^2)
  have b := le_max_right (l^2) (l*h^2)
  have c := mul_le_mul a (pow_le_pow_left₀ (by positivity) b 2)
    (by positivity) ((sq_nonneg l).trans a)
  calc
    (l*h)^4 = l^2 * (l*h^2)^2 := by ring
    _ ≤ _ := by simpa only [pow_succ, pow_zero, one_mul, mul_comm, mul_assoc, mul_left_comm] using c

-- Each digit contributes a scale l_i u_{i+1}, with u_{i+1}=u_i l_i.
-- The weighted product telescope forces the largest scale for any radices.
theorem digitProduct (u l : ℕ → ℕ) (n : ℕ)
    (one : u 0 = 1) (step : ∀ i, u (i+1) = u i * l i) :
    ∏ i ∈ range n, (l i * u (i+1))^(2^i) = u n ^ (2^n) := by
  induction n with
  | zero => simp [one]
  | succ n ih =>
    rw [prod_range_succ, ih, ← mul_pow, pow_succ 2 n, mul_comm (2^n) 2, pow_mul]
    congr 1
    rw [step n]
    ring

end Local454

#print axioms Local454.sameInfimum
#print axioms Local454.scanBound
#print axioms Local454.localDichotomy
#print axioms Local454.midpoint
#print axioms Local454.widthCost
#print axioms Local454.pairBudget
#print axioms Local454.reflectedPair
#print axioms Local454.centredScan
#print axioms Local454.crossTerm
#print axioms Local454.shiftSum
#print axioms Local454.twoDigit
#print axioms Local454.digitProduct
