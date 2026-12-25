import Edge
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.MeanValue

open scoped RealInnerProductSpace Topology
open Filter Set Orbit
noncomputable section
namespace Work
set_option maxHeartbeats 1400000

theorem second (f g : ℝ → ℝ) (c : ℝ)
    (first : ∀ t, HasDerivAt f (g t) t) (flat : g 0=0)
    (next : HasDerivAt g c 0)
    (low : ∀ᶠ t in 𝓝[>] (0:ℝ), f 0 ≤ f t) :
    0 ≤ c := by
  by_contra! hc
  have h1 : ∀ᶠ t in 𝓝[>] (0:ℝ), t⁻¹*g t < 0 := by
    simpa only [zero_add,flat,sub_zero,smul_eq_mul] using
      (next.tendsto_slope_zero_right.eventually (gt_mem_nhds hc))
  obtain ⟨b,hb,all⟩ := mem_nhdsGT_iff_exists_Ioo_subset.mp (h1.and low)
  change 0 < b at hb
  have hp : 0 < b/2 := by linarith
  have hq : b/2 < b := by linarith
  have l : f 0 ≤ f (b/2) := (all (show b/2 ∈ Ioo 0 b from ⟨hp,hq⟩)).2
  have cont : Continuous f := continuous_iff_continuousAt.mpr fun t => (first t).continuousAt
  obtain ⟨t,ht,k⟩ := exists_hasDerivAt_eq_slope f g hp cont.continuousOn (fun t _ => first t)
  have ng : t⁻¹ * g t < 0 := (all (show t ∈ Ioo 0 b from ⟨ht.1,lt_trans ht.2 hq⟩)).1
  rw [k] at ng
  exact (not_le.mpr ng) (mul_nonneg (inv_nonneg.mpr ht.1.le)
    (div_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr hp.le)))

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

structure Trial (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℝ E] where
  K : Op E
  sym : ∀ u v, ⟪u,K v⟫ = ⟪v,K u⟫
  inv : ∀ u, K (K u) = u
  F : E → ℝ
  G : E → E
  work : ∀ x v t, HasDerivAt (fun s : ℝ => F (x+s • v)) ⟪v,K (G (x+t • v))⟫ t
  A : E → Op E
  deriv : ∀ x, HasFDerivAt G (A x) x
  cont : Continuous A
  grad : ∀ x u v, ⟪u,K (A x v)⟫ = ⟪v,K (A x u)⟫
  flux : ∀ x, ⟪G x,K (G x)⟫ = ⟪x,K x⟫
  price : ℝ
  cheap : price < 1
  compare : ∀ x v, ∃ C : ℝ, ∀ᶠ t in 𝓝[>] (0:ℝ),
    2*F x ≤ F (x+t • v) + F (x+t • (-v)) + (price*|⟪v,K v⟫|)*t^2 + C*t^4

variable (P : Trial E)
theorem slope (x v : E) :
    HasDerivAt (fun t : ℝ => ⟪v,P.K (P.G (x+t • v))⟫) ⟪v,P.K (P.A x v)⟫ 0 := by
  have h := launch x v
  have hx : HasFDerivAt P.G (P.A x) (x + (0:ℝ) • v) := by simpa using P.deriv x
  have b := hx.comp_hasDerivAt 0 h
  have c := (hasDerivAt_const (0:ℝ) v).inner ℝ (P.K.hasFDerivAt.comp_hasDerivAt 0 b)
  simp only [inner_zero_left, add_zero] at c
  exact c

theorem stable (x v : E) : -P.price * |⟪v,P.K v⟫| ≤ ⟪v,P.K (P.A x v)⟫ := by
  obtain ⟨C,h⟩ := P.compare x v
  let B := P.price*|⟪v,P.K v⟫|
  let f := fun t : ℝ => P.F (x+t • v) + P.F (x+t • (-v)) + B*t^2 + C*t^4
  let g := fun t : ℝ => ⟪v,P.K (P.G (x+t • v))⟫ +
    ⟪-v,P.K (P.G (x+t • (-v)))⟫ + (2*B)*t + (4*C)*t^3
  have first (t : ℝ) : HasDerivAt f (g t) t := by
    have h4 : HasDerivAt (fun y => C*y^4) (4*C*t^3) t := by
      convert ((hasDerivAt_id' t).pow 4).const_mul C using 1
      norm_num
      ring
    have h2 : HasDerivAt (fun y => B*y^2) (2*B*t) t := by
      convert ((hasDerivAt_id' t).pow 2).const_mul B using 1
      norm_num
      ring
    exact (((P.work x v t).add (P.work x (-v) t)).add h2).add h4
  have next : HasDerivAt g (2*⟪v,P.K (P.A x v)⟫ + 2*B) 0 := by
    have h3 : HasDerivAt (fun y => 4*C*y^3) 0 (0:ℝ) := by
      simpa using ((hasDerivAt_id' (0:ℝ)).pow 3).const_mul (4*C)
    have h2 : HasDerivAt (fun y => 2*B*y) (2*B) (0:ℝ) := by
      simpa using (hasDerivAt_id' (0:ℝ)).const_mul (2*B)
    simpa only [g,Pi.add_def,map_neg,inner_neg_left,inner_neg_right,neg_neg, add_zero,two_mul]
      using ((((slope P x v).add (slope P x (-v))).add h2).add h3)
  have flat : g 0=0 := by simp [g,inner_neg_left]
  have low : ∀ᶠ t in 𝓝[>] (0:ℝ), f 0 ≤ f t := by
    filter_upwards [h] with t ht
    simpa [f,two_mul] using ht
  have z := second f g _ first flat next low
  unfold B at z
  linarith

def law : Law E :=
  ⟨P.K,P.sym,P.inv,P.G,P.A,P.deriv,P.cont,P.grad,P.flux,P.price,P.cheap,stable P⟩

theorem from_work (x v : E) : P.A x (P.A x v) = v := Edge.rigid (law P) x v

end Work
#print axioms Work.second
#print axioms Work.slope
#print axioms Work.stable
#print axioms Work.from_work
