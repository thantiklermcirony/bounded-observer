import Energy

namespace Reuse
noncomputable section
open Energy

def series (p : ℝ) : ℕ → ℝ
  | 0 => 0
  | n+1 => 1+p*series p n

theorem seriesPos {p : ℝ} (hp : 0 ≤ p) (n : ℕ) : 0 < series p (n+1) := by
  induction n with
  | zero => simp [series]
  | succ n ih => exact add_pos_of_pos_of_nonneg zero_lt_one (mul_nonneg hp ih.le)

theorem geometric (p : ℝ) (n : ℕ) : (1-p)*series p n = 1-p^n := by
  induction n with
  | zero => simp [series]
  | succ n ih =>
    rw [series,pow_succ]
    linarith only [congrArg (fun x => p*x) ih]

theorem propagate {p e l : ℝ} (hp : 0 ≤ p) (x y : ℕ → ℝ) (unit : y 0 = 1)
    (n : ℕ) (step : ∀ j, j ≤ n → p*y j ≤ x (j+1)+l)
    (error : ∀ j, j ≤ n → x j ≤ y j + e) :
    p^(n+1) ≤ x (n+1) + l*series p (n+1) + p*e*series p n := by
  induction n with
  | zero =>
    have z := step 0 le_rfl
    rw [unit] at z
    simpa [series] using z
  | succ n ih =>
    have v := ih (fun j hj => step j (Nat.le_succ_of_le hj))
       (fun j hj => error j (Nat.le_succ_of_le hj))
    have r := step (n+1) le_rfl
    have u := error (n+1) le_rfl
    have a : series p (n+1+1) = 1+p*series p (n+1) := rfl
    have b : series p (n+1) = 1+p*series p n := rfl
    rw [pow_succ,a,b]
    rw [b] at v
    linarith only [r,mul_le_mul_of_nonneg_left u hp,mul_le_mul_of_nonneg_left v hp]

theorem bound {p e : ℝ} (hp : 0 < p) (x y : ℕ → ℝ) (unit : y 0 = 1)
    (n : ℕ) (last : x (n+1) = 0) (step : ∀ j, j ≤ n → p*y j ≤ x (j+1))
    (error : ∀ j, j ≤ n → x j ≤ y j + e) : p^n ≤ e*series p n := by
  have h := propagate hp.le x y unit n (l:=0)
    (fun j hj => by simpa using step j hj) error
  apply le_of_mul_le_mul_left _ hp
  rw [last,pow_succ] at h
  linarith only [h]

def Passes (d : ℝ) : Prop :=
  ∃ (n : ℕ) (p e l : ℝ) (x y : ℕ → ℝ), 0 < p ∧ y 0 = 1 ∧ x (n+1) = 0 ∧
    (∀ j, j ≤ n → x j ≤ y j + e) ∧
    (d ≠ 0 → ∀ j, j ≤ n → p*y j ≤ x (j+1) + l) ∧
    l*series p (n+1) + p*e*series p n < p^(n+1)

theorem noDraw {d : ℝ} (test : Passes d) : d = 0 := by
  obtain ⟨n,p,e,l,x,y,hp,unit,last,error,step,safe⟩ := test
  by_contra b
  have h := propagate hp.le x y unit n (step b) error
  rw [last,zero_add] at h
  exact safe.not_ge h

variable {S E I : Type*} [Fintype S]

def Tested (e : E → S → ℝ) : Prop := ∀ x, Passes (∑ s, e x s)

theorem measured {e : E → S → ℝ} (tests : Tested e) : Balanced e :=
  fun x => noDraw (tests x)

theorem reuseToGeometry [LinearOrder I] (e : E → S → ℝ) (p : I → E → S → ℝ)
    (c : I → S → ℝ) (g : I → I → S → ℝ)
    (base : Tested e)
    (rank : ∀ f : S → ℝ, (∀ x, ∑ s, e x s * f s = 0) → ∀ a b, f a = f b)
    (diag : ∀ i a, g i i a = (c i a)^2 - 1)
    (symm : ∀ i j a, g i j a = g j i a)
    (single : ∀ i u, u = 1 ∨ u = -1 →
      Tested (fun x a => once (c i a) u (p i x a) (e x a)))
    (pair : ∀ i j, i < j → ∀ u, u = 1 ∨ u = -1 →
      Tested (fun x a => twice (c i a) (c j a) (g i j a) u (p i x a) (p j x a) (e x a))) :
    Balanced e ∧ (∀ i a b, c i a = c i b) ∧ (∀ i, Balanced (p i)) ∧
    (∀ i j a b, g i j a = g i j b) :=
  ⟨measured base, energyToGeometry e p c g rank diag symm
    (fun i u sign => measured (single i u sign))
    (fun i j lt u sign => measured (pair i j lt u sign))⟩

end
end Reuse

#print axioms Reuse.seriesPos
#print axioms Reuse.geometric
#print axioms Reuse.propagate
#print axioms Reuse.bound
#print axioms Reuse.noDraw
#print axioms Reuse.measured
#print axioms Reuse.reuseToGeometry
