import Time
import Pack

namespace Derive389
open Time389 Pack389
variable {X : Type*} [LinearOrder X] {e : X} {p : X → X → X}
    {E : ℕ → X → X → Prop}

structure Replay (e : X) (p : X → X → X) (E : ℕ → X → X → Prop) : Prop where
  first : ∀ x, e ≤ x
  start : ∀ x, p x e = x
  initial : ∀ x, p e x = x
  order : ∀ x, StrictMono (p x)
  onto : ∀ x y, x ≤ y → ∃ v, p x v = y
  same : ∀ i x a b, E i (p x a) (p x b) ↔ E i a b
  visible : ∀ x y, x < y → ∃ j, Fits (E j) x y 1
  finer : ∀ j k, j ≤ k → ∀ a b, E j a b → E k a b
  finite : ∀ j x, ∃ n, Best (E j) e x n

variable (r : Replay e p E)
include r in
theorem packing {N : ℕ → X → ℕ} (cap : ∀ j x, Best (E j) e x (N j x)) :
    Counts e p N := by
  have cross (j : ℕ) (x y : X) :
      N j x + N j y ≤ N j (p x y) ∧ N j (p x y) ≤ N j x + N j y + 1 := by
    have onto : ∀ a b, p x a ≤ b → ∃ z, p x z = b := by
      intro a b h
      have t := (r.order x).monotone (r.first a)
      rw [r.start] at t
      exact r.onto x b (t.trans h)
    have v := Pack389.move (p x) (r.order x) onto (r.same j x) (cap j y)
    rw [r.start] at v
    exact crossing (cap j x) v (cap j (p x y))
  refine ⟨r.first,?_,r.initial,?_,?_,?_,fun j x y => (cross j x y).1,
    fun j x y => (cross j x y).2⟩
  · intro j
    have h := (cross j e e).1
    rw [r.start] at h
    omega
  · intro x y h
    obtain ⟨v,hv⟩ := r.onto x y h.le
    have t : p x e < p x v := by rw [r.start,hv]; exact h
    exact ⟨v,(r.order x).lt_iff_lt.mp t,hv⟩
  · intro x hx
    obtain ⟨j,f⟩ := r.visible e x hx
    exact ⟨j,(cap j x).2 _ f⟩
  · intro j x y le
    have v := join (cap j x).1 (Fits.nil (E:= E j) le)
    exact (cap j y).2 _ v

include r in
theorem refine_hits {a b : X} {n j k : ℕ} (jk : j ≤ k)
    (h : Fits (E j) a b n) : Fits (E k) a b n := by
  induction h with
  | nil g => exact .nil g
  | step l g h _ ih => exact .step l g (r.finer j k jk _ _ h) ih

include r in
theorem many [DenselyOrdered X] (n : ℕ) (x : X) (h : e < x) :
    ∃ j, Fits (E j) e x n := by
  induction n generalizing x with
  | zero => exact ⟨0,.nil h.le⟩
  | succ n ih =>
    obtain ⟨z,l,u⟩ := exists_between h
    obtain ⟨j,f⟩ := ih z l
    obtain ⟨k,g⟩ := r.visible z x u
    exact ⟨max j k,join (refine_hits r (le_max_left _ _) f)
      (refine_hits r (le_max_right _ _) g)⟩

include r in
theorem clock [DenselyOrdered X] (u : X) (hu : e < u) :
    ∃! t : X → ℝ, StrictMono t ∧ t e = 0 ∧ t u = 1 ∧
      ∀ x y, t (p x y) = t x + t y := by
  choose N cap using r.finite
  have large (b : ℝ) : ∃ j, b < (N j u : ℝ) := by
    obtain ⟨n,hn⟩ := exists_nat_gt b
    obtain ⟨j,f⟩ := many r n u hu
    exact ⟨j,hn.trans_le (by exact_mod_cast (cap j u).2 n f)⟩
  refine ⟨_,scale (packing r cap) u hu large,?_⟩
  rintro t ⟨mono,start,unit,h⟩
  funext x
  exact Time389.unique r.first u t mono start unit h x

end Derive389
#print axioms Derive389.packing
#print axioms Derive389.refine_hits
#print axioms Derive389.many
#print axioms Derive389.clock
