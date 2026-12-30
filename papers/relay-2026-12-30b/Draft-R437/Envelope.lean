import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Envelope437

def dropAt (s : ℕ → ℝ) (n : ℕ) : ℝ := s n - s (n+1)

structure Quiet (s : ℕ → ℝ) : Prop where
  nonneg : ∀ n, 0 ≤ s n
  falling : ∀ n, s (n+1) ≤ s n
  flattening : ∀ n, dropAt s (n+1) ≤ dropAt s n

-- A cone predicate permits the positive semidefinite cone on Hermitian matrices.
-- No multiplication on the ordered space is required.
variable {E : Type*} [AddCommGroup E] [Module ℝ E]

def orbit (T : E →ₗ[ℝ] E) (n : ℕ) (x : E) : E := T^[n] x

def survival (T : E →ₗ[ℝ] E) (τ : E →ₗ[ℝ] ℝ) (e : E) (n : ℕ) : ℝ :=
  τ (orbit T n e)

theorem next (T : E →ₗ[ℝ] E) (n : ℕ) (x : E) :
    orbit T (n+1) x = T (orbit T n x) := Function.iterate_succ_apply' T n x

theorem orbitPositive (T : E →ₗ[ℝ] E) (C : E → Prop) (x : E)
    (pos : ∀ y, C y → C (T y)) (hx : C x) (n : ℕ) : C (orbit T n x) := by
  induction n with
  | zero => exact hx
  | succ n ih =>
    rw [next]
    exact pos _ ih

theorem orbitDifference (T : E →ₗ[ℝ] E) (e : E) (n : ℕ) :
    orbit T n (e - T e) = orbit T n e - orbit T (n+1) e := by
  induction n with
  | zero => rfl
  | succ n ih => rw [next T n (e - T e), ih, map_sub, ← next, ← next]

theorem dropTrace (T : E →ₗ[ℝ] E) (τ : E →ₗ[ℝ] ℝ) (e : E) (n : ℕ) :
    dropAt (survival T τ e) n = τ (orbit T n (e - T e)) := by
  rw [orbitDifference, map_sub]
  rfl

theorem process (T : E →ₗ[ℝ] E) (τ : E →ₗ[ℝ] ℝ) (e : E) (C : E → Prop)
    (init : C e) (subunital : C (e - T e))
    (positive : ∀ y, C y → C (T y)) (faith : ∀ y, C y → 0 ≤ τ y)
    (trace : ∀ y, C y → τ (T y) ≤ τ y) :
    Quiet (survival T τ e) := by
  constructor
  · intro n
    exact faith _ (orbitPositive T C e positive init n)
  · intro n
    apply sub_nonneg.mp
    rw [← dropAt, dropTrace]
    exact faith _ (orbitPositive T C _ positive subunital n)
  · intro n
    rw [dropTrace, dropTrace, next]
    exact trace _ (orbitPositive T C _ positive subunital n)

variable {s : ℕ → ℝ}

theorem tailLine (h : Quiet s) (m k : ℕ) :
    s m - (k : ℝ) * dropAt s (m-1) ≤ s (m+k) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have hd := (antitone_nat_of_succ_le h.flattening)
      (show m-1 ≤ m+k by omega)
    change s (m+k) - s (m+k+1) ≤ dropAt s (m-1) at hd
    rw [Nat.cast_succ, ← Nat.add_assoc]
    linarith only [ih, hd]

theorem envelope (h : Quiet s) (m k : ℕ) (hm : 1 ≤ m) :
    max 0 (s m - (k : ℝ)*(s (m-1) - s m)) ≤ s (m+k) ∧ s (m+k) ≤ s m := by
  have low := tailLine h m k
  rw [dropAt, Nat.sub_add_cancel hm] at low
  exact ⟨max_le (h.nonneg _) low,
    (antitone_nat_of_succ_le h.falling) (Nat.le_add_right m k)⟩

-- Earlier observed drops can be averaged over any nonempty prefix interval.
theorem accumulated (h : Quiet s) (a n m : ℕ) (hn : a+n ≤ m) :
    (n : ℝ) * dropAt s (m-1) ≤ s a - s (a+n) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hd := (antitone_nat_of_succ_le h.flattening)
      (show a+n ≤ m-1 by omega)
    change dropAt s (m-1) ≤ s (a+n) - s (a+n+1) at hd
    rw [Nat.cast_succ, ← Nat.add_assoc]
    linarith only [ih (by omega), hd]

theorem noisySecant (h : Quiet s) (a d k : ℕ) (hd : 0 < d) (L U V : ℝ)
    (early : s a ≤ U) (late : L ≤ s (a+d)) (upper : s (a+d) ≤ V) :
    max 0 (L - (k : ℝ)*((U-L)/(d : ℝ))) ≤ s (a+d+k) ∧
      s (a+d+k) ≤ V := by
  have slope : dropAt s (a+d-1) ≤ (U-L)/(d : ℝ) := by
    rw [le_div_iff₀ (Nat.cast_pos.mpr hd)]
    linarith only [accumulated h a d (a+d) le_rfl, early, late]
  refine ⟨max_le (h.nonneg _) ?_, ?_⟩
  · linarith only [tailLine h (a+d) k, late,
      mul_le_mul_of_nonneg_left slope (Nat.cast_nonneg k)]
  · exact le_trans ((antitone_nat_of_succ_le h.falling) (Nat.le_add_right _ _)) upper

-- Extremizers in the abstract class of quiet sequences.
-- A realization by a physical channel is a separate question.
noncomputable def extend (s : ℕ → ℝ) (m : ℕ) (r : ℝ) (n : ℕ) : ℝ :=
  if n < m then s n else max 0 (s m - ((n-m : ℕ) : ℝ)*r)

theorem after (s : ℕ → ℝ) (m : ℕ) (r : ℝ) (k : ℕ) :
    extend s m r (m+k) = max 0 (s m - (k : ℝ)*r) := by
  simp [extend]

theorem agree (h : Quiet s) (m : ℕ) (r : ℝ) (n : ℕ) (hn : n ≤ m) :
    extend s m r n = s n := by
  rcases hn.eq_or_lt with e | e
  · subst n
    simp [extend, max_eq_right (h.nonneg m)]
  · simp [extend, e]

theorem dropBefore (h : Quiet s) (m : ℕ) (r : ℝ) (n : ℕ) (hn : n < m) :
    dropAt (extend s m r) n = dropAt s n := by
  rw [dropAt, agree h m r n hn.le, agree h m r (n+1) hn]
  rfl

theorem dropAfter (s : ℕ → ℝ) (m : ℕ) (r : ℝ) (hr : 0 ≤ r)
    (n : ℕ) (hn : m ≤ n) :
    dropAt (extend s m r) n = min r (extend s m r n) := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hn
  rw [dropAt, Nat.add_assoc, after, after, Nat.cast_succ]
  have aux (x : ℝ) : max 0 x - max 0 (x-r) = min r (max 0 x) := by
    rcases le_total x 0 with hx | hx
    · rw [max_eq_left hx, max_eq_left (show x-r ≤ 0 by linarith), min_eq_right hr]
      ring
    · rw [max_eq_right hx]
      rcases le_total r x with he | he
      · rw [min_eq_left he, max_eq_right (sub_nonneg.mpr he)]
        ring
      · rw [min_eq_right he, max_eq_left (sub_nonpos.mpr he)]
        ring
  rw [show s m - ((k : ℝ)+1)*r = s m - (k : ℝ)*r - r by ring]
  exact aux _

theorem extendQuiet (h : Quiet s) (m : ℕ) (r : ℝ) (hr : 0 ≤ r)
    (slope : r ≤ dropAt s (m-1)) : Quiet (extend s m r) := by
  have hn (n : ℕ) : 0 ≤ extend s m r n := by
    unfold extend
    split
    · exact h.nonneg _
    · exact le_max_left _ _
  have down (n : ℕ) : extend s m r (n+1) ≤ extend s m r n := by
    apply sub_nonneg.mp
    rw [← dropAt]
    rcases lt_or_ge n m with e | e
    · rw [dropBefore h m r n e]
      exact sub_nonneg.mpr (h.falling n)
    · rw [dropAfter s m r hr n e]
      exact le_min hr (hn n)
  refine ⟨hn, down, ?_⟩
  intro n
  rcases lt_or_ge n m with e | e
  · rw [dropBefore h m r n e]
    rcases lt_or_ge (n+1) m with e' | e'
    · rw [dropBefore h m r _ e']
      exact h.flattening n
    · rw [dropAfter s m r hr _ e', show n = m-1 by omega]
      exact le_trans (min_le_left _ _) slope
  · rw [dropAfter s m r hr _ (by omega), dropAfter s m r hr n e]
    exact min_le_min le_rfl (down n)

theorem envelopeAttained (h : Quiet s) (m : ℕ) (hm : 1 ≤ m) :
    ∃ lo hi : ℕ → ℝ, Quiet lo ∧ Quiet hi ∧
      (∀ n ≤ m, lo n = s n ∧ hi n = s n) ∧
      (∀ k : ℕ, lo (m+k) = max 0 (s m - (k : ℝ)*(s (m-1)-s m)) ∧ hi (m+k) = s m) := by
  have dr : 0 ≤ dropAt s (m-1) := sub_nonneg.mpr (h.falling _)
  refine ⟨extend s m (dropAt s (m-1)), extend s m 0,
    extendQuiet h m _ dr le_rfl, extendQuiet h m 0 le_rfl dr, ?_, ?_⟩
  · intro n hn
    exact ⟨agree h m _ n hn, agree h m _ n hn⟩
  · intro k
    rw [after, after, dropAt, Nat.sub_add_cancel hm, mul_zero, sub_zero,
      max_eq_right (h.nonneg m)]
    exact ⟨rfl, rfl⟩

-- Every intermediate value is attained, at one chosen positive horizon.
theorem feasibleAt (h : Quiet s) (m k : ℕ) (hm : 1 ≤ m) (hk : 0 < k) (b : ℝ) :
    (∃ z : ℕ → ℝ, Quiet z ∧ (∀ n ≤ m, z n = s n) ∧ z (m+k) = b) ↔
      max 0 (s m - (k : ℝ)*(s (m-1)-s m)) ≤ b ∧ b ≤ s m := by
  constructor
  · rintro ⟨z, hz, prefixEq, last⟩
    have bound := envelope hz m k hm
    rwa [last, prefixEq m le_rfl, prefixEq (m-1) (Nat.sub_le m 1)] at bound
  · rintro ⟨lower, upper⟩
    have h₀ := (max_le_iff.mp lower).1
    have h₁ := (max_le_iff.mp lower).2
    have hk' : 0 < (k : ℝ) := Nat.cast_pos.mpr hk
    let r := (s m - b) / (k : ℝ)
    have hr : 0 ≤ r := div_nonneg (sub_nonneg.mpr upper) hk'.le
    have hs : r ≤ dropAt s (m-1) := by
      unfold r
      rw [div_le_iff₀ hk', dropAt, Nat.sub_add_cancel hm]
      linarith only [h₁]
    refine ⟨extend s m r, extendQuiet h m r hr hs, agree h m r, ?_⟩
    rw [after]
    unfold r
    rw [mul_div_cancel₀ _ hk'.ne', sub_sub_cancel, max_eq_right h₀]

end Envelope437

#print axioms Envelope437.next
#print axioms Envelope437.orbitPositive
#print axioms Envelope437.orbitDifference
#print axioms Envelope437.dropTrace
#print axioms Envelope437.process
#print axioms Envelope437.tailLine
#print axioms Envelope437.envelope
#print axioms Envelope437.accumulated
#print axioms Envelope437.noisySecant
#print axioms Envelope437.after
#print axioms Envelope437.agree
#print axioms Envelope437.dropBefore
#print axioms Envelope437.dropAfter
#print axioms Envelope437.extendQuiet
#print axioms Envelope437.envelopeAttained
#print axioms Envelope437.feasibleAt
