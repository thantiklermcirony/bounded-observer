import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Push

namespace Record
noncomputable section

def cost (f : ℤ → ℝ) (j : ℤ) := (f (j+1) + f (j-1))/2 - f j

theorem twoCopies (f : ℤ → ℝ) (j : ℤ) :
    4 * cost (cost f) j =
    f (j+2) - 4*f (j+1) + 6*f j - 4*f (j-1) + f (j-2) := by
  unfold cost
  simp only [show j+1+1=j+2 by omega, show j-1-1=j-2 by omega,
    show j+1-1=j by omega, show j-1+1=j by omega]
  ring

theorem upper (f : ℤ → ℝ) (h : ∀ j, cost f j ≤ 0) (i : ℤ) (n : ℕ) :
    f (i+n) ≤ f i + n*(f (i+1)-f i) ∧ f (i+n+1)-f (i+n) ≤ f (i+1)-f i := by
  induction n with
  | zero => simp
  | succ n ih =>
    have q := h (i+n+1)
    unfold cost at q
    rw [show i+(n:ℤ)+1-1=i+n by omega] at q
    push_cast
    rw [← add_assoc i]
    constructor <;> nlinarith [ih.1, ih.2]

theorem flip (f : ℤ → ℝ) (j : ℤ) : cost (fun i => f (-i)) j = cost f (-j) := by
  simp only [cost]
  rw [show -(j+1)= -j-1 by omega, show -(j-1)= -j+1 by omega]
  ring

theorem mirror (f : ℤ → ℝ) (h : ∀ j, cost f j ≤ 0) (n : ℕ) :
    f n + f (-(n:ℤ)) ≤ 2*f 0 := by
  have a := (upper f h 0 n).1
  have b := (upper (fun i => f (-i)) (by intro j; rw [flip]; exact h _) 0 n).1
  have c := h 0
  unfold cost at c
  simp only [zero_add, neg_zero, zero_sub] at a b c
  nlinarith [mul_nonpos_of_nonneg_of_nonpos (Nat.cast_nonneg (α := ℝ) n) c]

theorem mirrorAll (f : ℤ → ℝ) (h : ∀ j, cost f j ≤ 0) (i : ℤ) :
    f i + f (-i) ≤ 2*f 0 := by
  obtain ⟨n, rfl | rfl⟩ : ∃ n : ℕ, i = n ∨ i = -(n:ℤ) := by
    exact ⟨i.natAbs,by omega⟩
  · exact mirror f h n
  · rw [neg_neg, add_comm]
    exact mirror f h n

theorem envelope (f : ℤ → ℝ) (h : ∀ j, cost (cost f) j ≤ 0) (n : ℕ) :
    f n + f (-(n:ℤ)) ≤ 2*f 0 + 2*(n:ℝ)^2*cost f 0 := by
  let q (i : ℤ) := f i + f (-i) - 2*(i:ℝ)^2*cost f 0
  have conc : ∀ i, cost q i ≤ 0 := by
    intro i
    have eq : cost q i = cost f i + cost f (-i) - 2*cost f 0 := by
      simp only [q, cost]
      rw [show -(i+1)= -i-1 by omega, show -(i-1)= -i+1 by omega]
      push_cast
      ring
    rw [eq]
    linarith [mirrorAll (cost f) h i]
  have s := mirror q conc n
  unfold q at s
  simp only [neg_zero, neg_neg] at s
  push_cast at s
  linarith

theorem nonnegativeAtZero (f : ℤ → ℝ) (p : ∀ j, 0 ≤ f j)
    (h : ∀ j, cost (cost f) j ≤ 0) : 0 ≤ cost f 0 := by
  by_contra! bad
  obtain ⟨n, hn⟩ := exists_nat_gt (f 0 / (-cost f 0) + 1)
  have k : 0 < -cost f 0 := neg_pos.mpr bad
  have a : (1:ℝ) < n := by linarith [div_nonneg (p 0) k.le]
  have b : f 0 < (n:ℝ)^2 * (-cost f 0) := by
    apply (div_lt_iff₀ k).mp
    nlinarith
  linarith [p n,p (-(n:ℤ)),envelope f h n]

theorem nonnegative (f : ℤ → ℝ) (p : ∀ j, 0 ≤ f j)
    (h : ∀ j, cost (cost f) j ≤ 0) (i : ℤ) : 0 ≤ cost f i := by
  have eq : cost (fun j => f (i+j)) = fun j => cost f (i+j) := by
    funext j
    simp only [cost, add_assoc, sub_eq_add_neg]
  have a := nonnegativeAtZero (fun j => f (i+j)) (fun _ => p _) (by
    rw [eq]
    intro j
    simpa only [cost, add_assoc, sub_eq_add_neg] using h (i+j))
  simpa only [eq,add_zero] using a

theorem increasing (f : ℤ → ℝ) (p : ∀ j, 0 ≤ f j) (h : ∀ j, cost f j ≤ 0)
    (i : ℤ) : f i ≤ f (i+1) := by
  by_contra! bad
  obtain ⟨n, hn⟩ := exists_nat_gt (f i / (f i-f (i+1)))
  have b := (div_lt_iff₀ (sub_pos.mpr bad)).mp hn
  linarith [p (i+n),(upper f h i n).1]

theorem constant (f : ℤ → ℝ) (p : ∀ j, 0 ≤ f j) (h : ∀ j, cost f j ≤ 0)
    (j : ℤ) : f j = f 0 := by
  have step (i : ℤ) : f i = f (i+1) := by
    refine le_antisymm (increasing f p h i) ?_
    have s := increasing (fun k => f (-k)) (fun _ => p _)
      (by intro k; rw [flip]; exact h _) (-(i+1))
    simpa only [neg_neg, show -(-(i+1)+1)=i by omega] using s
  induction j using Int.induction_on with
  | zero => rfl
  | succ i ih => exact (step i).symm.trans ih
  | pred i ih => exact (step _).trans (by simpa only [sub_add_cancel] using ih)

theorem identical (f : ℤ → ℝ) (p : ∀ j, 0 ≤ f j)
    (h : ∀ j, cost (cost f) j ≤ 0) (j : ℤ) : cost f j = cost f 0 :=
  constant (cost f) (nonnegative f p h) h j

theorem affine (f : ℤ → ℝ) (h : ∀ j, cost f j = 0) (i : ℤ) :
    f i = f 0 + (i:ℝ) * (f 1 - f 0) := by
  have step (g : ℤ → ℝ) (hg : ∀ j, cost g j = 0) (n : ℕ) :
      g n = g 0 + n * (g 1 - g 0) := by
    have t := (upper g (fun j => (hg j).le) 0 n).1
    have s := (upper (fun j => -g j) (by
      intro j
      have u := hg j
      simp only [cost] at u ⊢
      linarith) 0 n).1
    simp only [zero_add] at s t
    linarith
  obtain ⟨n, rfl | rfl⟩ : ∃ n : ℕ, i = n ∨ i = -(n:ℤ) := ⟨i.natAbs,by omega⟩
  · push_cast
    exact step f h n
  · have a := step (fun j => f (-j)) (by intro j; rw [flip]; exact h _) n
    have b := h 0
    simp only [neg_zero, cost, zero_add, zero_sub] at a b
    push_cast
    nlinarith [congrArg (fun x : ℝ => (n:ℝ)*x) b]

theorem quadratic (f : ℤ → ℝ) (p : ∀ j, 0 ≤ f j)
    (h : ∀ j, cost (cost f) j ≤ 0) (j : ℤ) :
    f j = f 0 + (j:ℝ) * (f 1 - f 0 - cost f 0) + (j:ℝ)^2 * cost f 0 := by
  let q (i : ℤ) := f i - (i:ℝ)^2 * cost f 0
  have eq (i : ℤ) : cost q i = 0 := by
    have a := identical f p h i
    simp only [q,cost] at a ⊢
    push_cast
    linarith
  have r := affine q eq j
  simp only [q,Int.cast_zero,Int.cast_one] at r
  linarith

theorem finiteSpan (f : ℤ → ℝ) (B : ℝ) (p : ∀ j, 0 ≤ f j) (b : ∀ j, f j ≤ B)
    (h : ∀ j, cost (cost f) j ≤ 0) (j : ℤ) : f j = f 0 := by
  have z (i : ℤ) : cost (cost f) i = 0 := by
    change (cost f (i+1) + cost f (i-1))/2 - cost f i = 0
    rw [identical f p h (i+1), identical f p h (i-1), identical f p h i]
    ring
  let g (i : ℤ) := B - f i
  have eq : cost g = fun i => -cost f i := by
    funext i
    simp only [g,cost]
    ring
  have q (i : ℤ) : cost (cost g) i ≤ 0 := by
    rw [eq]
    have a := z i
    simp only [cost] at a ⊢
    linarith
  refine constant f p ?_ j
  intro i
  have c := nonnegative g (fun k => sub_nonneg.mpr (b k)) q i
  simpa only [eq, Left.nonneg_neg_iff] using c

end
end Record

#print axioms Record.twoCopies
#print axioms Record.upper
#print axioms Record.flip
#print axioms Record.mirror
#print axioms Record.mirrorAll
#print axioms Record.envelope
#print axioms Record.nonnegativeAtZero
#print axioms Record.nonnegative
#print axioms Record.increasing
#print axioms Record.constant
#print axioms Record.identical
#print axioms Record.affine
#print axioms Record.quadratic
#print axioms Record.finiteSpan
