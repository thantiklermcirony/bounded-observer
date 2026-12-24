import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Algebra.Field.GeomSum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/- R125. Count meter in a calibrated Fourier frame.
   The pre-averaging phase residual is a hypothesis. -/
namespace Echo
open Finset Real
noncomputable section
variable {ι : Type*}

def cis (t : ℝ) : ℂ := Complex.exp (↑t * Complex.I)
def amp (s : Finset ι) (δ : ι → ℝ) : ℂ :=
  (∑ j ∈ s, cis (δ j)) / (↑(↑s.card : ℝ) : ℂ)

theorem cosine (t e : ℝ) (ht : |t| ≤ e) : 1-e^2/2 ≤ cos t := by
  have p := abs_le.mp ht
  linarith only [sq_le_sq' p.1 p.2, one_sub_sq_div_two_le_cos (x:=t)]

theorem real_amp (s : Finset ι) (δ : ι → ℝ) :
    (amp s δ).re = (∑ j ∈ s, cos (δ j)) / (s.card : ℝ) := by
  simp only [amp,cis,Complex.div_ofReal_re,Complex.re_sum,Complex.exp_ofReal_mul_I_re]

theorem mean_cos (s : Finset ι) (δ : ι → ℝ) (e : ℝ)
    (hs : s.Nonempty) (h : ∀ j ∈ s, |δ j| ≤ e) :
    1-e^2/2 ≤ (amp s δ).re := by
  have p : 0 < (s.card : ℝ) := by exact_mod_cast Finset.card_pos.mpr hs
  rw [real_amp,le_div_iff₀ p,mul_comm]
  simpa only [Finset.sum_const,nsmul_eq_mul] using
    (Finset.sum_le_sum (s:=s) (fun j hj => cosine (δ j) e (h j hj)))

theorem scalar (z : ℂ) (e : ℝ) (he : 0 ≤ e) (hu : e ≤ 1) (h : 1-e^2/2 ≤ z.re) :
    1-e^2 ≤ ‖z‖^2 := by
  have p : 0 ≤ 1-e^2/2 := by nlinarith
  have a := pow_le_pow_left₀ p (h.trans (Complex.re_le_norm z)) 2
  linarith only [a, sq_nonneg (e^2)]

theorem correct (s : Finset ι) (δ : ι → ℝ) (e : ℝ) (hu : e ≤ 1)
    (hs : s.Nonempty) (h : ∀ j ∈ s, |δ j| ≤ e) :
    1-e^2 ≤ ‖amp s δ‖^2 := by
  obtain ⟨k,hk⟩ := hs
  exact scalar _ e ((abs_nonneg _).trans (h k hk)) hu
    (mean_cos s δ e ⟨k,hk⟩ h)

theorem cancel (t u : ℝ) : cis (t+u) * cis (-t) = cis u := by
  unfold cis
  rw [← Complex.exp_add]
  push_cast
  congr 1
  ring

theorem matched (s : Finset ι) (φ δ : ι → ℝ) (e : ℝ) (hu : e ≤ 1)
    (hs : s.Nonempty) (h : ∀ j ∈ s, |δ j| ≤ e) :
    1 - ‖(∑ j ∈ s, cis (φ j + δ j) * cis (-φ j)) / (↑(↑s.card : ℝ) : ℂ)‖^2 ≤ e^2 := by
  simp only [cancel]
  have p := correct s δ e hu hs h
  unfold amp at p
  linarith only [p]

def step (k : ℤ) : ℂ := ((k:ℂ) / 17) * (2*(π:ℂ)*Complex.I)

theorem nontrivial (k : ℤ) (lo : -17 < k) (hi : k < 17) (nz : k ≠ 0) :
    Complex.exp (step k) ≠ 1 := by
  intro h
  obtain ⟨m,hm⟩ := Complex.exp_eq_one_iff.mp h
  have z : 2*(π:ℂ)*Complex.I ≠ 0 :=
    mul_ne_zero (mul_ne_zero (by norm_num) (Complex.ofReal_ne_zero.mpr pi_pos.ne')) Complex.I_ne_zero
  have a := mul_right_cancel₀ z hm
  have b : (k:ℂ) = (m:ℂ)*17 := (div_eq_iff (by norm_num : (17:ℂ) ≠ 0)).mp a
  have : k = m*17 := by exact_mod_cast b
  omega

theorem periodic (k : ℤ) : Complex.exp (step k) ^ 17 = 1 := by
  rw [← Complex.exp_natCast_mul]
  convert Complex.exp_int_mul_two_pi_mul_I k using 2
  unfold step
  push_cast
  ring

theorem shifted (j : ℕ) (k : ℤ) :
    cis (2*π*k*((j:ℝ)-8)/17) =
    Complex.exp (-8 * step k) * Complex.exp (step k)^j := by
  unfold cis step
  rw [← Complex.exp_natCast_mul, ← Complex.exp_add]
  congr 1
  push_cast
  ring

theorem off_diagonal (k : ℤ) (lo : -17 < k) (hi : k < 17) (nz : k ≠ 0) :
    (∑ j ∈ range 17, cis (2*π*k*((j:ℝ)-8)/17)) = 0 := by
  simp only [shifted,← Finset.mul_sum,geom_sum_eq (nontrivial k lo hi nz),
    periodic,sub_self,zero_div,mul_zero]

def ideal (h : ℤ) (j : ℕ) : ℝ := 2*π*h*((j:ℝ)-8)/17

theorem difference (h l : ℤ) (j : ℕ) :
    cis (ideal h j) * cis (-ideal l j) = cis (ideal (h-l) j) := by
  unfold cis ideal
  rw [← Complex.exp_add]
  congr 1
  push_cast
  ring

theorem orthogonal (h l : ℤ) (hh : -8 ≤ h ∧ h ≤ 8) (hl : -8 ≤ l ∧ l ≤ 8) :
    (∑ j ∈ range 17, cis (ideal h j) * cis (-ideal l j)) / 17 =
      if h=l then 1 else 0 := by
  simp only [difference]
  by_cases z : h=l
  · subst l
    norm_num [ideal,cis]
  rw [ite_eq_right z,show (∑ j ∈ range 17, cis (ideal (h-l) j)) = 0 from
    off_diagonal (h-l) (by omega) (by omega) (by omega),zero_div]

def plaquette (F : ℝ → ℝ → ℝ) (x y : ℝ) := F x y - F x 0 - F 0 y + F 0 0

theorem local_phases (F : ℝ → ℝ → ℝ) (A B : ℝ → ℝ) (x y : ℝ) :
    plaquette (fun t u => F t u+A t+B u) x y = plaquette F x y := by
  unfold plaquette
  ring

theorem scalar_pulse (F : ℝ → ℝ) (x y : ℝ) :
    plaquette (fun t u => F (t+u)) x y = F (x+y)-F x-F y+F 0 := by
  simp only [plaquette,zero_add,add_zero]

theorem quadratic (P J x y : ℝ) :
    plaquette (fun t u => -2*P*√2*J*(t+u)^2/8) x y = -P*J/√2*x*y := by
  unfold plaquette
  have p : 0 < √2 := by positivity
  field_simp
  nlinarith only [show P*J*x*y*(√2)^2=2*P*J*x*y by rw [Real.sq_sqrt (by norm_num)]; ring]

def strength (P ε J : ℝ) : ℝ := 16*π*√2/(17*P*ε*J)

theorem calibrate (P ε J : ℝ) (hp : 0 < P) (he : 0 < ε) (hj : 0 < J) :
    P*ε*strength P ε J*J/√2 = 16*π/17 := by
  unfold strength
  have p : 0 < √2 := by positivity
  field_simp

theorem sample (P ε L J h j : ℝ) (cal : P*ε*L*J/√2 = 16*π/17) :
    P*J/√2*(h*ε/8)*(j*L) = 2*π*h*j/17 := by
  calc
    _ = P*ε*L*J/√2*(h*j/8) := by ring
    _ = _ := by rw [cal]; ring

theorem quadratic_phase (P ε J h j : ℝ) (hp : 0 < P) (he : 0 < ε) (hj : 0 < J) :
    -plaquette (fun t u => -2*P*√2*J*(t+u)^2/8) (h*ε/8) (j*strength P ε J) =
      2*π*h*j/17 := by
  rw [quadratic, ← sample P ε (strength P ε J) J h j (calibrate P ε J hp he hj)]
  ring

theorem phase_error (P ε L J h j r m : ℝ) (cal : P*ε*L*J/√2 = 16*π/17)
    (hh : |h| ≤ 8) (hj : |j| ≤ 8) (hr : 0 ≤ r)
    (rem : |m + P*J/√2*(h*ε/8)*(j*L)| ≤ |P*J/√2*(h*ε/8)*(j*L)| * r) :
    |-m - 2*π*h*j/17| ≤ 2*π*64/17*r := by
  rw [sample _ _ _ _ _ _ cal] at rem
  rw [show -m-2*π*h*j/17 = -(m+2*π*h*j/17) by ring,abs_neg]
  apply rem.trans
  apply mul_le_mul_of_nonneg_right _ hr
  rw [abs_div, abs_mul, abs_mul,abs_of_pos (show 0 < 2*π by positivity),
    abs_of_pos (show (0:ℝ) < 17 by norm_num)]
  have h' := mul_le_mul hh hj (abs_nonneg _) (by norm_num)
  linarith only [mul_le_mul_of_nonneg_left h' pi_pos.le]

def residual (d : ℝ) : ℝ := 15/8*d^2/(1-d)^4

theorem small (d : ℝ) (lo : 0 ≤ d) (hi : d ≤ 3/10^6) :
    2*π*64/17*residual d < 1/10^9 := by
  have b : 0 < 1-d := by linarith
  have c : (99/100:ℝ)^4 ≤ (1-d)^4 :=
    pow_le_pow_left₀ (by norm_num) (by linarith) _
  have q : residual d < 2/10^11 := by
    unfold residual
    rw [div_lt_iff₀ (by positivity : 0 < (1-d)^4)]
    linarith only [c,pow_le_pow_left₀ lo hi 2]
  have p : 0 ≤ residual d := by unfold residual; positivity
  linarith only [mul_le_mul pi_lt_four.le q.le p (by norm_num)]

theorem center (j : ℕ) (hj : j ∈ range 17) : |(j:ℝ)-8| ≤ 8 := by
  have p : (j:ℝ) ≤ 16 := by exact_mod_cast (show j ≤ 16 from by
    have := Finset.mem_range.mp hj
    omega)
  rw [abs_le]
  constructor <;> linarith [Nat.cast_nonneg (α:=ℝ) j]

def readout (m : ℕ → ℝ) (h : ℤ) : ℂ :=
  (∑ j ∈ range 17, cis (-m j) * cis (-ideal h j)) / 17

theorem meter (m : ℕ → ℝ) (h : ℤ) (P ε L J r : ℝ)
    (cal : P*ε*L*J/√2 = 16*π/17) (hh : |(h:ℝ)| ≤ 8)
    (hr : 0 ≤ r) (hu : 2*π*64/17*r ≤ 1)
    (rem : ∀ j ∈ range 17,
      |m j + P*J/√2*(h*ε/8)*(((j:ℝ)-8)*L)| ≤ |P*J/√2*(h*ε/8)*(((j:ℝ)-8)*L)| * r) :
    1 - ‖readout m h‖^2 ≤ (2*π*64/17*r)^2 := by
  have err (j : ℕ) (hj : j ∈ range 17) : |-m j-ideal h j| ≤ 2*π*64/17*r := by
    unfold ideal
    exact phase_error P ε L J (h:ℝ) ((j:ℝ)-8) r (m j) cal hh (center j hj) hr (rem j hj)
  have z := matched (range 17) (ideal h) (fun j => -m j - ideal h j)
    _ hu (by exact ⟨0, by simp⟩)
    err
  have eq (j : ℕ) : ideal h j + (-m j-ideal h j) = -m j := by ring
  simpa only [eq,Finset.card_range,Nat.cast_ofNat,Complex.ofReal_ofNat,readout] using z

theorem certificate (m : ℕ → ℝ) (h : ℤ) (P ε L J d : ℝ)
    (cal : P*ε*L*J/√2 = 16*π/17) (hh : |(h:ℝ)| ≤ 8) (lo : 0 ≤ d) (hi : d ≤ 3/10^6)
    (rem : ∀ j ∈ range 17,
      |m j + P*J/√2*(h*ε/8)*(((j:ℝ)-8)*L)| ≤
      |P*J/√2*(h*ε/8)*(((j:ℝ)-8)*L)| * residual d) :
    1 - ‖readout m h‖^2 < 1/10^18 := by
  have p : 0 ≤ residual d := by unfold residual; positivity
  have q := small d lo hi
  apply lt_of_le_of_lt (meter m h P ε L J (residual d) cal hh p (by linarith) rem)
  have z : 0 ≤ 2*π*64/17*residual d := by positivity
  nlinarith only [q,z]

theorem product_bound (x z u v : ℝ) (ha : x^2+z^2 ≤ 1) (hb : u^2+v^2 ≤ 1) :
    z*v + x*u ≤ 1 := by
  linarith only [ha,hb,sq_nonneg (z-v),sq_nonneg (x-u)]

theorem separable (s : Finset ι) (w x z u v : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (mass : ∑ i ∈ s, w i = 1)
    (ha : ∀ i ∈ s, x i^2+z i^2 ≤ 1) (hb : ∀ i ∈ s, u i^2+v i^2 ≤ 1) :
    (∑ i ∈ s, w i * (z i*v i + x i*u i)) ≤ 1 := by
  calc
    _ ≤ ∑ i ∈ s, w i * 1 := Finset.sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_left (product_bound _ _ _ _ (ha i hi) (hb i hi)) (hw i hi)
    _ = 1 := by simpa only [mul_one] using mass

theorem witness (W e : ℝ) (err : |W-2| ≤ 4*e) (he : e < 1/4) : 1 < W := by
  linarith only [he,(abs_le.mp err).1]

theorem distinguish (a b t e : ℝ) (triangle : 37/160 ≤ a+t+b)
    (ha : a ≤ e^2) (hb : b ≤ e^2) : 197/320-e^2 ≤ (1+t)/2 := by
  linarith only [triangle,ha,hb]

#print axioms cosine
#print axioms real_amp
#print axioms mean_cos
#print axioms scalar
#print axioms correct
#print axioms cancel
#print axioms matched
#print axioms nontrivial
#print axioms periodic
#print axioms shifted
#print axioms off_diagonal
#print axioms difference
#print axioms orthogonal
#print axioms local_phases
#print axioms scalar_pulse
#print axioms quadratic
#print axioms calibrate
#print axioms sample
#print axioms quadratic_phase
#print axioms phase_error
#print axioms small
#print axioms center
#print axioms meter
#print axioms certificate
#print axioms product_bound
#print axioms separable
#print axioms witness
#print axioms distinguish
end
end Echo
