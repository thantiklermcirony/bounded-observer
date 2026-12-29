import Mathlib

/-! Integer outer products. The two index sets and the table of multiplicities
are input. Nothing here asserts that the physical controls supply such a table. -/

namespace Split363
variable {I J : Type*}

def Splits (M : I → J → ℕ) : Prop :=
  ∃ (r : I → ℕ) (s : J → ℕ), (∀ i, 0 < r i) ∧ (∀ j, 0 < s j) ∧
    ∀ i j, M i j = r i * s j

def Pivot (M : I → J → ℕ) (p : I) (q : J) : Prop :=
  ∀ i j, M p q * M i j = M i q * M p j

def Minors (M : I → J → ℕ) : Prop := ∀ p q, Pivot M p q

theorem minors_of_split {M : I → J → ℕ} (h : Splits M) : Minors M := by
  obtain ⟨r, s, _, _, h⟩ := h
  intro p q i j
  simp only [h]
  ac_rfl

variable [Fintype J]

def content (v : J → ℕ) : ℕ := Finset.univ.gcd v

theorem content_scale (a : ℕ) (v : J → ℕ) :
    content (fun j => a * v j) = a * content v := by
  simp [content, Finset.gcd_mul_left]

theorem content_pos (v : J → ℕ) (q : J) (h : 0 < v q) : 0 < content v := by
  exact Nat.pos_of_ne_zero (Finset.gcd_ne_zero_iff.mpr ⟨q, Finset.mem_univ _, h.ne'⟩)

def primitive (v : J → ℕ) (j : J) : ℕ := v j / content v

theorem decompose (v : J → ℕ) (j : J) : content v * primitive v j = v j := by
  exact Nat.mul_div_cancel' (Finset.gcd_dvd (Finset.mem_univ j))

theorem primitive_content (v : J → ℕ) (hv : 0 < content v) : content (primitive v) = 1 := by
  apply Nat.eq_of_mul_eq_mul_left hv
  rw [← content_scale, Nat.mul_one, show (fun j => content v * primitive v j) = v from
      funext (decompose v)]

theorem canonical {M : I → J → ℕ} (p : I) (q : J)
    (hp : 0 < M p q) (h : Pivot M p q) :
    ∀ i j, M i j = content (M i) * primitive (M p) j := by
  intro i j
  have scaled : M p q * content (M i) = M i q * content (M p) := by
    rw [← content_scale, ← content_scale]
    exact congrArg content (funext (h i))
  apply Nat.eq_of_mul_eq_mul_left hp
  rw [h i j, ← Nat.mul_assoc, scaled, Nat.mul_assoc, decompose]

theorem split_iff_pivot {M : I → J → ℕ} (pos : ∀ i j, 0 < M i j) (p : I) (q : J) :
    Splits M ↔ Pivot M p q := by
  refine ⟨fun h => minors_of_split h p q, fun h => ?_⟩
  refine ⟨fun i => content (M i), primitive (M p), fun i => content_pos _ q (pos i q),
    ?_, canonical p q (pos p q) h⟩
  intro j
  apply Nat.pos_of_ne_zero
  intro hz
  have bad := decompose (M p) j
  rw [hz, Nat.mul_zero] at bad
  exact (pos p j).ne bad

theorem split_iff_minors [Nonempty I] [Nonempty J] {M : I → J → ℕ}
    (pos : ∀ i j, 0 < M i j) : Splits M ↔ Minors M := by
  refine ⟨minors_of_split, fun h => ?_⟩
  obtain ⟨p⟩ := ‹Nonempty I›
  obtain ⟨q⟩ := ‹Nonempty J›
  exact (split_iff_pivot pos p q).mpr (h p q)

/- Every other factorization moves a single common divisor out of all
row contents and into the primitive right factor. -/
theorem classify {M : I → J → ℕ} (p : I) (q : J) (hp : 0 < M p q)
    (h : Pivot M p q) (r : I → ℕ) (s : J → ℕ) :
    (∀ i j, M i j = r i * s j) ↔
    (∀ i, content (M i) = r i * content s) ∧
    (∀ j, s j = content s * primitive (M p) j) := by
  constructor
  · intro e
    have hr (i : I) : content (M i) = r i * content s := by
      rw [← content_scale]
      exact congrArg content (funext (e i))
    refine ⟨hr, ?_⟩
    intro j
    have pos : 0 < r p := by
      rw [e] at hp
      exact Nat.pos_of_mul_pos_right hp
    apply Nat.eq_of_mul_eq_mul_left pos
    rw [← e p j, ← Nat.mul_assoc, ← hr, decompose]
  · rintro ⟨hr, hs⟩ i j
    rw [canonical p q hp h i j, hr i, Nat.mul_assoc, ← hs j]

theorem possible_content [Fintype I] {M : I → J → ℕ}
    (p : I) (q : J) (hp : 0 < M p q) (h : Pivot M p q) (d : ℕ) :
    (∃ (r : I → ℕ) (s : J → ℕ), (∀ i j, M i j = r i * s j) ∧ content s = d) ↔
    d ∣ content (fun i => content (M i)) := by
  constructor
  · rintro ⟨r, s, e, rfl⟩
    apply Finset.dvd_gcd
    intro i _
    change content s ∣ content (M i)
    rw [((classify p q hp h r s).mp e).1 i]
    exact dvd_mul_left _ _
  · intro hd
    have divides (i : I) : d ∣ content (M i) :=
      Finset.dvd_gcd_iff.mp hd i (Finset.mem_univ _)
    refine ⟨fun i => content (M i) / d, fun j => d * primitive (M p) j, ?_, ?_⟩
    · intro i j
      rw [canonical p q hp h i j, ← Nat.mul_assoc, Nat.div_mul_cancel (divides i)]
    · rw [content_scale, primitive_content _ (content_pos _ q hp), Nat.mul_one]

#print axioms minors_of_split
#print axioms content_scale
#print axioms content_pos
#print axioms decompose
#print axioms primitive_content
#print axioms canonical
#print axioms split_iff_pivot
#print axioms split_iff_minors
#print axioms classify
#print axioms possible_content

end Split363
