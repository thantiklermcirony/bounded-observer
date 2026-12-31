import Barrier
import Label
namespace Ledger484
open Label484 Barrier484

variable {ι : Type} [Fintype ι] (d : ℕ) (n m : ι → ℕ)

/-- Substituting the two sector responses, including the fresh carrier. -/
noncomputable def f (x : ι → ℝ) (i : ι) :=
  x i * ((m i:ℝ)/n i) / d
noncomputable def c (x : ι → ℝ) (i : ι) :=
  x i * (1/(n i:ℝ)^2) / d

noncomputable def read (x : ι → ℝ) :=
  ∑ i, (m i:ℝ) * n i * x i

noncomputable def run : ℕ → ι → ℝ
  := Nat.rec (fun _ => 1/(d:ℝ)) (fun _ previous i =>
    (((d:ℝ)^2+1)*f d n m previous i+c d n previous i) / ((d:ℝ)^2+1+1))

omit [Fintype ι] in
theorem moments (j : ℕ) (i : ι) :
    run d n m j i = (tag d (n i) (m i) / (d * ((d:ℝ)^2+1+1))) ^ j / d := by
  induction j with
  | zero => simp [run]
  | succ j ih =>
    simp only [run] at ih ⊢
    unfold f c at ih ⊢
    rw [ih,pow_succ]
    simp only [tag,div_eq_mul_inv,mul_inv_rev]
    ring

theorem measured (j : ℕ) :
    read n m (run d n m j) =
      ∑ i, (m i:ℝ)*n i*((tag d (n i) (m i) / (d * ((d:ℝ)^2+1+1))) ^ j / d) := by
  simp only [read,moments]

noncomputable def trial : ℕ → ι → ℝ
  := Nat.rec (fun _ => 1/(d:ℝ)) (fun j previous i =>
    (d:ℝ)^2 * f d n m (f d n m previous) i -
      ((j:ℝ)+1)^2 * d * c d n previous i)

omit [Fintype ι] in
theorem response (hd : 0 < d) (j : ℕ) (i : ι) :
    (d:ℝ) * trial d n m j i = mark (m i) (n i) j := by
  have h : (d:ℝ) ≠ 0 := by positivity
  induction j with
  | zero => simp [trial,mark,h]
  | succ j ih =>
    rw [mark,← ih]
    simp only [trial]
    unfold f c
    field_simp

theorem decision (hd : 0 < d) (hm : ∀ i, 0 < m i) (hn : ∀ i, 0 < n i) (j : ℕ) :
    0 < read n m (trial d n m j) ↔ ∃ i, j+1 ≤ m i := by
  have h : (d:ℝ) * read n m (trial d n m j) = test m n j := by
    unfold read test
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by rw [← response d n m hd j i]; ring
  rw [← capacity m n hm hn j,← h]
  exact (mul_pos_iff_of_pos_left (by positivity : (0:ℝ) < d)).symm

end Ledger484

#print axioms Ledger484.moments
#print axioms Ledger484.measured
#print axioms Ledger484.response
#print axioms Ledger484.decision
