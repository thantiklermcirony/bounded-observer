import Mathlib

/-! Algebra for the moving line guide. The letters p and q are comoving
momenta, c is inverse scale, m is rest energy. Scalar factors in the
Fourier stress (form factor and volume dilution) are suppressed. -/
namespace OrderedGuide
noncomputable section
abbrev Spin := Matrix (Fin 2) (Fin 2) ℝ

def H (m c p : ℝ) : Spin := !![m,c*p;c*p,-m]
def Id2 (v : ℝ) : Spin := !![v,0;0,v]
def X (v : ℝ) : Spin := !![0,v;v,0]

theorem square (m c p : ℝ) :
    H m c p * H m c p = Id2 (m^2+c^2*p^2) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [H,Id2,Matrix.mul_apply,Fin.sum_univ_two] <;> ring

theorem energy_current (m c p q : ℝ) :
    H m c q * H m c ((p+q)/2) - H m c ((p+q)/2) * H m c p =
    Id2 ((q-p)*c^2*((p+q)/2)) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [H,Id2] <;> ring

theorem momentum_pressure (m c p q : ℝ) :
    H m c q * Id2 ((p+q)/2) - Id2 ((p+q)/2) * H m c p =
    X ((q-p)*c*((p+q)/2)) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [H,Id2,X] <;> ring

theorem mass_shell {m c p : ℝ} (hm : 0 < m) (hc : |c| ≤ 1)
    (hp : |p| ≤ 13*m/10) : m^2+c^2*p^2 < (2*m)^2 := by
  have a : c^2 ≤ 1 := by nlinarith [abs_le.mp hc]
  have b : p^2 ≤ (13*m/10)^2 := by
    simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg p) hp 2
  nlinarith [mul_le_mul_of_nonneg_right a (sq_nonneg p)]

theorem guide_cost {u b c d e f g : ℝ}
    (hu : u ≤ 174/10^10) (hb : b ≤ 197/10^9) (hc : c ≤ 129/10^10)
    (hd : d ≤ 1/10^15) (he : e ≤ 1/10^25) (hf : f ≤ 2/10^12)
    (hg : g ≤ 1/10^25) :
    u+b+c+d+e+f+g ≤ 228/10^9 := by linarith

theorem success {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h₀ : a^2 ≤ 475/10^6) (h₁ : b ≤ a+228/10^9) :
    9995249/10^7 < 1-b^2 := by
  have h : a ≤ 21795/10^6 := by nlinarith
  nlinarith

#print axioms square
#print axioms energy_current
#print axioms momentum_pressure
#print axioms mass_shell
#print axioms guide_cost
#print axioms success
end
end OrderedGuide
