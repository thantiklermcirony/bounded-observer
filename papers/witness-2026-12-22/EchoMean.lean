import WeightTest
noncomputable section
open Matrix LoopMap WordClock ClockFrame WeightTest
open InsideKernel.Reconstruction (QuantumWeb)
namespace EchoMean

variable {M : Type*} [Monoid M] [StarMul M] {n : ℕ} {f : M → ℂ} {Q : QuantumWeb M n}
  {z : M} {p : Fin n → ℝ} {ι : Type*} [Fintype ι]

def read (f : M → ℂ) (z x : M) := (f (z * star z * x) / f (z * star z)).re

theorem markedRead (s : Shows f Q) (a : marked f Q z p) (x : M) :
    read f z x = ∑ i, p i * (Q.act x i i).re := by
  have h : f (z * star z * x) / f (z * star z) =
      ∑ i, (p i : ℂ) * Q.act x i i := by
    apply (div_eq_iff a.1).mpr
    rw [← s (z * star z * x), map_mul, a.2.2,Finset.sum_mul]
    simp only [Matrix.trace,diag_apply,diagonal_mul]
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [read,h,Complex.re_sum]
  simp only [Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,zero_mul,sub_zero]

def proposal (q : Fin n → ℝ) (U : Mat n) :=
  star U * diagonal (fun j => (q j : ℂ)) * U

theorem panel (q : Fin n → ℝ) (U : Mat n) (i : Fin n) :
    (proposal q U i i).re = ∑ j, w U i j * q j := by
  rw [proposal,Matrix.mul_apply,Complex.re_sum]
  apply Finset.sum_congr rfl
  intro j _
  rw [Matrix.mul_diagonal,star_eq_conjTranspose,conjTranspose_apply]
  have e : star (U j i) * (q j : ℂ) * U j i =
      (w U i j : ℂ) * (q j : ℂ) := by
    rw [w,← Complex.normSq_eq_norm_sq,Complex.star_def,← Complex.mul_conj]
    ring
  rw [e,← Complex.ofReal_mul,Complex.ofReal_re]

/-- Only the real diagonal is needed for a particular preparation.
    Full operator accessibility can be certified by the stronger equality below. -/
def available (Q : QuantumWeb M n) (q : Fin n → ℝ) (U : Mat n)
    (x : ι → M) (b : ℝ) (a : ι → ℝ) :=
  proposal q U = (b : ℂ) • (1 : Mat n) + ∑ l, (a l : ℂ) • Q.act (x l)

def meter (f : M → ℂ) (z : M) (x : ι → M) (b : ℝ) (a : ι → ℝ) :=
  b + ∑ l, a l * read f z (x l)

theorem expected (s : Shows f Q) (m : marked f Q z p)
    {q : Fin n → ℝ} {U : Mat n} {x : ι → M} {b : ℝ} {a : ι → ℝ}
    (h : available Q q U x b a) : meter f z x b a = ∑ i, p i * ∑ j, w U i j * q j := by
  have ht (i : Fin n) : ∑ j, w U i j * q j =
      b + ∑ l, a l * (Q.act (x l) i i).re := by
    rw [← panel,h]
    simp only [Matrix.add_apply,Matrix.smul_apply,smul_eq_mul, Matrix.one_apply_eq,
      Matrix.sum_apply, mul_one,Complex.add_re,Complex.ofReal_re,Complex.re_sum,
      Complex.mul_re,Complex.ofReal_im,zero_mul,sub_zero]
  have ht' : ∑ i, p i * b = b := by rw [← Finset.sum_mul,WordClock.normal s m,one_mul]
  simp only [ht,meter,markedRead s m,mul_add,Finset.sum_add_distrib,ht',Finset.mul_sum]
  rw [Finset.sum_comm]
  simp only [mul_left_comm (a _) (p _)]

/-- A power sum of the hidden probabilities is itself a return ratio. -/
theorem moment (s : Shows f Q) (m : marked f Q z p) (k : ℕ) :
    f ((z * star z)^k) / f (z * star z)^k = ((∑ i, p i ^ k : ℝ) : ℂ) := by
  apply (div_eq_iff (pow_ne_zero k m.1)).mpr
  rw [← s ((z * star z)^k),map_pow,m.2.2,diagonal_pow,trace_diagonal,
    Complex.ofReal_sum,Finset.sum_mul]
  simp only [Pi.pow_apply,mul_pow,Complex.ofReal_pow]

end EchoMean

#print axioms EchoMean.markedRead
#print axioms EchoMean.panel
#print axioms EchoMean.expected
#print axioms EchoMean.moment
