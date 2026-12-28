import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Sym.Sym2
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R335. Strict middle events about a common centre. Each unordered
straddling pair has exactly one orientation with its first score below
the centre. Distinct outer labels may have equal scores.
-/

namespace Order335
noncomputable section
open Finset

variable {ι : Type*} [DecidableEq ι]

def below (S : Finset ι) (f : ι → ℝ) (c : ℝ) := S.filter fun i => f i < c
def above (S : Finset ι) (f : ι → ℝ) (c : ℝ) := S.filter fun i => c < f i

def pairs (S : Finset ι) (f : ι → ℝ) (c : ℝ) : Finset (Sym2 ι) :=
  ((below S f c).product (above S f c)).image (fun p => s(p.1,p.2))

theorem count (S : Finset ι) (f : ι → ℝ) (c : ℝ) :
    (pairs S f c).card = (below S f c).card * (above S f c).card := by
  unfold pairs
  rw [← card_product]
  apply card_image_of_injOn
  intro p hp q hq e
  rcases Sym2.mk_eq_mk_iff.mp e with rfl | h
  · rfl
  · have h1 := (mem_filter.mp (mem_product.mp hp).1).2
    have h2 := (mem_filter.mp (mem_product.mp hq).2).2
    rw [h] at h1
    exact (lt_asymm h2 h1).elim

omit [DecidableEq ι] in
theorem partition (S : Finset ι) (f : ι → ℝ) (c : ℝ)
    (h : ∀ i ∈ S, f i ≠ c) :
    (below S f c).card + (above S f c).card = S.card := by
  have ha : above S f c = S.filter (fun i => ¬ f i < c) := by
    ext i
    simp only [above,mem_filter]
    constructor
    · exact fun hi => ⟨hi.1,not_lt.mpr hi.2.le⟩
    · exact fun hi => ⟨hi.1,lt_of_le_of_ne (not_lt.mp hi.2) (h i hi.1).symm⟩
  rw [ha]
  exact card_filter_add_card_filter_not (fun i => f i < c)

theorem productBound (a b : ℕ) : a*b ≤ (a+b)^2/4 := by
  apply (Nat.le_div_iff_mul_le (by decide : 0 < 4)).mpr
  have h : (a:ℤ)*b*4 ≤ ((a:ℤ)+b)^2 := by
    nlinarith [sq_nonneg ((a:ℤ)-b)]
  exact_mod_cast h

theorem bound (S : Finset ι) (f : ι → ℝ) (c : ℝ)
    (h : ∀ i ∈ S, f i ≠ c) :
    (pairs S f c).card ≤ S.card^2/4 := by
  rw [count]
  have g := productBound (below S f c).card (above S f c).card
  rwa [partition S f c h] at g

theorem oddFloor (r : ℕ) : (2*r+1)^2/4 = r*(r+1) := by
  rw [show (2*r+1)^2 = 4*(r*(r+1))+1 by ring]
  omega

theorem oddBound (S : Finset ι) (f : ι → ℝ) (c : ℝ) (r : ℕ)
    (h : ∀ i ∈ S, f i ≠ c) (hs : S.card = 2*r+1) :
    (pairs S f c).card ≤ r*(r+1) := by
  have g := bound S f c h
  rwa [hs,oddFloor] at g

/-- An explicit sharp witness with integer scores and a half-integer centre. -/
theorem sharp (r : ℕ) :
    let S := range (2*r+1)
    let f : ℕ → ℝ := fun i => i
    let c : ℝ := r - 1/2
    S.card = 2*r+1 ∧ (∀ i ∈ S, f i ≠ c) ∧ (pairs S f c).card = r*(r+1) := by
  intro S f c
  have h (i : ℕ) : f i < c ↔ i < r := by
    unfold f c
    constructor
    · intro hi
      exact_mod_cast (show (i:ℝ) < r by linarith)
    · intro hi
      have hh : (i:ℝ)+1 ≤ r := by exact_mod_cast (show i+1 ≤ r by omega)
      linarith
  have hn (i : ℕ) (_hi : i ∈ S) : f i ≠ c := by
    unfold f c
    by_cases b : i < r
    · exact ((h i).mpr b).ne
    · have he : (r:ℝ) ≤ i := by exact_mod_cast (not_lt.mp b)
      linarith
  have hs : S.card = 2*r+1 := card_range _
  have hb : below S f c = range r := by
    ext i
    simp only [below,S,mem_filter,mem_range,h]
    omega
  have hp := partition S f c hn
  rw [hs,hb,card_range] at hp
  have ha : (above S f c).card = r+1 := by omega
  exact ⟨hs,hn,by rw [count,hb,card_range,ha]⟩

theorem strictDrop {r : ℝ} (hr : 2 ≤ r) :
    (r+1)/(2*r+1) < r/(2*r-1) := by
  rw [div_lt_div_iff₀ (by linarith) (by linarith)]
  nlinarith

end

#print axioms count
#print axioms partition
#print axioms productBound
#print axioms bound
#print axioms oddFloor
#print axioms oddBound
#print axioms sharp
#print axioms strictDrop

end Order335
