import ClockRisk
noncomputable section
open Matrix Real LoopMap WordClock ClockFrame WeightTest ClockRisk EchoMean
open InsideKernel.Reconstruction (QuantumWeb)
namespace SquareRead

variable {M : Type*} [Monoid M] [StarMul M] {n : ℕ} {f : M → ℂ} {Q : QuantumWeb M n}
  {z : M} {p q : Fin n → ℝ} {ι : Type*} [Fintype ι] {U : Mat n}
  {x : ι → M} {b : ℝ} {a : ι → ℝ}

def score (f : M → ℂ) (z : M) (q : Fin n → ℝ) (x : ι → M) (b : ℝ) (a : ι → ℝ) :=
  (f ((z * star z)^2) / f (z * star z)^2).re + (∑ j, q j^2) - 2*meter f z x b a

def residual (p q : Fin n → ℝ) (U : Mat n) :=
  ∑ i, ∑ j, w U i j * (p i - q j)^2

theorem identity (s : Shows f Q) (m : marked f Q z p)
    (u : U ∈ unitaryGroup (Fin n) ℂ) (h : available Q q U x b a) :
    score f z q x b a = residual p q U := by
  have pt (i j : Fin n) : w U i j * (p i - q j)^2 =
      w U i j * p i^2 + w U i j * q j^2 - 2*(p i * (w U i j * q j)) := by ring
  have rq : ∑ i, ∑ j, w U i j * q j^2 = ∑ j, q j^2 := by
    rw [Finset.sum_comm]
    simp only [← Finset.sum_mul,right u,one_mul]
  rw [score,moment s m,Complex.ofReal_re,expected s m h]
  simp only [residual,pt,Finset.sum_sub_distrib,Finset.sum_add_distrib,
    ← Finset.sum_mul,← Finset.mul_sum,left u,one_mul,rq]

theorem nonneg (p q : Fin n → ℝ) (U : Mat n) : 0 ≤ residual p q U := by
  exact Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ =>
    mul_nonneg (sq_nonneg _) (sq_nonneg _)

theorem equivalent (hp : ∀ i, 0 < p i) (hq : ∀ j, 0 < q j) :
    residual p q U = 0 ↔ mismatch p q U = 0 := by
  have a (i j : Fin n) : 0 ≤ w U i j * (p i - q j)^2 :=
    mul_nonneg (sq_nonneg _) (sq_nonneg _)
  rw [detect hp]
  constructor
  · intro h i j nz
    have y := (Finset.sum_eq_zero_iff_of_nonneg
      (fun i _ => Finset.sum_nonneg (fun j _ => a i j))).mp h i (Finset.mem_univ _)
    have z := (Finset.sum_eq_zero_iff_of_nonneg
      (fun j _ => a i j)).mp y j (Finset.mem_univ _)
    have k : 0 < w U i j := pow_pos (norm_pos_iff.mpr nz) 2
    have r := sub_eq_zero.mp (sq_eq_zero_iff.mp ((mul_eq_zero.mp z).resolve_left k.ne'))
    rw [cost,cost,r]
  · intro h
    apply Finset.sum_eq_zero
    intro i _
    apply Finset.sum_eq_zero
    intro j _
    by_cases a : U j i = 0
    · simp [w,a]
    · have r := h i j a
      rw [cost,cost,neg_inj] at r
      have g : p i = q j := log_injOn_pos (hp i) (hq j) r
      rw [g,sub_self]
      ring

end SquareRead

#print axioms SquareRead.identity
#print axioms SquareRead.nonneg
#print axioms SquareRead.equivalent
