import PortLimit
noncomputable section
open Real Matrix Subtick ExchangeCut PortLimit
namespace ThirdTick

def sign (a : Fin 2) : ℂ := if a=0 then 1 else -1

def parity (i : Three) := sign i.1 * sign i.2.1 * sign i.2.2

def active (i : Three) := i.2.1 = i.1 * i.2.2

instance (i : Three) : Decidable (active i) := by unfold active; infer_instance

/-- Physical basis. The two active blocks each have levels 0 and π per tick,
    and all four unused directions have level 2π. -/
def direct (s : ℝ) : Sq Three := Matrix.of fun i j =>
  if active i ∧ active j ∧ i.1 = j.1 then
    (1 + sign i.2.2 * sign j.2.2 * wave (-(π*s))) / 2
  else if i = j then wave (-(2*π*s)) else 0

def amplitude (s : ℝ) :=
  (∑ i : Three, parity i * ∑ j : Three, direct s i j) / 8

theorem copy (i : Fin 2) : direct 1 (i,i,1) (i,0,0) = 1 ∧
    direct 2 (i,0,0) (i,0,0) = 1 := by
  simp [direct,active,sign,Subtick.form,cos_neg,sin_neg,mul_comm π]

theorem row (s : ℝ) (i : Three) :
    ∑ j : Three, direct s i j = if active i then 1 else wave (-(2*π*s)) := by
  rcases i with ⟨i,j,k⟩
  fin_cases i <;> fin_cases j <;> fin_cases k <;>
    norm_num [Fintype.sum_prod_type,Fin.sum_univ_two,direct,active,sign] <;> ring

theorem formula (s : ℝ) :
    amplitude s = (wave (-(2*π*s))-1)/4 := by
  simp only [amplitude,row]
  norm_num [Fintype.sum_prod_type,Fin.sum_univ_two,active,parity,sign]
  ring

theorem chance (s : ℝ) : ‖amplitude s‖^2 = sin (π*s)^2 / 4 := by
  rw [formula,norm_div,div_pow,Complex.sq_norm,Complex.normSq_sub,
    Complex.normSq_eq_norm_sq,Subtick.unit,show -(2*π*s) = -(2*(π*s)) by ring]
  simp only [map_one,mul_one,wave,Complex.exp_ofReal_mul_I_re,cos_neg,cos_two_mul_eq_one_sub]
  norm_num
  ring

theorem prediction : ‖amplitude (1/3)‖^2 = 3/16 := by
  rw [chance,show π*(1/3) = π/3 by ring,sin_pi_div_three,div_pow,sq_sqrt (by norm_num)]
  norm_num

theorem separation {V : Sq Three} {u : Three → ℝ} (v : V ∈ unitaryGroup Three ℂ)
    (cap : ∀ i, |u i| ≤ 1) {J : Type*} [Fintype J] (L : J → Sq Three)
    (sum : H V u = ∑ j, L j) (small : ∀ j, misses (L j)) :
    1/8 ≤ ‖amplitude (1/3)‖^2 - ‖run V u (π/6) target input‖^2 := by
  rw [prediction]
  linarith [PortLimit.third v cap L sum small]

theorem sharp (a : ℝ) :
    ‖(wave (2*a)+wave (-(2*a))-2)/4‖^2 = sin a^4 := by
  have e : (wave (2*a)+wave (-(2*a))-2)/4 = -((↑(sin a ^ 2)) : ℂ) := by
    rw [Subtick.form,Subtick.form,cos_neg,sin_neg,cos_two_mul_eq_one_sub]
    push_cast
    ring
  rw [e,norm_neg,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (sq_nonneg _)]
  ring

end ThirdTick

#print axioms ThirdTick.copy
#print axioms ThirdTick.row
#print axioms ThirdTick.formula
#print axioms ThirdTick.chance
#print axioms ThirdTick.prediction
#print axioms ThirdTick.separation
#print axioms ThirdTick.sharp
