import OneContact

noncomputable section
namespace Masks
variable {E S P : Type*} [Fintype E] [DecidableEq E] [Fintype S]

def masked (u : S → E → ℝ) (x : E → ℝ) (s : S) :=
  ∑ i, u s i * x i

def Frame (u : S → E → ℝ) :=
  ∀ i j, (∑ s, u s i * u s j) = if i = j then 1 else 0

theorem decode (u : S → E → ℝ) (U : Frame u) (x : E → ℝ) (i : E) :
    (∑ s, u s i * masked u x s) = x i := by
  unfold Frame at U
  unfold masked
  simp only [Finset.mul_sum,← mul_assoc]
  rw [Finset.sum_comm]
  simp [← Finset.sum_mul, U,ite_mul]

theorem energy (u : S → E → ℝ) (U : Frame u) (x : E → ℝ) :
    (∑ s, (masked u x s)^2) = ∑ i, (x i)^2 := by
  have eq (s : S) : (masked u x s)^2 = ∑ i, x i * (u s i * masked u x s) := by
    rw [pow_two]
    conv_lhs => lhs; unfold masked
    rw [Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro i _
    ring
  simp_rw [eq]
  rw [Finset.sum_comm]
  simp only [← Finset.mul_sum,decode u U,pow_two]

/-- Each permutation maps the address i to A p i. One phase selects
the real component and a quarter turn selects the negative imaginary. -/
def delta (A : P → E → E) (G : E → E → ℂ) (g : ℝ) (p : P) (i : E) :=
    G (A p i) i - if A p i = i then (g : ℂ) else 0

def Matches (A : P → E → E) (G : E → E → ℂ) (g : ℝ) (u : S → E → ℝ) :=
  ∀ p s, masked u (fun i => (delta A G g p i).re) s = 0 ∧
         masked u (fun i => (delta A G g p i).im) s = 0

theorem diagonal (A : P → E → E) (reach : ∀ i j, ∃ p, A p i = j)
    (G : E → E → ℂ) (g : ℝ) (u : S → E → ℝ) (U : Frame u) :
    Matches A G g u ↔ ∀ j i, G j i = if j = i then (g : ℂ) else 0 := by
  constructor
  · intro h j i
    obtain ⟨p,rfl⟩ := reach i j
    apply sub_eq_zero.mp
    change delta A G g p i = 0
    apply Complex.ext
    · have re := decode u U (fun k => (delta A G g p k).re) i
      simp only [fun s => (h p s).1,mul_zero,Finset.sum_const_zero] at re
      exact re.symm
    · have im := decode u U (fun k => (delta A G g p k).im) i
      simp only [fun s => (h p s).2,mul_zero,Finset.sum_const_zero] at im
      exact im.symm
  · intro h p s
    simp [masked,delta,h]

theorem probed (A : P → E → E) (reach : ∀ i j, ∃ p, A p i = j)
    (G : E → E → ℂ) (g : ℝ) (u : S → E → ℝ) (U : Frame u)
    (h : Matches A G g u) : OneContact.Probed G g := by
  have eq := (diagonal A reach G g u U).mp h
  constructor
  · intro i
    simp [eq]
  · intro i j ne
    simp [eq,ne]
  · intro i j ne
    simp [eq,ne]

theorem fourSettings (base row col target : ℝ) :
    ((base + row + col + target) - (base - row + col - target) -
    (base + row - col - target) + (base - row - col + target)) / 4 = target := by
  ring

end Masks

#print axioms Masks.decode
#print axioms Masks.energy
#print axioms Masks.diagonal
#print axioms Masks.probed
#print axioms Masks.fourSettings
