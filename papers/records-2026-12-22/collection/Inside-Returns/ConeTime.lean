import WaveTrace
noncomputable section
open Matrix Passage QuietLift WaveTrace Delay ReadBack
namespace ConeTime

variable {V F : Type*} [Fintype V] [DecidableEq V] [Fintype F] [DecidableEq F]
  {G : SimpleGraph V} {t : Rule G} {μ : Pay V} {K : Sq (State V)}
  {p : Matrix Unit (State V) ℂ} {J : Matrix F (State V) ℂ} {U : Sq F} {E : State V → Sq F}

def row (f : Pay V) : Matrix Unit (State V) ℂ := fun _ x => f x
def column (μ : Pay V) (i : V) : Matrix (State V) Unit ℂ := fun x _ => (μ x : ℂ) * bit i x
def runs (t : Rule G) (K : Sq (State V)) :=
  ∀ f : Pay V, row f * K = row (move t f)

theorem moments (law : runs t K) (μ : Pay V) (i j : V) (n : ℕ) :
    test (row (bit j)) (column μ i) (K^n) = (corr t μ i j n : ℂ) := by
  have a : row (bit j) * K^n = row (run t j n) := by
    induction n with
    | zero => simp [run]
    | succ n ih => rw [pow_succ,← Matrix.mul_assoc,ih,law,run]
  unfold test
  rw [a,Matrix.mul_apply,corr,Delay.read,Complex.ofReal_sum]
  refine Finset.sum_congr rfl ?_
  intro x _
  simp only [row,column,Complex.ofReal_mul]
  ring

def wave (J : Matrix F (State V) ℂ) (U : Sq F) (p : Matrix Unit (State V) ℂ)
    (i j : V) (n : ℕ) :=
  test (row (bit j) * amplitudes p) (amplitudes p * (row (bit i))ᵀ) (Jᴴ * (step J U ^ n * J))

theorem weigh (m : ∀ x, (p () x)^2 = (μ x : ℂ)) (i : V) :
    amplitudes p * (amplitudes p * (row (bit i))ᵀ) = column μ i := by
  ext x y
  simp only [amplitudes,diagonal_mul,transpose_apply,row,column,← mul_assoc,← sq,m]

theorem reading (s : Calibrated J U E p K) (m : ∀ x, (p () x)^2 = (μ x : ℂ)) (i j : V) (n : ℕ) :
    wave J U p i j n = shifted (row (bit j)) (column μ i) K n 0 := by
  unfold wave shifted test
  rw [pow_zero,Matrix.mul_one,Matrix.mul_assoc (row (bit j)) (amplitudes p),predict s]
  simp only [Matrix.mul_assoc,weigh m]

theorem flight (stat : Delay.Law t μ) (law : runs t K) (s : Calibrated J U E p K)
    (m : ∀ x, (p () x)^2 = (μ x : ℂ)) {i j : V}
    (q : G.Walk i j) (minim : ∀ p : G.Walk i j, q.length ≤ p.length) :
    (∀ n, n ≤ q.length → wave J U p i j n = (corr t μ i j 0 : ℂ)) ∧
    (wave J U p i j (q.length+1) - (corr t μ i j 0 : ℂ) =
      2^q.length * ((corr t μ i j (q.length+1) : ℂ) - (corr t μ i j 0 : ℂ))) ∧
    (wave J U p i j (q.length+1)).re < corr t μ i j 0 := by
  have base : ∀ a, a ≤ q.length →
      test (row (bit j)) (column μ i) (K^a) = (corr t μ i j 0 : ℂ) := by
    intro a ha
    rw [moments law,same stat i j a (fun p => le_trans ha (minim p))]
  have firstChange := initialChange (r:=row (bit j)) (c:=column μ i)
    (K:=K) (q.length+1) 0 (corr t μ i j 0) (fun a ha => base a (by omega))
  rw [← reading s m,Nat.add_zero,factor,moments law] at firstChange
  refine ⟨?_,firstChange,?_⟩
  · intro n hn
    rw [reading s m]
    exact constantUntil _ _ _ (fun a ha => base a (by omega))
  · have drop := Delay.first stat q
    rw [same stat i j q.length minim] at drop
    have diff := congrArg Complex.re firstChange
    simp at diff
    have eq : ((2:ℂ)^q.length).re = (2:ℝ)^q.length := by
      have eqc : (2:ℂ)^q.length = ((2:ℝ)^q.length:ℝ) := by push_cast; rfl
      rw [eqc,Complex.ofReal_re]
    rw [eq] at diff
    linarith [mul_neg_of_pos_of_neg (show 0 < (2:ℝ)^q.length by positivity) (sub_neg.mpr drop)]

end ConeTime

#print axioms ConeTime.moments
#print axioms ConeTime.weigh
#print axioms ConeTime.reading
#print axioms ConeTime.flight
