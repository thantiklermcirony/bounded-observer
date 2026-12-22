import BlankCost
noncomputable section
open Real FiniteBill ClockFrame ReadingTime BlankCost NodeAverage BandEdge
namespace PhaseWindow

variable {n K h R : ℕ} {ι : Type*} {X : ι → Space n}
  {p : Fin n → ℝ} {t b W : ℝ}

def Returns (p : Fin n → ℝ) (X : ι → Space n) (K : ℕ) (t : ℝ) :=
  ∀ i, ∃ z : ℂ, roll (cost p) t X K i = z • X i

theorem same (a : Returns p X K t) (i : ι) (j l : Fin n)
    (x : weight X i j ≠ 0) (y : weight X i l ≠ 0) :
    phase K t (cost p j) = phase K t (cost p l) := by
  obtain ⟨z,v⟩ := a i
  have g (u : Fin n) (w : weight X i u ≠ 0) : phase K t (cost p u) = z := by
    have ne : X i u ≠ 0 := by
      intro h
      simp [weight,h] at w
    have e := congrArg (fun b : Space n => b u) v
    change X i u * phase K t (cost p u) = z * X i u at e
    rw [mul_comm z] at e
    exact mul_left_cancel₀ ne e
  exact (g j x).trans (g l y).symm

theorem integer {x y : ℝ} (eq : phase K t x = phase K t y) :
    ∃ r : ℤ, (K:ℝ)*t*(y-x) = r*(2*π) := by
  obtain ⟨r,e⟩ := Complex.exp_eq_exp_iff_exists_int.mp eq
  refine ⟨r,?_⟩
  apply Complex.ofReal_injective
  apply mul_left_cancel₀ Complex.I_ne_zero
  push_cast
  linear_combination e

theorem quantize (hk : 0 < K) (ht : 0 < t) {x y : ℝ} (le : x ≤ y)
    (narrow : t*(y-x) < 2*π) (eq : phase K t x = phase K t y) :
    y ≤ x + 2 * half K t ∧ ∃ l : Fin K, t*(y-(x+half K t)) = node K l := by
  obtain ⟨r,e⟩ := integer eq
  have kp : 0 < (K:ℝ) := by exact_mod_cast hk
  have wide : (0:ℝ) < 2*π := by positivity
  have r0 : 0 ≤ (r:ℝ) := by
    apply nonneg_of_mul_nonneg_left _ wide
    rw [← e]
    exact mul_nonneg (by positivity) (sub_nonneg.mpr le)
  have r1 : (r:ℝ) < K := by
    apply lt_of_mul_lt_mul_right _ wide.le
    rw [← e,mul_assoc]
    exact mul_lt_mul_of_pos_left narrow kp
  have a : (0:ℤ) ≤ r := by exact_mod_cast r0
  have b : r < (K:ℤ) := by exact_mod_cast r1
  have c : (r:ℝ)+1 ≤ K := by exact_mod_cast (show r+1 ≤ (K:ℤ) by omega)
  constructor
  · unfold half
    field_simp
    nlinarith only [e,mul_le_mul_of_nonneg_right c pi_pos.le]
  · refine ⟨⟨r.toNat,by omega⟩,?_⟩
    have g : ((r.toNat:ℕ):ℝ) = (r:ℝ) := by exact_mod_cast Int.toNat_of_nonneg a
    simp only [node,half,g]
    field_simp
    linarith only [e]

end PhaseWindow

#print axioms PhaseWindow.same
#print axioms PhaseWindow.integer
#print axioms PhaseWindow.quantize
