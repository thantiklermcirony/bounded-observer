import Mathlib

/-! A calibration by empty gates. Probability model assumptions are supplied. -/
namespace BO94.Blank
noncomputable section
open Finset
variable {ι : Type*} [Fintype ι]

def Q (p : ι → ι → ℝ) (a : ι → ℝ) := ∑ i, ∑ j, p i j * a i * a j

def shift [DecidableEq ι] (i : ι) (h : ℝ) (a : ι → ℝ) (k : ι) := a k + if k=i then h else 0

theorem uniform (p : ι → ι → ℝ) (hp : (∑ i, ∑ j, p i j) = 1) (x : ℝ) :
    Q p (fun _ => x) = x^2 := by
  unfold Q
  simp only [← sum_mul]
  rw [hp]
  ring

theorem matchLevel (G : ℝ → ℝ) (hg : Set.InjOn G (Set.Icc 0 1))
    (p : ι → ι → ℝ) (hp : (∑ i, ∑ j, p i j) = 1)
    {a : ι → ℝ} {x : ℝ} (ha : Q p a ∈ Set.Icc 0 1) (hx : x^2 ∈ Set.Icc (0:ℝ) 1)
    (h : G (Q p a) = G (Q p (fun _ => x))) :
    Q p a = x^2 := by
  rw [uniform p hp] at h
  exact hg ha hx h

theorem mixed [DecidableEq ι] (p : ι → ι → ℝ) (symm : ∀ i j, p i j = p j i)
    (i j : ι) (h : ℝ) (a : ι → ℝ) :
    Q p (shift i h (shift j h a)) - Q p (shift i h a) - Q p (shift j h a) + Q p a =
    2*h^2*p i j := by
  unfold Q
  simp only [← sum_sub_distrib, ← sum_add_distrib]
  have e : ∀ k l,
      p k l * shift i h (shift j h a) k * shift i h (shift j h a) l
        - p k l * shift i h a k * shift i h a l
        - p k l * shift j h a k * shift j h a l + p k l * a k * a l =
      (if k=i then if l=j then p k l*h^2 else 0 else 0) +
      (if k=j then if l=i then p k l*h^2 else 0 else 0) := by
    intro k l
    unfold shift
    split_ifs <;> ring
  simp only [e,sum_add_distrib]
  simp [symm j i]
  ring

def A (a b c d : ℝ) := (a*c+b*c+b*d)/3
def B (a b c d : ℝ) := (a*d+b^2+c^2)/3

theorem flip (e : ℝ) :
    A (1-e) 1 1 1 = 1-e/3 ∧ B (1-e) 1 1 1 = 1-e/3 ∧
    A (1-e/2) 1 1 (1-e/2) = 1-e/3 ∧
    B (1-e/2) 1 1 (1-e/2) = 1-e/3+e^2/12 := by
  refine ⟨?_,?_,?_,?_⟩ <;> simp only [A,B] <;> ring

theorem strict (G : ℝ → ℝ) (hg : StrictMonoOn G (Set.Icc 0 1))
    {e : ℝ} (he : 0 < e) (hu : e ≤ 1) :
    G (B (1-e) 1 1 1) < G (B (1-e/2) 1 1 (1-e/2)) := by
  rw [(flip e).2.1, (flip e).2.2.2]
  apply hg
  · constructor <;> linarith
  · constructor <;> nlinarith
  · nlinarith

#print axioms uniform
#print axioms matchLevel
#print axioms mixed
#print axioms flip
#print axioms strict
end
end BO94.Blank
