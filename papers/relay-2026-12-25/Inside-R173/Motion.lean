import Shell
import Mathlib.Tactic.LinearCombination
open Routes Phase Shell
noncomputable section
namespace Motion
set_option maxHeartbeats 1400000

-- d = 1-G(w,w), a = G(w,z), b = G(z,z), n = shell constant/frequency².
-- r = moving clock rate, y = lab energy/frequency, s = reciprocal flight time.
structure Shot (d a b r n : ℝ) where
  y : ℝ
  s : ℝ
  energy : 0 < y
  forward : 0 < s
  doppler : y * (d-s*a) = r
  shell : y^2 * (d-2*s*a-s^2*b) = n

variable {d a b r n : ℝ}

def phase (p : Shot d a b r n) := p.y*(a+p.s*b)

theorem center (p : Shot d a b r n) :
    d*phase p-r*a = (p.y*p.s)*(a^2+d*b) := by
  unfold phase
  linear_combination a * p.doppler

theorem square (p : Shot d a b r n) :
    (d*phase p-r*a)^2 = (r^2-d*n)*(a^2+d*b) := by
  have e : r^2-d*n = (p.y*p.s)^2*(a^2+d*b) := by
    calc
      _ = (p.y*(d-p.s*a))^2-d*(p.y^2*(d-2*p.s*a-p.s^2*b)) :=
        by rw [p.doppler,p.shell]
      _ = _ := by ring
  rw [center, e]
  ring

theorem positive (p : Shot d a b r n) (hd : 0 < d) (hb : 0 < b) :
    0 < d*phase p-r*a := by
  rw [center]
  exact mul_pos (mul_pos p.energy p.forward)
    (add_pos_of_nonneg_of_pos (sq_nonneg _) (mul_pos hd hb))

def same (d a b r n g : ℝ) : Prop :=
  ∃ p : Shot d a b r n, ∃ q : Shot d (-a) b r n, ((phase p+phase q)/2)^2 = (1-n)*g

theorem reading {g : ℝ} (hd : 0 < d) (hb : 0 < b) (h : same d a b r n g) :
    (r^2-d*n)*(a^2+d*b) = d^2*(1-n)*g := by
  obtain ⟨p,q,m⟩ := h
  have e : d*phase p-r*a = d*phase q-r*(-a) := by
    have z := square q
    rw [neg_sq] at z
    have t := (square p).trans z.symm
    nlinarith [positive p hd hb, positive q hd hb]
  have k : d*phase p-r*a = d*((phase p+phase q)/2) := by linarith
  rw [← square p,k,mul_pow,m]
  ring

theorem pair {g n' : ℝ} (hd : 0 < d) (hb : 0 < b) (ne : n ≠ n')
    (h : same d a b r n g) (h' : same d a b r n' g) :
    r^2 = d ∧ a^2 + d*b = d*g := by
  have i := reading hd hb h
  have j := reading hd hb h'
  have z : (d*(n'-n)) * ((a^2+d*b)-d*g) = 0 := by
    linarith
  have scale := sub_eq_zero.mp ((mul_eq_zero.mp z).resolve_left
    (mul_ne_zero hd.ne' (sub_ne_zero.mpr ne.symm)))
  have y : (r^2-d)*(a^2+d*b) = 0 := by
    linear_combination i - d*(1-n)*scale
  have p : 0 < a^2+d*b := by positivity
  exact ⟨sub_eq_zero.mp ((mul_eq_zero.mp y).resolve_right p.ne'),scale⟩

theorem interval {g n' : ℝ} (hd : 0 < d) (hb : 0 < b) (ne : n ≠ n')
    (h : same d a b r n g) (h' : same d a b r n' g) (t : ℝ) :
    d*t^2 - 2*t*a - b = (r*t-a/r)^2 - g := by
  obtain ⟨rate, length⟩ := pair hd hb ne h h'
  have nz : r ≠ 0 := by intro hz; rw [hz,zero_pow (by decide : 2 ≠ 0)] at rate; linarith
  apply mul_left_cancel₀ hd.ne'
  rw [← rate] at length ⊢
  field_simp
  nlinarith

theorem other {g : ℝ} (hd : 0 < d) (hb : 0 < b) (rate : r^2 = d) (ne : n ≠ 1)
    (h : same d a b r n g) : a^2+d*b = d*g := by
  have e := reading hd hb h
  rw [rate] at e
  apply mul_left_cancel₀ (mul_ne_zero hd.ne' (sub_ne_zero.mpr ne.symm))
  linarith

end Motion
#print axioms Motion.center
#print axioms Motion.square
#print axioms Motion.positive
#print axioms Motion.reading
#print axioms Motion.pair
#print axioms Motion.interval
#print axioms Motion.other
