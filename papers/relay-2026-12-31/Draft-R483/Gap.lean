import InsideKernel.Law
import Mathlib.NumberTheory.Transcendental.Lindemann.Basic
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic.FinCases

namespace Gap483
open InsideKernel.Reconstruction Matrix
open scoped Matrix

abbrev M := Matrix (Fin 2) (Fin 2) ℂ
noncomputable def W (g : M) := g.trace
noncomputable def web : QuantumWeb M 2 :=
  ⟨MonoidHom.id _, fun _ => rfl⟩

theorem law : Law W := by
  exact (one_law_iff_quantum W).mpr ⟨2,web,fun _ => rfl⟩

noncomputable def phase (t : ℝ) : ℂ :=
  ⟨t/2-1, Real.sqrt (1-(t/2-1)^2)⟩
noncomputable def trip (t : ℝ) : M := Matrix.diagonal ![1,phase t]

theorem unit_phase (t : ℝ) (h : 0 ≤ t) (k : t ≤ 4) :
    star (phase t) * phase t = 1 := by
  have s : 0 ≤ 1-(t/2-1)^2 := by nlinarith [mul_nonneg h (sub_nonneg.mpr k)]
  apply Complex.ext
  · simp [phase,Complex.mul_re]
    nlinarith [Real.sq_sqrt s]
  · simp [phase,Complex.mul_im]
    ring

theorem reversible (t : ℝ) (h : 0 ≤ t) (k : t ≤ 4) :
    star (trip t)*trip t = 1 ∧ trip t*star (trip t) = 1 := by
  have u : (starRingEnd ℂ) (phase t) * phase t = 1 := unit_phase t h k
  have v := (mul_comm _ _).trans u
  simp only [trip,Matrix.star_eq_conjTranspose]
  constructor <;> ext i j <;> fin_cases i <;> fin_cases j <;>
    simp [u,v]

theorem score (t : ℝ) (h : 0 ≤ t) (k : t ≤ 4) :
    Complex.normSq (W (star (1:M)*trip t)) = t := by
  have s : 0 ≤ 1-(t/2-1)^2 := by nlinarith [mul_nonneg h (sub_nonneg.mpr k)]
  simp [W,trip,Matrix.trace,Fin.sum_univ_two,Complex.normSq_apply,phase]
  nlinarith [Real.sq_sqrt s]

theorem whole_interval :
    Law W ∧ W 1 = 2 ∧ ∀ t : ℝ, 0 ≤ t → t ≤ 4 →
    ∃ g : M, star g * g = 1 ∧ g * star g = 1 ∧
      Complex.normSq (W (star (1:M)*g)) = t := by
  refine ⟨law,by simp [W],?_⟩
  intro t h k
  exact ⟨trip t,(reversible t h k).1,(reversible t h k).2,score t h k⟩

theorem outside :
    Law W ∧ W 1 = 2 ∧ ∃ g : M, star g * g = 1 ∧ g * star g = 1 ∧
      Transcendental ℤ (Complex.normSq (W (star (1:M)*g))) := by
  obtain ⟨a,b,c⟩ := whole_interval
  obtain ⟨g,u,v,e⟩ := c Real.pi Real.pi_pos.le Real.pi_lt_four.le
  exact ⟨a,b,g,u,v,e.symm ▸ Real.transcendental_pi⟩

end Gap483

#print axioms Gap483.law
#print axioms Gap483.unit_phase
#print axioms Gap483.reversible
#print axioms Gap483.score
#print axioms Gap483.whole_interval
#print axioms Gap483.outside
