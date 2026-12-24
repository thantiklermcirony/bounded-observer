import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Guess
noncomputable section

-- It suffices to test the direction of the measured pair itself.
theorem diskOfDirections (N W D : ℝ) (pos : 0<N)
    (test : ∀ u v : ℝ, (u*(W/N)+v*D)^2 ≤ u^2+v^2) :
    W^2+(N*D)^2 ≤ N^2 := by
  have h : ((W/N)^2+D^2)^2 ≤ (W/N)^2+D^2 := by
    simpa only [← sq] using test (W/N) D
  have unit : (W/N)^2+D^2 ≤ 1 := by
    by_contra! high
    nlinarith [mul_pos (sub_pos.mpr high) (show 0<(W/N)^2+D^2 by linarith)]
  rw [div_pow] at unit
  field_simp at unit
  nlinarith only [unit]

theorem transverse (N W D : ℝ) (pos : 0<N)
    (disk : W^2+(N*D)^2 ≤ N^2) :
    D ≤ Real.sqrt (1-(W/N)^2) := by
  have sqle : D^2 ≤ 1-(W/N)^2 := by
    rw [div_pow]
    field_simp
    nlinarith only [disk]
  exact (le_abs_self D).trans (by
    rw [← Real.sqrt_sq_eq_abs]
    exact Real.sqrt_le_sqrt sqle)

-- The symbolic inequality needs neither the calibration identity nor an
-- upper bound on the error. It holds for either sign of W and D.
theorem errorBound (N L W D e : ℝ) (pos : 0<N) (l : 0≤L)
    (record : (1-e)*L-e ≤ D) (disk : W^2+(N*D)^2 ≤ N^2) :
    (L-Real.sqrt (1-(W/N)^2))/(1+L) ≤ e := by
  apply (div_le_iff₀ (by positivity : 0<1+L)).mpr
  linarith only [record,transverse N W D pos disk]

theorem calibration (N C L : ℝ) (pos : 0<N) (l : 0≤L)
    (norm : (N*L)^2+C^2=N^2) :
    L≤1 ∧ L=Real.sqrt (1-(C/N)^2) := by
  have eq : L^2=1-(C/N)^2 := by
    rw [div_pow]
    field_simp
    nlinarith only [norm]
  constructor
  · nlinarith [sq_nonneg (C/N)]
  · rw [← eq,Real.sqrt_sq l]

theorem fromDirections (N C L W D e : ℝ) (pos : 0<N) (l : 0≤L)
    (norm : (N*L)^2+C^2=N^2) (record : (1-e)*L-e ≤ D)
    (test : ∀ u v : ℝ, (u*(W/N)+v*D)^2 ≤ u^2+v^2) :
    (Real.sqrt (1-(C/N)^2)-Real.sqrt (1-(W/N)^2)) /
      (1+Real.sqrt (1-(C/N)^2)) ≤ e := by
  rw [← (calibration N C L pos l norm).2]
  exact errorBound N L W D e pos l record (diskOfDirections N W D pos test)

-- A rational margin avoids subtracting two nearly equal square roots.
theorem margin (K S C N : ℝ) (k : 7.526≤K) (s : 0≤S) (t : S≤2.302)
    (c : 0≤C) (h : C≤2.51) (norm : N^2=K^2+S^2) :
    0.008*N^2 < ((K-S)/2)^2-C^2 := by
  have diff : (K-2.302)^2 ≤ (K-S)^2 :=
    pow_le_pow_left₀ (by linarith) (by linarith) 2
  have main := mul_nonneg (sub_nonneg.mpr k)
    (show 0≤0.242*(K+7.526)-1.151 by linarith)
  nlinarith only [main,diff,pow_le_pow_left₀ s t 2,pow_le_pow_left₀ c h 2,norm]

theorem safeError (N C L K S D e : ℝ) (pos : 0<N) (c : 0≤C) (l : 0≤L)
    (norm : (N*L)^2+C^2=N^2) (record : (1-e)*L-e ≤ D)
    (disk : ((K-S)/2)^2+(N*D)^2 ≤ N^2)
    (k : 7.526≤K) (s : 0≤S) (t : S≤2.302) (h : C≤2.51)
    (size : N^2=K^2+S^2) : 0.002 < e := by
  by_contra! small
  have cap := (calibration N C L pos l norm).1
  have low : L-0.004≤D := by
    nlinarith only [mul_le_mul_of_nonneg_right small l,small,cap,record]
  have loss : L^2-D^2 ≤ 0.008 := by
    nlinarith only [mul_le_mul_of_nonneg_right low l,cap,sq_nonneg (D-L)]
  nlinarith only [margin K S C N k s t c h size,norm,disk,
    mul_le_mul_of_nonneg_left loss (sq_nonneg N)]

#print axioms diskOfDirections
#print axioms transverse
#print axioms errorBound
#print axioms calibration
#print axioms fromDirections
#print axioms margin
#print axioms safeError

end
end Guess
