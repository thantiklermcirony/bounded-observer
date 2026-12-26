import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Scales
open Finset
noncomputable section
variable {S X I : Type*} [Fintype S]

def Same (t : S → ℝ) := ∀ s u, t s = t u
def Balanced (e : X → S → ℝ) := ∀ x, ∑ s, e x s = 0
def Separates (e a b : X → S → ℝ) :=
  ∀ f g h : S → ℝ,
    (∀ x, ∑ s, (e x s*f s + a x s*g s + b x s*h s) = 0) →
    Same f ∧ Same g ∧ Same h

def plus (e v : X → S → ℝ) (t : S → ℝ) (x : X) (s : S) :=
  t s * (e x s + v x s)
def minus (e v : X → S → ℝ) (r : S → ℝ) (x : X) (s : S) :=
  r s * (e x s - v x s)

theorem singles {e v b : X → S → ℝ} {t r : S → ℝ}
    (pt : ∀ s, 0 < t s) (pr : ∀ s, 0 < r s)
    (sep : Separates e (plus e v t) b) (rev : Balanced (minus e v r)) :
    Same t ∧ Same r := by
  have z := sep (fun s => 2*r s) (fun s => -(r s/t s)) (fun _ => 0) (by
    intro x
    refine Eq.trans ?_ (rev x)
    apply sum_congr rfl
    intro s _
    have h := (pt s).ne'
    unfold plus minus
    field_simp
    ring)
  have sr : Same r := fun s u => by linarith only [z.1 s u]
  refine ⟨?_,sr⟩
  intro s u
  have eq := neg_injective (z.2.1 s u)
  rw [sr s u] at eq
  exact (mul_left_cancel₀ (pr u).ne' ((div_eq_div_iff (pt s).ne' (pt u).ne').mp eq)).symm

theorem removeGain {e v w : X → S → ℝ} {t r : S → ℝ}
    (pt : ∀ s, 0 < t s) (pr : ∀ s, 0 < r s)
    (st : Same t) (sr : Same r)
    (sep : Separates e (plus e v t) (plus e w r)) : Separates e v w := by
  intro f g h z
  have d := sep (fun s => f s - g s - h s) (fun s => g s/t s) (fun s => h s/r s)
    (by
      intro x
      rw [← z x]
      apply sum_congr rfl
      intro s _
      have a := (pt s).ne'
      have b := (pr s).ne'
      unfold plus
      field_simp
      ring)
  have sg : Same g := by
    intro s u
    have y := d.2.1 s u
    dsimp only at y
    rw [st s u] at y
    exact (div_left_inj₀ (pt u).ne').mp y
  have sh : Same h := by
    intro s u
    have y := d.2.2 s u
    dsimp only at y
    rw [sr s u] at y
    exact (div_left_inj₀ (pr u).ne').mp y
  refine ⟨?_,sg,sh⟩
  intro s u
  linarith only [d.1 s u,sg s u,sh s u]

def pair (e v w : X → S → ℝ) (k a b : S → ℝ) (x : X) (s : S) :=
  k s * (e x s + a s*v x s + b s*w x s)

theorem coefficients {e v w : X → S → ℝ} {k a b : S → ℝ}
    (pk : ∀ s, 0 < k s) (sep : Separates e v w) (p : Balanced (pair e v w k a b)) :
    Same k ∧ Same a ∧ Same b := by
  have z := sep k (fun s => k s*a s) (fun s => k s*b s)
    (by
      intro x
      rw [← p x]
      apply sum_congr rfl
      intro s _
      unfold pair
      ring)
  exact ⟨z.1,fun s u => mul_left_cancel₀ (pk s).ne'
    (by rw [z.1 s u]; exact (by simpa only [z.1 s u] using z.2.1 s u)),
    fun s u => mul_left_cancel₀ (pk s).ne'
    (by rw [z.1 s u]; exact (by simpa only [z.1 s u] using z.2.2 s u))⟩

omit [Fintype S] in
theorem recoverC {c a b : S → ℝ} (sa : Same a) (sb : Same b) (pb : ∀ s, 0 < b s)
    (form : ∀ s, a s * (1+c s) = c s * (1+b s)) : Same c := by
  intro s u
  have f := form s
  rw [sa s u,sb s u] at f
  have nz : 1+b u-a u ≠ 0 := by
    intro hz
    have hp : a u = 1+b u := by linarith
    have z := form u
    rw [hp] at z
    linarith only [z,pb u]
  apply mul_left_cancel₀ nz
  linarith only [f,form u]

omit [Fintype S] in
theorem recoverG {c d g b : S → ℝ} (sc : Same c) (sd : Same d) (sb : Same b)
    (pb : ∀ s, 0 < b s) (form : ∀ s, b s * (c s*d s+g s) = d s) : Same g := by
  intro s u
  have f := form s
  rw [sc s u,sd s u,sb s u] at f
  apply mul_left_cancel₀ (pb u).ne'
  linarith only [f,form u]

theorem shared (e : X → S → ℝ) (v : I → X → S → ℝ)
    (t r c : I → S → ℝ) (k a b g : I → I → S → ℝ)
    (edge : I → I → Prop) (cover : ∀ i, ∃ j, edge i j)
    (pt : ∀ i s, 0 < t i s) (pr : ∀ i s, 0 < r i s)
    (pk : ∀ i j, edge i j → ∀ s, 0 < k i j s)
    (pb : ∀ i j, edge i j → ∀ s, 0 < b i j s)
    (sep : ∀ i j, edge i j → Separates e (plus e (v i) (t i)) (plus e (v j) (t j)))
    (rev : ∀ i, Balanced (minus e (v i) (r i)))
    (p : ∀ i j, edge i j → Balanced (pair e (v i) (v j) (k i j) (a i j) (b i j)))
    (fa : ∀ i j, edge i j → ∀ s, a i j s * (1+c i s) = c i s * (1+b i j s))
    (fb : ∀ i j, edge i j → ∀ s, b i j s * (c i s*c j s+g i j s) = c j s) :
    (∀ i, Same (c i)) ∧ (∀ i j, edge i j → Same (g i j)) := by
  have t0 (i : I) : Same (t i) := by
    obtain ⟨j,ij⟩ := cover i
    exact (singles (pt i) (pr i) (sep i j ij) (rev i)).1
  have ab (i j : I) (ij : edge i j) : Same (a i j) ∧ Same (b i j) :=
    (coefficients (pk i j ij) (removeGain (pt i) (pt j) (t0 i) (t0 j)
      (sep i j ij)) (p i j ij)).2
  have cs (i : I) : Same (c i) := by
    obtain ⟨j,ij⟩ := cover i
    exact recoverC (ab i j ij).1 (ab i j ij).2 (pb i j ij) (fa i j ij)
  exact ⟨cs,fun i j ij => recoverG (cs i) (cs j) (ab i j ij).2 (pb i j ij) (fb i j ij)⟩

end
end Scales

#print axioms Scales.singles
#print axioms Scales.removeGain
#print axioms Scales.coefficients
#print axioms Scales.recoverC
#print axioms Scales.recoverG
#print axioms Scales.shared
