import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A single-site change separates two positive resolutions of the identity.
The labels may be any disjoint finite families of real numbers. -/
namespace Slice320
noncomputable section
open scoped RealInnerProductSpace

variable {E F G ι κ : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [NormedAddCommGroup F] [InnerProductSpace ℝ F]
    [NormedAddCommGroup G] [InnerProductSpace ℝ G] [Fintype ι] [Fintype κ]

def Balanced (U : ι → E →ₗ[ℝ] F) : Prop :=
  ∀ z w : E, ∑ i, ⟪U i z, U i w⟫ = ⟪z, w⟫

def cost (U : ι → E →ₗ[ℝ] F) (t : ℝ) (u : E) (v : ι → E) : ℝ :=
  (∑ i, (⟪u - v i, u - v i⟫ + t * ⟪U i (v i), U i (v i)⟫)) -
    t / (1 + t) * ⟪u, u⟫

def remainder (t : ℝ) (x y : F) : ℝ :=
  ⟪x - y, x - y⟫ + t * ⟪y, y⟫ - t / (1 + t) * ⟪x, x⟫

theorem complete_square (x y : F) {t : ℝ} (h : 0 < 1+t) :
    remainder t x y =
    (1+t) * ⟪(x-y) - (t/(1+t)) • x, (x-y) - (t/(1+t)) • x⟫ := by
  unfold remainder
  simp only [inner_sub_left, inner_sub_right, real_inner_smul_left,
    real_inner_smul_right, real_inner_comm x y]
  field_simp
  ring

theorem remainder_nonneg (x y : F) {t : ℝ} (h : 0 < 1+t) :
    0 ≤ remainder t x y := by
  rw [complete_square x y h]
  exact mul_nonneg h.le real_inner_self_nonneg

theorem split_cost (U : ι → E →ₗ[ℝ] F) (hU : Balanced U) (t : ℝ)
    (u : E) (v : ι → E) [DecidableEq ι] :
    cost U t u v =
    ∑ i, (remainder t (U i u) (U i (v i)) +
      ∑ j ∈ Finset.univ.erase i, ⟪U j (u - v i), U j (u - v i)⟫) := by
  unfold cost
  rw [← hU u u, Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← hU (u - v i) (u - v i),
    ← Finset.add_sum_erase _ _ (Finset.mem_univ i)]
  unfold remainder
  rw [map_sub]
  ring

theorem cost_nonneg (U : ι → E →ₗ[ℝ] F) (hU : Balanced U)
    {t : ℝ} (h : 0 < 1+t) (u : E) (v : ι → E) : 0 ≤ cost U t u v := by
  classical
  rw [split_cost U hU]
  exact Finset.sum_nonneg fun _ _ => add_nonneg (remainder_nonneg _ _ h)
    (Finset.sum_nonneg fun _ _ => real_inner_self_nonneg)

theorem extract (U : ι → E →ₗ[ℝ] F) (hU : Balanced U) {t : ℝ}
    (h : 0 < 1+t) (u : E) (v : ι → E) (hz : cost U t u v = 0) (i : ι) :
    U i (u - v i) = (t/(1+t)) • U i u ∧
    ∀ j, j ≠ i → U j (u - v i) = 0 := by
  classical
  rw [split_cost U hU] at hz
  have hi := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ =>
    add_nonneg (remainder_nonneg (U i u) (U i (v i)) h)
      (Finset.sum_nonneg fun _ _ => real_inner_self_nonneg))).mp hz i (Finset.mem_univ i)
  have hn : 0 ≤ ∑ j ∈ Finset.univ.erase i, ⟪U j (u - v i), U j (u - v i)⟫ :=
    Finset.sum_nonneg fun _ _ => real_inner_self_nonneg
  have hp := remainder_nonneg (U i u) (U i (v i)) h
  constructor
  · have he : remainder t (U i u) (U i (v i)) = 0 := by linarith
    rw [complete_square _ _ h] at he
    rw [map_sub]
    exact sub_eq_zero.mp (inner_self_eq_zero.mp ((mul_eq_zero.mp he).resolve_left h.ne'))
  · intro j hj
    have he : ∑ k ∈ Finset.univ.erase i, ⟪U k (u - v i), U k (u - v i)⟫ = 0 := by
      linarith
    exact inner_self_eq_zero.mp ((Finset.sum_eq_zero_iff_of_nonneg
      (fun _ _ => real_inner_self_nonneg)).mp he j
        (Finset.mem_erase.mpr ⟨hj, Finset.mem_univ j⟩))

theorem single_component (U : ι → E →ₗ[ℝ] F) (hU : Balanced U) {t : ℝ}
    (h : 0 < 1+t) (u : E) (v : ι → E) (hz : cost U t u v = 0)
    (i : ι) (z : E) : ⟪u - v i, z⟫ = (t/(1+t)) * ⟪U i u, U i z⟫ := by
  obtain ⟨hs,ho⟩ := extract U hU h u v hz i
  rw [← hU (u - v i) z, Finset.sum_eq_single_of_mem i (Finset.mem_univ i)]
  · rw [hs, real_inner_smul_left]
  · intro j _ hj
    rw [ho j hj, inner_zero_left]

theorem retain (U : ι → E →ₗ[ℝ] F) (hU : Balanced U) {t : ℝ}
    (h : 0 < 1+t) (u : E) (v : ι → E) (hz : cost U t u v = 0) (z : E) :
    ∑ i, ⟪u - v i, z⟫ = t/(1+t) * ⟪u, z⟫ := by
  simp_rw [single_component U hU h u v hz]
  rw [← Finset.mul_sum, hU u z]

theorem weighted (U : ι → E →ₗ[ℝ] F) (hU : Balanced U) {t : ℝ}
    (h : 0 < 1+t) (u : E) (v : ι → E) (hz : cost U t u v = 0)
    (x : ι → ℝ) (i : ι) (z : E) :
    ∑ j, x j * ⟪U j (u - v i), U j z⟫ = x i * ⟪u - v i, z⟫ := by
  obtain ⟨hs,ho⟩ := extract U hU h u v hz i
  rw [Finset.sum_eq_single_of_mem i (Finset.mem_univ i)]
  · rw [hs, real_inner_smul_left, single_component U hU h u v hz]
  · intro j _ hj
    rw [ho j hj, inner_zero_left, mul_zero]

/-- Two disjoint label alphabets with the same compressed first moment
cannot both have zero finite-contrast cost for a nonzero detector. -/
theorem disjoint_test (U : ι → E →ₗ[ℝ] F) (V : κ → E →ₗ[ℝ] G)
    (hU : Balanced U) (hV : Balanced V) (x : ι → ℝ) (y : κ → ℝ)
    (sep : ∀ i j, x i ≠ y j)
    (matchMean : ∀ z w : E,
      ∑ i, x i * ⟪U i z, U i w⟫ = ∑ j, y j * ⟪V j z, V j w⟫)
    {t : ℝ} (h : 0 < 1+t) (hn : t ≠ 0) (u : E) (hu : u ≠ 0)
    (v : ι → E) (w : κ → E) :
    0 < cost U t u v + cost V t u w := by
  have a := cost_nonneg U hU h u v
  have b := cost_nonneg V hV h u w
  have ha : t/(1+t) ≠ 0 := div_ne_zero hn h.ne'
  by_contra! hz
  have hv : cost U t u v = 0 := by linarith
  have hw : cost V t u w = 0 := by linarith
  have orth (i : ι) (j : κ) : ⟪u - w j, u - v i⟫ = 0 := by
    have he := matchMean (u - v i) (u - w j)
    rw [weighted U hU h u v hv x i (u - w j),
        real_inner_comm (u - w j) (u - v i)] at he
    simp_rw [real_inner_comm (V _ (u - w j)) (V _ (u - v i))] at he
    rw [weighted V hV h u w hw y j (u - v i)] at he
    exact (mul_eq_zero.mp (show (x i - y j) * ⟪u - w j, u - v i⟫ = 0 by
      rw [sub_mul, he, sub_self])).resolve_left (sub_ne_zero.mpr (sep i j))
  have one (i : ι) : ⟪u - v i, u⟫ = 0 := by
    have he := retain V hV h u w hw (u - v i)
    rw [Finset.sum_eq_zero (fun j _ => orth i j)] at he
    rw [real_inner_comm]
    exact (mul_eq_zero.mp he.symm).resolve_left ha
  have he := retain U hU h u v hv u
  rw [Finset.sum_eq_zero (fun i _ => one i)] at he
  exact hu (inner_self_eq_zero.mp ((mul_eq_zero.mp he.symm).resolve_left ha))

/-- v i is the response to force u with just the i-th contribution reweighted. -/
def Response (U : ι → E →ₗ[ℝ] F) (t : ℝ) (u : E) (v : ι → E) : Prop :=
  ∀ i (z : E), ⟪v i, z⟫ + t * ⟪U i (v i), U i z⟫ = ⟪u, z⟫

def deficit {α : Type*} [Fintype α] (t : ℝ) (u : E) (v : α → E) : ℝ :=
  (∑ i, ⟪u, u - v i⟫) - t/(1+t) * ⟪u, u⟫

theorem cost_response (U : ι → E →ₗ[ℝ] F) (t : ℝ) (u : E) (v : ι → E)
    (h : Response U t u v) : cost U t u v = deficit t u v := by
  unfold cost deficit
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  have hi := h i (v i)
  simp only [inner_sub_left, inner_sub_right, real_inner_comm u (v i)]
  linarith

theorem response_separation (U : ι → E →ₗ[ℝ] F) (V : κ → E →ₗ[ℝ] G)
    (hU : Balanced U) (hV : Balanced V) (x : ι → ℝ) (y : κ → ℝ)
    (sep : ∀ i j, x i ≠ y j)
    (matchMean : ∀ z w : E,
      ∑ i, x i * ⟪U i z, U i w⟫ = ∑ j, y j * ⟪V j z, V j w⟫)
    {t : ℝ} (h : 0 < 1+t) (hn : t ≠ 0) (u : E) (hu : u ≠ 0)
    (v : ι → E) (w : κ → E) (hv : Response U t u v) (hw : Response V t u w) :
    0 < deficit t u v + deficit t u w := by
  rw [← cost_response U t u v hv, ← cost_response V t u w hw]
  exact disjoint_test U V hU hV x y sep matchMean h hn u hu v w

variable {σ : Type*} [Fintype σ]

def driven (U : ι → E →ₗ[ℝ] F) (r : σ → ι → ℝ) (u : E) (v : σ → E) : Prop :=
  ∀ s (z : E), ∑ i, (r s i)⁻¹ * ⟪U i (v s), U i z⟫ = ⟪u,z⟫

def loss (U : ι → E →ₗ[ℝ] F) (r : σ → ι → ℝ) (u : E) (v : σ → E) : ℝ :=
  ∑ s, ((∑ i, r s i * ⟪U i u, U i u⟫) - ⟪u, v s⟫)

def residual (r : ℝ) (p q : F) : ℝ :=
  r⁻¹ * ⟪q - r • p, q - r • p⟫

theorem residual_expand (p q : F) {r : ℝ} (h : 0 < r) :
    residual r p q = r * ⟪p, p⟫ - 2 * ⟪p, q⟫ + r⁻¹ * ⟪q, q⟫ := by
  unfold residual
  simp only [inner_sub_left, inner_sub_right, real_inner_smul_left, real_inner_smul_right,
    real_inner_comm p q]
  field_simp
  ring

theorem residual_positive (p q : F) {r : ℝ} (h : 0 < r) : 0 ≤ residual r p q :=
  mul_nonneg (inv_pos.mpr h).le real_inner_self_nonneg

theorem loss_squares (U : ι → E →ₗ[ℝ] F) (hU : Balanced U)
    (r : σ → ι → ℝ) (hr : ∀ s i, 0 < r s i) (u : E) (v : σ → E)
    (hv : driven U r u v) :
    loss U r u v = ∑ s, ∑ i, residual (r s i) (U i u) (U i (v s)) := by
  unfold loss
  refine Finset.sum_congr rfl fun s _ => ?_
  simp_rw [fun i => residual_expand (U i u) (U i (v s)) (hr s i)]
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
    hU u (v s), hv s (v s)]
  ring

theorem calibrated_loss (U : ι → E →ₗ[ℝ] F) (hU : Balanced U)
    (r : σ → ι → ℝ) (u : E) (v : σ → E)
    (hc : ∀ i, ∑ s, r s i = (Fintype.card σ : ℝ)) :
    loss U r u v = ∑ s, ⟪u, u - v s⟫ := by
  unfold loss
  simp_rw [inner_sub_right]
  rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, Finset.sum_comm]
  simp_rw [← Finset.sum_mul, hc]
  rw [← Finset.mul_sum, hU u u, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]

theorem loss_nonneg (U : ι → E →ₗ[ℝ] F) (hU : Balanced U)
    (r : σ → ι → ℝ) (hr : ∀ s i, 0 < r s i) (u : E) (v : σ → E)
    (hv : driven U r u v) : 0 ≤ loss U r u v := by
  rw [loss_squares U hU r hr u v hv]
  exact Finset.sum_nonneg fun s _ => Finset.sum_nonneg fun i _ =>
    residual_positive _ _ (hr s i)

theorem zero_loss (U : ι → E →ₗ[ℝ] F) (hU : Balanced U)
    (r : σ → ι → ℝ) (hr : ∀ s i, 0 < r s i) (u : E) (v : σ → E)
    (hv : driven U r u v) (hz : loss U r u v = 0) (s : σ) (i : ι) :
    U i (v s) = r s i • U i u := by
  rw [loss_squares U hU r hr u v hv] at hz
  have he := (Finset.sum_eq_zero_iff_of_nonneg (fun s _ => Finset.sum_nonneg
    fun i _ => residual_positive (U i u) (U i (v s)) (hr s i))).mp hz s (Finset.mem_univ s)
  have hi := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ =>
    residual_positive (U i u) (U i (v s)) (hr s i))).mp he i (Finset.mem_univ i)
  unfold residual at hi
  exact sub_eq_zero.mp (inner_self_eq_zero.mp
    ((mul_eq_zero.mp hi).resolve_left (inv_pos.mpr (hr s i)).ne'))

def readable [DecidableEq ι] (r : σ → ι → ℝ) : Prop :=
  ∃ a : ι → σ → ℝ, ∀ i j, ∑ s, a i s * r s j = if i = j then 1 else 0

omit [Fintype ι] in
theorem orthogonal_readable [DecidableEq ι] (f : σ → ι → ℝ)
    (r : σ → ι → ℝ) (hr : ∀ s j, r s j = 1 + f s j)
    (a : ℝ) (ha : a ≠ 0) (hb : ∀ i, ∑ s, f s i = 0)
    (hc : ∀ i j, ∑ s, f s i * f s j = if i = j then a else 0) :
    readable r := by
  refine ⟨fun i s => a⁻¹ * f s i, fun i j => ?_⟩
  simp_rw [mul_assoc]
  rw [← Finset.mul_sum]
  have hx (s : σ) : f s i * r s j = f s i + f s i * f s j := by
    rw [hr, mul_add, mul_one]
  simp_rw [hx]
  rw [Finset.sum_add_distrib, hb, hc, zero_add]
  split
  · exact inv_mul_cancel₀ ha
  · exact mul_zero _

theorem encode_slice [DecidableEq ι] (U : ι → E →ₗ[ℝ] F) (hU : Balanced U)
    (r : σ → ι → ℝ) (hr : ∀ s i, 0 < r s i) (hd : readable r)
    (u : E) (v : σ → E) (hv : driven U r u v) (hz : loss U r u v = 0) :
    ∃ p : ι → E, cost U 1 u p = 0 := by
  obtain ⟨a,ha⟩ := hd
  let g : ι → E := fun i => ∑ s, a i s • v s
  have hg (i j : ι) : U j (g i) = if i = j then U j u else 0 := by
    unfold g
    simp_rw [map_sum, map_smul, fun s => zero_loss U hU r hr u v hv hz s j, smul_smul]
    rw [← Finset.sum_smul, ha i j]
    split <;> simp
  let p : ι → E := fun i => u - (1/(1+1):ℝ) • g i
  refine ⟨p, ?_⟩
  rw [split_cost U hU]
  refine Finset.sum_eq_zero fun i _ => ?_
  have zw (c d : ℝ) (h₁ : c=0) (h₂ : d=0) : c+d=0 := by rw [h₁,h₂,add_zero]
  apply zw
  · rw [complete_square _ _ (by norm_num : (0:ℝ) < 1+1)]
    simp [p, map_sub, map_smul, hg i i]
  · refine Finset.sum_eq_zero fun j hj => ?_
    have hji := (Finset.mem_erase.mp hj).1
    simp [p, map_smul, hg i j, Ne.symm hji]

/-- Observable summed compliance deficit for two independent positive profiles
with readable columns, each column calibrated to have mean one. -/
theorem two_profiles [DecidableEq ι] [DecidableEq κ]
    (U : ι → E →ₗ[ℝ] F) (V : κ → E →ₗ[ℝ] G)
    (hU : Balanced U) (hV : Balanced V) (x : ι → ℝ) (y : κ → ℝ)
    (sep : ∀ i j, x i ≠ y j)
    (matchMean : ∀ z w : E,
      ∑ i, x i * ⟪U i z, U i w⟫ = ∑ j, y j * ⟪V j z, V j w⟫)
    (r : σ → ι → ℝ) (p : σ → κ → ℝ)
    (hr : ∀ s i, 0 < r s i) (hp : ∀ s j, 0 < p s j)
    (cr : ∀ i, ∑ s, r s i = (Fintype.card σ : ℝ))
    (cp : ∀ j, ∑ s, p s j = (Fintype.card σ : ℝ))
    (dr : readable r) (dp : readable p) (u : E) (hu : u ≠ 0)
    (v w : σ → E) (hv : driven U r u v) (hw : driven V p u w) :
    0 < (∑ s, ⟪u, u - v s⟫) + ∑ s, ⟪u, u - w s⟫ := by
  rw [← calibrated_loss U hU r u v cr, ← calibrated_loss V hV p u w cp]
  have a := loss_nonneg U hU r hr u v hv
  have b := loss_nonneg V hV p hp u w hw
  by_contra! hn
  obtain ⟨g,hg⟩ := encode_slice U hU r hr dr u v hv (by linarith)
  obtain ⟨k,hk⟩ := encode_slice V hV p hp dp u w hw (by linarith)
  have h := disjoint_test U V hU hV x y sep matchMean
    (by norm_num : (0:ℝ) < 1+1) one_ne_zero u hu g k
  linarith

end

#print axioms complete_square
#print axioms remainder_nonneg
#print axioms split_cost
#print axioms cost_nonneg
#print axioms extract
#print axioms single_component
#print axioms retain
#print axioms weighted
#print axioms disjoint_test
#print axioms cost_response
#print axioms response_separation
#print axioms residual_expand
#print axioms residual_positive
#print axioms loss_squares
#print axioms calibrated_loss
#print axioms loss_nonneg
#print axioms zero_loss
#print axioms orthogonal_readable
#print axioms encode_slice
#print axioms two_profiles

end Slice320
