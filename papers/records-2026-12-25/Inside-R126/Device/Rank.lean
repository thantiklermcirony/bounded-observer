import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

namespace Rank
open Real ComplexConjugate
open scoped InnerProductSpace
noncomputable section
variable {E ι κ γ : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

/- Work in any ambient complex Hilbert space, allowing unused levels.
   The matched vectors are normalized products. The two overlap assumptions
   below are exactly what the finite witness uses. -/

variable {s : Finset ι} {z w : ι → E}

def matchP (s : Finset ι) (z : ι → E) (x : E) : E :=
  ∑ i ∈ s, ⟪z i,x⟫_ℂ • z i
def total (s : Finset ι) (z : ι → E) : E := ∑ i ∈ s, z i
def amp (s : Finset ι) (z : ι → E) (x : E) := ⟪total s z,x⟫_ℂ
def corner (s : Finset ι) (z : ι → E) (x : E) : E :=
  (amp s z x / (s.card : ℂ)) • total s z

structure Frame (s : Finset ι) (z : ι → E) : Prop where
  unit : ∀ i ∈ s, ⟪z i,z i⟫_ℂ = 1
  distinct : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ⟪z i,z j⟫_ℂ = 0

def Flat (s : Finset ι) (z w : ι → E) : Prop :=
  ∀ i ∈ s, ∀ j ∈ s, ⟪z i,w j⟫_ℂ = 1 / (s.card : ℂ)

theorem flat_swap (h : Flat s z w) : Flat s w z := by
  intro j hj i hi
  rw [← inner_conj_symm, h i hi j hj, map_div₀, map_one, map_natCast]

theorem flat_product {a b : ℂ} {d : ℝ}
    (p : ‖a‖^2 = 1/d) (h : b = conj a) : a*b = 1/(d:ℂ) := by
  rw [h,Complex.mul_conj,Complex.normSq_eq_norm_sq,p]
  push_cast
  rfl

theorem pair_inner (h : Frame s z) {i : ι} (hi : i ∈ s) (x : E) :
    ⟪z i,matchP s z x⟫_ℂ = ⟪z i,x⟫_ℂ := by
  unfold matchP
  rw [inner_sum,Finset.sum_eq_single_of_mem i hi]
  · rw [inner_smul_right,h.unit i hi,mul_one]
  · intro j hj hji
    rw [inner_smul_right, h.distinct i hi j hj (Ne.symm hji),mul_zero]

theorem repeat_projection (h : Frame s z) (x : E) :
    matchP s z (matchP s z x) = matchP s z x := by
  unfold matchP
  apply Finset.sum_congr rfl
  intro i hi
  rw [← matchP, pair_inner h hi]

theorem symmetric (s : Finset ι) (z : ι → E) (x y : E) :
    ⟪matchP s z x,y⟫_ℂ = ⟪x,matchP s z y⟫_ℂ := by
  unfold matchP
  rw [sum_inner,inner_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [inner_smul_left, inner_smul_right, inner_conj_symm, mul_comm]

theorem project_difference (s : Finset ι) (z : ι → E) (x y : E) :
    matchP s z (x-y) = matchP s z x - matchP s z y := by
  simp only [matchP,inner_sub_right,sub_smul,Finset.sum_sub_distrib]

theorem diagonal_norm (h : Frame s z) (x : E) :
    ⟪matchP s z x,x⟫_ℂ = ↑(‖matchP s z x‖^2) := by
  rw [symmetric,← repeat_projection h x,← symmetric,repeat_projection h,
      inner_self_eq_norm_sq_to_K]
  push_cast
  rfl

theorem total_coeff (h : Frame s z) {i : ι} (hi : i ∈ s) :
    ⟪z i,total s z⟫_ℂ = 1 := by
  rw [total,inner_sum, Finset.sum_eq_single_of_mem i hi,h.unit i hi]
  exact fun j hj hji => h.distinct i hi j hj (Ne.symm hji)

theorem total_norm (h : Frame s z) : ‖total s z‖^2 = (s.card : ℝ) := by
  have e : ⟪total s z,total s z⟫_ℂ = (s.card : ℂ) := by
    conv_lhs => lhs; rw [total]
    rw [sum_inner]
    calc
      _ = ∑ _i ∈ s, (1:ℂ) := Finset.sum_congr rfl (fun _ hi => total_coeff h hi)
      _ = _ := by simp
  rw [inner_self_eq_norm_sq_to_K] at e
  apply Complex.ofReal_injective
  push_cast
  exact e

theorem cross_coeff (h : Flat s z w) {i : ι} (hi : i ∈ s) (x : E) :
    ⟪z i,matchP s w x⟫_ℂ = amp s w x / (s.card:ℂ) := by
  rw [matchP, inner_sum, amp, total, sum_inner, Finset.sum_div]
  apply Finset.sum_congr rfl
  intro j hj
  rw [inner_smul_right,h i hi j hj,mul_one_div]

theorem total_common (hz : Frame s z) (hw : Frame s w)
    (h : Flat s z w) (hs : 0 < s.card) : total s z = total s w := by
  have e : ⟪total s z,total s w⟫_ℂ = (s.card : ℂ) := by
    rw [total,total,sum_inner]
    have hh : (s.card : ℂ) ≠ 0 := by exact_mod_cast hs.ne'
    calc
      _ = ∑ _i ∈ s, (1:ℂ) := by
        apply Finset.sum_congr rfl
        intro i hi
        rw [inner_sum, Finset.sum_congr (s₁:=s) (s₂:=s)
          (g:=fun _ => 1 / (s.card : ℂ)) rfl (fun j hj => h i hi j hj)]
        rw [Finset.sum_const,nsmul_eq_mul,mul_one_div,div_self hh]
      _ = _ := by simp
  have d := norm_sub_sq (𝕜:=ℂ) (total s z) (total s w)
  rw [total_norm hz, total_norm hw,e] at d
  simp at d
  exact sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp (by linarith)))

theorem product_corner (hz : Frame s z) (hw : Frame s w)
    (h : Flat s z w) (hs : 0 < s.card) (x : E) :
    matchP s z (matchP s w x) = corner s z x := by
  rw [matchP,corner,amp]
  rw [total, Finset.smul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  rw [cross_coeff h hi, amp, ← total_common hz hw h hs, total]

theorem commute (hz : Frame s z) (hw : Frame s w)
    (h : Flat s z w) (hs : 0 < s.card) (x : E) :
    matchP s z (matchP s w x) = matchP s w (matchP s z x) := by
  rw [product_corner hz hw h hs, product_corner hw hz (flat_swap h) hs]
  unfold corner amp
  rw [total_common hz hw h hs]

theorem corner_norm (hz : Frame s z) (hs : 0 < s.card) (x : E) :
    ‖corner s z x‖^2 = ‖amp s z x‖^2 / (s.card : ℝ) := by
  have p : 0 < (s.card : ℝ) := by exact_mod_cast hs
  rw [corner, norm_smul, norm_div, mul_pow, total_norm hz, Complex.norm_natCast]
  field_simp

theorem pythagoras (hz : Frame s z) (x : E) :
    ‖x - matchP s z x‖^2 = ‖x‖^2 - ‖matchP s z x‖^2 := by
  rw [norm_sub_sq (𝕜:=ℂ),← symmetric,diagonal_norm hz]
  change ‖x‖^2 - 2*(‖matchP s z x‖^2) + ‖matchP s z x‖^2 = _
  ring

def score (s : Finset ι) (z w : ι → E) (x : E) :=
  ‖matchP s z x‖^2 + ‖matchP s w x‖^2

theorem projection_score (hz : Frame s z) (hw : Frame s w)
    (h : Flat s z w) (hs : 0 < s.card) (x : E) :
    score s z w x + ‖(x - matchP s w x) - matchP s z (x - matchP s w x)‖^2 =
      ‖x‖^2 + ‖amp s z x‖^2 / (s.card : ℝ) := by
  rw [pythagoras hz,pythagoras hw, project_difference,
      commute hz hw h hs, pythagoras hw, ← commute hz hw h hs, product_corner hz hw h hs,
      corner_norm hz hs,score]
  ring

theorem score_le (hz : Frame s z) (hw : Frame s w)
    (h : Flat s z w) (hs : 0 < s.card) (x : E) :
    score s z w x ≤ ‖x‖^2 + ‖amp s z x‖^2 / (s.card : ℝ) :=
  (le_add_of_nonneg_right (sq_nonneg _)).trans_eq (projection_score hz hw h hs x)

theorem cauchy (s : Finset ι) (a b : ι → ℂ) :
    ‖∑ i ∈ s, a i * b i‖^2 ≤ (∑ i ∈ s, ‖a i‖^2) * ∑ i ∈ s, ‖b i‖^2 := by
  apply (pow_le_pow_left₀ (norm_nonneg _) (norm_sum_le _ _) 2).trans
  apply Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul s
    (fun _ _ => sq_nonneg _) (fun _ _ => sq_nonneg _)
  intro i _
  rw [norm_mul,mul_pow]

theorem product_limit (s : Finset ι) {a b : ι → ℂ}
    (ha : ∑ i ∈ s, ‖a i‖^2 ≤ 1) (hb : ∑ i ∈ s, ‖b i‖^2 ≤ 1) :
    ‖∑ i ∈ s, a i * b i‖^2 ≤ 1 := by
  apply (cauchy s a b).trans
  exact (mul_le_of_le_one_right (Finset.sum_nonneg (fun _ _ => sq_nonneg _)) hb).trans ha

/- A Schmidt expansion implies this restriction on diagonal coordinates.
   The restriction admits unused levels. No orthogonality between the
   product terms is needed beyond the given coefficient budget. -/
def Terms (s : Finset ι) (z : ι → E) (x : E) (r : ℕ) : Prop :=
  ∃ (c : Fin r → ℂ) (a b : Fin r → ι → ℂ),
    (∑ j, ‖c j‖^2 ≤ 1) ∧ (∀ j, ∑ i ∈ s, ‖a j i‖^2 ≤ 1) ∧
    (∀ j, ∑ i ∈ s, ‖b j i‖^2 ≤ 1) ∧
    (∀ i ∈ s, ⟪z i,x⟫_ℂ = ∑ j, c j * (a j i * b j i))

theorem terms_of_expansion {r : ℕ} (s : Finset ι) (z : ι → E)
    (c : Fin r → ℂ) (a b : Fin r → ι → ℂ) (y : Fin r → E)
    (hc : ∑ j, ‖c j‖^2 ≤ 1) (ha : ∀ j, ∑ i ∈ s, ‖a j i‖^2 ≤ 1)
    (hb : ∀ j, ∑ i ∈ s, ‖b j i‖^2 ≤ 1)
    (hy : ∀ i ∈ s, ∀ j, ⟪z i,y j⟫_ℂ = a j i * b j i) :
    Terms s z (∑ j, c j • y j) r := by
  refine ⟨c,a,b,hc,ha,hb,?_⟩
  intro i hi
  rw [inner_sum]
  apply Finset.sum_congr rfl
  intro j _
  rw [inner_smul_right,hy i hi j]

theorem amp_bound {x : E} {r : ℕ} (t : Terms s z x r) :
    ‖amp s z x‖^2 ≤ (r:ℝ) := by
  obtain ⟨c,a,b,hc,ha,hb,hx⟩ := t
  have eq : amp s z x = ∑ j, c j * ∑ i ∈ s, a j i * b j i := by
    rw [amp,total,sum_inner,Finset.sum_congr rfl hx,Finset.sum_comm]
    simp only [Finset.mul_sum]
  rw [eq]
  apply (cauchy _ c (fun j => ∑ i ∈ s, a j i * b j i)).trans
  apply (mul_le_of_le_one_left (Finset.sum_nonneg (fun _ _ => sq_nonneg _)) hc).trans
  calc
    _ ≤ ∑ _j : Fin r, (1:ℝ) :=
      Finset.sum_le_sum fun j _ => product_limit s (ha j) (hb j)
    _ = _ := by simp

theorem fidelity_bound {x : E} {r : ℕ} (hz : Frame s z)
    (hs : 0 < s.card) (t : Terms s z x r) :
    ‖corner s z x‖^2 ≤ (r:ℝ) / s.card := by
  rw [corner_norm hz hs]
  exact div_le_div_of_nonneg_right (amp_bound t) (by positivity)

theorem pure_limit {x : E} {r : ℕ} (hz : Frame s z) (hw : Frame s w)
    (h : Flat s z w) (hs : 0 < s.card) (hx : ‖x‖ ≤ 1) (t : Terms s z x r) :
    score s z w x ≤ 1 + (r:ℝ) / s.card := by
  apply (score_le hz hw h hs x).trans
  apply add_le_add _ (div_le_div_of_nonneg_right (amp_bound t) (by positivity))
  simpa using pow_le_pow_left₀ (norm_nonneg _) hx 2

def ensemble (s : Finset ι) (z w : ι → E) (q : Finset κ) (p : κ → ℝ) (x : κ → E) :=
  ∑ k ∈ q, p k * score s z w (x k)

theorem mixed_limit (hz : Frame s z) (hw : Frame s w)
    (h : Flat s z w) (hs : 0 < s.card) (r : ℕ)
    (q : Finset κ) (p : κ → ℝ) (x : κ → E)
    (hp : ∀ k ∈ q, 0 ≤ p k) (mass : ∑ k ∈ q, p k ≤ 1)
    (hx : ∀ k ∈ q, ‖x k‖ ≤ 1) (terms : ∀ k ∈ q, Terms s z (x k) r) :
    ensemble s z w q p x ≤ 1 + (r:ℝ) / s.card := by
  calc
    _ ≤ ∑ k ∈ q, p k * (1 + (r:ℝ)/s.card) :=
      Finset.sum_le_sum fun k hk => mul_le_mul_of_nonneg_left
        (pure_limit hz hw h hs (hx k hk) (terms k hk)) (hp k hk)
    _ ≤ _ := by
      rw [← Finset.sum_mul]
      exact mul_le_of_le_one_left (by positivity) mass

theorem seventeen (hz : Frame s z) (hw : Frame s w)
    (h : Flat s z w) (hs : s.card = 17) (r : ℕ)
    (q : Finset κ) (p : κ → ℝ) (x : κ → E)
    (hp : ∀ k ∈ q, 0 ≤ p k) (mass : ∑ k ∈ q, p k ≤ 1)
    (hx : ∀ k ∈ q, ‖x k‖ ≤ 1) (terms : ∀ k ∈ q, Terms s z (x k) r)
    (high : 1 + 16/17 < ensemble s z w q p x) : 17 ≤ r := by
  have n := mixed_limit hz hw h (by omega) r q p x hp mass hx terms
  rw [hs] at n
  norm_num at n
  have g : (16:ℝ) < r := by linarith
  exact_mod_cast g

/- The Born probability of a match is the sum of the individual
   matched probabilities. The argument also supplies Bessel's bound
   for local coordinates on a possibly larger subsystem. -/
theorem coordinate_sum (hz : Frame s z) (x : E) :
    ‖matchP s z x‖^2 = ∑ i ∈ s, ‖⟪z i,x⟫_ℂ‖^2 := by
  apply Complex.ofReal_injective
  rw [← diagonal_norm hz, matchP, sum_inner, Complex.ofReal_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [inner_smul_left, mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq]

theorem bessel (hz : Frame s z) {x : E} (hx : ‖x‖ ≤ 1) :
    ∑ i ∈ s, ‖⟪z i,x⟫_ℂ‖^2 ≤ 1 := by
  rw [← coordinate_sum hz]
  have m := pow_le_pow_left₀ (norm_nonneg _) hx 2
  linarith [pythagoras hz x, sq_nonneg ‖x - matchP s z x‖]

section
variable {L R : Type*} [NormedAddCommGroup L] [InnerProductSpace ℂ L]
    [NormedAddCommGroup R] [InnerProductSpace ℂ R]

/- Only the product inner-product identity is used from a tensor product. -/
def TensorRule (mul : L → R → E) : Prop :=
  ∀ a b c d, ⟪mul a b,mul c d⟫_ℂ = ⟪a,c⟫_ℂ * ⟪b,d⟫_ℂ

variable {mul : L → R → E} {l l' : ι → L} {r r' : ι → R}

theorem match_frame (h : TensorRule mul) (hl : Frame s l) (hr : Frame s r) :
    Frame s (fun i => mul (l i) (r i)) := by
  constructor
  · intro i hi
    rw [h,hl.unit i hi,hr.unit i hi,mul_one]
  · intro i hi j hj hij
    rw [h,hl.distinct i hi j hj hij,zero_mul]

theorem match_flat (h : TensorRule mul)
    (left : ∀ i ∈ s, ∀ j ∈ s, ‖⟪l i,l' j⟫_ℂ‖^2 = 1 / (s.card : ℝ))
    (right : ∀ i ∈ s, ∀ j ∈ s, ⟪r i,r' j⟫_ℂ = conj ⟪l i,l' j⟫_ℂ) :
    Flat s (fun i => mul (l i) (r i)) (fun i => mul (l' i) (r' i)) := by
  intro i hi j hj
  rw [h]
  simpa only [Complex.ofReal_natCast] using flat_product (left i hi j hj) (right i hi j hj)

theorem schmidt_terms (h : TensorRule mul) (hl : Frame s l) (hr : Frame s r)
    {n : ℕ} (c : Fin n → ℂ) (a : Fin n → L) (b : Fin n → R)
    (hc : ∑ j, ‖c j‖^2 ≤ 1) (ha : ∀ j, ‖a j‖ ≤ 1) (hb : ∀ j, ‖b j‖ ≤ 1) :
    Terms s (fun i => mul (l i) (r i)) (∑ j, c j • mul (a j) (b j)) n :=
  terms_of_expansion s _ c (fun j i => ⟪l i,a j⟫_ℂ) (fun j i => ⟪r i,b j⟫_ℂ)
    (fun j => mul (a j) (b j)) hc (fun j => bessel hl (ha j))
      (fun j => bessel hr (hb j)) (fun _ _ _ => h _ _ _ _)

theorem rank_test (h : TensorRule mul)
    (hl : Frame s l) (hr : Frame s r) (hl' : Frame s l') (hr' : Frame s r')
    (left : ∀ i ∈ s, ∀ j ∈ s, ‖⟪l i,l' j⟫_ℂ‖^2 = 1 / (s.card : ℝ))
    (right : ∀ i ∈ s, ∀ j ∈ s, ⟪r i,r' j⟫_ℂ = conj ⟪l i,l' j⟫_ℂ)
    (hs : 0 < s.card) {n : ℕ} (q : Finset κ) (p : κ → ℝ) (x : κ → E)
    (hp : ∀ k ∈ q, 0 ≤ p k) (mass : ∑ k ∈ q, p k ≤ 1)
    (hx : ∀ k ∈ q, ‖x k‖ ≤ 1)
    (decompose : ∀ k ∈ q, ∃ (c : Fin n → ℂ) (a : Fin n → L) (b : Fin n → R),
      (∑ j, ‖c j‖^2 ≤ 1) ∧ (∀ j, ‖a j‖ ≤ 1) ∧ (∀ j, ‖b j‖ ≤ 1) ∧
      x k = ∑ j, c j • mul (a j) (b j)) :
    ensemble s (fun i => mul (l i) (r i)) (fun i => mul (l' i) (r' i)) q p x ≤
      1 + (n : ℝ) / s.card := by
  apply mixed_limit (match_frame h hl hr) (match_frame h hl' hr')
    (match_flat h left right) hs n q p x hp mass hx
  intro k hk
  obtain ⟨c,a,b,hc,ha,hb,eq⟩ := decompose k hk
  rw [eq]
  exact schmidt_terms h hl hr c a b hc ha hb
end

end
end Rank

#print axioms Rank.flat_swap
#print axioms Rank.flat_product
#print axioms Rank.pair_inner
#print axioms Rank.repeat_projection
#print axioms Rank.symmetric
#print axioms Rank.project_difference
#print axioms Rank.diagonal_norm
#print axioms Rank.total_coeff
#print axioms Rank.total_norm
#print axioms Rank.cross_coeff
#print axioms Rank.total_common
#print axioms Rank.product_corner
#print axioms Rank.commute
#print axioms Rank.corner_norm
#print axioms Rank.pythagoras
#print axioms Rank.projection_score
#print axioms Rank.score_le
#print axioms Rank.cauchy
#print axioms Rank.product_limit
#print axioms Rank.terms_of_expansion
#print axioms Rank.amp_bound
#print axioms Rank.fidelity_bound
#print axioms Rank.pure_limit
#print axioms Rank.mixed_limit
#print axioms Rank.seventeen
#print axioms Rank.coordinate_sum
#print axioms Rank.bessel
#print axioms Rank.match_frame
#print axioms Rank.match_flat
#print axioms Rank.schmidt_terms
#print axioms Rank.rank_test
