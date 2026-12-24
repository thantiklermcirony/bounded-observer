import InsideKernel.SignedSum

/-!
# Capacity is a whole number

The rules of `WebRules` take the capacity of each observer to be a whole number. Here that is
derived. It is enough that each observer is bounded somewhere: rule 3 holds at *some* size.

* `joined_stay`: staying put as one of the trips lowers the size of rule 3 by one.
* `capacity_whole`: if rule 3 holds at some size, the value of staying put is a whole number `m`,
  and rule 3 holds at size `m + 1`.
* `capacity_exact`: it fails at size `m`. So `m` is exactly how many things can be told apart.
* `bounded_web_iff_quantum`: Theorem 1 with no capacity assumed.
-/

namespace InsideKernel.Reconstruction

open scoped ComplexOrder

universe u v

section Capacity

variable {M : Type*} [Monoid M]

/-- If one trip is staying put, rule 3 at size `k + 1` is `W 1 - k` times rule 3 at size `k`. -/
theorem joined_stay (W : M → ℂ) (k : ℕ) (a : Fin k → M) :
    joined W (k + 1) (Fin.cons 1 a) = (W 1 - k) * joined W k a := by
  rw [joined]
  simp only [Fin.cons_zero, Fin.tail_cons, mul_one, Function.update_eq_self, Finset.sum_const,
    Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  ring

/-- **Capacity is a whole number.** -/
theorem capacity_whole (W : M → ℂ) : ∀ k : ℕ, (∀ a, joined W (k + 1) a = 0) →
    ∃ m : ℕ, m ≤ k ∧ W 1 = m ∧ ∀ a, joined W (m + 1) a = 0 := by
  intro k
  induction k with
  | zero =>
    intro h
    have := joined_stay W 0 Fin.elim0
    rw [h] at this
    exact ⟨0, le_rfl, by simpa [joined] using this.symm, h⟩
  | succ k ih =>
    intro h
    by_cases h1 : W 1 = ((k + 1 : ℕ) : ℂ)
    · exact ⟨k + 1, le_rfl, h1, h⟩
    · obtain ⟨m, hm, h2⟩ := ih fun a => by
        have := joined_stay W (k + 1) a
        rw [h] at this
        exact (mul_eq_zero.mp this.symm).resolve_left (sub_ne_zero.mpr h1)
      exact ⟨m, hm.trans (Nat.le_succ k), h2⟩

/-- Rule 3 fails at size `m` when the capacity is `m`, so no smaller bound would do. -/
theorem capacity_exact (W : M → ℂ) (m : ℕ) (h : W 1 = m) : joined W m (fun _ => 1) ≠ 0 := by
  rw [joined_const W 1 (one_mul 1), h]
  refine Finset.prod_ne_zero_iff.mpr fun i hi => sub_ne_zero.mpr ?_
  exact_mod_cast (Finset.mem_range.mp hi).ne'

end Capacity

variable {V : Type u}

/-- The rules for a web with no capacity named. Each observer is bounded somewhere, and that is all. -/
structure BoundedWeb (L : Links.{u, v} V) (W : ∀ x, L.Hom x x → ℂ) : Prop where
  /-- Rule 1: a round trip has the same value wherever it is entered. -/
  cyc : ∀ {x y} (g : L.Hom y x) (h : L.Hom x y), W x (L.comp g h) = W y (L.comp h g)
  /-- Rule 2: no negative chances, for any trips from `x` to `y`. -/
  pos : ∀ {x y} (k : ℕ) (g : Fin k → L.Hom x y) (c : Fin k → ℂ),
    0 ≤ ∑ i, ∑ j, star (c i) * c j * W x (L.comp (L.echo (g i)) (g j))
  /-- Rule 3: for each observer there is some number of trips at which the signed sum is zero. -/
  bounded : ∀ x, ∃ k : ℕ, ∀ a : Fin (k + 1) → L.Hom x x, signedSum (W x) (k + 1) a = 0

/-- Values that obey the rules have a whole-number capacity at every observer. -/
theorem BoundedWeb.capacity {L : Links.{u, v} V} {W : ∀ x, L.Hom x x → ℂ} (H : BoundedWeb L W) :
    ∃ n : V → ℕ, WebRules L n W := by
  have : ∀ x, ∃ m : ℕ, W x 1 = m ∧ ∀ a, joined (W x) (m + 1) a = 0 := fun x => by
    obtain ⟨k, hk⟩ := H.bounded x
    obtain ⟨m, -, h⟩ := capacity_whole (W x) k fun a => (joined_eq_signedSum _ _ _).trans (hk a)
    exact ⟨m, h⟩
  choose n h1 h2 using this
  exact ⟨n, H.cyc, H.pos, h2, h1⟩

/-- **Theorem 1 with no capacity assumed.** Round trips obey rules 1 to 3, with each observer bounded
somewhere, exactly when they are the traces of a web of finite quantum records. -/
theorem bounded_web_iff_quantum (L : Links.{u, v} V) (W : ∀ x, L.Hom x x → ℂ) :
    BoundedWeb L W ↔ ∃ (n : V → ℕ) (Q : RecordWeb L n), ∀ x g, (Q.act g).trace = W x g := by
  constructor
  · intro H
    obtain ⟨n, hn⟩ := H.capacity
    exact ⟨n, hn.quantum⟩
  · rintro ⟨n, hQ⟩
    have H := (web_rules_iff_quantum L n W).mpr hQ
    exact ⟨H.cyc, H.pos, fun x => ⟨n x, fun a => (joined_eq_signedSum _ _ _).symm.trans (H.bounded x a)⟩⟩

/-- The capacities are fixed by the values. -/
theorem capacity_unique {L : Links.{u, v} V} {W : ∀ x, L.Hom x x → ℂ} {n m : V → ℕ}
    (H : WebRules L n W) (H' : WebRules L m W) : n = m := by
  funext x
  have : (n x : ℂ) = m x := (H.one x).symm.trans (H'.one x)
  exact_mod_cast this

end InsideKernel.Reconstruction
