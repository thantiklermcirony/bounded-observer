import RandomDelay
noncomputable section
open Module Sector WaitMap RandomDelay MeasureTheory
namespace ClockLaw

def factor (w : ℝ) := ∫ t : ℝ in Set.Ioi 0,
    Complex.exp ((Complex.I * (w:ℂ) - 1) * t)

theorem cancel (w : ℝ) :
    (1-Complex.I*(w:ℂ)) * factor w = 1 := by
  have neg : (Complex.I*(w:ℂ)-1).re < 0 := by simp
  have ne : Complex.I*(w:ℂ)-1 ≠ 0 := by
    intro h
    rw [h] at neg
    simp at neg
  unfold factor
  rw [integral_exp_mul_complex_Ioi neg]
  simp only [Complex.ofReal_zero,mul_zero,Complex.exp_zero]
  field_simp
  ring

variable {V ι J : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]

/-- Spectral entries may be in any basis. The supplied coordinates
    separate operators and diagonalize the commutator. -/
structure spectral (K : Op V) (R : Op V → Op V) (J : Type*) where
  entry : J → Op V →ₗ[ℂ] ℂ
  freq : J → ℝ
  separates : ∀ X Y, (∀ j, entry j X = entry j Y) → X = Y
  moves : ∀ Y j, entry j (K*Y-Y*K) = Complex.I*(freq j:ℂ)*entry j Y
  sample : ∀ Y j, entry j (R Y) = factor (freq j)*entry j Y

theorem inverse {K : Op V} {R : Op V → Op V} (data : spectral K R J)
    (Y : Op V) : back K (R Y) = Y := by
  apply data.separates
  intro j
  have h : back K (R Y) = R Y - (K*R Y-R Y*K) := by
    change R Y - K*R Y + R Y*K = _
    abel
  rw [h,map_sub,data.moves,data.sample]
  calc
    _ = ((1-Complex.I*(data.freq j:ℂ))*factor (data.freq j))*data.entry j Y := by ring
    _ = _ := by rw [cancel,one_mul]

/-- End-to-end conditional statement, starting with a spectral waiting rule,
    a generated support and the specified measurement statistics. -/
theorem one [Fintype ι] [FiniteDimensional ℂ V]
    (u : ι → V) (S : Submodule ℂ V) (A : Subalgebra ℂ (Op V))
    (G : Set (Op V)) (K H : Op V) (R : Op V → Op V)
    (cross twice : Op V → Op V → ℝ)
    (data : spectral K R J)
    (initial : ∀ X ∈ A, stable S X)
    (delay : generated S (support u) K) (generators : A = Algebra.adjoin ℂ G)
    (lab : H ∈ A)
    (norm : ∀ X ∈ G, pair u X X = 1)
    (first : ∀ X ∈ G, cross (back H X) X = pair u (R (back H X)) X)
    (both : ∀ X ∈ G, twice (back H X) (back H X) = pair u (R (back H X)) (R (back H X))) :
    (∀ X ∈ G, test cross twice H X = 0) ↔
      ∀ X ∈ A, stable (support u) X ∧ acts (support u) (K-H) X :=
  RandomDelay.one u S A G K H R cross twice (inverse data) initial delay generators lab norm first both

end ClockLaw

#print axioms ClockLaw.cancel
#print axioms ClockLaw.inverse
#print axioms ClockLaw.one
