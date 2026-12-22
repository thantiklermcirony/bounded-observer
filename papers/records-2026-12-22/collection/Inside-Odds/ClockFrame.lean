import FiniteBill
noncomputable section
open scoped InnerProductSpace
open Real CyclicReads FiniteBill
namespace ClockFrame

variable {n : ℕ} {ι : Type*}
abbrev Space (n : ℕ) := EuclideanSpace ℂ (Fin n)

def phase (m : ℕ) (t e : ℝ) := Complex.exp (-Complex.I * (m:ℂ) * (t:ℂ) * (e:ℂ))
def roll (H : Fin n → ℝ) (t : ℝ) (X : ι → Space n) (m : ℕ) (i : ι) : Space n :=
  WithLp.toLp 2 (fun j => X i j * phase m t (H j))
def weight (X : ι → Space n) (i : ι) (j : Fin n) := ‖X i j‖ ^ 2
def cost (p : Fin n → ℝ) (j : Fin n) := -log (p j)
def average (p : Fin n → ℝ) (X : ι → Space n) (i : ι) := mean (weight X i) (cost p)
def energy (p : Fin n → ℝ) (X : ι → Space n) (i : ι) (j : Fin n) :=
  cost p j - average p X i

variable (H : Fin n → ℝ) (t : ℝ) (X : ι → Space n)

theorem normPhase (m : ℕ) (e : ℝ) : ‖phase m t e‖ = 1 := by
  simp [phase,Complex.norm_exp,Complex.mul_re,Complex.mul_im]

theorem start : roll H t X 0 = X := by
  funext i
  ext j
  simp [roll,phase]

theorem compose (u k : ℕ) (e : ℝ) :
    phase (u+k) t e = phase u t e * phase k t e := by
  unfold phase
  rw [← Complex.exp_add]
  congr 1
  push_cast
  ring

theorem invariant (u v k : ℕ) (i l : ι) :
    ⟪roll H t X (u+k) i,roll H t X (v+k) l⟫_ℂ = ⟪roll H t X u i,roll H t X v l⟫_ℂ := by
  simp only [EuclideanSpace.inner_eq_star_dotProduct,dotProduct,Pi.star_apply]
  refine Finset.sum_congr rfl fun j _ => ?_
  change (X l j * phase (v+k) t (H j)) * star (X i j * phase (u+k) t (H j)) =
    (X l j * phase v t (H j)) * star (X i j * phase u t (H j))
  have a : phase k t (H j) * star (phase k t (H j)) = 1 := by
    rw [Complex.star_def,Complex.mul_conj,Complex.normSq_eq_norm_sq,normPhase]
    simp
  rw [compose,compose,star_mul,star_mul,star_mul]
  linear_combination (X l j * phase v t (H j) * star (X i j) * star (phase u t (H j))) * a

theorem spectrum (i : ι) (m : ℕ) :
    ⟪roll H t X 0 i,roll H t X m i⟫_ℂ =
      ∑ j, (weight X i j : ℂ) * Complex.exp (-Complex.I * (m:ℂ) * (t:ℂ) * (H j:ℂ)) := by
  rw [start,EuclideanSpace.inner_eq_star_dotProduct]
  unfold dotProduct
  refine Finset.sum_congr rfl fun j _ => ?_
  change (X i j * phase m t (H j)) * star (X i j) = (↑(‖X i j‖^2 : ℝ) : ℂ) * phase m t (H j)
  rw [Complex.sq_norm,← Complex.mul_conj,Complex.star_def]
  ring

theorem probability (o : Orthonormal ℂ X) (i : ι) : ∑ j, weight X i j = 1 := by
  simp only [weight,← EuclideanSpace.norm_sq_eq,o.norm_eq_one,one_pow]

variable [Fintype ι] {h R : ℕ}

theorem capture (m : ℕ) (j : Fin n) :
    mass (roll H t X) m (EuclideanSpace.single j 1) = ∑ i, weight X i j := by
  unfold mass
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [EuclideanSpace.inner_single_right]
  change ‖(1:ℂ) * (starRingEnd ℂ) (X i j * phase m t (H j))‖ ^ 2 = _
  simp only [one_mul,Complex.norm_conj,norm_mul,normPhase,mul_one,weight]

theorem packed (a : Dial (roll H t X) h R) (p : Fin n → ℝ)
    (hp : ∀ j, 0 < p j) (hs : ∑ j, p j = 1) :
    ((h*R : ℕ):ℝ) * (∑ i, ∑ j, p j * weight X i j) ≤ 1 := by
  have cap := packing a (fun j => EuclideanSpace.single j 1) p (by intro j; simp)
    (fun j => (hp j).le) hs (by intro m; simp only [capture])
  simp only [capture,Finset.mul_sum] at cap
  rw [Nat.cast_mul,Finset.sum_comm]
  simp only [Finset.mul_sum]
  exact cap

end ClockFrame

#print axioms ClockFrame.normPhase
#print axioms ClockFrame.start
#print axioms ClockFrame.compose
#print axioms ClockFrame.invariant
#print axioms ClockFrame.spectrum
#print axioms ClockFrame.probability
#print axioms ClockFrame.capture
#print axioms ClockFrame.packed
