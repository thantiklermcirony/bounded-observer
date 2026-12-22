import TwoRead
noncomputable section
open Real FiniteBill ClockFrame ReadingTime BlankCost BandEdge PhaseWindow
open Immediate MustMeet Writer ThreePorts Subtick Swing Contrast
open scoped InnerProductSpace
namespace PairGap
variable {n K h R F : ℕ} {ι Y : Type*}
  {X : ι → Space n} {q : ι → ℝ} {p : Fin n → ℝ} {t b W : ℝ}

theorem velocity (grid : Grid p X K t) (two : K=2) (i : ι) :
    (t:ℂ) • generator p (X i) - (↑(t*average p X i):ℂ) • X i =
    (↑(π/2:ℝ)*Complex.I) • (wave (t*average p X i) • later p t X i) := by
  apply PiLp.ext
  intro j
  let m := average p X i
  let E := cost p j
  change (t:ℂ)*(↑E*X i j) - ↑(t*m)*X i j =
    (↑(π/2:ℝ)*Complex.I)*(wave (t*m)*(X i j*phase 1 t E))
  by_cases w : X i j = 0
  · simp [w]
  have id : wave (t*m)*phase 1 t E = wave (-(t*(E-m))) := by
    simpa [show t*m-t*E = -(t*(E-m)) by ring] using combine (t*m) 1 t E
  rw [mul_left_comm (wave _),id,form,
    show (t:ℂ)*(↑E*X i j) - ↑(t*m)*X i j = ↑(t*(E-m))*X i j by push_cast; ring]
  have u : t*(E-m) = π/2 ∨ t*(E-m) = -(π/2) := Direct.onlyTwo grid two i j w
  rcases u with a|a <;> rw [a] <;>
    simp <;> ring_nf <;> simp [Complex.I_sq] <;> ring

theorem magnitude (grid : Grid p X K t) (two : K=2) (ht : 0 < t) (i : ι)
    (v : Space n) (zero : ⟪v,X i⟫_ℂ = 0) :
    t * ‖⟪v,generator p (X i)⟫_ℂ‖ = (π/2)*‖⟪v,later p t X i⟫_ℂ‖ := by
  have e := congrArg (fun y : Space n => ⟪v,y⟫_ℂ) (velocity grid two i)
  rw [inner_sub_right,inner_smul_right,inner_smul_right,zero,mul_zero,sub_zero,
    inner_smul_right,inner_smul_right] at e
  have z := congrArg norm e
  simpa only [norm_mul,Complex.norm_real,Complex.norm_I,Subtick.unit,one_mul,mul_one,
    Real.norm_of_nonneg ht.le,Real.norm_of_nonneg (by positivity : 0 ≤ π/2)] using z

theorem perturbed (p : Fin n → ℝ) (G : Space n → Space n) (u v : Space n) (d : ℝ)
    (hu : ‖u‖=1) (hv : ‖v‖=1) (bound : ∀ x, ‖x‖ = 1 → ‖generator p x - G x‖ ≤ d) :
    |‖⟪v,generator p u⟫_ℂ‖ - ‖⟪v,G u⟫_ℂ‖| ≤ d := by
  refine le_trans (abs_norm_sub_norm_le _ _) ?_
  rw [← inner_sub_right]
  refine le_trans (norm_inner_le_norm _ _) ?_
  rw [hv,one_mul]
  exact bound _ hu


variable [Fintype ι] [Fintype Y] {y : Y} {f : ι → Y} {B : Ports ι Y (h*R) n}

theorem distance (room : Room p X q h R F t b W) (k : 1 < h*R) (two : h*R=2)
    (a : runs p X t B (latch (h:=h) (R:=R) y f))
    (i j : ι) (diff : f j ≠ f i) (sat : minimum (h*R) F t W = bill q (average p X))
    (G : Space n → Space n) (d : ℝ)
    (close : ∀ x, ‖x‖ = 1 → ‖generator p x - G x‖ ≤ d)
    (equal : let e := entry B G ⟨1,k⟩ ⟨0,Nat.zero_lt_of_lt k⟩ (f i) y
             ‖e i‖ = ‖e j‖) : π/4 ≤ t*d := by
  classical
  let v (m : ι) := B (m,f i,⟨1,k⟩)
  have orth (m : ι) : ⟪v m,X m⟫_ℂ = 0 := by
    unfold v
    rw [initially a (Nat.zero_lt_of_lt k),orthonormal_iff_ite.mp B.orthonormal]
    simp [Fin.ext_iff]
  have rel (m : ι) := magnitude (contact room sat) two room.device.time m (v m) (orth m)
  have one := rel i
  have none := rel j
  have u : ⟪v i,later p t X i⟫_ℂ = 1 := by
    unfold v later
    rw [delivered a i 1 Nat.one_pos k]
    simp
  have w : ⟪v j,later p t X j⟫_ℂ = 0 := by
    unfold v later
    rw [delivered a j 1 Nat.one_pos k,orthonormal_iff_ite.mp B.orthonormal]
    simp [Ne.symm diff]
  rw [u,norm_one,mul_one] at one
  rw [w,norm_zero,mul_zero] at none
  have mG : ‖⟪v i,G (X i)⟫_ℂ‖ = ‖⟪v j,G (X j)⟫_ℂ‖ := by
    rw [initially a (Nat.zero_lt_of_lt k),initially a (Nat.zero_lt_of_lt k)]
    exact equal
  have uv (m : ι) : ‖X m‖=1 := by rw [initially a (Nat.zero_lt_of_lt k)]; simp
  have vv (m : ι) : ‖v m‖=1 := by simp [v]
  have bound (m : ι) := abs_le.mp (perturbed p G _ _ d (uv m) (vv m) close)
  have lo := (bound i).2
  rw [mG] at lo
  have ht := room.device.time.le
  linarith only [one,none,mul_le_mul_of_nonneg_left lo ht,
    mul_le_mul_of_nonneg_left (bound j).1 ht]

end PairGap

#print axioms PairGap.velocity
#print axioms PairGap.magnitude
#print axioms PairGap.perturbed
#print axioms PairGap.distance
