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
namespace Record263
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000

/- First contact. The analytic passage from the walk to flux and weight
is a paper proof in Meet.md. These statements begin at those formulas. -/
def odds (u : ℝ) := (1+u)/(1-u)
def rapid (u : ℝ) := Real.log (odds u)/2
def hit (u v : ℝ) := 2*(u-v)/((1+u)*(1-v))
def port (u v : ℝ) := (1+u)/2*((1-v)/2)
def inside (u : ℝ) := -1 < u ∧ u < 1

variable {u v w t m x y : ℝ}

theorem odds_pos (hu : inside u) : 0 < odds u :=
  div_pos (by linarith [hu.1]) (by linarith [hu.2])

theorem port_pos (hu : inside u) (hv : inside v) : 0 < port u v := by
  unfold port
  have a : 0 < 1 + u := by linarith [hu.1]
  have b : 0 < 1 - v := by linarith [hv.2]
  positivity

theorem flux_over_weight (u v : ℝ) : ((u-v)/2)/port u v = hit u v := by
  unfold hit port
  simp only [div_eq_mul_inv, _root_.mul_inv_rev, inv_inv]
  ring

theorem flux_paid (hu : inside u) (hv : inside v) :
    hit u v * port u v = (u-v)/2 := by
  rw [← flux_over_weight, div_mul_cancel₀ _ (port_pos hu hv).ne']

theorem kernel_unique (hu : inside u) (hv : inside v)
    (h : x * port u v = (u-v)/2) : x = hit u v := by
  apply mul_right_cancel₀ (port_pos hu hv).ne'
  rw [h,flux_paid hu hv]

theorem hit_pos (hu : inside u) (hv : inside v) (h : v < u) : 0 < hit u v := by
  exact div_pos (by linarith) (mul_pos (by linarith [hu.1]) (by linarith [hv.2]))

theorem miss_ratio (hu : inside u) (hv : inside v) :
    1-hit u v = odds v / odds u := by
  unfold hit odds
  have a : 1 + u ≠ 0 := by linarith [hu.1]
  have b : 1 - v ≠ 0 := by linarith [hv.2]
  field_simp
  ring

theorem hit_lt_one (hu : inside u) (hv : inside v) : hit u v < 1 := by
  have h := div_pos (odds_pos hv) (odds_pos hu)
  rw [← miss_ratio hu hv] at h
  linarith

theorem log_miss (hu : inside u) (hv : inside v) :
    -(Real.log (1-hit u v))/2 = rapid u - rapid v := by
  rw [miss_ratio hu hv, Real.log_div (odds_pos hv).ne' (odds_pos hu).ne']
  unfold rapid
  ring

theorem ordered_composition (hu : inside u) (hv : inside v) (hw : inside w) :
    (1-hit u v)*(1-hit v w) = 1-hit u w := by
  rw [miss_ratio hu hv, miss_ratio hv hw, miss_ratio hu hw]
  have b := (odds_pos hv).ne'
  have a := (odds_pos hu).ne'
  field_simp

theorem coordinate_unique (f : ℝ → ℝ)
    (h : ∀ a b, inside a → inside b → b < a →
      f a - f b = -(Real.log (1-hit a b))/2)
    (hu : inside u) : f u = rapid u + f 0 := by
  have hz : inside 0 := by unfold inside; norm_num
  have hr : rapid 0 = 0 := by norm_num [rapid, odds]
  rcases lt_trichotomy u 0 with h1 | h2 | h3
  · linarith [h 0 u hz hu h1, log_miss hz hu]
  · rw [h2,hr,zero_add]
  · linarith [h u 0 hu hz h3, log_miss hu hz]

def boost (b u : ℝ) := (u-b)/(1-u*b)

theorem boost_den (hu : inside u) (hw : inside w) : 0 < 1-u*w := by
  nlinarith [mul_pos (show 0 < 1-u by linarith [hu.2]) (show 0 < 1+w by linarith [hw.1]),
             mul_pos (show 0 < 1+u by linarith [hu.1]) (show 0 < 1-w by linarith [hw.2])]

theorem boost_inside (hu : inside u) (hw : inside w) : inside (boost w u) := by
  unfold inside boost
  rw [lt_div_iff₀ (boost_den hu hw), div_lt_iff₀ (boost_den hu hw)]
  constructor
  · nlinarith [mul_pos (show 0 < 1+u by linarith [hu.1]) (show 0 < 1-w by linarith [hw.2])]
  · nlinarith [mul_pos (show 0 < 1-u by linarith [hu.2]) (show 0 < 1+w by linarith [hw.1])]

theorem boost_odds (hu : inside u) (hw : inside w) :
    odds (boost w u) = odds u / odds w := by
  unfold boost odds
  have d := (boost_den hu hw).ne'
  have e : 1-w ≠ 0 := by linarith [hw.2]
  have a : 1-u ≠ 0 := by linarith [hu.2]
  have b : 1+w ≠ 0 := by linarith [hw.1]
  have z : 1-(u-w)/(1-u*w) ≠ 0 := by
    exact (sub_pos.mpr (boost_inside hu hw).2).ne'
  apply (div_eq_iff z).2
  field_simp
  ring

theorem boost_invariance (hu : inside u) (hv : inside v) (hw : inside w) :
    hit (boost w u) (boost w v) = hit u v := by
  have h := miss_ratio (boost_inside hu hw) (boost_inside hv hw)
  rw [boost_odds hu hw,boost_odds hv hw,div_div_div_cancel_right₀ (odds_pos hw).ne'] at h
  linarith [miss_ratio hu hv]

theorem time_from_stationary_phase (h : (u-v)*t/2 = 1) (h' : v < u) :
    t = 2/(u-v) := by
  apply (eq_div_iff (by linarith : u-v ≠ 0)).2
  linarith

theorem invert_record (ht : t ≠ 0) (h : (u-v)*t/2 = 1) (g : (u+v)*t/2 = m) :
    (m+1)/t = u ∧ (m-1)/t = v := by
  rw [div_eq_iff ht,div_eq_iff ht]
  constructor <;> linarith

theorem record_formula (hu : inside u) (hv : inside v) (ht : t ≠ 0)
    (h : (u-v)*t/2 = 1) (g : (u+v)*t/2 = m) :
    hit u v = 4*t/((t+1)^2-m^2) := by
  have hd : (1+u)*(1-v) ≠ 0 := (mul_pos (by linarith [hu.1]) (by linarith [hv.2])).ne'
  have he : (t+1)^2-m^2 = (1+u)*(1-v)*t^2 := by
    rw [show (t+1)^2-m^2=(t+1+m)*(t+1-m) by ring,
        show t+1+m=(1+u)*t by linarith, show t+1-m=(1-v)*t by linarith]
    ring
  rw [he]
  unfold hit
  have a : 1+u ≠ 0 := by linarith [hu.1]
  have b : 1-v ≠ 0 := by linarith [hv.2]
  field_simp
  linarith

theorem efficiency_identity (hu : inside u) (hv : inside v) (hw : inside w) (e : ℝ) :
    (e*hit u v)*(e*hit v w) = e*(e*hit u v + e*hit v w - e*hit u w) := by
  linear_combination e^2 * ordered_composition hu hv hw

theorem calibration (hu : inside u) (hv : inside v) (hw : inside w) (h : v < u)
    (g : w < v) (e : ℝ) (he : 0 < e) :
    (e*hit u v)*(e*hit v w)/(e*hit u v + e*hit v w - e*hit u w) = e := by
  have H := efficiency_identity hu hv hw e
  have hp : 0 < (e*hit u v)*(e*hit v w) :=
    mul_pos (mul_pos he (hit_pos hu hv h)) (mul_pos he (hit_pos hv hw g))
  have hn : e*hit u v + e*hit v w - e*hit u w ≠ 0 := by
    intro hz
    rw [hz,mul_zero] at H
    exact hp.ne' H
  exact (div_eq_iff hn).mpr H

theorem equal_gap_test :
    hit (1/2) 0 = 2/3 ∧ hit (1/4) (-(1/4)) = 16/25 ∧
    hit (1/2) (-(1/2)) = 8/9 := by norm_num [hit]

theorem unequal_speeds_same_hit :
    hit (1/2) 0 = hit (1/5) (-(1/3)) := by norm_num [hit]

theorem incoming_weight {a b c d : ℝ} (h : a+b=1) (g : c+d=1)
    (ha : a-b=u) (hc : c-d=v) : a*d = port u v := by
  unfold port
  rw [show a=(1+u)/2 by linarith, show d=(1-v)/2 by linarith]

theorem hit_order (hu : inside u) (hv : inside v) :
    0 < hit u v ↔ v < u := by
  have h : 0 < (1+u)*(1-v) := mul_pos (by linarith [hu.1]) (by linarith [hv.2])
  unfold hit
  rw [lt_div_iff₀ h]
  constructor <;> intro h1 <;> linarith

theorem odds_injective (hu : inside u) (hv : inside v) (h : odds u = odds v) :
    u = v := by
  unfold odds at h
  rw [div_eq_div_iff (by linarith [hu.2] : 1-u ≠ 0) (by linarith [hv.2] : 1-v ≠ 0)] at h
  linarith

theorem conserved_ratio (hu : inside u) (hv : inside v) (hx : inside x) (hy : inside y)
    (h : hit u v = hit x y) : odds v / odds u = odds y / odds x := by
  rw [← miss_ratio hu hv,← miss_ratio hx hy,h]

theorem common_shift (hu : inside u) (hv : inside v) (hx : inside x) (hy : inside y)
    (h : hit u v = hit x y) : odds x / odds u = odds y / odds v := by
  have e := conserved_ratio hu hv hx hy h
  rw [div_eq_div_iff (odds_pos hu).ne' (odds_pos hx).ne'] at e
  rw [div_eq_div_iff (odds_pos hu).ne' (odds_pos hv).ne']
  linarith

/- Only values on the chosen speed set are constrained. All ordered
comparisons involving its reference speed 0 suffice. -/
theorem only_boost (f : ℝ → ℝ) (hu : inside u) (hfu : inside (f u)) (hz : inside (f 0))
    (h : (0 < u → hit (f u) (f 0) = hit u 0) ∧
         (u < 0 → hit (f 0) (f u) = hit 0 u)) :
    f u = boost (-(f 0)) u := by
  have zero : inside 0 := by unfold inside; norm_num
  have hn : inside (-f 0) := by unfold inside; constructor <;> linarith [hz.1,hz.2]
  have hx : odds (f u) / odds u = odds (f 0) / odds 0 := by
    rcases lt_trichotomy u 0 with a | b | c
    · exact (common_shift zero hu hz hfu (h.2 a).symm).symm
    · rw [b]
    · exact common_shift hu zero hfu hz (h.1 c).symm
  apply odds_injective hfu (boost_inside hu hn)
  rw [boost_odds hu hn,show odds (-f 0) = (odds (f 0))⁻¹ by
    unfold odds
    rw [inv_div,sub_neg_eq_add, ← sub_eq_add_neg]]
  rw [show odds 0 = 1 by norm_num [odds],div_one,div_eq_iff (odds_pos hu).ne'] at hx
  rw [hx,div_inv_eq_mul,mul_comm]

theorem deadline_equivalence (h : v < u) (x : ℝ) :
    2/(u-v) < x ↔ 2 < x*(u-v) := by
  exact div_lt_iff₀ (by linarith : 0 < u-v)

theorem inverse_correction (hu : inside u) (hv : inside v) (h : v < u) (p : ℝ) :
    (p*hit u v)/hit u v = p := mul_div_cancel_right₀ _ (hit_pos hu hv h).ne'

theorem two_orientations (hu : inside u) (hv : inside v) (p : ℝ) (h : u ≠ v) :
    (if v < u then p*hit u v/hit u v else 0) +
    (if u < v then p*hit v u/hit v u else 0) = p := by
  rcases h.lt_or_gt with a | b
  · rw [ite_eq_right (not_lt_of_ge a.le), ite_eq_left a, zero_add, inverse_correction hv hu a]
  · rw [ite_eq_left b, ite_eq_right (not_lt_of_ge b.le), add_zero, inverse_correction hu hv b]

theorem tag_orthogonal {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (V : E → E) (hV : ∀ x y, ⟪V x, V y⟫ = ⟪x, y⟫)
    (e : E) {n : ℕ} (h : ∀ j : ℕ, 0 < j → j ≤ n → ⟪e, V^[j] e⟫ = 0)
    (i j : ℕ) (hij : i < j) (hj : j ≤ n) : ⟪V^[i] e, V^[j] e⟫ = 0 := by
  have cancel : ∀ k : ℕ, ∀ x y, ⟪V^[k] x, V^[k] y⟫ = ⟪x, y⟫ := by
    intro k
    induction k with
    | zero => intros; rfl
    | succ k ih =>
      intro x y
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply', hV, ih]
  have eq : V^[j] e = V^[i] (V^[j-i] e) := by
    rw [← Function.iterate_add_apply, Nat.add_sub_of_le hij.le]
  rw [eq, cancel]
  exact h _ (Nat.sub_pos_of_lt hij) (le_trans (Nat.sub_le j i) hj)

theorem boost_moves_right (hu : inside u) (hw : inside w) (h : w < 0) :
    u < boost w u := by
  unfold boost
  rw [lt_div_iff₀ (boost_den hu hw)]
  have p : 0 < (1-u)*(1+u) := mul_pos (by linarith [hu.2]) (by linarith [hu.1])
  nlinarith [mul_neg_of_neg_of_pos h p]

theorem boost_moves_left (hu : inside u) (hw : inside w) (h : 0 < w) :
    boost w u < u := by
  unfold boost
  rw [div_lt_iff₀ (boost_den hu hw)]
  have p : 0 < (1-u)*(1+u) := mul_pos (by linarith [hu.2]) (by linarith [hu.1])
  nlinarith [mul_pos h p]

theorem bounded_band_breaks_boost (hu : inside u) (hv : inside v) (hw : inside w)
    (hi : boost w u ≤ u) (lo : v ≤ boost w v) : w = 0 := by
  rcases lt_trichotomy w 0 with h | h | h
  · exact False.elim (not_lt_of_ge hi (boost_moves_right hu hw h))
  · exact h
  · exact False.elim (not_lt_of_ge lo (boost_moves_left hv hw h))

theorem no_band_relabelling (f : ℝ → ℝ) (hu : inside u) (hv : inside v)
    (hfu : inside (f u)) (hfv : inside (f v)) (hz : inside (f 0))
    (hi : f u ≤ u) (lo : v ≤ f v)
    (ha : 0 < u) (hb : v < 0)
    (hu0 : hit (f u) (f 0) = hit u 0) (hv0 : hit (f 0) (f v) = hit 0 v)
    (hx : inside x) (hfx : inside (f x))
    (h : (0 < x → hit (f x) (f 0) = hit x 0) ∧
         (x < 0 → hit (f 0) (f x) = hit 0 x)) : f x = x := by
  have hn : inside (-f 0) := by unfold inside; constructor <;> linarith [hz.1,hz.2]
  rw [only_boost f hu hfu hz ⟨fun _ => hu0,fun H => False.elim (by linarith)⟩] at hi
  rw [only_boost f hv hfv hz ⟨fun H => False.elim (by linarith),fun _ => hv0⟩] at lo
  rw [only_boost f hx hfx hz h,bounded_band_breaks_boost hu hv hn hi lo]
  simp [boost]

def correction (t m : ℝ) := ((t+1)^2-m^2)/(4*t)

theorem inverse_weight (hu : inside u) (hv : inside v) (ht : 0 < t)
    (h : (u-v)*t/2 = 1) (g : (u+v)*t/2 = m) :
    correction t m = (hit u v)⁻¹ := by
  rw [record_formula hu hv ht.ne' h g, inv_div]
  rfl

theorem correction_floor (ht : 1 ≤ t) (lo : 1-t ≤ m) (hi : m ≤ t-1) :
    1 ≤ correction t m := by
  have a : 0 < 4*t := by linarith
  unfold correction
  rw [le_div_iff₀ a]
  nlinarith [mul_nonneg (sub_nonneg.mpr hi) (sub_nonneg.mpr lo)]

theorem correction_cap (ht : 1 ≤ t) (hd : t ≤ x) :
    correction t m ≤ (x+1)^2/(4*x) := by
  unfold correction
  rw [div_le_div_iff₀ (by linarith : 0 < 4*t) (by linarith : 0 < 4*x)]
  have hx : 0 ≤ x := by linarith
  have h : 0 ≤ x*t-1 := by nlinarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hd) h, mul_nonneg hx (sq_nonneg m)]

theorem cap_attained (t : ℝ) : correction t 0 = (t+1)^2/(4*t) := by
  simp [correction]

theorem correction_recovers (hu : inside u) (hv : inside v) (ht : 0 < t)
    (h : (u-v)*t/2 = 1) (g : (u+v)*t/2 = m) (p : ℝ) :
    p*hit u v*correction t m = p := by
  have hc : v < u := by
    by_contra! hs
    have hz := mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hs) ht.le
    linarith
  rw [inverse_weight hu hv ht h g, ← div_eq_mul_inv, inverse_correction hu hv hc]

end

#print axioms odds_pos
#print axioms port_pos
#print axioms flux_over_weight
#print axioms flux_paid
#print axioms kernel_unique
#print axioms hit_pos
#print axioms miss_ratio
#print axioms hit_lt_one
#print axioms log_miss
#print axioms ordered_composition
#print axioms coordinate_unique
#print axioms boost_den
#print axioms boost_inside
#print axioms boost_odds
#print axioms boost_invariance
#print axioms time_from_stationary_phase
#print axioms invert_record
#print axioms record_formula
#print axioms efficiency_identity
#print axioms calibration
#print axioms equal_gap_test
#print axioms unequal_speeds_same_hit
#print axioms incoming_weight
#print axioms hit_order
#print axioms odds_injective
#print axioms conserved_ratio
#print axioms common_shift
#print axioms only_boost
#print axioms deadline_equivalence
#print axioms inverse_correction
#print axioms two_orientations
#print axioms tag_orthogonal
#print axioms boost_moves_right
#print axioms boost_moves_left
#print axioms bounded_band_breaks_boost
#print axioms no_band_relabelling
#print axioms inverse_weight
#print axioms correction_floor
#print axioms correction_cap
#print axioms cap_attained
#print axioms correction_recovers
end Record263
