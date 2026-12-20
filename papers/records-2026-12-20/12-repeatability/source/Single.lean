import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Convex.Slope
import Mathlib.Topology.Algebra.Order.Field
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith

/- Single-carrier spectral test, real scalar part.
   The physical inputs include the channel assignment, sign continuity,
   and (for the secant method) the convex energy and support estimates. -/
namespace OneSource
open Filter Set
open scoped Topology

/-- The initial energy is E. Along an admissible path r gives the energy
    retained by the parent branch and d gives the two daughters' total cost. -/
theorem exact_split {E : ℝ} {r d : ℝ → ℝ}
    (hr : ContinuousOn r (Icc 0 1)) (hd : ContinuousOn d (Icc 0 1))
    (start : r 0 = E) (cost : 0 < d 0) (surplus : d 1 < E - r 1) :
    ∃ t ∈ Ioo (0 : ℝ) 1, r t + d t = E := by
  apply intermediate_value_Ioo' (show (0:ℝ) ≤ 1 by norm_num) (hr.add hd)
  change r 1 + d 1 < E ∧ E < r 0 + d 0
  constructor <;> linarith

/-- No exact event on this path precludes a strictly positive endpoint surplus. -/
theorem no_excess {E : ℝ} {r d : ℝ → ℝ}
    (hr : ContinuousOn r (Icc 0 1)) (hd : ContinuousOn d (Icc 0 1))
    (start : r 0 = E) (cost : 0 < d 0)
    (safe : ¬ ∃ t ∈ Ioo (0 : ℝ) 1, r t + d t = E) :
    E - r 1 ≤ d 1 :=
  le_of_not_gt (fun h => safe (exact_split hr hd start cost h))

/-- A direct route if the increment limit is already available.
    The absence of a split is only required at arbitrarily large P. -/
theorem increment_limit {E : ℝ → ℝ} {r : ℝ → ℝ → ℝ} {d : ℝ → ℝ} {v : ℝ}
    (hd : ContinuousOn d (Icc 0 1)) (cost : 0 < d 0)
    (lim : Tendsto (fun P => E P - r P 1) atTop (𝓝 v))
    (ok : ∃ᶠ P in atTop, ContinuousOn (r P) (Icc 0 1) ∧ r P 0 = E P ∧
      ¬ ∃ t ∈ Ioo (0 : ℝ) 1, r P t + d t = E P) :
    v ≤ d 1 := by
  apply le_of_tendsto_of_frequently lim
  exact ok.mono fun _ h => no_excess h.1 hd h.2.1 cost h.2.2

/-- A convex recoil profile evaluated at t = 0, 1, T. -/
theorem secant {f : ℝ → ℝ} {T : ℝ}
    (hf : ConvexOn ℝ univ f) (hT : 1 ≤ T) :
    f 0 - f T ≤ T * (f 0 - f 1) := by
  rcases hT.eq_or_lt with e|lt
  · rw [← e, one_mul]
  · have hs := hf.slope_mono_adjacent (mem_univ 0) (mem_univ T) zero_lt_one lt
    rw [sub_zero, div_one, le_div_iff₀ (sub_pos.mpr lt)] at hs
    linarith

/-- For f(t)=F(Pn-tk), a=h(n), b=h(n-εk), the two support error
    bounds and no endpoint surplus suffice for a finite-P estimate. -/
theorem support_bound {f : ℝ → ℝ} {P ε a b M D : ℝ}
    (hp : 0 < P) (large : 1 ≤ P*ε)
    (hf : ConvexOn ℝ univ f) (lo : P*a-M ≤ f 0)
    (hi : f (P*ε) ≤ P*b+M) (endpoint : f 0 - f 1 ≤ D) :
    a - b ≤ D*ε + 2*M/P := by
  have h := (secant hf large).trans
    (mul_le_mul_of_nonneg_left endpoint (by linarith : 0 ≤ P*ε))
  rw [add_comm (D*ε), ← sub_le_iff_le_add, le_div_iff₀ hp]
  linarith

/-- Endpoint inequalities alone suffice, even when a threshold equality
    is allowed. Here h(ε) denotes h_W(n-εk) and v is the projected
    derivative v·k. No increment limit for F is assumed. -/
theorem endpoint_limit {f : ℝ → ℝ → ℝ} {h : ℝ → ℝ} {M v D : ℝ}
    (der : Tendsto (fun ε => (h 0-h ε)/ε) (𝓝[>] (0:ℝ)) (𝓝 v))
    (ok : ∃ᶠ P in atTop, ConvexOn ℝ univ (f P) ∧
      P*h 0-M ≤ f P 0 ∧ (∀ ε : ℝ, 0 < ε → f P (P*ε) ≤ P*h ε+M) ∧
      f P 0 - f P 1 ≤ D) :
    v ≤ D := by
  apply le_of_tendsto der
  have pos : ∀ᶠ ε in 𝓝[>] (0:ℝ), 0 < ε := self_mem_nhdsWithin
  refine pos.mono fun ε he => (div_le_iff₀ he).mpr ?_
  have l0 : Tendsto (fun P : ℝ => 2*M/P) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_id
  have l : Tendsto (fun P : ℝ => D*ε + 2*M/P) atTop (𝓝 (D*ε)) := by
    simpa only [add_zero] using (tendsto_const_nhds (x := D*ε)).add l0
  apply ge_of_tendsto_of_frequently l
  refine (ok.and_eventually (eventually_ge_atTop (1/ε))).mono ?_
  rintro P ⟨⟨cv,lo,hi,ep⟩,hp⟩
  exact support_bound (lt_of_lt_of_le (one_div_pos.mpr he) hp)
    ((div_le_iff₀ he).mp hp) cv lo (hi ε he) ep

/-- The secant proof needs no separate limit assumption about F.
    Here h(ε) denotes h_W(n-εk), and v is the projected derivative v·k.
    The admissible path r may differ from the straight recoil profile f
    in the interior, as long as the two endpoints agree. -/
theorem front_pair {f r : ℝ → ℝ → ℝ} {h d : ℝ → ℝ} {M v : ℝ}
    (hd : ContinuousOn d (Icc 0 1)) (cost : 0 < d 0)
    (der : Tendsto (fun ε => (h 0-h ε)/ε) (𝓝[>] (0:ℝ)) (𝓝 v))
    (ok : ∃ᶠ P in atTop, ConvexOn ℝ univ (f P) ∧
      P*h 0-M ≤ f P 0 ∧ (∀ ε : ℝ, 0 < ε → f P (P*ε) ≤ P*h ε+M) ∧
      ContinuousOn (r P) (Icc 0 1) ∧ r P 0 = f P 0 ∧ r P 1 = f P 1 ∧
      ¬ ∃ t ∈ Ioo (0 : ℝ) 1, r P t + d t = f P 0) :
    v ≤ d 1 := by
  apply endpoint_limit (f := f) (M := M) der
  refine ok.mono ?_
  rintro P ⟨cv,lo,hi,hr,h0,h1,safe⟩
  refine ⟨cv,lo,hi,?_⟩
  rw [← h1]
  exact no_excess hr hd h0 cost safe

/-- Collinear finite test. The half-momentum moving daughter costs at most
    bP/2+M, the stationary partner at most M. Reverse orientation for
    an antiparticle test, with a and b denoting the reversed slopes. -/
theorem finite_slope_gap {r d : ℝ → ℝ} {P a b M : ℝ}
    (hp : 0 < P)
    (hr : ContinuousOn r (Icc 0 1)) (hd : ContinuousOn d (Icc 0 1))
    (cost : 0 < d 0) (safe : ¬ ∃ t ∈ Ioo (0 : ℝ) 1, r t + d t = r 0)
    (lo : a*P-M ≤ r 0) (hi : r 1 ≤ a*P/2+M)
    (pair : d 1 ≤ b*P/2+2*M) :
    a-b ≤ 8*M/P := by
  apply (le_div_iff₀ hp).mpr
  linarith [no_excess hr hd rfl cost safe]

#print axioms exact_split
#print axioms no_excess
#print axioms increment_limit
#print axioms secant
#print axioms support_bound
#print axioms endpoint_limit
#print axioms front_pair
#print axioms finite_slope_gap
end OneSource
