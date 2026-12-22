import Immediate
noncomputable section
open Real FiniteBill ClockFrame ReadingTime BlankCost Immediate
open scoped InnerProductSpace
namespace MustMeet

variable {n h R F : ℕ} {ι : Type*} [Fintype ι] {X : ι → Space n}
  {q : ι → ℝ} {p : Fin n → ℝ} {t b W : ℝ}

def generator (p : Fin n → ℝ) (v : Space n) : Space n :=
  WithLp.toLp 2 (fun j => (cost p j : ℂ) * v j)

def later (p : Fin n → ℝ) (t : ℝ) (X : ι → Space n) (i : ι) := roll (cost p) t X 1 i

omit [Fintype ι] in
theorem energyOverlap (i : ι) :
    ⟪X i,generator p (later p t X i)⟫_ℂ =
      ∑ j, (weight X i j : ℂ) * (cost p j : ℂ) * phase 1 t (cost p j) := by
  rw [EuclideanSpace.inner_eq_star_dotProduct]
  unfold dotProduct
  refine Finset.sum_congr rfl fun j _ => ?_
  change ((cost p j : ℂ) * (X i j * phase 1 t (cost p j))) * star (X i j) =
    (↑(‖X i j‖^2 : ℝ) : ℂ) * (cost p j : ℂ) * phase 1 t (cost p j)
  rw [Complex.sq_norm,← Complex.mul_conj,Complex.star_def]
  ring

theorem link (room : Room p X q h R F t b W) (k : 1 < h*R)
    (sat : Grid p X (h*R) t) (i : ι) :
    ⟪X i,generator p (later p t X i)⟫_ℂ ≠ 0 := by
  intro silent
  rw [energyOverlap] at silent
  have ov : ∑ j, (weight X i j : ℂ) * phase 1 t (cost p j) = 0 := by
    exact (spectrum _ _ X i 1).symm.trans (PhaseRead.vanishes room.device.read i i 1 Nat.one_pos k)
  let m := average p X i
  have z : (∑ j, (↑(weight X i j * (t*energy p X i j)) : ℂ) *
      Complex.exp ((↑(-(t*energy p X i j)) : ℂ) * Complex.I)) = 0 := by
    calc
      _ = ((∑ j, (weight X i j : ℂ) * (cost p j : ℂ) * phase 1 t (cost p j)) -
        (m:ℂ) * (∑ j, (weight X i j : ℂ) * phase 1 t (cost p j))) *
        (t:ℂ) * Complex.exp (Complex.I*t*m) := by
          rw [Finset.mul_sum,← Finset.sum_sub_distrib,Finset.sum_mul,Finset.sum_mul]
          refine Finset.sum_congr rfl fun j _ => ?_
          unfold phase energy
          rw [← mul_assoc (m:ℂ),← sub_mul, mul_right_comm _ _ (t:ℂ),mul_assoc _ (Complex.exp _),
            ← Complex.exp_add]
          dsimp [m]
          push_cast
          ring_nf
      _ = 0 := by rw [silent,ov]; ring
  have u := congrArg Complex.im z
  simp only [Complex.im_sum, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
    zero_mul, add_zero, Complex.exp_ofReal_mul_I_im, Real.sin_neg, mul_neg,
    Finset.sum_neg_distrib, Complex.zero_im, neg_eq_zero,mul_assoc] at u
  apply (direct room k sat i).ne'
  simpa only [slopeTest,mul_assoc] using u

/-- The tests can be any family of Hermitian local readouts distinguishing
    the two successive preparations with eigenvalues one and zero. -/
theorem touch {α β : Type*} [Fintype α]
    (room : Room p X q h R F t b W) (k : 1 < h*R)
    (sat : Grid p X (h*R) t) (i : ι)
    (L : α → Space n →ₗ[ℂ] Space n)
    (sum : ∀ v, generator p v = ∑ j, L j v)
    (test : β → Space n →ₗ[ℂ] Space n)
    (symm : ∀ j, (test j).IsSymmetric)
    (yes : ∀ j, test j (X i) = X i) (no : ∀ j, test j (later p t X i) = 0) :
    ∃ m, ∀ j, ∃ v, test j (L m v) ≠ L m (test j v) := by
  by_contra! h
  apply link room k sat i
  rw [sum,inner_sum]
  apply Finset.sum_eq_zero
  intro m _
  obtain ⟨j,comm⟩ := h m
  have a := symm j (X i) (L m (later p t X i))
  rw [yes,comm,no,map_zero,inner_zero_right] at a
  exact a

end MustMeet

#print axioms MustMeet.energyOverlap
#print axioms MustMeet.link
#print axioms MustMeet.touch
