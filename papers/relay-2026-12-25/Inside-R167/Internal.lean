import Mathlib.Analysis.Complex.Basic
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Matrix
namespace Internal
variable {n : ℕ}
abbrev Mat (d : ℕ) := Matrix (Fin d) (Fin d) ℂ
noncomputable def mirror (A : Mat n) := Aᴴᵀ

theorem mulMirror (A B : Mat n) : mirror (A*B) = mirror A * mirror B := by
  unfold mirror
  rw [conjTranspose_mul,transpose_mul]

theorem adjMirror (A : Mat n) : mirror Aᴴ = (mirror A)ᴴ := by
  ext
  simp [mirror]

theorem listMirror (l : List (Mat n)) : (l.map mirror).prod = mirror l.prod := by
  induction l with
  | nil => simp [mirror]
  | cons a t ih =>
    rw [List.map_cons,List.prod_cons,List.prod_cons,ih,mulMirror]

noncomputable def prob (rho : Mat n) (l : List (Mat n)) :=
  (l.prod*rho*l.prodᴴ).trace.re

theorem sameRecord (rho : Mat n) (l : List (Mat n)) :
    prob (mirror rho) (l.map mirror) = prob rho l := by
  unfold prob
  rw [listMirror,← adjMirror,← mulMirror,← mulMirror]
  unfold mirror
  rw [trace_transpose,trace_conjTranspose]
  simp

theorem reverseGenerator (H : Mat n) :
    mirror ((-Complex.I) • H) = (-Complex.I) • (-mirror H) := by
  ext
  simp [mirror,Complex.conj_I]

variable {ι : Type*} [Fintype ι]

noncomputable def avg (w x : ι → ℝ) := ∑ i, w i*x i

theorem spread (w x : ι → ℝ) (total : ∑ i,w i=1) :
    avg w x - avg w (fun i => x i*(1-x i)) =
      (avg w x)^2 + ∑ i, w i*(x i-avg w x)^2 := by
  let a := avg w x
  have expa (i : ι) : w i*(x i-a)^2 =
      w i*x i - w i*(x i*(1-x i)) - 2*(w i*x i)*a + w i*a^2 := by ring
  have z : ∑ i,w i*(x i-a)^2 =
      avg w x - avg w (fun i => x i*(1-x i)) - 2*avg w x*a+a^2 := by
    simp only [expa,Finset.sum_add_distrib,Finset.sum_sub_distrib,
      ← Finset.sum_mul,← Finset.mul_sum,total,one_mul,avg]
  change _ = a^2 + ∑ i,w i*(x i-a)^2
  rw [z]
  unfold a
  ring

theorem hiddenTime (w x : ι → ℝ) (total : ∑ i,w i=1)
    (positive : ∀ i, 0≤w i) (a bias : ℝ) (live : 0≤a) :
    a*(avg w x)^2 ≤ (bias+a*avg w x) -
      (bias+a*avg w (fun i => x i*(1-x i))) := by
  have h : (avg w x)^2 ≤ avg w x - avg w (fun i => x i*(1-x i)) := by
    rw [spread w x total]
    exact le_add_of_nonneg_right (Finset.sum_nonneg fun i _ => mul_nonneg (positive i) (sq_nonneg _))
  linarith [mul_le_mul_of_nonneg_left h live]

end Internal
#print axioms Internal.mulMirror
#print axioms Internal.adjMirror
#print axioms Internal.listMirror
#print axioms Internal.sameRecord
#print axioms Internal.reverseGenerator
#print axioms Internal.spread
#print axioms Internal.hiddenTime
