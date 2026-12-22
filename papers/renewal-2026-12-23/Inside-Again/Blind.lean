import Mathlib
namespace Blind

/-! Indices are representatives 0,...,n-1. away from the middle anti-diagonal
the clock translations of an arithmetic spectrum have two visible endpoints. -/
theorem endpoints (x y n : ℤ) (h : x+y < n-1) :
    min x (n-1-y) = x ∧ min y (n-1-x) = y := by
  exact ⟨min_eq_left (by omega),min_eq_left (by omega)⟩

theorem opposite (x y n : ℤ) (h : n-1 < x+y) :
    min x (n-1-y) = n-1-y ∧ min y (n-1-x) = n-1-x := by
  exact ⟨min_eq_right (by omega),min_eq_right (by omega)⟩

theorem reflection (x y u v n : ℤ)
    (e : min x (n-1-y) = min u (n-1-v))
    (f : min y (n-1-x) = min v (n-1-u)) :
    (x=u ∧ y=v) ∨ (u=n-1-y ∧ v=n-1-x) := by
  omega

theorem obstruction (a : ℤ → ℤ) (n x y : ℤ) (lo : 0 ≤ x) (hi : x < n)
    (lo' : 0 ≤ y) (hi' : y < n)
    (symm : ∀ i, 0 ≤ i → i < n → a (n-1-i)=n-1-a i)
    (grid : ∀ i j, 0 ≤ i → i < n → 0 ≤ j → j < n → a i=a j → i=j)
    (e : a x+a y=a (n-1-y)+a (n-1-x)) : x+y=n-1 := by
  rw [symm y lo' hi',symm x lo hi] at e
  have k := grid x (n-1-y) lo hi (by omega) (by omega)
  rw [symm y lo' hi'] at k
  omega

theorem common (a : ℤ → ℤ) (n x y u v : ℤ) (lo : 0 ≤ x) (hi : x < n)
    (lo' : 0 ≤ y) (hi' : y < n)
    (symm : ∀ i, 0 ≤ i → i < n → a (n-1-i)=n-1-a i)
    (grid : ∀ i j, 0 ≤ i → i < n → 0 ≤ j → j < n → a i=a j → i=j)
    (hx : x+y ≠ n-1) 
    (e : min x (n-1-y) = min u (n-1-v))
    (f : min y (n-1-x) = min v (n-1-u))
    (same : a x+a y=a u+a v) : x=u ∧ y=v := by
  rcases reflection x y u v n e f with ok|⟨rfl,rfl⟩
  · exact ok
  · exact False.elim (hx (obstruction a n x y lo hi lo' hi' symm grid same))

theorem gain (score δ : ℝ) (h : score ≤ 1/2+Real.sqrt δ) (s : score > 1/2)
    (pos : 0 ≤ δ) : (score-1/2)^2 ≤ δ := by
  have e := pow_le_pow_left₀ (by linarith : 0 ≤ score-1/2)
    (by linarith : score-1/2 ≤ Real.sqrt δ) 2
  rwa [Real.sq_sqrt pos] at e

end Blind

#print axioms Blind.endpoints
#print axioms Blind.opposite
#print axioms Blind.reflection
#print axioms Blind.obstruction
#print axioms Blind.common
#print axioms Blind.gain
