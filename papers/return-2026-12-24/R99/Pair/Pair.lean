import InsideKernel.Law

namespace BO99.Pair
open Matrix InsideKernel.Reconstruction
open scoped ComplexConjugate
noncomputable section

abbrev Joint := Matrix (Fin 4) (Fin 4) ℂ
def step (q : ℂ) : Joint := !![1,0,0,0;0,0,q,0;0,q,0,0;0,0,0,1]
def phase (z : ℂ) : Joint := !![1,0,0,0;0,z,0,0;0,0,z,0;0,0,0,1]
def initial : Joint := !![1/2,0,0,0;0,1/2,0,0;0,0,0,0;0,0,0,0]
def stored : Joint := !![1/2,0,0,0;0,0,0,0;0,0,1/2,0;0,0,0,0]
def projector (m : ℂ) : Joint :=
  !![1/2,0,m/2,0;0,1/2,0,m/2;m/2,0,1/2,0;0,m/2,0,1/2]
def evolve (U x : Joint) := U*x*Uᴴ
def amplitude (x : Joint) := 2*(x 2 0 + x 3 1)
def branch (m : ℂ) := projector m * stored * projector m

theorem trace_law : Law (fun U : Joint => U.trace) := by
  apply (one_law_iff_quantum _).mpr
  exact ⟨4, ⟨MonoidHom.id Joint, fun _ => rfl⟩, fun _ => rfl⟩

theorem unitary_step {q : ℂ} (hq : q * (starRingEnd ℂ) q = 1) :
    step q * (step q)ᴴ = 1 := by
  ext i j : 1
  fin_cases i <;> fin_cases j <;>
    simp [step,Matrix.mul_apply,Fin.sum_univ_succ,hq]

theorem load {q : ℂ} (hq : q * (starRingEnd ℂ) q = 1) :
    evolve (step q) initial = stored := by
  ext i j : 1
  fin_cases i <;> fin_cases j <;>
    norm_num [evolve,initial,stored,step,Matrix.mul_apply,Fin.sum_univ_succ]
  linear_combination hq/2

theorem step_squared (q : ℂ) : (step q)^2 = phase (q^2) := by
  ext i j : 1
  fin_cases i <;> fin_cases j <;>
    simp [step,phase,Matrix.mul_apply,Fin.sum_univ_succ,pow_two]

theorem phase_power (z : ℂ) (n : ℕ) : phase z ^ n = phase (z^n) := by
  induction n with
  | zero =>
    ext i j : 1
    rw [pow_zero,pow_zero]
    fin_cases i <;> fin_cases j <;> simp [phase]
  | succ n ih =>
    rw [pow_succ,ih,pow_succ]
    ext i j : 1
    fin_cases i <;> fin_cases j <;> simp [phase,Matrix.mul_apply,Fin.sum_univ_succ]

theorem even_wait (q : ℂ) (n : ℕ) :
    step q ^ (2*n) = phase ((q^2)^n) := by
  rw [pow_mul,step_squared,phase_power]

theorem read_branch (z m : ℂ) :
    amplitude (evolve (phase z) (branch m)) = m*z/2 := by
  simp [amplitude,evolve,branch,stored,projector,phase,Matrix.mul_apply,Fin.sum_univ_succ]
  ring

def joint (U : Joint) (n : ℕ) (m : ℂ) :=
  amplitude (evolve (U^(2*n)) (projector m * evolve U initial * projector m))

theorem erase_or_keep {q : ℂ} (hq : q * (starRingEnd ℂ) q = 1) (n : ℕ) :
    joint (step q) n 1 + joint (step q) n (-1) = 0 ∧
    joint (step q) n 1 - joint (step q) n (-1) = (q^2)^n := by
  unfold joint
  rw [load hq,even_wait]
  change (amplitude (evolve _ (branch 1)) + amplitude (evolve _ (branch (-1))) = 0 ∧
    amplitude (evolve _ (branch 1)) - amplitude (evolve _ (branch (-1))) = _)
  simp only [read_branch]
  constructor <;> ring

theorem read_return {q : ℂ} (hq : q * (starRingEnd ℂ) q = 1) (n : ℕ) :
    joint (step q) n 1 - joint (step q) n (-1) =
      (step q ^ (2*n)).trace/2 - 1 := by
  rw [(erase_or_keep hq n).2,even_wait]
  simp [phase,Matrix.trace,Fin.sum_univ_succ]
  ring

theorem global_phase (a : ℂ) (ha : a ≠ 0) (q : ℂ) (n : ℕ) :
    (2:ℂ)^(2*n) * ((a • step q)^(2*n)).trace /
      (2*((a • step q).trace)^(2*n)) = (step q ^ (2*n)).trace / 2 := by
  have h : (step q).trace = 2 := by norm_num [step,Matrix.trace,Fin.sum_univ_succ]
  rw [smul_pow,trace_smul,trace_smul,h,smul_eq_mul,smul_eq_mul,mul_pow]
  field_simp

def seen (q : ℂ) (n : ℕ) := joint (step q) n 1 - joint (step q) n (-1)

theorem extrapolate {q : ℂ} (hq : q * (starRingEnd ℂ) q = 1) (n : ℕ) :
    seen q n = (seen q 1)^n := by
  simp only [seen,(erase_or_keep hq _).2,pow_one]

theorem whole_from_one {D : Type*} [Monoid D] [StarMul D] (Q : QuantumWeb D 4)
    {W : D → ℂ} (rep : ∀ x, (Q.act x).trace = W x)
    (g : D) (q a : ℂ) (hq : q * (starRingEnd ℂ) q = 1) (ha : a ≠ 0)
    (hg : Q.act g = a • step q) (n : ℕ) :
    Law W ∧ (seen q 1)^n = (2:ℂ)^(2*n) * W (g^(2*n)) /
      (2*(W g)^(2*n)) - 1 := by
  refine ⟨(one_law_iff_quantum W).mpr ⟨4,Q,rep⟩,?_⟩
  rw [← extrapolate hq,← rep,← rep,map_pow,hg,global_phase a ha]
  exact read_return hq n

#print axioms extrapolate
#print axioms whole_from_one
#print axioms trace_law
#print axioms unitary_step
#print axioms load
#print axioms step_squared
#print axioms phase_power
#print axioms even_wait
#print axioms read_branch
#print axioms erase_or_keep
#print axioms read_return
#print axioms global_phase
end
end BO99.Pair
