import Capacity
noncomputable section
open Matrix InsideKernel.Reconstruction ObserverClosure InternalReader ThermalPath

namespace CentralTest

def contrast (a b c : ℂ) : ℝ :=
  pairReading id a (c^2) - pairReading id (a^2) (b^2)

theorem form (x y : ℂ) : pairReading id x y = (x * star y).re := by
  simp [pairReading,Complex.mul_re]

theorem upper (z : ℂ) (h : z * star z = 1) :
    0 ≤ 1 - z.re ∧ (1 - z.re = 0 ↔ z = 1) := by
  have p := congrArg Complex.re h
  simp [Complex.mul_re] at p
  constructor
  · nlinarith [sq_nonneg (z.re-1),sq_nonneg z.im]
  · constructor
    · intro hz
      apply Complex.ext
      · simp
        linarith
      · simp
        have a : z.re = 1 := by linarith
        rw [a] at p
        nlinarith
    · intro hz
      rw [hz]
      simp

theorem ordinary (z : ℂ) (h : z * star z = 1) :
    contrast (z^2) (star z ^ 3) z = 1 - (z^10).re := by
  have a : z^2 * star z ^ 2 = 1 := by rw [← mul_pow,h,one_pow]
  rw [contrast,form,form,star_pow,a,star_pow,star_pow,star_star]
  rw [show (z^2)^2 * (z^3)^2 = z^10 by ring,Complex.one_re]

theorem rival (w s : ℂ) (h : w * star w = 1) (t : s^2 = 1) :
    contrast w (s*w) (s*star w^2) = (w^5).re - 1 := by
  have a : w^2 * star w ^ 2 = 1 := by rw [← mul_pow,h,one_pow]
  rw [contrast,form,form,mul_pow,t,one_mul,mul_pow,t,one_mul,
    star_pow,star_pow,star_star,star_pow,a,Complex.one_re]
  rw [show w * (w^2)^2 = w^5 by ring]

theorem sign_test (z w s : ℂ) (hz : z * star z = 1) (hw : w * star w = 1)
    (t : s^2 = 1) :
    0 ≤ contrast (z^2) (star z ^ 3) z ∧
    contrast w (s*w) (s*star w^2) ≤ 0 ∧
    (contrast (z^2) (star z ^ 3) z = 0 ↔ z^10 = 1) ∧
    (contrast w (s*w) (s*star w^2) = 0 ↔ w^5 = 1) := by
  have u := upper (z^10) (by rw [star_pow,← mul_pow,hz,one_pow])
  have v := upper (w^5) (by rw [star_pow,← mul_pow,hw,one_pow])
  rw [ordinary z hz,rival w s hw t]
  exact ⟨u.1,by linarith [v.1],u.2,(show (w^5).re - 1 = 0 ↔ 1 - (w^5).re = 0 by
    constructor <;> intro e <;> linarith).trans v.2⟩

def row3 (z : ℂ) := (z^2,star z ^ 3,z,z^6)
def row2 (w s : ℂ) := (w,s*w,s*star w^2,star w^2)

/-- At a zero of the test the entire central table coincides. -/
theorem shared (z : ℂ) (hz : z * star z = 1) (k : z^10 = 1) :
    row3 z = row2 (z^2) (z^5) := by
  have h (n : ℕ) : z^n * star z ^ n = 1 := by rw [← mul_pow,hz,one_pow]
  have a : star z ^ 3 = z^5 * z^2 := by
    calc
      _ = z^10 * star z ^ 3 := by rw [k,one_mul]
      _ = z^5 * z^2 * (z^3 * star z ^ 3) := by ring
      _ = _ := by rw [h,mul_one]
  have b : z = z^5 * (star z ^ 2)^2 := by
    calc
      _ = z * (z^4 * star z ^ 4) := by rw [h,mul_one]
      _ = _ := by ring
  have c : z^6 = (star z ^ 2)^2 := by
    calc
      _ = z^6 * (z^4 * star z ^ 4) := by rw [h,mul_one]
      _ = z^10 * (star z ^ 2)^2 := by ring
      _ = _ := by rw [k,one_mul]
  unfold row3 row2
  rw [star_pow,a,c,← b]

theorem shared_reverse (w s : ℂ) (hw : w * star w = 1) (t : s^2 = 1)
    (k : w^5 = 1) : ∃ z : ℂ, z * star z = 1 ∧ z^10 = 1 ∧ row3 z = row2 w s := by
  have ss : s * star s = 1 := by
    rcases sq_eq_one_iff.mp t with p | p <;> simp [p]
  let z := s * w^3
  have h : z * star z = 1 := by
    unfold z
    rw [star_mul,star_pow]
    calc
      _ = s * star s * (w * star w)^3 := by ring
      _ = _ := by rw [ss,hw,one_pow,mul_one]
  have a : z^2 = w := by
    calc
      _ = s^2 * w^5 * w := by unfold z; ring
      _ = _ := by rw [t,k,one_mul,one_mul]
  have b : z^5 = s := by
    calc
      _ = (s^2)^2 * s * (w^5)^3 := by unfold z; ring
      _ = _ := by rw [t,k,one_pow,one_pow,one_mul,mul_one]
  have p : z^10 = 1 := by rw [show z^10 = (z^2)^5 by ring,a,k]
  exact ⟨z,h,p,by rw [shared z h p,a,b]⟩

variable {X Z : Type*} [Fintype X] [DecidableEq X] [Fintype Z] [DecidableEq Z]
    {M : Type*} [Monoid M] [StarMul M] {n : ℕ} {W : M → ℂ}

/-- Two matched two-step programs. An idle run is unnecessary for
determining the sign, since the common response is strictly positive. -/
theorem two_programs {Q : QuantumWeb M n} (hQ : ∀ g, (Q.act g).trace = W g)
    (D : Reader X) {a b c : M} (p : Ports Q Z a (c^2)) (q : Ports Q Z (a^2) (b^2))
    (aa : unitReturn W (a^2) = (unitReturn W a)^2)
    (bb : unitReturn W (b^2) = (unitReturn W b)^2)
    (cc : unitReturn W (c^2) = (unitReturn W c)^2) :
    0 < gain D ∧
    2 * (trace (raw D p)).re - 2 * (trace (raw D q)).re =
      gain D * contrast (unitReturn W a) (unitReturn W b) (unitReturn W c) := by
  refine ⟨gain_positive D,?_⟩
  rw [live_block,live_block]
  change signal Q (gain D) a (c^2) - signal Q (gain D) (a^2) (b^2) = _
  rw [signal_value Q hQ,signal_value Q hQ,← mul_sub]
  simp only [pairReading,aa,bb,cc,contrast,id_eq]

end CentralTest

#print axioms CentralTest.form
#print axioms CentralTest.upper
#print axioms CentralTest.ordinary
#print axioms CentralTest.rival
#print axioms CentralTest.sign_test
#print axioms CentralTest.shared
#print axioms CentralTest.shared_reverse
#print axioms CentralTest.two_programs
