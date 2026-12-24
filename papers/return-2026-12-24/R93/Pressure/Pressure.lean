import Mathlib

/-! R93. Per-element energies and what compression comparisons identify. -/
namespace BO93.Pressure

theorem separate {X Q : Type*} (x₀ : X) (q₀ : Q) (E : X → Q → ℝ) :
    (∀ x i j, E x i - E x j = E x₀ i - E x₀ j) ↔
    ∃ C : X → ℝ, ∀ x i, E x i = E x₀ i + C x := by
  constructor
  · intro h
    exact ⟨fun x => E x q₀ - E x₀ q₀, fun x i => by linarith [h x i q₀]⟩
  · rintro ⟨C,h⟩ x i j
    rw [h x i, h x j]
    ring

theorem exchange (d : ℕ → ℝ) :
    (∀ i j, d (i+1) + d j = d i + d (j+1)) ↔
    ∀ k : ℕ, d k = d 0 + k * (d 1 - d 0) := by
  constructor
  · intro h k
    induction k with
    | zero => simp
    | succ k ih =>
      push_cast
      linarith [h k 0]
  · intro h i j
    rw [h (i+1),h (j+1),h i,h j]
    push_cast
    ring

theorem chain (d : ℕ → ℝ) (ε : ℝ) (h : ∀ i, |d (i+1) - d i| ≤ ε) (k : ℕ) :
    |d k - d 0| ≤ k * ε := by
  induction k with
  | zero => simp
  | succ k ih =>
    push_cast
    have ht := abs_add_le (d (k+1) - d k) (d k - d 0)
    rw [sub_add_sub_cancel] at ht
    linarith [h k]

theorem focus (E F : ℝ → ℝ) {n x y : ℝ} (hn : 0 < n)
    (he : HasDerivAt E x n) (hf : HasDerivAt F y n) :
    (n * E n + n^2*x - (n * F n + n^2*y))/n =
        (E n - F n) + n * deriv (E - F) n := by
  rw [(he.sub hf).deriv]
  field_simp
  ring

theorem parcel (f : ℝ → ℝ) (h : ∀ n t : ℝ, 0 ≤ n → 0 ≤ t → f (n+t) = f n + f t)
    {n a b : ℝ} (hn : 0 < n) (hd : HasDerivAt f a n) (h0 : HasDerivAt f b 0) :
    a = b := by
  have he : HasDerivAt (fun t => f (n+t)) a 0 := by
    have hh := (show HasDerivAt f a (n+0) by simpa).comp 0
      ((hasDerivAt_id' (0 : ℝ)).const_add n)
    simpa [Function.comp_def] using hh
  have eq : Set.EqOn (fun t => f n + f t) (fun t => f (n+t)) (Set.Ici (0 : ℝ)) :=
    fun t ht => (h n t hn.le ht).symm
  have he' := (h0.const_add (f n)).hasDerivWithinAt (s := Set.Ici (0 : ℝ))
  exact UniqueDiffWithinAt.eq_deriv (Set.Ici (0 : ℝ)) (uniqueDiffWithinAt_Ici (0 : ℝ)) he.hasDerivWithinAt
    (he'.congr eq.symm (h n 0 hn.le le_rfl))

#print axioms separate
#print axioms exchange
#print axioms chain
#print axioms focus
#print axioms parcel
end BO93.Pressure
