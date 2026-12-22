import Subtick
noncomputable section
open Real FiniteBill ClockFrame ReadingTime BlankCost BandEdge PhaseWindow
open Immediate MustMeet Writer ThreePorts Subtick
open scoped InnerProductSpace
namespace Swing
variable {n h R F : ℕ} {ι : Type*}
  {X : ι → Space n} {q : ι → ℝ} {p : Fin n → ℝ} {t b W a : ℝ} {i : ι}

def onLine (p : Fin n → ℝ) (X : ι → Space n) (i : ι) (a t : ℝ) :=
  ∀ j, X i j ≠ 0 → levels a t (cost p j)

theorem band [Fintype ι] (room : Room p X q h R F t b W) (two : h*R=2)
    (ret : Returns p X (h*R) t) (cap : t*W ≤ 2*π) (i : ι) :
    ∃ a, onLine p X i a t := by
  classical
  rw [two] at ret
  let S := Finset.univ.filter (fun l => weight X i l ≠ 0)
  have ne : S.Nonempty := by
    by_contra e
    have z (j : Fin n) : weight X i j = 0 := by
      by_contra w
      exact e ⟨j,Finset.mem_filter.mpr ⟨Finset.mem_univ _,w⟩⟩
    simpa [z] using Occupied.norm room.device i
  obtain ⟨l,v,g⟩ := Finset.exists_min_image S (cost p) ne
  refine ⟨cost p l,fun j w => ?_⟩
  have u : weight X i j ≠ 0 := by simp [weight,w]
  apply points (g j (Finset.mem_filter.mpr ⟨Finset.mem_univ _,u⟩)) room.device.time _
    (same ret i l j (Finset.mem_filter.mp v).2 u)
  exact le_trans (mul_le_mul_of_nonneg_left (by linarith [(room.window j).2,
      (room.window l).1]) room.device.time.le) cap

theorem amplitude (grid : onLine p X i a t) (s : ℝ)
    (y : Space n) (z : ⟪y,X i⟫_ℂ = 0) :
    wave (s*(t*a+π))*⟪y,roll (cost p) (s*t) X 1 i⟫_ℂ =
    -↑(line s)*(wave (t*a)*⟪y,later p t X i⟫_ℂ) - gain t s * ⟪y,generator p (X i)⟫_ℂ := by
  have v : wave (s*(t*a+π)) • roll (cost p) (s*t) X 1 i =
      lead a t s • X i - (↑(line s):ℂ) • (wave (t*a) • later p t X i) -
      gain t s • generator p (X i) := by
    apply PiLp.ext
    intro j
    change wave (s*(t*a+π)) * (X i j * phase 1 (s*t) (cost p j)) =
      lead a t s * X i j - ↑(line s) * (wave (t*a) * (X i j * phase 1 t (cost p j))) -
      gain t s * (↑(cost p j)*X i j)
    by_cases w : X i j = 0
    · simp [w]
    rw [mul_left_comm,interpolate (grid j w)]
    ring
  rw [← inner_smul_right,v,inner_sub_right,inner_sub_right,inner_smul_right,z,
    inner_smul_right,inner_smul_right,inner_smul_right]
  ring

theorem realPart (grid : onLine p X i a t) :
    (⟪wave (t*a) • later p t X i,generator p (X i)⟫_ℂ).im = 0 := by
  rw [EuclideanSpace.inner_eq_star_dotProduct]
  unfold dotProduct
  rw [Complex.im_sum]
  apply Finset.sum_eq_zero
  intro j _
  change ((↑(cost p j) * X i j) * star (wave (t*a)*(X i j*phase 1 t (cost p j)))).im = 0
  by_cases w : X i j = 0
  · simp [w]
  rw [mul_left_comm (wave _)]
  rcases Subtick.sign (grid j w) with e|e <;> simp [e] <;> ring

end Swing

#print axioms Swing.band
#print axioms Swing.amplitude
#print axioms Swing.realPart
