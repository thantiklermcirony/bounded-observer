import Base

namespace Inside547

open InsideKernel.Reconstruction

noncomputable section
variable {M : Type*} [Monoid M] [StarMul M] {k l : ℕ}

def E (W : M → ℂ) {k : ℕ} (σ τ : Equiv.Perm (Fin k)) (a b : Fin k → M) : ℂ :=
  side W (τ * σ⁻¹) fun t => star (a (σ⁻¹ t)) * b (σ⁻¹ t)

/-- The two blocks occupy consecutive intervals, with order preserved within each. -/
def blockPerm (σ : Equiv.Perm (Fin k)) (π : Equiv.Perm (Fin l)) :
    Equiv.Perm (Fin (k+l)) :=
  finSumFinEquiv.permCongr (Equiv.Perm.sumCongr σ π)

def blockPath (a : Fin k → M) (x : Fin l → M) : Fin (k+l) → M := Fin.append a x

theorem block_left (σ : Equiv.Perm (Fin k)) (π : Equiv.Perm (Fin l)) (i : Fin k) :
    blockPerm σ π (Fin.castAdd l i) = Fin.castAdd l (σ i) := by
  rw [blockPerm, Equiv.permCongr_apply, finSumFinEquiv_symm_apply_castAdd]
  rfl

theorem block_right (σ : Equiv.Perm (Fin k)) (π : Equiv.Perm (Fin l)) (i : Fin l) :
    blockPerm σ π (Fin.natAdd k i) = Fin.natAdd k (π i) := by
  rw [blockPerm, Equiv.permCongr_apply, finSumFinEquiv_symm_apply_natAdd]
  rfl

open Classical in
omit [StarMul M] in
/-- An increasing embedding which preserves the permutation and labels preserves
the highest traveller in each cycle, its period and its ordered product. -/
theorem factor_embed (W : M → ℂ) (σ : Equiv.Perm (Fin k)) (a : Fin k → M)
    (π : Equiv.Perm (Fin l)) (x : Fin l → M) (e : Fin k → Fin l) (he : StrictMono e)
    (hc : Function.Semiconj e σ π) (hx : ∀ i, x (e i) = a i) (i : Fin k) :
    (if InsideKernel.Reconstruction.Top π (e i) then W (tour x π (e i)) else 1) =
      (if InsideKernel.Reconstruction.Top σ i then W (tour a σ i) else 1) := by
  have it (n : ℕ) : π^[n] (e i) = e (σ^[n] i) := (hc.iterate_right n i).symm
  have hp : Function.minimalPeriod π (e i) = Function.minimalPeriod σ i := by
    apply Function.minimalPeriod_eq_minimalPeriod_iff.mpr
    intro n
    change π^[n] (e i) = e i ↔ σ^[n] i = i
    rw [it, he.injective.eq_iff]
  have ht : InsideKernel.Reconstruction.Top π (e i) ↔ InsideKernel.Reconstruction.Top σ i := by
    apply forall_congr'
    intro n
    rw [it, he.le_iff_le]
  have hv : tour x π (e i) = tour a σ i := by
    rw [tour, tour, hp]
    apply congrArg List.prod
    apply List.map_congr_left
    intro n _
    rw [it, hx]
  simp only [ht, hv]

omit [StarMul M] in
theorem side_block (W : M → ℂ) (σ : Equiv.Perm (Fin k)) (a : Fin k → M)
    (π : Equiv.Perm (Fin l)) (x : Fin l → M) :
    side W (blockPerm σ π) (blockPath a x) = side W σ a * side W π x := by
  classical
  unfold side
  rw [Fin.prod_univ_add]
  congr 1
  · refine Finset.prod_congr rfl fun i _ => ?_
    exact factor_embed W σ a _ _ (Fin.castAdd l) (Fin.strictMono_castAdd l)
      (fun t => (block_left σ π t).symm) (Fin.append_left a x) i
  · refine Finset.prod_congr rfl fun i _ => ?_
    exact factor_embed W π x _ _ (Fin.natAdd k) (Fin.strictMono_natAdd k)
      (fun t => (block_right σ π t).symm) (Fin.append_right a x) i

theorem perm_back (σ : Equiv.Perm (Fin k)) (i : Fin k) : σ⁻¹ (σ i) = i :=
  σ.symm_apply_apply i

theorem block_rel (σ τ : Equiv.Perm (Fin k)) (π ρ : Equiv.Perm (Fin l)) :
    blockPerm τ ρ * (blockPerm σ π)⁻¹ = blockPerm (τ * σ⁻¹) (ρ * π⁻¹) := by
  rw [mul_inv_eq_iff_eq_mul]
  apply Equiv.ext
  intro i
  rw [Equiv.Perm.mul_apply]
  refine Fin.addCases (fun j => ?_) (fun j => ?_) i
  · rw [block_left, block_left, block_left, Equiv.Perm.mul_apply, perm_back]
  · rw [block_right, block_right, block_right, Equiv.Perm.mul_apply, perm_back]

/-- Multiplicativity of a Law entry on disjoint blocks, without assuming Law. -/
theorem E_block (W : M → ℂ) (σ τ : Equiv.Perm (Fin k)) (a b : Fin k → M)
    (π ρ : Equiv.Perm (Fin l)) (x y : Fin l → M) :
    E W (blockPerm σ π) (blockPerm τ ρ) (blockPath a x) (blockPath b y) =
      E W σ τ a b * E W π ρ x y := by
  have h : (fun t => star (blockPath a x ((blockPerm σ π)⁻¹ t)) *
        blockPath b y ((blockPerm σ π)⁻¹ t)) =
      blockPath (fun t => star (a (σ⁻¹ t)) * b (σ⁻¹ t))
        (fun t => star (x (π⁻¹ t)) * y (π⁻¹ t)) := by
    funext i
    obtain ⟨i, rfl⟩ := (blockPerm σ π).surjective i
    simp only [perm_back]
    refine Fin.addCases (fun j => ?_) (fun j => ?_) i
    · simp only [block_left, blockPath, Fin.append_left, perm_back]
    · simp only [block_right, blockPath, Fin.append_right, perm_back]
  unfold E
  rw [block_rel, h, side_block]

end
end Inside547

namespace Inside547

open scoped ComplexOrder

/-- If every power stays in the closed right half-plane, the number itself is
a nonnegative real. Only powers whose exponents are powers of two are needed. -/
theorem powers_real {z : ℂ} (h : ∀ n : ℕ, 0 ≤ (z^n).re) : 0 ≤ z := by
  by_cases hz : z = 0
  · rw [hz]
  have hp : 0 < ‖z‖ := norm_pos_iff.mpr hz
  let u := z / (‖z‖ : ℂ)
  have hu : ‖u‖ = 1 := by
    dsimp [u]
    rw [norm_div, Complex.norm_real, Real.norm_of_nonneg hp.le,
      div_self hp.ne']
  have pos : ∀ n : ℕ, 0 ≤ (u^n).re := by
    intro n
    dsimp [u]
    rw [div_pow, ← Complex.ofReal_pow, Complex.div_ofReal_re]
    exact div_nonneg (h n) (pow_nonneg hp.le n)
  have step (n : ℕ) : 2 * (1 - (u^n).re) ≤ 1 - (u^(n*2)).re := by
    have norm := Complex.sq_norm (u^n)
    rw [norm_pow, hu, one_pow, one_pow, Complex.normSq_apply] at norm
    have upper := Complex.re_le_norm (u^n)
    rw [norm_pow, hu, one_pow] at upper
    rw [pow_mul, pow_two, Complex.mul_re]
    nlinarith only [norm, mul_le_mul_of_nonneg_left upper (pos n)]
  have grow (k : ℕ) : (2:ℝ)^k * (1 - u.re) ≤ 1 - (u^(2^k)).re := by
    induction k with
    | zero => simp
    | succ k ih =>
      rw [pow_succ, pow_succ (2:ℕ)]
      linarith only [ih, step (2^k)]
  have eq : u.re = 1 := by
    apply le_antisymm ((Complex.re_le_norm u).trans_eq hu)
    by_contra! bad
    have d : 0 < 1 - u.re := sub_pos.mpr bad
    obtain ⟨k, hk⟩ := pow_unbounded_of_one_lt (1 / (1 - u.re)) (show (1:ℝ) < 2 by norm_num)
    exact (not_lt_of_ge ((grow k).trans (sub_le_self 1 (pos _)))) ((div_lt_iff₀ d).mp hk)
  have norm := Complex.sq_norm u
  rw [hu, one_pow, Complex.normSq_apply, eq] at norm
  have im : u.im = 0 := by
    apply sq_eq_zero_iff.mp
    nlinarith only [norm]
  rw [Complex.nonneg_iff]
  refine ⟨by simpa using h 1, ?_⟩
  dsimp [u] at im
  rw [Complex.div_ofReal_im] at im
  exact ((div_eq_zero_iff.mp im).resolve_right hp.ne').symm

end Inside547
open InsideKernel.Reconstruction
open scoped ComplexOrder
open Finset
noncomputable section
namespace Inside547
set_option maxHeartbeats 2400000
set_option maxRecDepth 4500

variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}
variable {ι : Type} [Fintype ι] {κ : Type} [Fintype κ] {k l : ℕ}
variable {z w z' w' : ℂ}

def Q (W : M → ℂ) (σ : ι → Equiv.Perm (Fin k)) (a : ι → Fin k → M)
    (c : ι → ℂ) : ℂ :=
  ∑ i, ∑ j, star (c i) * c j * E W (σ i) (σ j) (a i) (a j)

def RealTests (W : M → ℂ) : Prop :=
  ∀ (n : ℕ) {I : Type} [Fintype I] (σ : I → Equiv.Perm (Fin n))
    (a : I → Fin n → M) (c : I → ℝ), (∑ i, c i) = 0 →
    0 ≤ ∑ i, ∑ j, c i * c j * (E W (σ i) (σ j) (a i) (a j)).re

inductive Pair (W : M → ℂ) : ℂ → ℂ → Prop where
  | make {n : ℕ} {I : Type} [Fintype I] (σ : I → Equiv.Perm (Fin n)) (a : I → Fin n → M)
    (c : I → ℂ) (h : (∑ i, c i) = 0) :
    Pair W (Q W σ a c) (Q W σ a (fun i => star (c i)))

theorem conj_zero (c : ι → ℂ) (h : (∑ i, c i) = 0) :
    (∑ i, star (c i)) = 0 := by rw [← star_sum,h,star_zero]

theorem reverse_pair (p : Pair W z w) : Pair W w z := by
  cases p with
  | make σ a c h =>
    simpa only [star_star] using Pair.make (W:=W) σ a _ (conj_zero c h)

theorem as_real (H : RealTests W) (σ : ι → Equiv.Perm (Fin k)) (a : ι → Fin k → M)
    (u : ι → ℝ) (h : (∑ i, u i) = 0) :
    0 ≤ (Q W σ a (fun i => (u i : ℂ))).re := by
  simpa only [Q, Complex.re_sum, Complex.star_def, Complex.conj_ofReal,
    ← Complex.ofReal_mul, Complex.re_ofReal_mul] using H k σ a u h

theorem split_scalar (x y : ℂ) :
    star x * y + star (star x) * star y =
    2 * (star (x.re : ℂ) * (y.re : ℂ) + star (x.im : ℂ) * (y.im : ℂ)) := by
  apply Complex.ext <;> simp <;> ring

theorem split_form (W : M → ℂ) (σ : ι → Equiv.Perm (Fin k)) (a : ι → Fin k → M)
    (c : ι → ℂ) :
    Q W σ a c + Q W σ a (fun i => star (c i)) =
      2 * (Q W σ a (fun i => ((c i).re : ℂ)) + Q W σ a (fun i => ((c i).im : ℂ))) := by
  simp only [Q, ← sum_add_distrib, mul_sum]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  rw [← add_mul, ← add_mul, split_scalar, mul_assoc]

theorem sum_real (H : RealTests W) (p : Pair W z w) : 0 ≤ (z+w).re := by
  cases p with
  | make σ a c h =>
    have r := as_real H σ a (fun i => (c i).re) (by rw [← Complex.re_sum,h,Complex.zero_re])
    have s := as_real H σ a (fun i => (c i).im) (by rw [← Complex.im_sum,h,Complex.zero_im])
    rw [split_form, two_mul, Complex.add_re, Complex.add_re]
    linarith

theorem product_form (W : M → ℂ) (σ : ι → Equiv.Perm (Fin k)) (a : ι → Fin k → M)
    (π : κ → Equiv.Perm (Fin l)) (x : κ → Fin l → M) (c : ι → ℂ) (d : κ → ℂ) :
    Q W (fun t : ι × κ => blockPerm (σ t.1) (π t.2))
      (fun t => blockPath (a t.1) (x t.2)) (fun t => c t.1 * d t.2) =
    Q W σ a c * Q W π x d := by
  simp only [Q, Fintype.sum_prod_type, E_block]
  rw [sum_mul]
  refine sum_congr rfl fun i _ => ?_
  rw [sum_comm, sum_mul]
  refine sum_congr rfl fun j _ => ?_
  simp only [mul_sum]
  refine sum_congr rfl fun u _ => sum_congr rfl fun v _ => ?_
  rw [star_mul]
  ring

theorem product_pair (p : Pair W z w) (q : Pair W z' w') : Pair W (z*z') (w*w') := by
  cases p with
  | @make n I _ σ a c h =>
    cases q with
    | @make m J _ π x d g =>
      have b : (∑ t : I × J, c t.1 * d t.2) = 0 := by
        simp [Fintype.sum_prod_type, ← mul_sum, g]
      have e := Pair.make (W:=W) (fun t : I × J => blockPerm (σ t.1) (π t.2))
        (fun t => blockPath (a t.1) (x t.2)) (fun t => c t.1 * d t.2) b
      rw [← product_form W σ a π x c d, ← product_form W σ a π x
        (fun i => star (c i)) (fun i => star (d i))]
      simpa only [star_mul'] using e

theorem power_pair (p : Pair W z w) (n : ℕ) : Pair W (z^(n+1)) (w^(n+1)) := by
  induction n with
  | zero => simpa
  | succ n ih =>
    rw [pow_succ z (n+1),pow_succ w (n+1)]
    exact product_pair ih p

theorem diagonal (H : RealTests W) (p : Pair W z z) : 0 ≤ z := by
  apply powers_real
  intro n
  cases n with
  | zero => simp
  | succ n =>
    have r := sum_real H (power_pair p n)
    rw [Complex.add_re] at r
    linarith

theorem product_real (H : RealTests W) (p : Pair W z w) : 0 ≤ z*w := by
  have r := product_pair p (reverse_pair p)
  rw [mul_comm w z] at r
  exact diagonal H r

theorem same_sign (h : 0 ≤ z*w) (s : 0 ≤ (z+w).re) : 0 ≤ z.re := by
  obtain ⟨r,i⟩ := Complex.nonneg_iff.mp h
  rw [Complex.add_re] at s
  by_contra! b
  have hw : 0 < w.re := by linarith
  have a : (z*w).re * z.re = (z.re^2+z.im^2)*w.re := by
    rw [Complex.mul_re]
    rw [Complex.mul_im] at i
    linear_combination z.im * i
  have t : 0 < z.re^2 + z.im^2 := by
    nlinarith [sq_pos_of_neg b,sq_nonneg z.im]
  have u := mul_nonpos_of_nonneg_of_nonpos r b.le
  linarith [mul_pos t hw]

theorem recover (H : RealTests W) (p : Pair W z w) : 0 ≤ z := by
  apply powers_real
  intro n
  cases n with
  | zero => simp
  | succ n =>
    have q := power_pair p n
    exact same_sign (product_real H q) (sum_real H q)

theorem recover_balanced (H : RealTests W) : Inside546.Balanced W := by
  intro k m σ a c h
  exact recover H (Pair.make σ a c h)

theorem restrict_real (H : Inside546.Balanced W) : RealTests W := by
  intro k I _ σ a c h
  have b : ∑ i, (c i : ℂ) = 0 := by rw [← Complex.ofReal_sum,h,Complex.ofReal_zero]
  have pos : 0 ≤ Q W σ a (fun i => (c i : ℂ)) := Inside546.listed H k σ a _ b
  have r := (Complex.nonneg_iff.mp pos).1
  simpa only [Q, Complex.re_sum, Complex.star_def, Complex.conj_ofReal,
    ← Complex.ofReal_mul, Complex.re_ofReal_mul] using r

theorem real_iff_quantum (W : M → ℂ) : RealTests W ↔
    ∃ (n : ℕ) (T : QuantumWeb M n), ∀ g, (T.act g).trace = W g := by
  rw [← Inside546.balanced_iff_quantum W]
  exact ⟨recover_balanced, restrict_real⟩

end Inside547
end


namespace Inside547

variable {M : Type*} [Monoid M] [StarMul M]

def Cosine (S : Multiset M → ℝ) : Prop :=
  S 0 = 1 ∧ ∀ x y, S (x+y) + S (x + y.map star) = 2 * S x * S y

def D (S : Multiset M → ℝ) (x y : Multiset M) := S x * S y - S (x+y)

variable {S : Multiset M → ℝ}

theorem cosine_rev (h : Cosine S) (x : Multiset M) : S (x.map star) = S x := by
  have h0 := h.2 0 x
  rw [zero_add, zero_add, h.1] at h0
  linarith only [h0]

theorem deficit_add (h : Cosine S) (x y z : Multiset M) :
    D S (x+y) z = S x * D S y z + S y * D S x z := by
  have a := h.2 (x+y) z
  have b := h.2 (x+z) y
  have c := h.2 (y + z.map star) x
  rw [show x+z+y = x+y+z by ac_rfl] at b
  have rev : S (y + z.map star + x.map star) = S (x+z+y.map star) := by
    rw [← cosine_rev h (y + z.map star + x.map star)]
    simp only [Multiset.map_add, Multiset.map_map, Function.comp_def, star_star,
      Multiset.map_id']
    congr 1
    ac_rfl
  rw [rev, show y + z.map star + x = x + y + z.map star by ac_rfl] at c
  unfold D
  linear_combination -a/2 - b/2 + c/2 + S x * (h.2 y z)

theorem deficit_rank (h : Cosine S) (x y z : Multiset M) :
    D S x z * D S y z = D S x y * D S z z := by
  have eq : D S (x+y+z) z = D S (x+(y+z)) z := by rw [add_assoc]
  rw [deficit_add h (x+y) z z, deficit_add h x y z, deficit_add h x (y+z) z,
    deficit_add h y z z] at eq
  unfold D at eq ⊢
  linear_combination eq

end Inside547

namespace Inside547
open InsideKernel.Reconstruction

noncomputable section
variable {M : Type*} [Monoid M] [StarMul M] {k : ℕ}

open Classical in
def bag (σ τ : Equiv.Perm (Fin k)) (a b : Fin k → M) : Multiset M :=
  let π := τ * σ⁻¹
  let x := fun t => star (a (σ⁻¹ t)) * b (σ⁻¹ t)
  ∑ i, if InsideKernel.Reconstruction.Top π i then ({tour x π i} : Multiset M) else 0

theorem cycle_period_rev (π : Equiv.Perm (Fin k)) (i : Fin k) :
    Function.minimalPeriod (⇑π⁻¹) i = Function.minimalPeriod π i := by
  apply Function.minimalPeriod_eq_minimalPeriod_iff.mpr
  intro n
  change (⇑π⁻¹)^[n] i = i ↔ π^[n] i = i
  have left : Function.LeftInverse (⇑π⁻¹) π := π.symm_apply_apply
  have right : Function.LeftInverse (⇑π) (⇑π⁻¹) := π.apply_symm_apply
  constructor
  · intro h
    have e := right.iterate n i
    rw [h] at e
    exact e
  · intro h
    have e := left.iterate n i
    rw [h] at e
    exact e

theorem cycle_top_backward (π : Equiv.Perm (Fin k)) (i : Fin k)
    (h : InsideKernel.Reconstruction.Top π i) : InsideKernel.Reconstruction.Top π⁻¹ i := by
  intro n
  rw [← Function.iterate_mod_minimalPeriod_eq, cycle_period_rev]
  let d := Function.minimalPeriod π i
  let j := n % d
  have hd : 0 < d := Function.minimalPeriod_pos_of_mem_periodicPts
    (Function.Injective.mem_periodicPts π.injective i)
  have hj : j ≤ d := (Nat.mod_lt n hd).le
  have doneAt : π^[j] (π^[d-j] i) = i := by
    rw [← Function.iterate_add_apply, Nat.add_sub_of_le hj]
    exact Function.iterate_minimalPeriod
  have left : Function.LeftInverse (⇑π⁻¹) π := π.symm_apply_apply
  have step := left.iterate j (π^[d-j] i)
  rw [doneAt] at step
  exact step.le.trans (h (d-j))

theorem cycle_top_rev (π : Equiv.Perm (Fin k)) (i : Fin k) :
    InsideKernel.Reconstruction.Top π⁻¹ i ↔ InsideKernel.Reconstruction.Top π i := by
  constructor
  · intro h
    simpa only [inv_inv] using cycle_top_backward π⁻¹ i h
  · exact cycle_top_backward π i

def cycleWord (x : Fin k → M) (π : Equiv.Perm (Fin k)) (i : Fin k) (n : ℕ) : M :=
  ((List.range n).map fun m => x (π^[m] i)).prod

omit [StarMul M] in
theorem cycle_word_first (x : Fin k → M) (π : Equiv.Perm (Fin k)) (i : Fin k) (n : ℕ) :
    cycleWord x π i (n+1) = x i * cycleWord x π (π i) n := by
  rw [cycleWord, List.range_succ_eq_map, List.map_cons, List.prod_cons, List.map_map]
  rfl

omit [StarMul M] in
theorem cycle_word_last (x : Fin k → M) (π : Equiv.Perm (Fin k)) (i : Fin k) (n : ℕ) :
    cycleWord x π i (n+1) = cycleWord x π i n * x (π^[n] i) := by
  rw [cycleWord, List.range_succ, List.map_append, List.prod_append,
    List.map_cons, List.map_nil, List.prod_singleton]
  rfl

/-- Walk back from the endpoint, so the first reversed edge is the last forward edge. -/
theorem cycle_word_rev (x y : Fin k → M) (π : Equiv.Perm (Fin k))
    (hy : ∀ j, y (π j) = star (x j)) (i : Fin k) (n : ℕ) :
    cycleWord y π⁻¹ (π^[n] i) n = star (cycleWord x π i n) := by
  induction n with
  | zero => simp [cycleWord]
  | succ n ih =>
    have back (j : Fin k) : π⁻¹ (π j) = j := π.symm_apply_apply j
    rw [cycle_word_first, cycle_word_last x, Function.iterate_succ_apply', hy, back, ih, star_mul]

theorem cycle_tour_rev (x y : Fin k → M) (π : Equiv.Perm (Fin k))
    (hy : ∀ j, y (π j) = star (x j)) (i : Fin k) :
    tour y π⁻¹ i = star (tour x π i) := by
  have eqn := cycle_word_rev x y π hy i (Function.minimalPeriod π i)
  rw [Function.iterate_minimalPeriod] at eqn
  rw [tour, cycle_period_rev]
  exact eqn

omit [Monoid M] [StarMul M] in
theorem bag_map_sum (f : M → M) (s : Fin k → Multiset M) :
    (∑ i, s i).map f = ∑ i, (s i).map f :=
  map_sum (Multiset.mapAddMonoidHom f) s Finset.univ

theorem bag_rev (σ τ : Equiv.Perm (Fin k)) (a b : Fin k → M) :
    bag τ σ b a = (bag σ τ a b).map star := by
  classical
  let π := τ * σ⁻¹
  let x := fun t => star (a (σ⁻¹ t)) * b (σ⁻¹ t)
  let y := fun t => star (b (τ⁻¹ t)) * a (τ⁻¹ t)
  have rel : σ * τ⁻¹ = π⁻¹ := by rw [show π = τ * σ⁻¹ from rfl, mul_inv_rev, inv_inv]
  have hy (j : Fin k) : y (π j) = star (x j) := by
    have back (t : Fin k) : τ⁻¹ (τ t) = t := τ.symm_apply_apply t
    simp only [x, y, π, Equiv.Perm.mul_apply, back, star_mul, star_star]
  unfold bag
  rw [bag_map_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [rel, cycle_tour_rev x y π hy]
  simp only [cycle_top_rev]
  split <;> simp [x, π]

end
end Inside547

open InsideKernel.Reconstruction Finset
noncomputable section
namespace Inside547
set_option maxHeartbeats 3000000
set_option maxRecDepth 6000

variable {M : Type*} [Monoid M] [StarMul M] {S : Multiset M → ℝ} {F : Multiset M → ℂ}

def Character (F : Multiset M → ℂ) : Prop :=
  F 0 = 1 ∧ ∀ x y, F (x+y) = F x * F y

def Matches (S : Multiset M → ℝ) (F : Multiset M → ℂ) : Prop :=
  ∀ x, 2 * S x = (F x).re + (F (x.map star)).re

theorem root_negative (d : ℝ) : ∃ z : ℂ, z^2 = -(d : ℂ) := by
  by_cases h : 0 ≤ d
  · refine ⟨(Real.sqrt d : ℂ) * Complex.I, ?_⟩
    rw [mul_pow, ← Complex.ofReal_pow, Real.sq_sqrt h, Complex.I_sq]
    ring
  · refine ⟨(Real.sqrt (-d) : ℂ), ?_⟩
    rw [← Complex.ofReal_pow, Real.sq_sqrt (by linarith : 0 ≤ -d), Complex.ofReal_neg]

theorem deficit_rev (h : Cosine S) (x z : Multiset M) :
    D S (x.map star) z = -D S x z := by
  unfold D
  rw [cosine_rev h,add_comm (x.map star),add_comm x z]
  nlinarith [h.2 z x]

theorem pivot_mul (h : Cosine S) (x y z : Multiset M) {r : ℂ}
    (hr : r^2 = -(D S z z : ℂ)) (nz : r ≠ 0) :
    ((S (x+y) : ℂ) + D S (x+y) z / r) =
    ((S x : ℂ) + D S x z / r) * ((S y : ℂ) + D S y z / r) := by
  have t : (D S x z : ℂ) * D S y z = (D S x y : ℂ) * D S z z := by
    exact_mod_cast deficit_rank h x y z
  have g : (D S x y : ℂ) = (S x : ℂ)* S y - S (x+y) := by simp [D]
  rw [deficit_add h, Complex.ofReal_add, Complex.ofReal_mul, Complex.ofReal_mul]
  field_simp
  linear_combination -t - (D S x y : ℂ) * hr + r^2 * g

theorem cosine_character (h : Cosine S) :
    ∃ F : Multiset M → ℂ, Character F ∧ Matches S F := by
  by_cases q : ∀ z, D S z z = 0
  · refine ⟨fun x => S x, ⟨?_,?_⟩,?_⟩
    · simp [h.1]
    · intro x y
      have t := deficit_rank h x x y
      rw [q y, mul_zero] at t
      have e := mul_self_eq_zero.mp t
      unfold D at e
      dsimp only
      rw [← sub_eq_zero.mp e, Complex.ofReal_mul]
    · intro x
      simp [cosine_rev h, two_mul]
  · push Not at q
    obtain ⟨z,hz⟩ := q
    obtain ⟨r,hr⟩ := root_negative (D S z z)
    have nz : r ≠ 0 := by
      intro e
      simp [e,hz] at hr
    refine ⟨fun x => (S x : ℂ) + D S x z / r, ⟨?_,?_⟩,?_⟩
    · simp [D,h.1]
    · exact fun x y => pivot_mul h x y z hr nz
    · intro x
      dsimp only
      rw [deficit_rev h, cosine_rev h, Complex.ofReal_neg,neg_div,
        Complex.add_re,Complex.add_re, Complex.neg_re,Complex.ofReal_re]
      ring

omit [Monoid M] [StarMul M] in
theorem character_add (h : Character F) (x : M) (s : Multiset M) :
    F (x ::ₘ s) = F {x} * F s := by rw [← Multiset.singleton_add, h.2]

omit [Monoid M] [StarMul M] in
theorem character_product (h : Character F) (s : Multiset M) :
    F s = (s.map (fun g => F {g})).prod := by
  induction s using Multiset.induction_on with
  | empty => simp [h.1]
  | cons x t ih => rw [character_add h,Multiset.map_cons,Multiset.prod_cons,← ih]

omit [Monoid M] [StarMul M] in
theorem character_sum {ι : Type} (h : Character F) (s : Finset ι)
    (g : ι → Multiset M) : F (∑ i ∈ s, g i) = ∏ i ∈ s, F (g i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [h.1]
  | @insert a s ha ih => rw [sum_insert ha,prod_insert ha,h.2,ih]

def Relative (S : Multiset M → ℝ) : Prop :=
  ∀ (k : ℕ) {I : Type} [Fintype I] (σ : I → Equiv.Perm (Fin k))
    (a : I → Fin k → M) (c : I → ℝ), (∑ i, c i) = 0 →
    0 ≤ ∑ i, ∑ j, c i * c j * S (bag (σ i) (σ j) (a i) (a j))

theorem bag_character (h : Character F) {k : ℕ} (σ τ : Equiv.Perm (Fin k)) (a b : Fin k → M) :
    F (bag σ τ a b) = E (fun g => F {g}) σ τ a b := by
  classical
  unfold bag E side
  dsimp only
  rw [character_sum h]
  apply prod_congr rfl
  intro i _
  split <;> simp [h.1]

theorem take_average (h : Character F) (m : Matches S F) {k : ℕ}
    (σ τ : Equiv.Perm (Fin k)) (a b : Fin k → M) :
    2*S (bag σ τ a b) =
    (E (fun g => F {g}) σ τ a b).re + (E (fun g => F {g}) τ σ b a).re := by
  rw [m,← bag_rev,bag_character h,bag_character h]

theorem equal_scores (h : Character F) (m : Matches S F)
    {k : ℕ} {I : Type} [Fintype I] (σ : I → Equiv.Perm (Fin k)) (a : I → Fin k → M)
    (c : I → ℝ) :
    (∑ i, ∑ j, c i * c j * S (bag (σ i) (σ j) (a i) (a j))) =
    ∑ i, ∑ j, c i * c j * (E (fun g => F {g}) (σ i) (σ j) (a i) (a j)).re := by
  let r := fun i j => c i * c j * (E (fun g => F {g}) (σ i) (σ j) (a i) (a j)).re
  have e (i j : I) : 2 * (c i * c j * S (bag (σ i) (σ j) (a i) (a j))) = r i j + r j i := by
    unfold r
    linear_combination c i * c j * take_average h m (σ i) (σ j) (a i) (a j)
  have u : 2 * (∑ i, ∑ j, c i * c j * S (bag (σ i) (σ j) (a i) (a j))) =
      (∑ i, ∑ j, r i j) + (∑ i, ∑ j, r j i) := by
    simp only [mul_sum, e, sum_add_distrib]
  rw [sum_comm (f := fun i j => r j i)] at u
  change _ = ∑ i, ∑ j, r i j
  linarith

theorem transfer (h : Character F) (m : Matches S F) :
    Relative S ↔ RealTests (fun g => F {g}) := by
  constructor
  · intro u k I _ σ a c hc
    rw [← equal_scores h m]
    exact u k σ a c hc
  · intro u k I _ σ a c hc
    rw [equal_scores h m]
    exact u k σ a c hc

def record {n : ℕ} (T : QuantumWeb M n) (s : Multiset M) : ℂ :=
  (s.map (fun g => (T.act g).trace)).prod

variable {n : ℕ} (T : QuantumWeb M n)

theorem record_character : Character (record T) := by
  constructor
  · simp [record]
  · intro s t
    simp [record, Multiset.prod_add]

theorem record_single (g : M) : record T {g} = (T.act g).trace := by simp [record]

theorem record_reverse (s : Multiset M) : record T (s.map star) = star (record T s) := by
  induction s using Multiset.induction_on with
  | empty => simp [record]
  | cons g s ih =>
    rw [Multiset.map_cons, character_add (record_character T),
      character_add (record_character T),ih,record_single,record_single, T.echo]
    simp [Matrix.trace_conjTranspose,star_mul']

theorem record_matches : Matches (fun x => (record T x).re) (record T) := by
  intro s
  rw [record_reverse]
  simp [two_mul]

theorem record_cosine : Cosine (fun x => (record T x).re) := by
  constructor
  · simp [record]
  · intro s t
    dsimp only
    rw [(record_character T).2, (record_character T).2, record_reverse]
    simp
    ring

theorem from_records (hc : Cosine S) (h : Relative S) :
    ∃ (n : ℕ) (T : QuantumWeb M n), ∀ s, S s = (record T s).re := by
  obtain ⟨F,hF,m⟩ := cosine_character hc
  obtain ⟨j,A,q⟩ := (real_iff_quantum _).mp ((transfer hF m).mp h)
  refine ⟨j,A,?_⟩
  have eq : F = record A := by
    funext s
    rw [character_product hF]
    simp only [record,q]
  rw [eq] at m
  intro s
  have a := m s
  have b := record_matches A s
  linarith

theorem from_matrices : Relative (fun s => (record T s).re) := by
  apply (transfer (record_character T) (record_matches T)).mpr
  apply (real_iff_quantum _).mpr
  exact ⟨n,T,fun g => (record_single T g).symm⟩

theorem from_inside (S : Multiset M → ℝ) : Cosine S ∧ Relative S ↔
    ∃ (d : ℕ) (A : QuantumWeb M d), ∀ s, S s = (record A s).re := by
  constructor
  · exact fun h => from_records h.1 h.2
  · rintro ⟨d,A,h⟩
    rw [show S = fun s => (record A s).re from funext h]
    exact ⟨record_cosine A,from_matrices A⟩

def Short (S : Multiset M → ℝ) : Prop :=
  S 0 = 1 ∧ ∀ x y, y.card ≤ 2 →
    S (x+y) + S (x+y.map star) = 2*S x*S y

def err (S : Multiset M → ℝ) (x y : Multiset M) :=
  S (x+y) + S (x+y.map star) - 2*S x*S y

theorem flip_err (h : Short S) (x y z : Multiset M) (c : z.card ≤ 2) :
    err S x (y+z) + err S x (y+z.map star) = 2 * S z * err S x y := by
  have r := h.2 (x+y) z c
  have s := h.2 (x+y.map star) z c
  have t := h.2 y z c
  have e : (z.map star).map star = z := by simp [Multiset.map_map]
  unfold err
  rw [Multiset.map_add,Multiset.map_add,e]
  simp only [add_assoc] at r s
  linear_combination r + s - 2 * S x * t

theorem extend_short (h : Short S) : Cosine S := by
  refine ⟨h.1,?_⟩
  intro x y
  have t : err S x y = 0 ∧ ∀ a : M, err S x (y+{a}) = 0 := by
    induction y using Multiset.induction_on with
    | empty =>
      constructor
      · exact sub_eq_zero.mpr (h.2 x 0 (by simp))
      · intro a
        exact sub_eq_zero.mpr (h.2 x _ (by simp))
    | cons b y ih =>
      rw [← Multiset.singleton_add, add_comm]
      refine ⟨ih.2 b, ?_⟩
      intro a
      have r := flip_err h x (y+{b}) {a} (by simp)
      have s := flip_err h x (y+{star a}) {b} (by simp)
      have u := flip_err h x y ({b}+{a}) (by simp)
      rw [ih.2 b, Multiset.map_singleton] at r
      rw [ih.2 (star a), Multiset.map_singleton] at s
      rw [ih.1, Multiset.map_add,Multiset.map_singleton,Multiset.map_singleton] at u
      rw [add_assoc, add_assoc,add_comm ({star a} : Multiset M) {b},
          add_comm ({star a} : Multiset M) {star b}] at s
      rw [add_assoc,add_assoc] at r
      rw [add_assoc]
      linarith
  exact sub_eq_zero.mp t.1

def Preference (S : Multiset M → ℝ) : Prop :=
  ∀ (k : ℕ) {I : Type} [Fintype I] (σ : I → Equiv.Perm (Fin k))
    (a : I → Fin k → M) (p q : I → ℝ), (∀ i, 0 ≤ p i) → (∀ i, 0 ≤ q i) →
    (∑ i, p i) = (∑ i, q i) →
    (∑ i, ∑ j, (p i*q j + q i*p j) * S (bag (σ i) (σ j) (a i) (a j))) ≤
    ∑ i, ∑ j, (p i*p j + q i*q j) * S (bag (σ i) (σ j) (a i) (a j))

theorem contrast {I : Type} [Fintype I] (A : I → I → ℝ) (p q : I → ℝ) :
    (∑ i, ∑ j, (p i*q j + q i*p j)*A i j) ≤ (∑ i, ∑ j, (p i*p j + q i*q j)*A i j) ↔
    0 ≤ ∑ i, ∑ j, (p i - q i)*(p j - q j)*A i j := by
  rw [← sub_nonneg]
  simp only [← sum_sub_distrib]
  suffices H : ∀ i j, (p i*p j + q i*q j)*A i j - (p i*q j + q i*p j)*A i j =
      (p i - q i)*(p j - q j)*A i j by simp_rw [H]
  intro i j
  ring

theorem preference_iff : Preference S ↔ Relative S := by
  constructor
  · intro h k I _ σ a c t
    have u := h k σ a (fun i => c i + |c i|) (fun i => |c i|)
      (fun i => by linarith [neg_le_abs (c i)]) (fun i => abs_nonneg (c i))
      (by rw [sum_add_distrib,t,zero_add])
    rw [contrast] at u
    simpa only [add_sub_cancel_right] using u
  · intro h k I _ σ a p q _ _ e
    rw [contrast]
    exact h k σ a (fun i => p i - q i) (by rw [sum_sub_distrib,e,sub_self])

theorem two_piles (S : Multiset M → ℝ) : Short S ∧ Preference S ↔
    ∃ (d : ℕ) (A : QuantumWeb M d), ∀ s, S s = (record A s).re := by
  rw [← from_inside, preference_iff]
  exact and_congr ⟨extend_short,fun h => ⟨h.1,fun x y _ => h.2 x y⟩⟩ Iff.rfl

theorem read_size : (record T {(1 : M)}).re = (n : ℝ) := by
  rw [record_single, map_one, Matrix.trace_one, Fintype.card_fin]
  simp

theorem read_product (x y : M) :
    (record T {x}).re * (record T {y}).re - (record T ({x}+{y})).re =
      (T.act x).trace.im * (T.act y).trace.im := by
  rw [(record_character T).2,record_single,record_single,Complex.mul_re]
  ring

theorem real_sign {X : Type*} (u v : X → ℝ)
    (e : ∀ i j, u i * u j = v i * v j) :
    (∀ i, v i = u i) ∨ (∀ i, v i = -u i) := by
  by_cases g : ∀ i, u i = 0
  · left
    intro i
    have t := e i i
    rw [g i,zero_mul] at t
    rw [g i]
    exact mul_self_eq_zero.mp t.symm
  push Not at g
  obtain ⟨a,h⟩ := g
  have m : (v a - u a)*(v a + u a) = 0 := by nlinarith [e a a]
  rcases mul_eq_zero.mp m with t | t
  · left
    intro i
    apply mul_left_cancel₀ h
    have p := e a i
    rw [sub_eq_zero.mp t] at p
    exact p.symm
  · right
    intro i
    apply mul_left_cancel₀ h
    have p := e a i
    rw [eq_neg_of_add_eq_zero_left t] at p
    linarith

theorem trace_choice {m : ℕ} (U : QuantumWeb M m)
    (known : ∀ s : Multiset M, s.card ≤ 2 → (record T s).re = (record U s).re) :
    (∀ g, (U.act g).trace = (T.act g).trace) ∨
    (∀ g, (U.act g).trace = star (T.act g).trace) := by
  have a (x : M) : (T.act x).trace.re = (U.act x).trace.re := by
    simpa only [record_single] using known {x} (by simp)
  have e (x y : M) : (T.act x).trace.im * (T.act y).trace.im =
      (U.act x).trace.im * (U.act y).trace.im := by
    rw [← read_product T,← read_product U,known {x} (by simp),known {y} (by simp),
      known ({x}+{y}) (by simp)]
  rcases real_sign (fun g => (T.act g).trace.im) (fun g => (U.act g).trace.im) e with h|h
  · exact Or.inl (fun g => Complex.ext (a g).symm (h g))
  · exact Or.inr (fun g => Complex.ext (a g).symm (h g))

def mirror : QuantumWeb M n where
  act := {
    toFun := fun g => (T.act (star g)).transpose
    map_one' := by simp
    map_mul' := by intro x y; rw [star_mul,map_mul,Matrix.transpose_mul] }
  echo := by
    intro g
    change (T.act (star (star g))).transpose =
      (T.act (star g)).transpose.conjTranspose
    rw [star_star,T.echo]
    ext i j
    simp

theorem mirror_value (g : M) : ((mirror T).act g).trace = star (T.act g).trace := by
  change (T.act (star g)).transpose.trace = _
  rw [Matrix.trace_transpose,T.echo,Matrix.trace_conjTranspose]

theorem matrix_choice (U : QuantumWeb M n)
    (known : ∀ s : Multiset M, s.card ≤ 2 → (record T s).re = (record U s).re) :
    ∃ (P : QuantumWeb M n) (V : Matrix (Fin n) (Fin n) ℂ),
      (P=T ∨ P=mirror T) ∧ V.conjTranspose * V = 1 ∧ V * V.conjTranspose = 1 ∧
        ∀ g, U.act g = V.conjTranspose * P.act g * V := by
  rcases trace_choice T U known with h|h
  · obtain ⟨V,r,s,t⟩ := T.unique U T.rules (fun _ => rfl) h
    exact ⟨T,V,Or.inl rfl,r,s,t⟩
  · have q : ∀ g, (U.act g).trace = ((mirror T).act g).trace := fun g =>
      (h g).trans (mirror_value T g).symm
    obtain ⟨V,r,s,t⟩ := (mirror T).unique U (mirror T).rules (fun _ => rfl) q
    exact ⟨mirror T,V,Or.inr rfl,r,s,t⟩

def Counts (S : Multiset M → ℝ) : Prop :=
  ∀ (k : ℕ) {I : Type} [Fintype I] (σ : I → Equiv.Perm (Fin k))
    (a : I → Fin k → M) (c : I → ℤ), (∑ i, c i) = 0 →
    0 ≤ ∑ i, ∑ j, (c i : ℝ) * c j * S (bag (σ i) (σ j) (a i) (a j))

theorem clear_denominators {I : Type} [Fintype I] (c : I → ℚ) :
    ∃ (b : ℕ) (v : I → ℤ), 0 < b ∧ ∀ i, (v i : ℝ) = (b : ℝ) * (c i : ℝ) := by
  classical
  let q := fun i => (c i).den
  let b := ∏ i, q i
  refine ⟨b,fun i => ((∏ j ∈ univ.erase i, q j : ℕ) : ℤ) * (c i).num, ?_, ?_⟩
  · exact prod_pos (fun i _ => (c i).den_pos)
  · intro i
    have d : b = (∏ j ∈ univ.erase i, q j) * q i := (prod_erase_mul _ q (mem_univ i)).symm
    have nz : ((c i).den : ℝ) ≠ 0 := by exact_mod_cast (c i).den_ne_zero
    rw [d, Rat.cast_def,Int.cast_mul, Int.cast_natCast,Nat.cast_mul]
    dsimp only [q]
    field_simp

theorem rational_test {I : Type} [Fintype I] (A : I → I → ℝ)
    (h : ∀ v : I → ℤ, (∑ i, v i) = 0 → 0 ≤ ∑ i, ∑ j, (v i : ℝ) * v j * A i j)
    (c : I → ℚ) (hc : (∑ i, c i) = 0) :
    0 ≤ ∑ i, ∑ j, (c i : ℝ) * c j * A i j := by
  obtain ⟨b,v,p,e⟩ := clear_denominators c
  have z : (∑ i, v i) = 0 := by
    have tz : ∑ i, (v i : ℝ) = 0 := by
      simp_rw [e,← mul_sum,← Rat.cast_sum,hc,Rat.cast_zero,mul_zero]
    exact_mod_cast tz
  have bpos : 0 < (b : ℝ)^2 := by positivity
  apply nonneg_of_mul_nonneg_right _ bpos
  convert h v z using 1
  simp only [mul_sum,e]
  exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring

theorem dense_test {I : Type} [Fintype I] (A : I → I → ℝ)
    (h : ∀ v : I → ℤ, (∑ i, v i) = 0 → 0 ≤ ∑ i, ∑ j, (v i : ℝ) * v j * A i j)
    (c : I → ℝ) (hc : (∑ i, c i) = 0) :
    0 ≤ ∑ i, ∑ j, c i * c j * A i j := by
  classical
  cases isEmpty_or_nonempty I with
  | inl => simp
  | inr ok =>
    let r := Classical.choice ok
    let fix := fun (x : I → ℝ) (i : I) => x i - if i=r then ∑ j, x j else 0
    have continuous_fix (i : I) : Continuous (fun x => fix x i) := by
      by_cases e : i=r
      · simp only [fix,e,ite_true]
        fun_prop
      · simp only [fix,e,ite_false]
        fun_prop
    have dr : DenseRange (fun q : I → ℚ => fun i => (q i : ℝ)) :=
      DenseRange.piMap (X:=fun _ : I => ℚ) (Y:=fun _ => ℝ) (f:=fun _ => Rat.cast)
        (fun _ => Rat.denseRange_cast)
    let P := fun x => 0 ≤ ∑ i, ∑ j, fix x i * fix x j * A i j
    have closed : IsClosed {x | P x} := by
      unfold P
      apply isClosed_le continuous_const
      exact continuous_finsetSum _ fun i _ => continuous_finsetSum _ fun j _ =>
        ((continuous_fix i).mul (continuous_fix j)).mul continuous_const
    have test (q : I → ℚ) : P (fun i => (q i : ℝ)) := by
      let u := fun i => q i - if i=r then ∑ j, q j else 0
      have z : (∑ i, u i) = 0 := by simp [u,sum_sub_distrib]
      have eq (i : I) : (u i : ℝ) = fix (fun j => (q j : ℝ)) i := by
        by_cases e : i=r <;> simp [u,fix,e]
      have b := rational_test A h u z
      simp_rw [eq] at b
      exact b
    have d := dr.induction_on (p:=P) c closed test
    simpa [P,fix,hc] using d

theorem counts_iff : Counts S ↔ Relative S := by
  constructor
  · intro h k I _ σ a
    exact dense_test _ (h k σ a)
  · intro h k I _ σ a c e
    exact h k σ a (fun i => (c i : ℝ)) (by exact_mod_cast e)

theorem count_and_reverse (S : Multiset M → ℝ) : Short S ∧ Counts S ↔
    ∃ (d : ℕ) (A : QuantumWeb M d), ∀ s, S s = (record A s).re := by
  rw [← two_piles,preference_iff,counts_iff]

end Inside547
end

#print axioms Inside547.block_left
#print axioms Inside547.block_right
#print axioms Inside547.factor_embed
#print axioms Inside547.side_block
#print axioms Inside547.perm_back
#print axioms Inside547.block_rel
#print axioms Inside547.E_block
#print axioms Inside547.powers_real
#print axioms Inside547.conj_zero
#print axioms Inside547.reverse_pair
#print axioms Inside547.as_real
#print axioms Inside547.split_scalar
#print axioms Inside547.split_form
#print axioms Inside547.sum_real
#print axioms Inside547.product_form
#print axioms Inside547.product_pair
#print axioms Inside547.power_pair
#print axioms Inside547.diagonal
#print axioms Inside547.product_real
#print axioms Inside547.same_sign
#print axioms Inside547.recover
#print axioms Inside547.recover_balanced
#print axioms Inside547.restrict_real
#print axioms Inside547.real_iff_quantum
#print axioms Inside547.cosine_rev
#print axioms Inside547.deficit_add
#print axioms Inside547.deficit_rank
#print axioms Inside547.cycle_period_rev
#print axioms Inside547.cycle_top_backward
#print axioms Inside547.cycle_top_rev
#print axioms Inside547.cycle_word_first
#print axioms Inside547.cycle_word_last
#print axioms Inside547.cycle_word_rev
#print axioms Inside547.cycle_tour_rev
#print axioms Inside547.bag_map_sum
#print axioms Inside547.bag_rev
#print axioms Inside547.root_negative
#print axioms Inside547.deficit_rev
#print axioms Inside547.pivot_mul
#print axioms Inside547.cosine_character
#print axioms Inside547.character_add
#print axioms Inside547.character_product
#print axioms Inside547.character_sum
#print axioms Inside547.bag_character
#print axioms Inside547.take_average
#print axioms Inside547.equal_scores
#print axioms Inside547.transfer
#print axioms Inside547.record_character
#print axioms Inside547.record_single
#print axioms Inside547.record_reverse
#print axioms Inside547.record_matches
#print axioms Inside547.record_cosine
#print axioms Inside547.from_records
#print axioms Inside547.from_matrices
#print axioms Inside547.from_inside
#print axioms Inside547.flip_err
#print axioms Inside547.extend_short
#print axioms Inside547.contrast
#print axioms Inside547.preference_iff
#print axioms Inside547.two_piles
#print axioms Inside547.read_size
#print axioms Inside547.read_product
#print axioms Inside547.real_sign
#print axioms Inside547.trace_choice
#print axioms Inside547.mirror_value
#print axioms Inside547.matrix_choice
#print axioms Inside547.clear_denominators
#print axioms Inside547.rational_test
#print axioms Inside547.dense_test
#print axioms Inside547.counts_iff
#print axioms Inside547.count_and_reverse
