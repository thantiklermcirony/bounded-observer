import InsideKernel.Law
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Return328
noncomputable section

open InsideKernel.Reconstruction Finset
open scoped ComplexOrder

variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}

def g (W : M → ℂ) (x y : M) := (W (star x * y)).re

theorem law_square (H : Law W) {m : ℕ} (v : Fin m → M) (a : Fin m → ℝ) :
    0 ≤ ∑ i, ∑ j, a i * a j * g W (v i) (v j) := by
  have h := H 1 m (fun _ => 1) (fun i _ => v i) (fun i => (a i : ℂ))
  simp only [inv_one, mul_one, InsideKernel.Reconstruction.side_one,
    Fin.prod_univ_one] at h
  have h' := (Complex.nonneg_iff.mp h).1
  simpa [g,Complex.re_sum,Complex.mul_re] using h'

def sqCost {m : ℕ} (W : M → ℂ) (v : Fin m → M) (a : Fin m → ℝ) :=
  ∑ i, ∑ j, a i * a j * g W (v i) (v j)

theorem prepend {m : ℕ} (x : M) (c : ℝ) (v : Fin m → M) (a : Fin m → ℝ) :
    sqCost W (Fin.cons x v) (Fin.cons c a) =
      c^2 * g W x x + c * ∑ j, a j * (g W x (v j) + g W (v j) x) +
      sqCost W v a := by
  unfold sqCost
  rw [Fin.sum_univ_succ]
  simp only [Fin.cons_zero,Fin.cons_succ]
  simp_rw [Fin.sum_univ_succ]
  simp only [Fin.cons_zero,Fin.cons_succ,sum_add_distrib,mul_sum,mul_add]
  simp only [← mul_assoc, mul_comm _ c, sq]
  ring

theorem self_zero (H : Law W) (x : M) :
    0 ≤ g W x x := by
  simpa using law_square H (m:=1) (fun _ => x) (fun _ => 1)

theorem return_bound (H : Law W) {m : ℕ} (v : Fin m → M) (a : Fin m → ℝ)
    (x y : M) (b : ℝ)
    (hx : g W x x = b) (hy : g W y y = b)
    (hs : g W y x = g W x y) :
    b - sqCost W (Fin.cons x v) (Fin.cons 1 a)
      - sqCost W (Fin.cons y v) (Fin.cons 1 a) ≤ g W x y := by
  have h : 0 ≤ sqCost W (Fin.cons x (Fin.cons y v))
      (Fin.cons (1/2) (Fin.cons (1/2) a)) := law_square H _ _
  rw [prepend,prepend,Fin.sum_univ_succ] at h
  simp only [Fin.cons_zero, Fin.cons_succ,hx,hy,hs] at h
  rw [prepend,prepend,hx,hy]
  linarith

theorem exact_revival (H : Law W) {m : ℕ} (v : Fin m → M) (a : Fin m → ℝ)
    (x y : M) (b : ℝ)
    (hx : g W x x = b) (hy : g W y y = b)
    (hs : g W y x = g W x y)
    (h1 : sqCost W (Fin.cons x v) (Fin.cons 1 a) = 0)
    (h2 : sqCost W (Fin.cons y v) (Fin.cons 1 a) = 0) :
    g W x y = b := by
  have h := return_bound H v a x y b hx hy hs
  have h' : 0 ≤ sqCost W (Fin.cons x (Fin.cons y (fun _ : Fin 0 => x)))
      (Fin.cons 1 (Fin.cons (-1) (fun _ : Fin 0 => 0))) := law_square H _ _
  rw [prepend,prepend,Fin.sum_univ_succ] at h'
  simp [Fin.cons_zero, Fin.cons_succ,hx,hy,hs,sqCost] at h'
  linarith

theorem full_sum {m : ℕ} (v : Fin m → M) (b : ℝ)
    (hv : ∀ i j, g W (v i) (v j) = if i=j then b else 0) :
    sqCost W v (fun _ => 1) = (m:ℝ)*b := by
  simp [sqCost, hv]

theorem packing (H : Law W) {m : ℕ} (v : Fin m → M) (C : M) (b : ℝ)
    (hv : ∀ i j, g W (v i) (v j) = if i=j then b else 0)
    (hc : ∀ i, g W C (v i) + g W (v i) C = 2*b) :
    (m:ℝ)*b ≤ g W C C := by
  have h : 0 ≤ sqCost W (Fin.cons C v) (Fin.cons (-1) (fun _ => 1)) :=
    law_square H _ _
  rw [prepend,full_sum v b hv] at h
  simp only [hc,one_mul,sum_const,card_univ,Fintype.card_fin,nsmul_eq_mul] at h
  linarith

theorem block_residual {m : ℕ} (v : Fin m → M) (x C : M) (b : ℝ)
    (hv : ∀ i j, g W (v i) (v j) = if i=j then b else 0)
    (hc : ∀ i, g W C (v i) + g W (v i) C = 2*b)
    (hx : g W x x = b) (hxc : g W x C + g W C x = 2*b)
    (ho : ∀ i, g W x (v i) + g W (v i) x = 0) :
    sqCost W (Fin.cons x (Fin.cons C v))
      (Fin.cons 1 (Fin.cons (-1) (fun _ => 1))) = g W C C - ((m:ℝ)+1)*b := by
  rw [prepend, prepend, full_sum v b hv, Fin.sum_univ_succ]
  simp only [Fin.cons_zero, Fin.cons_succ, hc, ho, hx, hxc, one_mul,
    sum_const,card_univ,Fintype.card_fin,nsmul_eq_mul]
  ring

theorem timed_return (H : Law W) {m : ℕ} (v : Fin m → M) (x y C : M) (b : ℝ)
    (hv : ∀ i j, g W (v i) (v j) = if i=j then b else 0)
    (hc : ∀ i, g W C (v i) + g W (v i) C = 2*b)
    (hx : g W x x = b) (hxc : g W x C + g W C x = 2*b)
    (ho : ∀ i, g W x (v i) + g W (v i) x = 0)
    (hy : g W y y = b) (hyc : g W y C + g W C y = 2*b)
    (ht : ∀ i, g W y (v i) + g W (v i) y = 0)
    (hs : g W y x = g W x y)
    (hfull : g W C C = ((m:ℝ)+1)*b) :
    g W x y = b := by
  refine exact_revival H (Fin.cons C v) (Fin.cons (-1) (fun _ => 1)) x y b hx hy hs ?_ ?_
  · rw [block_residual v x C b hv hc hx hxc ho,hfull,sub_self]
  · rw [block_residual v y C b hv hc hy hyc ht,hfull,sub_self]

theorem alternative_symmetry (H : Law W) (u x : M) (hu : star u * u = 1) :
    W (u*x*star u) = W x := by
  rw [H.start, ← mul_assoc, hu, one_mul]

theorem records {ι : Type} [Fintype ι] (n a c : ι → ℝ) (b D : ℝ)
    (hold : ∀ i, n i*b ≤ c i) (ha : ∀ i, 0 ≤ a i)
    (full : ∑ i, a i*c i ≤ D) :
    (∑ i, n i * a i)*b ≤ D := by
  rw [sum_mul]
  apply le_trans _ full
  refine sum_le_sum fun i _ => ?_
  rw [mul_comm (n i), mul_assoc]
  exact mul_le_mul_of_nonneg_left (hold i) (ha i)

theorem observed_history (H : Law W) {ι α : Type} [Fintype ι]
    (L : ℕ) (s n k : ι → ℕ) (C : ι → M) (b : ℝ)
    (v : ℕ → M) (word : ℕ → α)
    (diag : ∀ j, g W (v j) (v j) = b)
    (same : ∀ j l t, g W (v j) (v (j+l)) = g W (v t) (v (t+l)))
    (symm : ∀ j l, g W (v j) (v l) = g W (v l) (v j))
    (different : ∀ j l, j+l < L → word j ≠ word (j+l) → g W (v j) (v (j+l)) = 0)
    (test : ∀ i l, 0 < l → l < n i → ∃ t, t+l < L ∧ word t ≠ word (t+l))
    (fits : ∀ i j, j < n i →
       g W (C i) (v (s i+j)) + g W (v (s i+j)) (C i) = 2*b)
    (budget : ∑ i, (k i:ℝ) * g W (C i) (C i) ≤ (W 1).re) :
    (∑ i, (n i:ℝ) * k i) * b ≤ (W 1).re := by
  refine records (fun i => (n i:ℝ)) (fun i => (k i:ℝ))
    (fun i => g W (C i) (C i)) b (W 1).re ?_ (fun i => Nat.cast_nonneg _) budget
  intro i
  have hz (j l : ℕ) (hjl : j < l) (hl : l < n i) :
      g W (v (s i+j)) (v (s i+l)) = 0 := by
    obtain ⟨t,ht,hd⟩ := test i (l-j) (by omega) (by omega)
    have he := same (s i+j) (l-j) t
    rw [show s i + j + (l-j) = s i+l by omega] at he
    exact he.trans (different t (l-j) ht hd)
  refine packing H (fun j : Fin (n i) => v (s i+j.val)) (C i) b ?_ (fun j => fits i _ j.isLt)
  intro x y
  split_ifs with he
  · subst y
    exact diag _
  · rcases lt_or_gt_of_ne he with h|h
    · exact hz _ _ h y.isLt
    · rw [symm]
      exact hz _ _ h x.isLt

theorem mismatch_budget (H : Law W) {ι : Type} [Fintype ι]
    (k : ι → ℕ) (C : ι → M) (u : (i : ι) → Fin (k i) → M)
    (proj : ∀ i, star (C i) * C i = C i)
    (hu : ∀ i j, star (u i j) * u i j = 1)
    (many : ∑ i, ∑ j, (W (u i j * C i * star (u i j))).re ≤ (W 1).re) :
    ∑ i, (k i:ℝ) * g W (C i) (C i) ≤ (W 1).re := by
  have eq (i : ι) (j : Fin (k i)) :
      W (u i j * C i * star (u i j)) = W (C i) :=
    alternative_symmetry H _ _ (hu i j)
  simpa [eq,g,proj] using many


end

#print axioms law_square
#print axioms prepend
#print axioms self_zero
#print axioms return_bound
#print axioms exact_revival
#print axioms full_sum
#print axioms packing
#print axioms block_residual
#print axioms timed_return
#print axioms alternative_symmetry
#print axioms records
#print axioms observed_history
#print axioms mismatch_budget

end Return328
