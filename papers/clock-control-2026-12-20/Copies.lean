import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination

/- Scalar parts of the shared-reference bounds and the field reader.
   The invariant measurement, coarea and evolution steps are on paper. -/
namespace Copies

theorem amplitude_floor (a b : ℝ) (h : a ≤ 187/100*b)
    (j : 1-a ≤ 742/100*b) : 100/929 ≤ b := by linarith

theorem gap_decoder (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : a ≤ 187/100*b) (j : 1-a ≤ 742/100*b) :
    a*(1-a) ≤ (187/100)*(742/100)*b^2 := by
  nlinarith [mul_le_mul_of_nonneg_left j ha, mul_le_mul_of_nonneg_right h hb]

theorem no_three_levels_at_725 (a b x e : ℝ)
    (h : a ≤ 187/100*b) (j : 1-a ≤ 742/100*b)
    (he : e ≤ 1/725)
    (hy : b ≤ 3/10*(a-x+e)+5/3*(x+e))
    (hn : b ≤ 1/16*(25/26-a+x+e)+8*(1/26-x+e)) : False := by
  have k : b ≤ 19/77*a+6273/116116+83/29*e := by
    linarith only [hy, hn]
  linarith only [h, j, he, k]

theorem three_path (x y z r : ℝ) (hr : r^2 = 2) (hp : 0 < r) :
    2*(x*y+y*z) ≤ r*(x^2+y^2+z^2) := by
  have k : 2*(x^2+y^2+z^2)-2*r*(x*y+y*z) =
      (x-z)^2 + (x+z-r*y)^2 := by
    linear_combination -y^2 * hr
  have s : 0 ≤ (x-z)^2 + (x+z-r*y)^2 :=
    add_nonneg (sq_nonneg _) (sq_nonneg _)
  apply le_of_mul_le_mul_left _ hp
  nlinarith only [k,s,congrArg (fun v => v*(x^2+y^2+z^2)) hr]

theorem edge_envelope (s t : ℝ) (hs : 0 ≤ s) (ht : 1 ≤ t) :
    ((s+1)*t)^2 ≤ ((s+1)*(t+1))*((s+2)*t) := by
  have ht0 : 0 ≤ t := by linarith
  have h := mul_nonneg (mul_nonneg (show 0 ≤ s+1 by linarith) ht0)
    (show 0 ≤ s+t+2 by linarith)
  linarith only [h]

theorem weighted_pair (d x y c : ℝ) (hd : d^2 ≤ 2*x*y)
    (hx : 0 ≤ x) (hy : 0 ≤ y) :
    2*c*d ≤ 2*c^2*x+y := by
  have a : 0 ≤ 2*c^2*x+y :=
    add_nonneg (mul_nonneg (by nlinarith [sq_nonneg c]) hx) hy
  have h : (2*c*d)^2 ≤ (2*c^2*x+y)^2 := by
    nlinarith only [sq_nonneg (2*c^2*x-y),
      mul_le_mul_of_nonneg_left hd (sq_nonneg (2*c))]
  by_contra! bad
  nlinarith

theorem no_uncorrelated_125 (v e : ℝ) (he : e ≤ 1/125)
    (low : 1 ≤ 9*v) (up : v ≤ (187/100)*(742/100)*e) :
    False := by linarith

theorem no_uncorrelated_103 (v e : ℝ) (he : e ≤ 1/103)
    (low : 1 ≤ 9*v) (up : v ≤ (29*101/256)*e) :
    False := by linarith

theorem shared_phase_covariance (x y : ℝ) (h : x^2+y^2=1) :
    (2/13)^2*((1+(2/5)*(x^2-y^2))/2-((4/5)*x)^2)
    = (6*x^2+30*y^2)/4225 := by linarith

theorem load_margin (s d r : ℝ) (hp : 0 < s)
    (hd : 3/4*s ≤ r) (hu : r ≤ 420*s)
    (h : |d-r| ≤ (1/1024)*|d|) : s/4 ≤ d ∧ d ≤ 421*s := by
  rcases abs_le.mp h with ⟨l,u⟩
  rcases le_total 0 d with k|k
  · rw [abs_of_nonneg k] at l u
    constructor <;> linarith
  · rw [abs_of_nonpos k] at l u
    constructor <;> linarith

theorem propagated_margin (s d r M : ℝ) (hp : 0 < s)
    (hd : 3/4*s ≤ r) (hu : r ≤ 420*s) (h : |d-r| ≤ M/1024)
    (k : M ≤ 421*s) : s/4 ≤ d ∧ d ≤ 421*s := by
  rcases abs_le.mp h with ⟨l,u⟩
  constructor <;> linarith

theorem copy_without_erasure (q0 q1 gain y0 y1 : ℝ)
    (hq : q1-q0=0) (hy : y1-y0 = gain*q1) :
    q1=q0 ∧ y1=y0+gain*q0 := by
  constructor <;> nlinarith [congrArg (fun v => gain*v) hq]

theorem local_difference (gain charge err raw : ℝ)
    (bound : |err| ≤ gain*charge/2)
    (out : raw = gain*charge+err) :
    gain*charge/2 ≤ raw ∧ raw ≤ 3*gain*charge/2 := by
  rcases abs_le.mp bound with ⟨l,u⟩
  constructor <;> linarith

theorem two_charge_cost (a b v e : ℝ)
    (ha : a^2 ≤ v) (hb : b^2 ≤ 2*e-v) :
    (a^2+b^2)/2 ≤ e := by linarith

theorem reset_requires_flux (q r loss : ℝ) (hq : 0 < q) (hr : r = 0)
    (h : r = q + loss) : loss < 0 := by linarith

theorem signed_copy (q p : ℝ) (hu : 1 ≤ q) (hl : -(1/4) ≤ p) :
    3/4 ≤ p+q := by linarith

theorem charge_toll (q p : ℝ) (hu : 1 ≤ q) (hl : -(1/4) ≤ p) :
    1/2 ≤ (p+q)^2-p^2 := by
  nlinarith [mul_nonneg (show 0 ≤ q by linarith) (show 0 ≤ p+1/4 by linarith)]

theorem smooth_gate_toll (q p x : ℝ) (hq : |q| ≤ 2)
    (hp : |p| ≤ 1/4) (hx : 0 ≤ x) :
    |2*q*(p+x*q)| ≤ 1+8*x := by
  rw [abs_mul, abs_mul, abs_of_pos (show (0:ℝ)<2 by norm_num)]
  have e : |p+x*q| ≤ 1/4 + x*2 := by
    apply le_trans (abs_add_le _ _)
    rw [abs_mul,abs_of_nonneg hx]
    exact add_le_add hp (mul_le_mul_of_nonneg_left hq hx)
  nlinarith only [e, mul_le_mul_of_nonneg_right hq (abs_nonneg (p+x*q))]

theorem budget_block (m k diff : ℝ) (bound : m/2 ≤ diff)
    (stop : 2*k^2 ≤ m) : k^2-diff ≤ 0 := by linarith

theorem clock_reaction (k change : ℝ) (kin : 10 ≤ k) (cap : change ≤ 10) :
    90 ≤ k^2-change := by nlinarith

theorem reflect_margin (r : ℝ) (h : r ≤ (10/(4*90 : ℝ))^2) :
    1295/1296 ≤ 1-r := by linarith

end Copies
