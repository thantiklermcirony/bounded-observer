import Mathlib

/- R106. Algebraic steps in the observer comparison.
The field equations, analytic projection identity, oscillator and
operator estimates remain written arguments in the chapters. -/
namespace BO106
noncomputable section

theorem squeezing (a b c d : ℝ) (h : a*d-b*c=1) :
    (a-d)^2+(b+c)^2 = a^2+b^2+c^2+d^2-2 := by
  linear_combination -2 * h

theorem rotation_test (a b c d : ℝ) (h : a*d-b*c=1) :
    a^2+b^2+c^2+d^2=2 ↔ a=d ∧ b= -c := by
  have hs := squeezing a b c d h
  constructor
  · intro h0
    constructor <;> nlinarith [sq_nonneg (a-d),sq_nonneg (b+c)]
  · rintro ⟨ha,hb⟩
    linarith [show (a-d)^2+(b+c)^2=0 by rw [ha,hb]; ring]

theorem count_error (e t : ℝ) (he : e ≤ (20*(1/25)^3+15*(1/15)^4)/2)
    (ht : t ≤ 1/1000000) : e+t < 1/1000 := by linarith

theorem phase_loss (p t : ℝ) (hp : |p-1/2| ≤ 1/(2*11^3)+t)
    (ht : t ≤ 1/1000000) : 499/1000 < p ∧ p < 501/1000 := by
  obtain ⟨h₁,h₂⟩ := abs_le.mp hp
  constructor <;> linarith

theorem flux_shift (d r e : ℝ) :
    3/2*(d+e-d*(1-r))^2 = 3*d^2*r^2/2+3*d*e*r+3*e^2/2 := by ring

theorem field_odd (d i common : ℝ) :
    ((common+3*d*i)-(common+3*(-d)*i))/2=3*d*i := by ring

theorem sum_cost (a b c : ℝ) :
    (a-b)^2 ≤ 2*((a+c)^2+(b+c)^2) := by
  nlinarith [sq_nonneg (a+b+2*c)]

theorem one_arm (e a b : ℝ) (h : e ≤ 2*(a+b)) :
    e/4 ≤ a ∨ e/4 ≤ b := by by_contra! h'; obtain ⟨ha,hb⟩ := h'; linarith

theorem silent_sensing (p n z : ℝ) (h : p^2 ≤ 4*n*z) (hz : n=0) :
    p = 0 := by rw [hz] at h; nlinarith

theorem three_pulses (x t c : ℝ) :
    ((x-t)^2-c)-2*(x^2-c)+((x+t)^2-c) = 2*t^2 := by ring

theorem projection (q i m h k : ℝ) (hh : 0<h) (hk : 0<k)
    (orth : ∀ x y : ℝ, 0 ≤ q-2*x*i-2*y*m+h*x^2+k*y^2) :
    i^2/h + m^2/k ≤ q := by
  have h0 := orth (i/h) (m/k)
  field_simp at h0 ⊢
  linarith

theorem angular_mean (t x y z : ℝ) :
    ((t-x)^2+(t+x)^2+(t-y)^2+(t+y)^2+(t-z)^2+(t+z)^2)/6 =
      t^2+(x^2+y^2+z^2)/3 := by ring

theorem local_number (d i l n : ℝ)
    (h : 128*i^2 ≤ n*Real.pi^2*l^4) :
    32*(3*d*i)^2 ≤ 9*Real.pi*n*(Real.pi*d^2*l^3/4)*l := by
  nlinarith only [mul_le_mul_of_nonneg_left h (sq_nonneg d)]

theorem local_energy (d i l e : ℝ)
    (h : 360*i^2 ≤ e*Real.pi*l^5) :
    10*(3*d*i)^2 ≤ e*(Real.pi*d^2*l^3/4)*l^2 := by
  nlinarith only [mul_le_mul_of_nonneg_left h (sq_nonneg d)]

theorem short_torus (i j b u a l n : ℝ)
    (hl : 0<l) (hu : u=Real.pi*l^3/6) (ha : u*(1+a) ≤ 7/10)
    (hi : i^2+60*j/l^2 ≤ b*u) (hj : 0 ≤ j)
    (hn : Real.pi*((1-u*a)*b-i^2) ≤ l*n) :
    9/5*(i^2+60*j/l^2) ≤ n*l^4 := by
  have h₁ : 0 < u := by rw [hu]; positivity
  have h₂ : i^2 ≤ b*u := le_trans (le_add_of_nonneg_right (by positivity)) hi
  have hb : 0 ≤ b := nonneg_of_mul_nonneg_left (le_trans (sq_nonneg i) h₂) h₁
  have h₃ : Real.pi*(3/10*b) ≤ l*n := by
    apply le_trans _ hn
    apply mul_le_mul_of_nonneg_left _ Real.pi_pos.le
    nlinarith [mul_le_mul_of_nonneg_right ha hb]
  rw [hu] at hi
  nlinarith only [hi,mul_le_mul_of_nonneg_right h₃ (pow_pos hl 3).le]

/- The geometric step linking the least coherent extension to the
largest local mean difference per unit standard deviation. -/
open scoped RealInnerProductSpace

theorem invisible_residue {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]
    (z v x : H) (orth : ⟪x, z-v⟫ = 0) :
    ⟪x,z⟫ = ⟪x,v⟫ := by
  rw [inner_sub_right] at orth
  exact sub_eq_zero.mp orth

theorem extension_min {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]
    (z v : H) (orth : ⟪v, z-v⟫ = 0) :
    ‖v‖^2 ≤ ‖z‖^2 := by
  have e := norm_add_sq_real v (z-v)
  rw [orth,add_comm v (z-v),sub_add_cancel] at e
  nlinarith [sq_nonneg ‖z-v‖]

theorem local_test {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]
    (z v x : H) (orth : ⟪x, z-v⟫ = 0) :
    (2*⟪x,z⟫)^2 ≤ 4*‖x‖^2*‖v‖^2 := by
  rw [invisible_residue z v x orth]
  have h := abs_real_inner_le_norm x v
  have hh := pow_le_pow_left₀ (abs_nonneg _) h 2
  rw [sq_abs] at hh
  nlinarith only [hh]

theorem local_saturation {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]
    (z v : H) (orth : ⟪v, z-v⟫ = 0) :
    (2*⟪v,z⟫)^2 = 4*‖v‖^2*‖v‖^2 := by
  rw [invisible_residue z v v orth,real_inner_self_eq_norm_sq]
  ring

theorem ball_bound (d g n : ℝ) (hg : 0<g)
    (cs : (3*d*g)^2 ≤ 2*n*(4*g)) :
    9*d^2*g/8 ≤ n := by
  apply le_of_mul_le_mul_right _ hg
  nlinarith only [cs]

theorem same_constant (d g : ℝ) (hg : 0 < g) :
    (3*d*g)^2/(4*(2*g)) = 9*d^2*g/8 := by field_simp; ring

theorem active_reading (d g n i : ℝ)
    (h : 2*i^2 ≤ g*n) :
    (3*d*i)^2 ≤ 4*(9*d^2*g/8)*n := by
  nlinarith only [mul_le_mul_of_nonneg_left h (sq_nonneg d)]

theorem torus_bit (p n : ℝ) (hp : (2*p-1)^2 ≤ n)
    (hn : n ≤ 68/100/(2^36)) : p < 0.5000016 := by
  by_contra! bad
  nlinarith

end
end BO106

#print axioms BO106.squeezing
#print axioms BO106.rotation_test
#print axioms BO106.count_error
#print axioms BO106.phase_loss
#print axioms BO106.flux_shift
#print axioms BO106.field_odd
#print axioms BO106.sum_cost
#print axioms BO106.one_arm
#print axioms BO106.silent_sensing
#print axioms BO106.three_pulses
#print axioms BO106.projection
#print axioms BO106.angular_mean
#print axioms BO106.local_number
#print axioms BO106.local_energy
#print axioms BO106.short_torus
#print axioms BO106.invisible_residue
#print axioms BO106.extension_min
#print axioms BO106.local_test
#print axioms BO106.local_saturation
#print axioms BO106.ball_bound
#print axioms BO106.same_constant
#print axioms BO106.active_reading
#print axioms BO106.torus_bit
