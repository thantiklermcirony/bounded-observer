import SquareRead
noncomputable section
open Matrix Real WordClock ClockFrame WeightTest ClockRisk PhaseBudget SquareRead
namespace NoiseFloor

def gain (t : ℝ) := 2+2*|t|

theorem swing (t a b : ℝ) : ‖phase 1 t a - phase 1 t b‖ ≤ |t| * |b-a| := by
  have s : ‖phase 1 t a - phase 1 t b‖ = 2*|sin (t*(b-a)/2)| :=
    (sq_eq_sq₀ (norm_nonneg _) (by positivity)).mp (chord t a b)
  have h : |sin (t*(b-a)/2)| ≤ |t*(b-a)/2| := abs_sin_le_abs
  rw [abs_div,abs_mul,abs_of_pos (by norm_num : (0:ℝ)<2)] at h
  rw [s]
  linarith

theorem price {p q : ℝ} (a : 0 < p) (b : 0 < q) :
    q * (log p - log q) ≤ p-q := by
  rw [← log_div a.ne' b.ne']
  have t := mul_le_mul_of_nonneg_left (log_le_sub_one_of_pos (div_pos a b)) b.le
  rwa [mul_sub,mul_div_cancel₀ _ b.ne',mul_one] at t

theorem single {p q : ℝ} (a : 0 < p) (b : 0 < q) (t : ℝ) :
    p * ‖phase 1 t (-log p) - phase 1 t (-log q)‖^2 ≤
      gain t * |p-q| + 2*(p-q) := by
  let d := ‖phase 1 t (-log p) - phase 1 t (-log q)‖
  have z : 0 ≤ d := norm_nonneg _
  have hi : d ≤ 2 := by
    have v := norm_sub_le (phase 1 t (-log p)) (phase 1 t (-log q))
    rw [normPhase,normPhase] at v
    exact v.trans (by norm_num)
  have upper : p*d^2 ≤ 2*(p*d) := by
    have r := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hi z) a.le
    linarith
  apply upper.trans
  have l : d ≤ |t| * |log p-log q| := by
    simpa only [neg_sub_neg] using swing t (-log p) (-log q)
  unfold gain
  rcases le_total q p with h|h
  · rw [abs_of_nonneg (sub_nonneg.mpr h)]
    rw [abs_of_nonneg (sub_nonneg.mpr (log_le_log b h))] at l
    have r := mul_le_mul_of_nonneg_left l b.le
    have v := mul_le_mul_of_nonneg_left (price a b) (abs_nonneg t)
    have y := mul_le_mul_of_nonneg_left hi (sub_nonneg.mpr h)
    linarith
  · rw [abs_of_nonpos (sub_nonpos.mpr h)]
    rw [abs_sub_comm,abs_of_nonneg (sub_nonneg.mpr (log_le_log a h))] at l
    have r := mul_le_mul_of_nonneg_left l a.le
    have v := mul_le_mul_of_nonneg_left (price b a) (abs_nonneg t)
    linarith

variable {n : ℕ} {p q H : Fin n → ℝ} {c d : ℝ} {U : Mat n}

def total (p q : Fin n → ℝ) (U : Mat n) := ∑ i, ∑ j, w U i j * |p i - q j|

theorem cauchy (hn : 0 < n) (p q : Fin n → ℝ) (u : U ∈ unitaryGroup (Fin n) ℂ) :
    total p q U ^ 2 ≤ n * SquareRead.residual p q U := by
  let T := total p q U
  have h : 0 ≤ ∑ i, ∑ j, w U i j * ((n:ℝ)*|p i-q j|-T)^2 :=
    Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ =>
      mul_nonneg (sq_nonneg _) (sq_nonneg _)
  have pt (i j : Fin n) : w U i j * ((n:ℝ)*|p i-q j|-T)^2 =
      (n:ℝ)^2 * (w U i j * (p i-q j)^2) -
      (2*n*T) * (w U i j * |p i-q j|) + w U i j * T^2 := by
    rw [sub_sq,mul_pow,sq_abs]
    ring
  simp only [pt,Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,
    ← Finset.sum_mul,left u,one_mul,Finset.sum_const,Finset.card_univ,
    Fintype.card_fin,nsmul_eq_mul] at h
  apply le_of_mul_le_mul_left _ (show 0 < (n:ℝ) by exact_mod_cast hn)
  unfold SquareRead.residual total
  unfold T total at h
  linarith

theorem combined (a : ∀ i, 0 < p i) (b : ∀ j, 0 < q j)
    (s : ∑ i, p i = 1) (r : ∑ j, q j = 1) (u : U ∈ unitaryGroup (Fin n) ℂ)
    (law : ∀ i, H i = d - c*log (p i)) (t : ℝ) :
    risk p H q U c d t ≤ gain (c*t) * total p q U := by
  have pt (i j : Fin n) : p i * ‖(U * step H t - trial q U c d t) j i‖^2 ≤
      gain (c*t) * (w U i j * |p i-q j|) + 2*(w U i j*p i) - 2*(w U i j*q j) := by
    rw [entry law,norm_mul,norm_mul,normPhase,one_mul,mul_pow,cost,cost]
    have k := mul_le_mul_of_nonneg_left (single (a i) (b j) (c*t))
      (show 0 ≤ w U i j from sq_nonneg _)
    unfold w at *
    linarith
  have rq : ∑ i, ∑ j, w U i j * q j = 1 := by
    rw [Finset.sum_comm]
    simp only [← Finset.sum_mul,right u,one_mul,r]
  have y := Finset.sum_le_sum (s:=Finset.univ) (fun i _ =>
    Finset.sum_le_sum (s:=Finset.univ) (fun j _ => pt i j))
  simp only [Finset.sum_sub_distrib,Finset.sum_add_distrib,← Finset.mul_sum,
    ← Finset.sum_mul,left u,one_mul,rq,s] at y
  simp only [risk,total,← Finset.mul_sum]
  linarith

theorem stableSquare (a : ∀ i, 0 < p i) (b : ∀ j, 0 < q j)
    (s : ∑ i, p i = 1) (r : ∑ j, q j = 1) (u : U ∈ unitaryGroup (Fin n) ℂ)
    (law : ∀ i, H i = d - c*log (p i)) (t : ℝ) :
    risk p H q U c d t ^ 2 ≤ gain (c*t)^2 * (n * SquareRead.residual p q U) := by
  have hn : 0 < n := by
    by_contra! l
    obtain rfl : n = 0 := Nat.eq_zero_of_le_zero l
    simp at s
  have z : 0 ≤ risk p H q U c d t :=
    Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun _ _ => mul_nonneg (a i).le (sq_nonneg _)
  have h := pow_le_pow_left₀ z (combined a b s r u law t) 2
  rw [mul_pow] at h
  exact h.trans (mul_le_mul_of_nonneg_left (cauchy hn p q u) (sq_nonneg _))

end NoiseFloor

#print axioms NoiseFloor.swing
#print axioms NoiseFloor.price
#print axioms NoiseFloor.single
#print axioms NoiseFloor.cauchy
#print axioms NoiseFloor.combined
#print axioms NoiseFloor.stableSquare
