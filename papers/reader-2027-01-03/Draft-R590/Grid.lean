import Mathlib
/- Finite fields and rings are allowed for the counter. Coordinates live on the
   unwrapped cover, and the field equations need only hold on the rectangle. -/
namespace Diamond
variable {R : Type*} [CommRing R]

def diff (f : ℕ → ℕ → R) (u v : ℕ) :=
  f u v - f u 0 - f 0 v + f 0 0

theorem along (a : ℕ → ℕ → R) (u j : ℕ)
    (h : ∀ i < u, a (i+1) j = a i j + 1) : a u j - a 0 j = (u:R) := by
  induction u with
  | zero => simp
  | succ n ih =>
    have hs := ih (fun i hi => h i (by omega))
    rw [h n (by omega), Nat.cast_succ, add_sub_right_comm, hs]

theorem volume (a b : ℕ → ℕ → R) (u v : ℕ)
    (ha : ∀ i < u, ∀ j < v, a (i+1) j = a i j + 1)
    (hb : ∀ i ≤ u, ∀ j < v, b i (j+1) = b i j + a i j) :
    diff b u v = (u:R) * v := by
  induction v with
  | zero => simp [diff]
  | succ n ih =>
    have h := ih (fun i hi j hj => ha i hi j (by omega))
      (fun i hi j hj => hb i hi j (by omega))
    have w := along a u n (fun i hi => ha i hi n (by omega))
    unfold diff at *
    rw [hb u le_rfl n (by omega), hb 0 (by omega) n (by omega), Nat.cast_succ]
    linear_combination h + w

theorem reunion (f : ℕ → ℕ → R) (u v : ℕ) (m c : R) :
    (m + 2*f 0 0 - f u 0) + (c - f 0 v) + f u v - (m+c+f 0 0) = diff f u v := by
  unfold diff
  ring

theorem total (d : ℕ → R) (c : R) (h : ∀ n, d (n+1) - d n = c) (n : ℕ) :
    d n - d 0 = (n:R)*c := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Nat.cast_succ]
    linear_combination (h k) + ih

theorem dilation (u v : ℝ) (pos : u+v ≠ 0) :
    1-((u-v)/(u+v))^2 = 4*u*v/(u+v)^2 := by
  field_simp
  ring

theorem stamps (d : ℚ) : (4 + 6*d + d/4) - (4 + d + 6*d/19) = 375*d/76 := by
  ring

theorem aliasing : (4 : ZMod 10007) = 10011 := by decide
end Diamond
#print axioms Diamond.along
#print axioms Diamond.volume
#print axioms Diamond.reunion
#print axioms Diamond.total
#print axioms Diamond.dilation
#print axioms Diamond.stamps
#print axioms Diamond.aliasing
