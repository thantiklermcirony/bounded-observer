import InsideKernel.Skeleton

/-!
# Which records determine a unique chance rule?

An extension of Daniel John Murray's `only_one_chance_rule` in
`InsideKernel/Skeleton.lean` (The Bounded Observer, 17 December 2026).
The three-term positivity argument below is adapted from that proof.
We retain the law and all assumptions on chances. We replace the share-one
hypothesis with a necessary and sufficient test on loop values.
-/

namespace RecordTest

open Matrix InsideKernel.Reconstruction
open scoped ComplexOrder

variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ} {e g : M} {n : ℕ}

/-- The chance hypotheses of `only_one_chance_rule` grouped together. -/
structure Admissible (W : M → ℂ) (e : M) (p : M → ℂ) : Prop where
  one : p 1 = 1
  sure : p e = 1
  pos : ∀ (m : ℕ) (g : Fin m → M) (c : Fin m → ℂ),
    0 ≤ ∑ i, ∑ j, star (c i) * c j * p (star (g i) * g j)
  blind : ∀ (m : ℕ) (g : Fin m → M) (c : Fin m → ℂ),
    (∀ b, ∑ i, c i * W (g i * b) = 0) → ∑ i, c i * p (g i) = 0

/-- The defect is evaluated entirely on trips. -/
def defect (W : M → ℂ) (e g : M) : ℂ :=
  W e * W (e * star g * e * g * e) - star (W (e * g)) * W (e * g)

private theorem sandwich {p : M → ℂ} (hp : Admissible W e p) (he : star e * e = e)
    (g : M) : p g = p (e * g * e) := by
  have self : star e = e := by
    have := congrArg star he
    rwa [star_mul, star_star, he, eq_comm] at this
  have again : e * e = e := by rwa [self] at he
  have look : ∀ (y : M) (z : ℂ), 0 ≤ p (star y * y) + z * (p (star y) - p (star y * e)) +
      star z * (p y - p (e * y)) := by
    intro y z
    have h := hp.pos 3 ![y, 1, e] ![1, z, -z]
    simp only [Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.tail_cons, Matrix.head_cons, star_one, one_mul, mul_one, self, again, star_neg, hp.one,
      hp.sure] at h
    convert h using 1
    ring
  have after : ∀ y, p y = p (y * e) := fun y => by
    have := slope_zero _ _ _ (look (star y))
    rw [star_star] at this
    exact sub_eq_zero.mp this
  refine Eq.trans ?_ (after (e * g))
  apply sub_eq_zero.mp
  apply slope_zero (p (star g * g)) _ (p (star g) - p (star g * e))
  intro z
  have := look g (star z)
  rw [star_star] at this
  convert this using 1
  ring

private theorem trace_identity {E X : Matrix (Fin n) (Fin n) ℂ}
    (es : Eᴴ = E) (ee : E * E = E) (ex : E * X = X)
    {z : ℂ} (hz : z * trace E = trace X) :
    trace ((X - z • E)ᴴ * (X - z • E)) = trace (Xᴴ * X) - z * star (trace X) := by
  have hx := congrArg Matrix.conjTranspose ex
  rw [Matrix.conjTranspose_mul, es] at hx
  rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_smul, es, sub_mul, mul_sub, mul_sub, Matrix.mul_smul, hx,
    Matrix.smul_mul, ex, Matrix.smul_mul, Matrix.mul_smul, ee, Matrix.trace_sub,
    Matrix.trace_sub, Matrix.trace_sub, Matrix.trace_smul, Matrix.trace_conjTranspose,
    Matrix.trace_smul, Matrix.trace_smul, Matrix.trace_smul]
  simp only [smul_eq_mul, hz, sub_self, sub_zero]

/-- Vanishing of the defect means exactly that the compressed trip is scalar. -/
theorem defect_iff (Q : QuantumWeb M n) (hQ : ∀ a, (Q.act a).trace = W a)
    (he : star e * e = e) (ht : W e ≠ 0) (g : M) :
    defect W e g = 0 ↔ Q.act e * Q.act g * Q.act e = (W (e * g) / W e) • Q.act e := by
  obtain ⟨es, ee⟩ := question_matrix Q he
  let E := Q.act e
  let X := E * Q.act g * E
  have ex : E * X = X := by unfold X E; rw [← mul_assoc, ← mul_assoc, ee]
  have xt : trace X = W (e * g) := by
    unfold X E
    rw [Matrix.trace_mul_cycle, ee, ← map_mul, hQ]
  have xx : trace (Xᴴ * X) = W (e * star g * e * g * e) := by
    unfold X E
    rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, es, ← Q.echo, ← hQ]
    simp only [map_mul, ← mul_assoc]
    rw [mul_assoc (Q.act e * Q.act (star g)) (Q.act e) (Q.act e), ee]
  have hz : W (e * g) / W e * trace E = trace X := by rw [xt, show trace E = _ from hQ e, div_mul_cancel₀ _ ht]
  change defect W e g = 0 ↔ X = _ • E
  rw [← sub_eq_zero (a := X), ← Matrix.trace_conjTranspose_mul_self_eq_zero_iff, trace_identity es ee ex hz,
    xx, xt, sub_eq_zero, defect, sub_eq_zero, div_mul_eq_mul_div, eq_div_iff ht]
  rw [mul_comm (W e), mul_comm (W (e * g))]

/-- The forward implication for a single trip. -/
theorem forced (law : Law W) (he : star e * e = e) (ht : W e ≠ 0)
    {p : M → ℂ} (hp : Admissible W e p) (hg : defect W e g = 0) :
    p g = W (e * g) / W e := by
  obtain ⟨n, Q, hQ⟩ := (one_law_iff_quantum W).mp law
  have scalar := (defect_iff Q hQ he ht g).mp hg
  have h := hp.blind 2 ![e * g * e, e] ![1, -(W (e * g) / W e)] fun b => by
    simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_fin_one, one_mul]
    rw [← hQ (e * g * e * b), ← hQ (e * b), map_mul, map_mul, map_mul, map_mul, scalar, smul_mul_assoc,
      Matrix.trace_smul, smul_eq_mul]
    ring
  simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_fin_one,
    one_mul, hp.sure, mul_one] at h
  rw [sandwich hp he g]
  linear_combination h

private noncomputable def state (Q : QuantumWeb M n) (X : Matrix (Fin n) (Fin n) ℂ) (a : M) : ℂ :=
  trace (Xᴴ * Q.act a * X) / trace (Xᴴ * X)

private theorem state_ok (Q : QuantumWeb M n) (hQ : ∀ a, (Q.act a).trace = W a)
    {X : Matrix (Fin n) (Fin n) ℂ} (hx : X ≠ 0) (ex : Q.act e * X = X) :
    Admissible W e (state Q X) := by
  have h : trace (Xᴴ * X) ≠ 0 := mt Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp hx
  constructor
  · rw [state, map_one, mul_one, div_self h]
  · rw [state, mul_assoc, ex, div_self h]
  · intro m a c
    simp only [state, ← mul_div_assoc, ← Finset.sum_div]
    apply div_nonneg _ (Matrix.posSemidef_conjTranspose_mul_self X).trace_nonneg
    have q := (Matrix.posSemidef_conjTranspose_mul_self (∑ i, c i • (Q.act (a i) * X))).trace_nonneg
    convert q using 1
    simp only [Matrix.conjTranspose_sum, Matrix.conjTranspose_smul, Finset.sum_mul_sum,
      Matrix.trace_sum, Matrix.smul_mul, Matrix.mul_smul, Matrix.trace_smul, smul_eq_mul,
      Matrix.conjTranspose_mul, map_mul, Q.echo, mul_assoc]
    exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => mul_left_comm _ _ _
  · intro m a c hzero
    let B := ∑ i, c i • Q.act (a i)
    have hb : ∀ b, trace (B * Q.act b) = 0 := by
      intro b
      unfold B
      simp only [Matrix.sum_mul, Matrix.smul_mul, Matrix.trace_sum, Matrix.trace_smul, smul_eq_mul,
        ← map_mul, hQ]
      exact hzero b
    have b0 : B = 0 := by
      apply Matrix.trace_mul_conjTranspose_self_eq_zero_iff.mp
      have hm : Bᴴ = ∑ i, star (c i) • Q.act (star (a i)) := by
        simp only [B, Matrix.conjTranspose_sum, Matrix.conjTranspose_smul, Q.echo]
      rw [hm]
      simp only [Matrix.mul_sum, Matrix.mul_smul, Matrix.trace_sum, Matrix.trace_smul, hb,
        smul_zero, Finset.sum_const_zero]
    have bz : trace (Xᴴ * B * X) = 0 := by rw [b0, mul_zero, zero_mul, Matrix.trace_zero]
    simp only [B, Matrix.mul_sum, Matrix.sum_mul, Matrix.mul_smul, Matrix.smul_mul,
      Matrix.trace_sum, Matrix.trace_smul, smul_eq_mul] at bz
    simp only [state, ← mul_div_assoc, ← Finset.sum_div, bz, zero_div]

/-- The trace ratio always gives one admissible rule, even when others exist. -/
theorem ratio_admissible (law : Law W) (he : star e * e = e) (ht : W e ≠ 0) :
    Admissible W e (fun a => W (e * a) / W e) := by
  obtain ⟨n, Q, hQ⟩ := (one_law_iff_quantum W).mp law
  obtain ⟨es, ee⟩ := question_matrix Q he
  have ne : Q.act e ≠ 0 := fun h => ht (by rw [← hQ, h, Matrix.trace_zero])
  have p := state_ok Q hQ ne ee
  have eq : state Q (Q.act e) = fun a => W (e * a) / W e := by
    funext a
    rw [state, es, ee, Matrix.trace_mul_cycle, ee, ← map_mul, hQ, hQ]
  exact eq ▸ p

private theorem polarize {E G : Matrix (Fin n) (Fin n) ℂ} (es : Eᴴ = E) (ee : E * E = E)
    (h : ∀ Y, E * Y = Y → trace (Yᴴ * G * Y) = 0) : E * G * E = 0 := by
  let X := E * G * E
  have ex : E * X = X := by unfold X; rw [← mul_assoc, ← mul_assoc, ee]
  have hX := congrArg Matrix.conjTranspose ex
  rw [Matrix.conjTranspose_mul, es] at hX
  have cross : trace (Xᴴ * G * E) = 0 := by
    apply slope_zero 0 _ (trace (Eᴴ * G * X))
    intro z
    have k := h (X + z • E) (by rw [mul_add, ex, Matrix.mul_smul, ee])
    simp only [Matrix.conjTranspose_add, Matrix.conjTranspose_smul, add_mul, mul_add,
      Matrix.smul_mul, Matrix.mul_smul, Matrix.trace_add, Matrix.trace_smul, smul_eq_mul,
      h X ex, h E ee, mul_zero, add_zero] at k
    apply le_of_eq
    symm
    linear_combination k
  apply Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp
  change trace (Xᴴ * (E * G * E)) = 0
  rw [← mul_assoc, ← mul_assoc, hX, cross]

/-- A single trip has its value forced if and only if its loop defect vanishes. -/
theorem defect_iff_forced (law : Law W) (he : star e * e = e) (ht : W e ≠ 0) (g : M) :
    defect W e g = 0 ↔ ∀ p, Admissible W e p → p g = W (e * g) / W e := by
  refine ⟨fun hg _ hp => forced law he ht hp hg, ?_⟩
  intro h
  obtain ⟨n, Q, hQ⟩ := (one_law_iff_quantum W).mp law
  obtain ⟨es, ee⟩ := question_matrix Q he
  let z := W (e * g) / W e
  let G := Q.act g - z • (1 : Matrix (Fin n) (Fin n) ℂ)
  have u : Q.act e * G * Q.act e = 0 := by
    apply polarize es ee
    intro Y ey
    by_cases hy : Y = 0
    · rw [hy, mul_zero, Matrix.trace_zero]
    have hy' : trace (Yᴴ * Y) ≠ 0 := mt Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp hy
    have k := h _ (state_ok Q hQ hy ey)
    unfold state at k
    unfold G
    rw [mul_sub, Matrix.mul_smul, mul_one, sub_mul, Matrix.smul_mul,
      Matrix.trace_sub, Matrix.trace_smul, smul_eq_mul, sub_eq_zero]
    exact (div_eq_iff hy').mp k
  unfold G at u
  rw [mul_sub, Matrix.mul_smul, mul_one, sub_mul, Matrix.smul_mul, ee, sub_eq_zero] at u
  exact (defect_iff Q hQ he ht g).mpr u

/-- Full criterion, with existence included. No share-one assumption is needed. -/
theorem unique_chance_iff (law : Law W) (he : star e * e = e) (ht : W e ≠ 0) :
    (∃! p, Admissible W e p) ↔ ∀ g, defect W e g = 0 := by
  have ha := ratio_admissible law he ht
  constructor
  · intro h g
    apply (defect_iff_forced law he ht g).mpr
    intro p hp
    exact congrFun (h.unique hp ha) g
  · intro h
    exact ⟨_, ha, fun _ hp => funext fun g => forced law he ht hp (h g)⟩

#print axioms defect_iff
#print axioms ratio_admissible
#print axioms defect_iff_forced
#print axioms unique_chance_iff
end RecordTest
