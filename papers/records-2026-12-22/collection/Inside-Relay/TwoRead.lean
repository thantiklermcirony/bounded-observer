import Direct
noncomputable section
open Real FiniteBill ClockFrame ReadingTime BlankCost BandEdge PhaseWindow
open Immediate MustMeet Writer ThreePorts Subtick Swing Contrast
open scoped InnerProductSpace
namespace TwoRead
variable {n h R F : ℕ} {ι Y : Type*} [Fintype ι] [Fintype Y]
  {X : ι → Space n} {q : ι → ℝ} {p : Fin n → ℝ} {t b W : ℝ}
  {y : Y} {f : ι → Y} {B : Ports ι Y (h*R) n}

def delta (p : Fin n → ℝ) (X : ι → Space n) (t : ℝ) (B : Ports ι Y (h*R) n)
    (k : 1 < h*R) (r : Y) (i j : ι) (s : ℝ) :=
  chance p t X i (B (i,r,⟨1,k⟩)) s - chance p t X j (B (j,r,⟨1,k⟩)) s

def matchEntry (B : Ports ι Y (h*R) n) (p : Fin n → ℝ) (k : 1 < h*R)
    (y z : Y) (i j : ι) :=
  let e := entry B (generator p) ⟨1,k⟩ ⟨0,Nat.zero_lt_of_lt k⟩ z y
  ‖e i‖ = ‖e j‖

theorem pairs {α : Type*} [Fintype α] (k : 1 < h*R) (y z : Y) (change : y ≠ z) (i j : ι)
    (L : α → Space n →ₗ[ℂ] Space n) (sum : ∀ v, generator p v = ∑ m, L m v)
    (each : ∀ m, blind B (L m)) : matchEntry B p k y z i j := by
  unfold matchEntry entry
  dsimp only
  rw [sum,sum,inner_sum,inner_sum]
  apply congrArg (fun a : ℂ => ‖a‖)
  refine Finset.sum_congr rfl fun m _ => ?_
  exact each m _ _ (by intro eq; have u := congrArg Fin.val eq; exact Nat.one_ne_zero u)
    _ _ (Ne.symm change) i j

theorem curves (room : Room p X q h R F t b W) (k : 1 < h*R) (two : h*R=2)
    (a : runs p X t B (latch (h:=h) (R:=R) y f))
    (i j : ι) (diff : f j ≠ f i) (s : ℝ) :
    (minimum (h*R) F t W = bill q (average p X) → delta p X t B k (f i) i j s = line s) ∧
    (Returns p X (h*R) t → t*W ≤ 2*π → matchEntry B p k y (f i) i j →
      delta p X t B k (f i) i j s = line s ^ 2) := by
  classical
  let v := B (j,f i,⟨1,k⟩)
  have hi : later p t X i = B (i,f i,⟨1,k⟩) := delivered a i _ Nat.one_pos k
  have hj : later p t X j = B (j,f j,⟨1,k⟩) := delivered a j _ Nat.one_pos k
  have orth (m : ι) : ⟪B (m,f i,⟨1,k⟩),X m⟫_ℂ = 0 := by
    rw [initially a (Nat.zero_lt_of_lt k),orthonormal_iff_ite.mp B.orthonormal]
    simp [Fin.ext_iff]
  have x : ⟪later p t X i,X i⟫_ℂ = 0 := hi.symm ▸ orth i
  have ok : ⟪later p t X i,later p t X i⟫_ℂ = 1 := by
    simp [hi]
  have no : ⟪v,later p t X j⟫_ℂ = 0 := by
    unfold v
    rw [hj,orthonormal_iff_ite.mp B.orthonormal]
    simp [Ne.symm diff]
  unfold delta
  rw [← hi]
  constructor
  · intro sat
    have d := contact room sat
    rw [Direct.read d two i s _ x,Direct.read d two j s v (orth j),ok,no]
    simp
  · intro ret cap equal
    obtain ⟨u,e⟩ := band room two ret cap i
    obtain ⟨l,g⟩ := band room two ret cap j
    have same : ‖⟪later p t X i,generator p (X i)⟫_ℂ‖ = ‖⟪v,generator p (X j)⟫_ℂ‖ := by
      rw [hi,initially a (Nat.zero_lt_of_lt k),initially a (Nat.zero_lt_of_lt k)]
      exact equal
    rw [bright e s x ok,dark g s v (orth j) no,same]
    ring

theorem half : line (1/2) = 1/2 := by
  rw [line,← div_eq_mul_one_div,Real.cos_pi_div_two,sub_zero]

end TwoRead

#print axioms TwoRead.pairs
#print axioms TwoRead.curves
#print axioms TwoRead.half
