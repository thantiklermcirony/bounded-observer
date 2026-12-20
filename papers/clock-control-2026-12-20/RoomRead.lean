import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/- ClosedRoom and MaterialRead. Algebraic checks only. The Cauchy construction
and scaled existence estimates are arguments on paper. -/
namespace RoomRead

theorem room_energy (rho tang q grad b : ℝ)
    (h : b^2 = 2*rho - tang - q^2 - grad - 1) :
    (b^2 + tang + q^2 + grad + 1)/2 = rho := by linarith

theorem energy_margin (rho tang q grad : ℝ)
    (hr : 12/5 ≤ rho) (ht : tang ≤ 1/10)
    (hq : q^2 ≤ 1/10) (hg : grad ≤ 31/10) :
    1/2 ≤ 2*rho - tang - q^2 - grad - 1 := by linarith

theorem identified_scale (m a s t d : ℝ) (hm : 0 < m)
    (hs : s ≠ 0) (ht : t ≠ 0)
    (one : d = (m-a)/s + a/s) (two : d = m/t) :
    s = t := by
  rw [← add_div, sub_add_cancel] at one
  have hz := (div_eq_div_iff hs ht).mp (one.symm.trans two)
  exact (mul_left_cancel₀ (ne_of_gt hm) hz).symm

theorem matrix_margin (err cap noise gain r : ℝ) (he : 0 ≤ err)
    (h1 : err ≤ gain * noise + r * err) (h2 : r ≤ 1/2)
    (h3 : gain * noise ≤ cap) : err ≤ 2 * cap := by
  linarith [mul_le_mul_of_nonneg_right h2 he]

theorem inverse_noise {ι : Type*} [Fintype ι] [Nonempty ι]
    (x y : ι → ℝ) (Z R : ι → ι → ℝ) (gain noise : ℝ)
    (rebuild : ∀ i, x i = (∑ j, Z i j * y j) + (∑ j, R i j * x j))
    (hz : ∀ i, ∑ j, |Z i j| ≤ gain)
    (hr : ∀ i, ∑ j, |R i j| ≤ 1/2)
    (hn : ∀ j, |y j| ≤ noise) (hnn : 0 ≤ noise) (i : ι) :
    |x i| ≤ 2 * (gain * noise) := by
  classical
  obtain ⟨k, _, hk⟩ := Finset.exists_max_image Finset.univ (fun j => |x j|)
    Finset.univ_nonempty
  have bound (v f : ι → ℝ) (b c : ℝ) (bf : ∀ j, |f j| ≤ b)
      (bv : ∑ j, |v j| ≤ c) (h : 0 ≤ b) : |∑ j, v j * f j| ≤ c * b := by
    calc
      _ ≤ ∑ j, |v j * f j| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ j, |v j| * b := Finset.sum_le_sum fun j _ => by
        rw [abs_mul]
        exact mul_le_mul_of_nonneg_left (bf j) (abs_nonneg _)
      _ = (∑ j, |v j|) * b := (Finset.sum_mul ..).symm
      _ ≤ _ := mul_le_mul_of_nonneg_right bv h
  have h : |x k| ≤ gain * noise + 1/2 * |x k| := by
    conv_lhs => rw [rebuild k]
    exact le_trans (abs_add_le _ _) (add_le_add (bound (Z k) y _ _ hn (hz k) hnn)
      (bound (R k) x _ _ (fun j => hk j (Finset.mem_univ j)) (hr k) (abs_nonneg _)))
  exact le_trans (hk i (Finset.mem_univ _)) (matrix_margin _ (gain*noise) _ gain (1/2) (abs_nonneg _)
    h le_rfl (by rfl))

theorem retarded_difference (a b h u v du dv s : ℝ)
    (h1 : du + a*h^2*u=s) (h2 : dv + b*h^2*v=s) :
    (du-dv) + a*h^2*(u-v) = (b-a)*h^2*v := by linarith

theorem volume_noise (h noise : ℝ) (hp : 0<h) :
    (noise/h^6)/h^5 = noise/h^11 := by field_simp

theorem fifth_order (h : ℝ) (hp : 0<h) :
    (h^6 + h^12/h^6)/h^5=2*h := by field_simp; ring

theorem pointer_energy (a g f : ℝ) :
    (a^2)/2 + g*a*f = (a+g*f)^2/2 - g^2*f^2/2 := by ring


/- Conditional discrimination test in OneSign.md.
Only polynomial, scalar and error inequalities are checked here. -/
theorem wave_polynomial (t z : ℝ) :
    (z^3 + 3*t*z^2 + 6*t^2*z + 2*t^3) -
      (3*t^2*z + t^3) = (t+z)^3 := by ring

theorem pulse_lower (a b c : ℝ) (ha : -1/16 ≤ a)
    (hb : 0 ≤ b) (hc : -1/4096 ≤ c) :
    1/16 ≤ 1/10 + (a+b+c)/2 := by linarith

theorem pulse_upper (a b c : ℝ) (ha : a ≤ 1/16)
    (hb : b ≤ 1/256) (hc : c ≤ 1/4096) :
    1/10 + (a+b+c)/2 ≤ 33/243 := by linarith

theorem reaction_margin (x d p : ℝ) (hp : 2 ≤ p)
    (hm : x ≤ 33 + 3*x/256) (he : p-d ≤ 3*x/256) :
    3/2 < d := by linarith

theorem cone_pair (g u : ℝ) (h : |g-u| ≤ 9/128)
    (hu : 3/4 ≤ u) (hv : u ≤ 5/4) :
    2/3 ≤ g ∧ g ≤ 4/3 := by
  have a := abs_le.mp h
  constructor <;> linarith [a.1, a.2]

theorem tail_margin (k g : ℝ)
    (hg : 2/3 ≤ g) (hu : g ≤ 4/3)
    (e : |k-g| ≤ (4/3)*((32/31:ℝ)^2-1)) :
    1/2 ≤ k ∧ k ≤ 2 := by
  have a := abs_le.mp e
  constructor <;> linarith [a.1, a.2]

theorem signed_readout (a b d : ℝ) (m : 0 < d)
    (sig : 4*d ≤ a-b) (x y : ℝ)
    (ex : |x-a| ≤ d) (ey : |y-b| ≤ d) :
    0 < x-y := by
  linarith [(abs_le.mp ex).1, (abs_le.mp ey).2]

theorem fixed_noise (x y e : ℝ) (a : |x| ≤ e) (b : |y| ≤ e) :
    ∃ z : ℝ, |z-x| ≤ e ∧ |z-y| ≤ e := by
  exact ⟨0, by simpa using a, by simpa using b⟩

end RoomRead
