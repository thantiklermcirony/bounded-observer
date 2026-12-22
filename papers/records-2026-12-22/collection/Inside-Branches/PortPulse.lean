import Earliest
noncomputable section
open Matrix
namespace PortPulse
variable {I : Type*} [Fintype I] [DecidableEq I]
abbrev Mat (I : Type*) := Matrix I I ℂ
def block (A B C : Mat I) : Fin 4 → Mat I :=
  ![A+B+C,A+B-C,A-B+C,A-B-C]

theorem total (A B C : Mat I) (a : A^2=1) (b : B^2=1) (c : C^2=1) :
    ∑ j, block A B C j ^ 2 = 4 * (3 : Mat I) := by
  simp [block,Fin.sum_univ_succ]
  calc
    _ = 4*(A^2+B^2+C^2) := by noncomm_ring
    _ = _ := by rw [a,b,c]; norm_num

theorem extract (A B C : Mat I) (h : ∀ j, block A B C j ^ 2 = 3) :
    A*B+B*A=0 ∧ A*C+C*A=0 ∧ B*C+C*B=0 := by
  have u := h 0
  have v := h 1
  have w := h 2
  have x := h 3
  simp [block,pow_two,add_mul,mul_add,sub_mul,mul_sub] at u v w x
  refine ⟨?_,?_,?_⟩ <;> ext i j
  all_goals
    replace u := congrArg (fun M => M i j) u
    replace v := congrArg (fun M => M i j) v
    replace w := congrArg (fun M => M i j) w
    replace x := congrArg (fun M => M i j) x
    simp only [Matrix.add_apply,Matrix.sub_apply,Matrix.zero_apply] at *
  · linear_combination (u+v-w-x)/4
  · linear_combination (u-v+w-x)/4
  · linear_combination (u-v-w+x)/4

theorem flat {A : Mat I} (h : A.IsHermitian) (e : ∀ i, h.eigenvalues i ^ 2 = 3) :
    A^2 = 3 := by
  have key : (diagonal (RCLike.ofReal ∘ h.eigenvalues) : Mat I)^2 = 3 := by
    rw [pow_two,diagonal_mul_diagonal]
    have t : (fun i => (RCLike.ofReal ∘ h.eigenvalues) i * (RCLike.ofReal ∘ h.eigenvalues) i : I → ℂ)
        = fun _ => (3 : ℂ) := by
      funext i
      simp [←pow_two]
      exact_mod_cast e i
    rw [t]
    exact diagonal_natCast 3
  exact (congrArg (fun M => M^2) h.spectral_theorem).trans
    (by simp only [← map_pow,key,map_ofNat])

theorem energy {A : Mat I} (h : A.IsHermitian) :
    trace (A^2) = ((∑ i, h.eigenvalues i ^ 2 : ℝ) : ℂ) := by
  have t := congrArg (fun M => trace (M^2)) h.spectral_theorem
  simp only [← map_pow] at t
  simp only [Unitary.conjStarAlgAut_apply,pow_two,diagonal_mul_diagonal] at t
  rw [Matrix.trace_mul_cycle] at t
  simpa [trace_diagonal,pow_two] using t

variable {A B C : Mat I}
theorem norm (h : ∀ j, (block A B C j).IsHermitian)
    (a : A^2=1) (b : B^2=1) (c : C^2=1) :
    ∑ ji : Fin 4 × I, ((h ji.1).eigenvalues ji.2)^2 = 12*Fintype.card I := by
  rw [Fintype.sum_prod_type]
  have q := congrArg trace (total A B C a b c)
  rw [Matrix.trace_sum] at q
  simp_rw [energy (h _)] at q
  have f : (4:Mat I)*3 = (12:ℕ) • (1:Mat I) := by norm_num
  rw [f,Matrix.trace_smul,Matrix.trace_one] at q
  simp only [nsmul_eq_mul,Nat.cast_ofNat,← Complex.ofReal_sum] at q
  exact_mod_cast q

open Real
def angle (h : ∀ j, (block A B C j).IsHermitian) (t : ℝ) (ji : Fin 4 × I) :=
  |(h ji.1).eigenvalues ji.2| * t

theorem fastest (h : ∀ j, (block A B C j).IsHermitian)
    (a : A^2=1) (b : B^2=1) (c : C^2=1) [Nonempty I]
    (t : ℝ) (ht : 0 ≤ t) (zero : ∑ ji, cos (angle h t ji) = 0)
    (quick : 3*t^2 ≤ π^2/4) :
    3*t^2 = π^2/4 ∧ A*B+B*A=0 ∧ A*C+C*A=0 ∧ B*C+C*B=0 := by
  let p := (4*(Fintype.card I:ℝ))⁻¹
  have hp : 0 < p := by unfold p; positivity
  have sz : 0 < (Fintype.card I:ℝ) := by positivity
  have mass : ∑ _ : Fin 4 × I, p = 1 := by
    simp [p]; field_simp
  have e : ∑ ji, p*(angle h t ji)^2 = 3*t^2 := by
    simp only [angle,mul_pow,sq_abs,← Finset.mul_sum,← Finset.sum_mul,norm h a b c]
    unfold p
    field_simp
    ring
  have full := Earliest.rigidity (fun _ => p) (angle h t) mass (fun _ => hp)
    (fun ji => mul_nonneg (abs_nonneg _) ht) (by rw [← Finset.mul_sum,zero,mul_zero]) (e ▸ quick)
  have bound : 3*t^2 = π^2/4 := by
    rw [← e]
    simp_rw [full,← Finset.sum_mul,mass]
    ring
  have tz : t^2 ≠ 0 := by nlinarith [pi_pos]
  refine ⟨bound,extract A B C (fun j => flat (h j) (fun i => ?_))⟩
  have q := congrArg (fun x => x^2) (full (j,i))
  simp only [angle,mul_pow,sq_abs] at q
  apply mul_right_cancel₀ tz
  linarith
end PortPulse

#print axioms PortPulse.total
#print axioms PortPulse.extract
#print axioms PortPulse.flat
#print axioms PortPulse.energy
#print axioms PortPulse.norm
#print axioms PortPulse.fastest
