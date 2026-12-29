import Mathlib
import InsideKernel.Law

/-! A finite interference experiment on two reversible paths. -/
namespace Frame380
open Matrix Module Polynomial
open scoped Matrix.Norms.Frobenius
noncomputable section

variable {d J K : ℕ}
abbrev Mat (n : ℕ) := Matrix (Fin n) (Fin n) ℂ

theorem span_powers (hd : 0 < d) (V : Mat d) (n : ℕ) :
    V^n ∈ Submodule.span ℂ (Set.range (fun i : Fin d => V ^ i.val)) := by
  have hdeg : V.charpoly.natDegree = d := by simp [Matrix.charpoly_natDegree_eq_dim]
  have hne : V.charpoly ≠ 1 := by
    intro h
    rw [h, natDegree_one] at hdeg
    omega
  let p : ℂ[X] := (X^n) %ₘ V.charpoly
  have hp : p.natDegree < d := (natDegree_modByMonic_lt (X^n) V.charpoly_monic hne).trans_eq hdeg
  have hev : aeval V p = V^n := by
    unfold p
    rw [aeval_modByMonic_eq_self_of_root (Matrix.aeval_self_charpoly V)]
    simp
  rw [← hev, aeval_eq_sum_range' hp]
  apply Submodule.sum_mem
  intro i hi
  apply Submodule.smul_mem
  exact Submodule.subset_span ⟨⟨i, Finset.mem_range.mp hi⟩,rfl⟩

theorem frob (A : Mat d) :
    ‖A‖^2 = (Aᴴ * A).trace.re := by
  have h := Matrix.frobenius_norm_sq_eq_trace A
  rw [Matrix.trace_mul_comm] at h
  change (↑‖A‖ : ℂ)^2 = (Aᴴ * A).trace at h
  rw [← Complex.ofReal_pow] at h
  exact congrArg Complex.re h

theorem trace_bound (A : Mat d) :
    ‖A.trace‖^2 ≤ d * (Aᴴ * A).trace.re := by
  have h := Matrix.norm_trace_mul_le_frobenius_norm (1 : Mat d) A
  rw [Matrix.one_mul] at h
  have h1 : ‖(1 : Mat d)‖^2 = (d : ℝ) := by
    simp [frob, Matrix.trace_one]
  have hs := pow_le_pow_left₀ (norm_nonneg _) h 2
  rwa [mul_pow, h1, frob A] at hs

theorem entry_sum (A : Mat d) :
    (Aᴴ * A).trace.re = ∑ i, ∑ j, ‖A i j‖^2 := by
  rw [Matrix.trace_mul_comm]
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.conjTranspose_apply,
    Complex.re_sum, Complex.star_def, Complex.mul_conj, Complex.ofReal_re, Complex.sq_norm]

theorem square_frame {m : ℕ} (A : Matrix (Fin m) (Fin J) ℂ) :
    ‖(Aᴴ * A).trace‖^2 ≤ m * ∑ i, ∑ j, ‖(Aᴴ * A) i j‖^2 := by
  have h := trace_bound (A * Aᴴ)
  rw [Matrix.trace_mul_comm A Aᴴ, Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose,
    ← Matrix.mul_assoc (A * Aᴴ) A Aᴴ, Matrix.trace_mul_cycle (A * Aᴴ) A Aᴴ] at h
  rw [← entry_sum]
  simp only [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose, Matrix.mul_assoc] at *
  exact h

abbrev Flat (n : ℕ) := EuclideanSpace ℂ (Fin n × Fin n)

def flat : Mat d →ₗ[ℂ] Flat d where
  toFun A := WithLp.toLp 2 (fun p => A p.1 p.2)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem flatten_pair (A B : Mat d) :
    inner ℂ (flat A) (flat B) = (Aᴴ * B).trace := by
  rw [EuclideanSpace.inner_eq_star_dotProduct, dotProduct, Fintype.sum_prod_type]
  simp only [flat, Pi.star_apply,
    Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.conjTranspose_apply]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => mul_comm _ _

theorem powers_frame {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    [FiniteDimensional ℂ E] (hd : 0 < d) (V : Mat d) (L : Mat d →ₗ[ℂ] E)
    (a : Fin J → ℕ) :
    ‖∑ i, inner ℂ (L (V^(a i))) (L (V^(a i)))‖^2 ≤
      d * ∑ i, ∑ j, ‖inner ℂ (L (V^(a i))) (L (V^(a j)))‖^2 := by
  let S := Submodule.span ℂ (Set.range fun i : Fin d => V ^ i.val)
  let H := S.map L
  let m := finrank ℂ H
  have hd' : m ≤ d := by
    apply (Submodule.finrank_map_le L S).trans
    simpa only [Fintype.card_fin, Set.finrank, S] using
      (finrank_range_le_card (R := ℂ) (fun i : Fin d => V ^ i.val))
  let y : Fin J → H := fun i => ⟨L (V^(a i)), V^(a i), span_powers hd V (a i), rfl⟩
  let b := stdOrthonormalBasis ℂ H
  let A : Matrix (Fin m) (Fin J) ℂ := fun k i => inner ℂ (b k) (y i)
  have h (i j : Fin J) :
      (Aᴴ * A) i j = inner ℂ (L (V^(a i))) (L (V^(a j))) := by
    change (Aᴴ * A) i j = inner ℂ (y i) (y j)
    rw [Matrix.mul_apply, ← b.sum_inner_mul_inner]
    apply Finset.sum_congr rfl
    intro k _
    rw [Matrix.conjTranspose_apply]
    change star (inner ℂ (b k) (y i)) * inner ℂ (b k) (y j) = _
    congr 1
    exact inner_conj_symm _ _
  have hbound := square_frame A
  simp only [Matrix.trace, Matrix.diag_apply, h] at hbound
  exact hbound.trans (mul_le_mul_of_nonneg_right (by exact_mod_cast hd') (by positivity))

theorem placements (U M : Mat d) (hu : U * Uᴴ = 1) (K : ℕ) :
    (K : ℝ)^2 * ‖M.trace‖^2 ≤
      d * ∑ r : Fin K, ∑ s : Fin K,
        let B := fun t : Fin K => (U^t.val)ᴴ * M * U^t.val
        ((B r)ᴴ * B s).trace.re := by
  let B := fun t : Fin K => (U^t.val)ᴴ * M * U^t.val
  have un (n : ℕ) : U^n * (U^n)ᴴ = 1 := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ, Matrix.conjTranspose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc U, hu,
        Matrix.one_mul, ih]
  have tr (t : Fin K) : (B t).trace = M.trace := by
    unfold B
    rw [Matrix.trace_mul_cycle, un, Matrix.one_mul]
  have hb := trace_bound (∑ i : Fin K, B i)
  rw [Matrix.trace_sum, Matrix.conjTranspose_sum, Finset.sum_mul] at hb
  simp only [tr, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
    norm_mul, Complex.norm_natCast, mul_pow, Finset.mul_sum, Matrix.trace_sum,
    Complex.re_sum] at hb
  simpa only [Finset.mul_sum] using hb

theorem comparison (J K d : ℕ) (hd : 0 < d) (U V : Mat d)
    (_hu : Uᴴ * U = 1) (hu' : U * Uᴴ = 1)
    (hv : Vᴴ * V = 1) (_hv' : V * Vᴴ = 1) :
    (J : ℝ)^2 * (K : ℝ)^2 ≤
      ∑ a : Fin J, ∑ b : Fin J, ∑ r : Fin K, ∑ s : Fin K,
        let A := (V^a.val)ᴴ * V^b.val
        let B := fun t : Fin K => (U^t.val)ᴴ * A * U^t.val
        ((B r)ᴴ * B s).trace.re := by
  have un (n : ℕ) : (V^n)ᴴ * V^n = 1 := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ, Matrix.conjTranspose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc (V^n)ᴴ,
        ih, Matrix.one_mul, hv]
  have h := powers_frame hd V flat (fun i : Fin J => i.val)
  simp only [flatten_pair, un, Matrix.trace_one, Fintype.card_fin, Finset.sum_const,
    Finset.card_univ, nsmul_eq_mul, norm_mul, Complex.norm_natCast, mul_pow] at h
  have hd' : (0:ℝ) < d := by exact_mod_cast hd
  apply (mul_le_mul_iff_right₀ hd').mp
  apply (mul_le_mul_iff_right₀ hd').mp
  refine le_trans (b := (d : ℝ) * (K^2 * ∑ a : Fin J, ∑ b : Fin J,
      ‖((V^a.val)ᴴ * V^b.val).trace‖^2)) ?_ ?_
  · convert mul_le_mul_of_nonneg_left h (sq_nonneg (K : ℝ)) using 1 <;> ring
  · apply mul_le_mul_of_nonneg_left _ hd'.le
    simp only [Finset.mul_sum]
    refine Finset.sum_le_sum fun a _ => Finset.sum_le_sum fun b _ => ?_
    simpa only [Finset.mul_sum] using placements U ((V^a.val)ᴴ * V^b.val) hu' K

end
end Frame380
/-! R380. Transport a finite matrix bound to the original loop values.
The nonzero assumption excludes the zero-dimensional record allowed by the law. -/
namespace Front380

open Matrix InsideKernel.Reconstruction

theorem from_law {M : Type*} [Monoid M] [StarMul M]
    (W : M → ℂ) (law : Law W) (hne : W 1 ≠ 0) (u v : M)
    (hu : star u * u = 1) (hu' : u * star u = 1)
    (hv : star v * v = 1) (hv' : v * star v = 1)
    (J K : ℕ) :
    (J : ℝ)^2 * (K : ℝ)^2 ≤
      ∑ a : Fin J, ∑ b : Fin J, ∑ r : Fin K, ∑ s : Fin K,
        let x := star (v^a.val) * v^b.val
        let w := fun t : Fin K => star (u^t.val) * x * u^t.val
        (W (star (w r) * w s)).re := by
  obtain ⟨d, Q, hQ⟩ := (one_law_iff_quantum W).mp law
  have hd : 0 < d := by
    apply Nat.pos_of_ne_zero
    intro h0
    apply hne
    rw [← hQ, map_one, Matrix.trace_one, Fintype.card_fin, h0, Nat.cast_zero]
  have huQ : (Q.act u)ᴴ * Q.act u = 1 := by rw [← Q.echo, ← map_mul, hu, map_one]
  have huQ' : Q.act u * (Q.act u)ᴴ = 1 := by rw [← Q.echo, ← map_mul, hu', map_one]
  have hvQ : (Q.act v)ᴴ * Q.act v = 1 := by rw [← Q.echo, ← map_mul, hv, map_one]
  have hvQ' : Q.act v * (Q.act v)ᴴ = 1 := by rw [← Q.echo, ← map_mul, hv', map_one]
  simpa only [← hQ, Q.echo, map_mul, map_pow] using
    Frame380.comparison J K d hd (Q.act u) (Q.act v) huQ huQ' hvQ hvQ'


end Front380

namespace Frame380
open Matrix
noncomputable section
variable {d J K : ℕ}
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

/-- Stack the state after all possible prefix lengths. -/
def stack (L : Mat d →ₗ[ℂ] E) (U : Mat d) (K : ℕ) :
    Mat d →ₗ[ℂ] PiLp 2 (fun _ : Fin K => E) where
  toFun A := WithLp.toLp 2 (fun i => L (A * U^i.val))
  map_add' A B := by
    ext i
    change L ((A+B) * U^i.val) = L (A * U^i.val) + L (B * U^i.val)
    rw [add_mul, map_add]
  map_smul' z A := by
    ext i
    change L ((z • A) * U^i.val) = z • L (A * U^i.val)
    rw [Matrix.smul_mul, map_smul]

theorem gram (L : Mat d →ₗ[ℂ] E) (U A B : Mat d) (K : ℕ) :
    inner ℂ (stack L U K A) (stack L U K B) =
      ∑ i : Fin K, inner ℂ (L (A * U^i.val)) (L (B * U^i.val)) := by
  rw [PiLp.inner_apply]
  rfl

theorem cancel (V : Mat d) (h : Vᴴ * V = 1) (n : ℕ) :
    (V^n)ᴴ * V^n = 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, Matrix.conjTranspose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc (V^n)ᴴ,
        ih, Matrix.one_mul, h]

theorem place_pair (L : Mat d →ₗ[ℂ] E)
    (hc : ∀ A B, inner ℂ (L A) (L B) = inner ℂ (L 1) (L (Aᴴ * B)))
    (U V : Mat d) (hv : Vᴴ * V = 1) (K a b : ℕ) (hab : a ≤ b) :
    inner ℂ (stack L U K (V^a)) (stack L U K (V^b)) =
      inner ℂ (L 1) (∑ r : Fin K, L ((U^r.val)ᴴ * V^(b-a) * U^r.val)) := by
  rw [gram, inner_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [hc, Matrix.conjTranspose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc (V^a)ᴴ]
  have eq : (V^a)ᴴ * V^b = V^(b-a) := by
    have hb : V^b = V^a * V^(b-a) := by rw [← pow_add, Nat.add_sub_of_le hab]
    rw [hb, ← Matrix.mul_assoc, cancel V hv, Matrix.one_mul]
  rw [eq, Matrix.mul_assoc]

theorem place_squared (L : Mat d →ₗ[ℂ] E)
    (hc : ∀ A B, inner ℂ (L A) (L B) = inner ℂ (L 1) (L (Aᴴ * B)))
    (hn : ‖L 1‖ = 1) (U V : Mat d) (hv : Vᴴ * V = 1) (K a b : ℕ) :
    ‖inner ℂ (stack L U K (V^a)) (stack L U K (V^b))‖^2 ≤
      ‖∑ r : Fin K, L ((U^r.val)ᴴ * V^(Nat.dist a b) * U^r.val)‖^2 := by
  apply pow_le_pow_left₀ (norm_nonneg _)
  rcases le_total a b with h|h
  · rw [place_pair L hc U V hv K a b h, show Nat.dist a b = b-a by unfold Nat.dist; omega]
    exact (norm_inner_le_norm _ _).trans (by rw [hn,one_mul])
  · rw [← norm_inner_symm, place_pair L hc U V hv K b a h,
        show Nat.dist a b = a-b by unfold Nat.dist; omega]
    exact (norm_inner_le_norm _ _).trans (by rw [hn,one_mul])

theorem arbitrary_start [FiniteDimensional ℂ E] (hd : 0 < d) (L : Mat d →ₗ[ℂ] E)
    (hc : ∀ A B, inner ℂ (L A) (L B) = inner ℂ (L 1) (L (Aᴴ * B)))
    (hn : ‖L 1‖ = 1) (U V : Mat d) (hu : Uᴴ * U = 1) (hv : Vᴴ * V = 1)
    (J K : ℕ) :
    (J : ℝ)^2 * (K : ℝ)^2 ≤
    d * ∑ a : Fin J, ∑ b : Fin J,
      ‖∑ r : Fin K, L ((U^r.val)ᴴ * V^(Nat.dist a.val b.val) * U^r.val)‖^2 := by
  have hp := powers_frame hd V (stack L U K) (fun i : Fin J => i.val)
  have h (m : ℕ) :
      inner ℂ (stack L U K (V^m)) (stack L U K (V^m)) = (K : ℂ) := by
    rw [place_pair L hc U V hv K m m le_rfl, Nat.sub_self, pow_zero, inner_sum]
    have hz : inner ℂ (L 1) (L 1) = 1 := by
      simp [inner_self_eq_norm_sq_to_K, hn]
    simp only [cancel U hu, hz, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, nsmul_eq_mul, mul_one]
  have hdiag : ‖∑ a : Fin J, inner ℂ (stack L U K (V^a.val))
      (stack L U K (V^a.val))‖^2 = (J : ℝ)^2 * (K : ℝ)^2 := by
    simp only [h, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
      norm_mul, Complex.norm_natCast, mul_pow]
  rw [← hdiag]
  apply hp.trans
  apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg d)
  exact Finset.sum_le_sum fun a _ => Finset.sum_le_sum fun b _ =>
    place_squared L hc hn U V hv K a.val b.val

end
end Frame380


namespace Frame380
open Matrix
noncomputable section
variable {d J K : ℕ}

def prepare (F : Mat d) : Mat d →ₗ[ℂ] Flat d where
  toFun M := flat (M * F)
  map_add' A B := by simp only [add_mul, map_add]
  map_smul' z A := by simp only [Matrix.smul_mul, map_smul, RingHom.id_apply]

theorem prep_pair (F A B : Mat d) :
    inner ℂ (prepare F A) (prepare F B) =
      inner ℂ (prepare F 1) (prepare F (Aᴴ * B)) := by
  change inner ℂ (flat (A*F)) (flat (B*F)) = inner ℂ (flat (1*F)) (flat (Aᴴ*B*F))
  rw [flatten_pair, flatten_pair, Matrix.one_mul, Matrix.conjTranspose_mul]
  simp only [Matrix.mul_assoc]

theorem prep_norm (F : Mat d) (hn : (Fᴴ * F).trace = 1) :
    ‖prepare F 1‖ = 1 := by
  have h : inner ℂ (prepare F 1) (prepare F 1) = 1 := by
    change inner ℂ (flat (1*F)) (flat (1*F)) = 1
    rw [Matrix.one_mul, flatten_pair, hn]
  rw [inner_self_eq_norm_sq_to_K] at h
  change (↑‖prepare F 1‖ : ℂ)^2 = 1 at h
  rw [← Complex.ofReal_pow] at h
  have hs : ‖prepare F 1‖^2 = 1 := by simpa only [Complex.ofReal_re, Complex.one_re] using congrArg Complex.re h
  nlinarith [norm_nonneg (prepare F 1)]

/-- The actual forward-only word, with exactly j consecutive V calls. -/
def schedule (U V : Mat d) (K j : ℕ) :=
  ∑ r : Fin K, U^(K-1-r.val) * V^j * U^r.val

theorem forward (U V : Mat d) (hu' : U * Uᴴ = 1) (K j : ℕ) :
    schedule U V K j =
      U^(K-1) * (∑ r : Fin K, (U^r.val)ᴴ * V^j * U^r.val) := by
  have un (n : ℕ) : U^n * (U^n)ᴴ = 1 := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ, Matrix.conjTranspose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc U, hu',
        Matrix.one_mul, ih]
  unfold schedule
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun r _ => ?_
  have head : U^(K-1) * (U^r.val)ᴴ = U^(K-1-r.val) := by
    have hu : U^(K-1) = U^(K-1-r.val) * U^r.val := by
      rw [← pow_add, Nat.sub_add_cancel (show r.val ≤ K-1 by omega)]
    rw [hu, Matrix.mul_assoc, un, Matrix.mul_one]
  rw [← Matrix.mul_assoc, ← Matrix.mul_assoc, head]

def energy (F U V : Mat d) (K j : ℕ) : ℝ :=
  let M := schedule U V K j * F
  (Mᴴ * M).trace.re

theorem energy_eq (F U V : Mat d) (hu : Uᴴ * U = 1) (hu' : U * Uᴴ = 1)
    (K j : ℕ) :
    energy F U V K j =
      ‖∑ r : Fin K, prepare F ((U^r.val)ᴴ * V^j * U^r.val)‖^2 := by
  let Z := (∑ r : Fin K, (U^r.val)ᴴ * V^j * U^r.val) * F
  have h : (U^(K-1)*Z)ᴴ * (U^(K-1)*Z) = Zᴴ*Z := by
    rw [Matrix.conjTranspose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc (U^(K-1))ᴴ,
      cancel U hu, Matrix.one_mul]
  unfold energy
  rw [forward U V hu', ← map_sum]
  dsimp only
  rw [Matrix.mul_assoc (U^(K-1))]
  change ((U^(K-1)*Z)ᴴ * (U^(K-1)*Z)).trace.re = ‖flat Z‖^2
  rw [h, ← flatten_pair Z Z, inner_self_eq_norm_sq_to_K]
  change ((↑‖flat Z‖ : ℂ)^2).re = _
  rw [← Complex.ofReal_pow, Complex.ofReal_re]

theorem diagonal_energy (F U V : Mat d) (hn : (Fᴴ * F).trace = 1)
    (hu : Uᴴ * U = 1) (hu' : U * Uᴴ = 1) (K : ℕ) :
    energy F U V K 0 = (K : ℝ)^2 := by
  rw [energy_eq F U V hu hu']
  simp only [pow_zero, mul_one, cancel U hu, Finset.sum_const, Finset.card_univ, Fintype.card_fin]
  rw [← Nat.cast_smul_eq_nsmul ℂ, norm_smul, Complex.norm_natCast, prep_norm F hn, mul_one]

def tally (F U V : Mat d) (J K : ℕ) : ℝ :=
  ∑ a : Fin J, ∑ b : Fin J,
    if a = b then 0 else energy F U V K (Nat.dist a.val b.val) - K

theorem unpack (F U V : Mat d) (hn : (Fᴴ * F).trace = 1)
    (hu : Uᴴ * U = 1) (hu' : U * Uᴴ = 1) (J K : ℕ) :
    (∑ a : Fin J, ∑ b : Fin J, energy F U V K (Nat.dist a.val b.val)) =
      tally F U V J K + (J : ℝ)*K*(J+K-1) := by
  have h (a b : Fin J) :
      energy F U V K (Nat.dist a.val b.val) =
        (if a = b then 0 else energy F U V K (Nat.dist a.val b.val) - K) +
          ((if a = b then (K : ℝ)^2-K else 0) + K) := by
    by_cases hab : a = b
    · subst b
      simp [Nat.dist, diagonal_energy F U V hn hu hu']
    · simp [hab]
  unfold tally
  conv_lhs => enter [2,a,2,b]; rw [h]
  simp only [Finset.sum_add_distrib, Finset.sum_ite_eq, Finset.mem_univ, ite_true,
    Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  ring

theorem single_device (hd : 0 < d) (F U V : Mat d) (hn : (Fᴴ * F).trace = 1)
    (hu : Uᴴ * U = 1) (hu' : U * Uᴴ = 1) (hv : Vᴴ * V = 1) (J K : ℕ) :
    (J : ℝ)*K*(J*K - d*(J+K-1)) ≤ d * tally F U V J K := by
  have h := arbitrary_start hd (prepare F) (prep_pair F) (prep_norm F hn) U V hu hv J K
  simp_rw [← energy_eq F U V hu hu'] at h
  rw [unpack F U V hn hu hu'] at h
  linarith only [h]

end
end Frame380

#print axioms Frame380.span_powers
#print axioms Frame380.frob
#print axioms Frame380.trace_bound
#print axioms Frame380.entry_sum
#print axioms Frame380.square_frame
#print axioms Frame380.flatten_pair
#print axioms Frame380.powers_frame
#print axioms Frame380.placements
#print axioms Frame380.comparison
#print axioms Front380.from_law
#print axioms Frame380.gram
#print axioms Frame380.cancel
#print axioms Frame380.place_pair
#print axioms Frame380.place_squared
#print axioms Frame380.arbitrary_start
#print axioms Frame380.prep_pair
#print axioms Frame380.prep_norm
#print axioms Frame380.forward
#print axioms Frame380.energy_eq
#print axioms Frame380.diagonal_energy
#print axioms Frame380.unpack
#print axioms Frame380.single_device
