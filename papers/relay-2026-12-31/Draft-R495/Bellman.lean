import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Bellman495

theorem propagation {S : Type} (B : (S → ℝ) → (S → ℝ)) (V : ℕ → S → ℝ)
    (base : ∀ s, V 0 s = 0) (step : ∀ n, V (n+1) = B (V n))
    (mono : ∀ f g : S → ℝ, (∀ s, f s ≤ g s) → ∀ s, B f s ≤ B g s)
    (add : ∀ (f : S → ℝ) (u : ℝ) s, B (fun x => f x + u) s = B f s + u)
    (h : S → ℝ) (l r w : ℝ) (range : ∀ s, -w ≤ h s ∧ h s ≤ 0)
    (cert : ∀ s, h s + l ≤ B h s ∧ B h s ≤ h s + r) (n : ℕ) (s : S) :
    h s + n*l ≤ V n s ∧ V n s ≤ h s + (n*r + w) := by
  induction n generalizing s with
  | zero =>
    rw [base]
    constructor <;> norm_num <;> linarith [range s]
  | succ n ih =>
    have lo := mono (fun x => h x + n*l) (V n) (fun x => (ih x).1) s
    have hi := mono (V n) (fun x => h x + (n*r+w)) (fun x => (ih x).2) s
    rw [add] at lo hi
    rw [step, Nat.cast_succ]
    constructor <;> linarith [cert s]

theorem excess (x y w c : ℝ) (h : y ≤ c*x+c) (a : x ≤ w)
    (hc : 0 ≤ c) (hw : c*w+c=w) : y ≤ w := by
  linarith [mul_le_mul_of_nonneg_left a hc]

theorem lower (g : ℝ) (h : 3776416/10000000 < g) :
    6888208/10000000 < (1+g)/2 := by
  linarith

theorem upper (g : ℝ) (h : g < 3776432/10000000) :
    (1+g)/2 < 6888216/10000000 := by
  linarith

end Bellman495

#print axioms Bellman495.propagation
#print axioms Bellman495.excess
#print axioms Bellman495.lower
#print axioms Bellman495.upper
