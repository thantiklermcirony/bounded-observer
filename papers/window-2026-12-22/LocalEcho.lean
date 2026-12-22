import VisibleGap
noncomputable section
open Real Matrix TwoSlopes VisibleGap WordClock ClockFrame LoopMap
open InsideKernel.Reconstruction (QuantumWeb)
namespace LocalEcho

variable {n : ℕ} {p H : Fin n → ℝ} {c d : ℝ} {Y : Mat n}

def evolve (H : Fin n → ℝ) (t : ℝ) (Y : Mat n) :=
  step H (-t) * Y * step H t

def mean (p : Fin n → ℝ) (D : Mat n) := ∑ i, (p i : ℂ) * D i i

def start (p H : Fin n → ℝ) (Y : Mat n) (t : ℝ) :=
  mean p (Yᴴ * evolve H t Y)

def back (p H : Fin n → ℝ) (Y : Mat n) (t : ℝ) :=
  mean p (Y * evolve H t Yᴴ)

theorem spectral (law : ∀ i, H i = d - c * log (p i)) (Y : Mat n) (t : ℝ) (i j : Fin n) :
    evolve H t Y i j = Y i j * Complex.exp (↑(c*Z p (i,j)*t) * Complex.I) := by
  rw [evolve,step,step,Matrix.mul_diagonal,Matrix.diagonal_mul,law,law,
    phase,phase,mul_comm _ (Y i j),mul_assoc,← Complex.exp_add]
  congr 2
  simp only [Z]
  push_cast
  ring

theorem asWord {M : Type*} [Monoid M] [StarMul M] {f : M → ℂ}
    {Q : QuantumWeb M n} {z : M} (s : Shows f Q) (a : marked f Q z p) (x : M) :
    f (z * star z * x) / f (z * star z) = mean p (Q.act x) := by
  apply (div_eq_iff a.1).mpr
  rw [← s (z * star z * x),map_mul,a.2.2,mean,Finset.sum_mul]
  simp only [Matrix.trace,diag_apply,diagonal_mul]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem first (law : ∀ i, H i = d - c * log (p i)) (Y : Mat n) (t : ℝ) :
    start p H Y t = ∑ k : Idx n, ((p k.2 * amp Y k : ℝ) : ℂ) *
      Complex.exp (↑(c * Z p k * t) * Complex.I) := by
  rw [start,mean,Fintype.sum_prod_type,Finset.sum_comm (s:=Finset.univ (α:=Fin n))]
  simp only [Matrix.mul_apply,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  simp only [conjTranspose_apply,spectral law,amp,Complex.star_def,Complex.ofReal_mul,
    ← Complex.normSq_eq_norm_sq,Complex.normSq_eq_conj_mul_self]
  ring

theorem second (law : ∀ i, H i = d - c * log (p i)) (Y : Mat n) (t : ℝ) :
    back p H Y t = ∑ k : Idx n, ((p k.1 * amp Y k : ℝ) : ℂ) *
      Complex.exp (↑(c * (-Z p) k * t) * Complex.I) := by
  rw [back,mean,Fintype.sum_prod_type]
  simp only [Matrix.mul_apply,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  have g : (-Z p) (i,j) = Z p (j,i) := by simp [Z]
  simp only [g,conjTranspose_apply,spectral law,amp,Complex.star_def,Complex.ofReal_mul,
    ← Complex.normSq_eq_norm_sq,Complex.normSq_eq_conj_mul_self]
  ring

theorem static (law : ∀ i, H i = d - c * log (p i)) (Y : Mat n) :
    (start p H Y 0).re = A p Y ∧ (back p H Y 0).re = B p Y := by
  simp [first law,second law,A,B,Complex.re_sum]

def pairedEcho (p H : Fin n → ℝ) (Y : Mat n) (t : ℝ) :=
  (start p H Y t).im / (start p H Y 0).re +
  (back p H Y t).im / (back p H Y 0).re

theorem derivative (law : ∀ i, H i = d - c * log (p i)) (Y : Mat n) :
    HasDerivAt (pairedEcho p H Y) (sumRate p Y c) 0 := by
  have e : pairedEcho p H Y = fun t =>
      echo (F p Y) (Z p) c t + echo (R p Y) (-Z p) c t := by
    funext t
    rw [pairedEcho,(static law Y).1,(static law Y).2,first law,second law]
    simp only [Complex.im_sum,Complex.mul_im,Complex.ofReal_re,Complex.ofReal_im,
      Complex.exp_ofReal_mul_I_im,zero_mul,add_zero,Finset.sum_div,echo,F,R,div_mul_eq_mul_div]
  rw [e]
  exact (TwoSlopes.slope _ _ _).add (TwoSlopes.slope _ _ _)

theorem predicts (law : ∀ i, H i = d - c * log (p i)) (pure : pureGap p Y) (t : ℝ) :
    evolve H t Y = Complex.exp (↑(c*ratio p Y*t) * Complex.I) • Y := by
  ext i j
  rw [spectral law,Matrix.smul_apply,smul_eq_mul]
  by_cases h : Y i j = 0
  · simp [h]
  · simp only [Z,pure i j h,mul_comm]

end LocalEcho

#print axioms LocalEcho.spectral
#print axioms LocalEcho.asWord
#print axioms LocalEcho.first
#print axioms LocalEcho.second
#print axioms LocalEcho.static
#print axioms LocalEcho.derivative
#print axioms LocalEcho.predicts
