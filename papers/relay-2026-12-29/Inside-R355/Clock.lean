import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Complex
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.GCongr

/-! R355. Calibration by a finite mixture of fixed conditional delays.

A branch starts with a fixed offset, amplitude, phase and nonnegative
delay. Its readout stays between -1 and 1 for all real inputs. The
probabilities are positive, sum to one and are independent of input.
No statistical error model or implementation of a clock is assumed.

The final sections prove necessity of the class weights, number of
branches, and lower bounds on both costs. An explicit finite plan
attains both bounds simultaneously. The dyadic and three-sample
estimates also allow imperfect endpoints. The asymptotic constant
and infinite Fourier series in Delay.md are outside these proofs. -/

namespace Clock355
noncomputable section
open Real

structure Branch where
  c : ℝ
  a : ℝ
  t : ℝ
  phase : ℝ
  amp : 0 ≤ a
  delay : 0 ≤ t
  bound : |c| + a ≤ 1

def f (b : Branch) (x : ℝ) := b.c + b.a * cos (b.t*x + b.phase)

structure Plan (V : Type*) [Fintype V] where
  B : V → Branch
  w : V → ℝ
  positive : ∀ i, 0 < w i
  total : ∑ i, w i = 1

variable {V : Type*} [Fintype V]

def F (p : Plan V) (x : ℝ) := ∑ i, p.w i * f (p.B i) x
def cost (p : Plan V) := ∑ i, p.w i * (p.B i).t
def moment (p : Plan V) := ∑ i, p.w i * (p.B i).t^2
def pins (p : Plan V) := F p 1 = 1 ∧ F p (-1) = -1

theorem low (b : Branch) (x : ℝ) : -1 ≤ f b x := by
  unfold f
  nlinarith [b.bound,b.amp,neg_le_abs b.c,neg_one_le_cos (b.t*x+b.phase)]

theorem high (b : Branch) (x : ℝ) : f b x ≤ 1 := by
  unfold f
  nlinarith [b.bound,b.amp,le_abs_self b.c,cos_le_one (b.t*x+b.phase)]

theorem gap (p : Plan V) (x : ℝ) :
    ∑ i, p.w i * (1 - f (p.B i) x) = 1 - F p x := by
  simp only [mul_sub,mul_one,Finset.sum_sub_distrib,p.total,F]

theorem lock (p : Plan V) (h : pins p) (i : V) :
    f (p.B i) 1 = 1 ∧ f (p.B i) (-1) = -1 := by
  have a := gap p 1
  rw [h.1,sub_self] at a
  have b : ∑ j, p.w j * (1 + f (p.B j) (-1)) = 0 := by
    simp only [mul_add,mul_one,Finset.sum_add_distrib,p.total]
    change 1 + F p (-1) = 0
    rw [h.2,add_neg_cancel]
  have r := (Finset.sum_eq_zero_iff_of_nonneg
    (fun j _ => mul_nonneg (p.positive j).le (sub_nonneg.mpr (high (p.B j) 1)))).mp a i
    (Finset.mem_univ i)
  have l := (Finset.sum_eq_zero_iff_of_nonneg
    (fun j _ => mul_nonneg (p.positive j).le (show 0 ≤ 1 + f (p.B j) (-1) by
      linarith [low (p.B j) (-1)]))).mp b i (Finset.mem_univ i)
  have e := (mul_eq_zero.mp r).resolve_left (p.positive i).ne'
  have d := (mul_eq_zero.mp l).resolve_left (p.positive i).ne'
  constructor <;> linarith

def rigid (b : Branch) :=
  b.c = 0 ∧ b.a = 1 ∧ cos (b.t + b.phase) = 1 ∧ cos (b.phase - b.t) = -1

theorem extreme (b : Branch) (a : f b 1 = 1) (d : f b (-1) = -1) : rigid b := by
  rw [f,mul_one] at a
  rw [f,mul_neg_one,neg_add_eq_sub] at d
  have x : b.c + b.a ≥ 1 := by nlinarith [b.amp,cos_le_one (b.t+b.phase)]
  have y : b.c - b.a ≤ -1 := by nlinarith [b.amp,neg_one_le_cos (b.phase-b.t)]
  have e : b.a = 1 := by linarith [b.bound,abs_nonneg b.c]
  have z : b.c = 0 := by linarith
  rw [z,e,one_mul,zero_add] at a d
  exact ⟨z,e,a,d⟩

theorem rigidity (p : Plan V) (h : pins p) (i : V) : rigid (p.B i) :=
  extreme _ (lock p h i).1 (lock p h i).2

theorem near_right (b : Branch) (h : rigid b) (u : ℝ) :
    f b (1-u) = cos (b.t*u) := by
  obtain ⟨z,a,c,_⟩ := h
  have e := sin_eq_zero_iff_cos_eq.mpr (Or.inl c)
  rw [f,z,a,zero_add,one_mul,show b.t*(1-u)+b.phase=b.t+b.phase-b.t*u by ring,
    cos_sub,c,e,one_mul,zero_mul,add_zero]

theorem frequency (b : Branch) (h : rigid b) : ∃ j : ℕ, b.t = (2*j+1)*π/2 := by
  have r := near_right b h 2
  rw [show (1:ℝ)-2= -1 by norm_num,f,mul_neg_one,neg_add_eq_sub,h.1,h.2.1,h.2.2.2,
    one_mul,zero_add,mul_comm] at r
  obtain ⟨j,hj⟩ := cos_eq_neg_one_iff.mp r.symm
  have k : 0 ≤ j := by
    by_contra! g
    have v : j ≤ -1 := by omega
    have e : (j:ℝ) ≤ -1 := by exact_mod_cast v
    nlinarith [Real.pi_pos,b.delay]
  refine ⟨j.toNat,?_⟩
  rw [← Int.cast_natCast,Int.toNat_of_nonneg k]
  linarith


def loss (x : ℝ) := 1 - cos x
def dropAt (p : Plan V) (u : ℝ) := ∑ i, p.w i * loss ((p.B i).t*u)

theorem loss_nonneg (x : ℝ) : 0 ≤ loss x := sub_nonneg.mpr (cos_le_one x)

theorem loss_small (x : ℝ) : loss x ≤ x^2/2 :=
  sub_le_comm.mp Real.one_sub_sq_div_two_le_cos

theorem drop_eq (p : Plan V) (h : pins p) (u : ℝ) : dropAt p u = 1 - F p (1-u) := by
  rw [← gap]
  apply Finset.sum_congr rfl
  intro i _
  rw [near_right (p.B i) (rigidity p h i)]
  rfl

theorem drop_exact (p : Plan V) (h : pins p) (u : ℝ) (hit : F p (1-u) = 1-u) :
    dropAt p u = u := by rw [drop_eq p h,hit,sub_sub_cancel]

theorem quadratic (p : Plan V) (u : ℝ) : dropAt p u ≤ moment p * (u^2/2) := by
  rw [dropAt,moment,Finset.sum_mul]
  apply Finset.sum_le_sum
  intro i _
  calc
    _ ≤ p.w i * (((p.B i).t*u)^2/2) := mul_le_mul_of_nonneg_left (loss_small _) (p.positive i).le
    _ = _ := by ring

theorem exact_moment (p : Plan V) (h : pins p) {u : ℝ} (pos : 0 < u)
    (hit : F p (1-u) = 1-u) : 2/u ≤ moment p := by
  have e := quadratic p u
  rw [drop_exact p h u hit] at e
  apply (div_le_iff₀ pos).mpr
  apply (mul_le_mul_iff_left₀ pos).mp
  nlinarith

theorem one_point (p : Plan V) (h : pins p) {u : ℝ} (pos : 0 < u)
    (hit : F p (1-u) = 1-u) : ∃ i, √(2/u) ≤ (p.B i).t := by
  have a := exact_moment p h pos hit
  by_contra! b
  have n : ∃ i : V, 0 < p.w i := by
    by_contra! z
    have m := Finset.sum_nonpos (s:=Finset.univ) (fun i _ => z i)
    linarith [p.total]
  obtain ⟨i,_⟩ := n
  have e (j : V) (_ : j ∈ Finset.univ) : p.w j * (p.B j).t^2 < p.w j * (2/u) := by
    apply mul_lt_mul_of_pos_left _ (p.positive j)
    by_contra! r
    exact (b j).not_ge (Real.sqrt_le_iff.mpr ⟨(p.B j).delay,r⟩)
  have w := Finset.sum_lt_sum (fun j hj => (e j hj).le)
    ⟨i,Finset.mem_univ i,e i (Finset.mem_univ i)⟩
  rw [← Finset.sum_mul,p.total,one_mul] at w
  exact a.not_gt w

/-- Calibrating at two adjacent spacings costs more than the
    curvature bound alone would imply. -/
theorem double_loss (p : Plan V) (u : ℝ) :
    dropAt p (2*u) - 2*dropAt p u =
      ∑ i, 2 * (p.w i * loss ((p.B i).t*u)) * cos ((p.B i).t*u) := by
  rw [dropAt,dropAt,Finset.mul_sum,←Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [loss,loss,mul_left_comm (p.B i).t 2,cos_two_mul]
  ring

theorem negative_or_zero (p : Plan V) {u : ℝ} (pos : 0 < dropAt p u)
    (d : dropAt p (2*u) ≤ 2*dropAt p u) :
    ∃ i, cos ((p.B i).t*u) ≤ 0 := by
  by_contra! e
  obtain ⟨i,hi,z⟩ := Finset.exists_ne_zero_of_sum_ne_zero pos.ne'
  have a (j : V) : 0 ≤ p.w j * loss ((p.B j).t*u) :=
    mul_nonneg (p.positive j).le (loss_nonneg _)
  have b := Finset.sum_pos'
    (s:=Finset.univ)
    (fun j _ => mul_nonneg (mul_nonneg (show 0 ≤ (2:ℝ) by norm_num) (a j)) (e j).le)
    ⟨i,hi,mul_pos (mul_pos (by norm_num) (lt_of_le_of_ne (a i) (Ne.symm z))) (e i)⟩
  rw [←double_loss] at b
  linarith

theorem two_points (p : Plan V) (h : pins p) {u : ℝ} (pos : 0 < u)
    (one : F p (1-u) = 1-u) (two : F p (1-2*u) = 1-2*u) :
    ∃ i, π/(2*u) ≤ (p.B i).t := by
  have a := drop_exact p h u one
  have b := drop_exact p h (2*u) two
  obtain ⟨i,e⟩ := negative_or_zero p (u:=u) (by linarith) (by linarith)
  refine ⟨i,(div_le_iff₀ (by positivity : 0 < 2*u)).mpr ?_⟩
  by_contra! m
  have n := mul_nonneg (p.B i).delay pos.le
  exact e.not_gt (Real.cos_pos_of_mem_Ioo ⟨by linarith [Real.pi_pos],by linarith⟩)


/- The slack is quadratic at small angles and bounded by two at large
   angles. This gives a single telescoping estimate on all scales. -/
def score (x : ℝ) := x / (2+x)
def step (u : ℝ) (i : ℕ) := 2^i*u

theorem score_bounds {x : ℝ} (h : 0 ≤ x) : 0 ≤ score x ∧ score x ≤ 1 := by
  unfold score
  exact ⟨by positivity,(div_le_iff₀ (by positivity)).mpr (by linarith)⟩

theorem gain {x : ℝ} (h : 0 ≤ x) :
    loss x ≤ 6*x * (score (2*x) - score x) := by
  have a : 6*x * (score (2*x) - score x) = 6*x^2/((1+x)*(2+x)) := by
    unfold score
    field_simp
    ring
  rw [a,le_div_iff₀ (by positivity)]
  rcases le_total x 2 with lo | hi
  · have bound : (1+x)*(2+x) ≤ 12 := by nlinarith
    calc
      _ ≤ (x^2/2) * 12 := mul_le_mul (loss_small _) bound (by positivity) (by positivity)
      _ = _ := by ring
  · have bound : (1+x)*(2+x) ≤ 3*x^2 := by nlinarith
    have b : loss x ≤ 2 := by unfold loss; linarith [Real.neg_one_le_cos x]
    calc
      _ ≤ 2 * (3*x^2) := mul_le_mul b bound (by positivity) (by positivity)
      _ = _ := by ring

theorem step_pos {u : ℝ} (pos : 0 < u) (i : ℕ) : 0 < step u i := by
  unfold step
  positivity

theorem step_next (t u : ℝ) (i : ℕ) : t * step u (i+1) = 2*(t*step u i) := by
  rw [step,step,pow_succ]
  ring

theorem budget {u t : ℝ} (pos : 0 < u) (ht : 0 ≤ t) (n : ℕ) :
    ∑ i ∈ Finset.range n, loss (t * step u i) / step u i ≤ 6*t := by
  let z i := score (t * step u i)
  have b (i : ℕ) : 0 ≤ z i ∧ z i ≤ 1 := score_bounds (mul_nonneg ht (step_pos pos i).le)
  calc
    _ ≤ ∑ i ∈ Finset.range n, 6*t * (z (i+1) - z i) := by
      apply Finset.sum_le_sum
      intro i _
      rw [div_le_iff₀ (step_pos pos i)]
      dsimp only [z]
      rw [step_next]
      exact (gain (mul_nonneg ht (step_pos pos i).le)).trans_eq (by ring)
    _ = 6*t * (z n - z 0) := by rw [←Finset.mul_sum,Finset.sum_range_sub]
    _ ≤ 6*t := mul_le_of_le_one_right (by positivity) (by linarith [(b n).2,(b 0).1])

theorem mean_budget (p : Plan V) {u : ℝ} (pos : 0 < u) (n : ℕ) :
    ∑ i ∈ Finset.range n, dropAt p (step u i) / step u i ≤ 6*cost p := by
  simp only [dropAt,div_eq_mul_inv,Finset.sum_mul,mul_assoc]
  rw [Finset.sum_comm,cost,Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  rw [←Finset.mul_sum,mul_left_comm]
  exact mul_le_mul_of_nonneg_left (budget pos (p.B i).delay n) (p.positive i).le

/-- If the spacings u, 2u, ..., 2^(n-1)u calibrate exactly then the
    mean delay is at least n/6. No assumption about the largest delay
    enters this bound. -/
theorem dyadic (p : Plan V) (h : pins p) {u : ℝ} (pos : 0 < u) (n : ℕ)
    (hits : ∀ i ∈ Finset.range n, F p (1-step u i) = 1-step u i) :
    (n:ℝ) ≤ 6 * cost p := by
  have a (i : ℕ) (hi : i ∈ Finset.range n) :
      dropAt p (step u i) / step u i = 1 := by
    rw [drop_exact p h _ (hits i hi),div_self (step_pos pos i).ne']
  have b := mean_budget p pos n
  rw [Finset.sum_eq_card_nsmul a,Finset.card_range,nsmul_eq_mul,mul_one] at b
  exact b


/- Approximation. Only the reading at the right endpoint and the
   sampled spacings matter. Exact pinning is unnecessary here. -/
theorem loss_shift (x y : ℝ) : loss (x-y) ≤ 2*loss x + 2*loss y := by
  unfold loss
  rw [cos_sub]
  nlinarith [Real.sin_sq_add_cos_sq x,Real.sin_sq_add_cos_sq y,
    sq_nonneg (sin x + sin y),sq_nonneg (cos x + cos y - 2)]

theorem robust_branch (b : Branch) (u : ℝ) :
    1 - f b (1-u) ≤ 2*(1-f b 1) + 2*loss (b.t*u) := by
  have baseline : 0 ≤ 1 - b.c - b.a := by linarith [le_abs_self b.c,b.bound]
  have unit : b.a ≤ 1 := by linarith [b.bound,abs_nonneg b.c]
  have e := mul_le_mul_of_nonneg_left (loss_shift (b.t+b.phase) (b.t*u)) b.amp
  have w := mul_le_of_le_one_left (loss_nonneg (b.t*u)) unit
  rw [f,f,mul_one,show b.t*(1-u)+b.phase=b.t+b.phase-b.t*u by ring]
  unfold loss at *
  linarith

theorem robust_plan (p : Plan V) (u : ℝ) :
    1 - F p (1-u) ≤ 2*(1-F p 1) + 2*dropAt p u := by
  rw [←gap,←gap,dropAt,Finset.mul_sum,Finset.mul_sum,←Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro i _
  exact (mul_le_mul_of_nonneg_left (robust_branch (p.B i) u) (p.positive i).le).trans_eq
    (by ring)

/-- With endpoint and sample errors at most e, spacings above 6e
    still force a positive contribution per dyadic scale. -/
theorem stable_drop (p : Plan V) {u e : ℝ} (large : 6*e ≤ u)
    (endpoint : 1-e ≤ F p 1) (sample : F p (1-u) ≤ 1-u+e) :
    u/4 ≤ dropAt p u := by linarith [robust_plan p u]

theorem stable_dyadic (p : Plan V) {u e : ℝ} (pos : 0 < u) (large : 6*e ≤ u)
    (endpoint : 1-e ≤ F p 1) (n : ℕ)
    (samples : ∀ i ∈ Finset.range n, F p (1-step u i) ≤ 1-step u i+e) :
    (n:ℝ) ≤ 24 * cost p := by
  have a (i : ℕ) (hi : i ∈ Finset.range n) :
      1/4 ≤ dropAt p (step u i) / step u i := by
    have g : u ≤ step u i :=
      le_mul_of_one_le_left pos.le (one_le_pow₀ (by norm_num : (1:ℝ) ≤ 2))
    rw [le_div_iff₀ (step_pos pos i)]
    exact (show 1/4*step u i = step u i/4 by ring).trans_le
      (stable_drop p (large.trans g) endpoint (samples i hi))
  have b := (Finset.sum_le_sum a).trans (mean_budget p pos n)
  rw [Finset.sum_const,Finset.card_range,nsmul_eq_mul] at b
  linarith

/-- Exact identity on the whole interval is impossible for any
    finite plan. The obstruction already occurs near one endpoint. -/
theorem no_identity (p : Plan V) : ¬ (∀ x ∈ Set.Icc (-1:ℝ) 1, F p x = x) := by
  intro exactAll
  have h : pins p := ⟨exactAll 1 (by constructor <;> norm_num),
    exactAll (-1) (by constructor <;> norm_num)⟩
  let m := |moment p| + 1
  have a : 1 ≤ m := by unfold m; linarith [abs_nonneg (moment p)]
  have b : 0 < m := by linarith
  have u : 1/m ≤ 1 := (div_le_iff₀ b).mpr (by linarith)
  have v : 0 < 1/m := by positivity
  have hit := exactAll (1 - 1/m) (by constructor <;> linarith)
  have q := exact_moment p h v hit
  rw [div_div_eq_mul_div,div_one] at q
  unfold m at q
  linarith [le_abs_self (moment p)]


/- Even the worst delay bound is stable. These estimates only use
   data at 1, 1-u and 1-2u. No left endpoint is required. -/
theorem phase_error (x y : ℝ) :
    cos x - cos (y-x) ≤ 1/4 + 2*loss y := by
  have e := cos_add x (y-x)
  rw [add_sub_cancel] at e
  have a : (cos x - cos (y-x))^2 ≤ 2 * loss y := by
    unfold loss
    nlinarith [sq_nonneg (sin x + sin (y-x)),sin_sq_add_cos_sq x,
      sin_sq_add_cos_sq (y-x)]
  nlinarith [sq_nonneg (cos x - cos (y-x) - 1/2)]

theorem short_phase (x y : ℝ) (small : x^2 ≤ 1) :
    9 * loss (y-x) ≤ 14 * loss y + 4 * loss (y-2*x) := by
  have smallLoss : loss x ≤ 1/2 := by linarith [loss_small x]
  have c : 1/4 - 2 * loss y ≤ cos (y-x) := by
    have e := phase_error x y
    unfold loss at *
    linarith
  have q := mul_le_mul_of_nonneg_right c (loss_nonneg x)
  have m := mul_le_mul_of_nonneg_left smallLoss (loss_nonneg y)
  have r : loss y - 2 * loss (y-x) + loss (y-2*x) =
      2 * cos (y-x) * loss x := by
    have e := cos_add (y-x) x
    have f := cos_sub (y-x) x
    rw [sub_add_cancel] at e
    rw [show y-x-x=y-2*x by ring] at f
    unfold loss
    linarith
  linarith [loss_shift y x]

theorem short_branch (b : Branch) (u : ℝ) (small : (b.t*u)^2 ≤ 1) :
    9*(1-f b (1-u)) ≤ 14*(1-f b 1) + 4*(1-f b (1-2*u)) := by
  have base : 0 ≤ 1-b.c-b.a := by linarith [b.bound,le_abs_self b.c]
  have e := mul_le_mul_of_nonneg_left (short_phase _ (b.t+b.phase) small) b.amp
  unfold loss at e
  simp only [f,mul_one,show b.t*(1-u)+b.phase=b.t+b.phase-b.t*u by ring,
    show b.t*(1-2*u)+b.phase=b.t+b.phase-2*(b.t*u) by ring]
  linarith

theorem short_plan (p : Plan V) (u : ℝ) (small : ∀ i, ((p.B i).t*u)^2 ≤ 1) :
    9*(1-F p (1-u)) ≤ 14*(1-F p 1) + 4*(1-F p (1-2*u)) := by
  rw [← gap,← gap,← gap,Finset.mul_sum,Finset.mul_sum,Finset.mul_sum,
    ←Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro i _
  have e := mul_le_mul_of_nonneg_left (short_branch (p.B i) u (small i)) (p.positive i).le
  linarith

theorem stable_max (p : Plan V) {u e : ℝ} (pos : 0 < u) (clear : 27*e < u)
    (endpoint : 1-e ≤ F p 1) (one : F p (1-u) ≤ 1-u+e)
    (two : 1-2*u-e ≤ F p (1-2*u)) :
    ∃ i, 1/u < (p.B i).t := by
  by_contra! b
  have s (i : V) : ((p.B i).t*u)^2 ≤ 1 := by
    have hi := (le_div_iff₀ pos).mp (b i)
    have lo := mul_nonneg (p.B i).delay pos.le
    nlinarith
  linarith [short_plan p u s]


/- Exact uniform grids. Each admissible cosine class must occur.
   This is a real finite-difference proof with no Fourier inversion
   theorem assumed. -/
def wave (x : ℝ) (n : ℕ) := cos (n*x)
def flux (x y : ℝ) (n : ℕ) :=
  wave x n * cos (n*y-y) - cos (n*x-x) * wave y n
def overlap (x y : ℝ) (m : ℕ) := ∑ n ∈ Finset.range m, wave x n * wave y n

theorem diff (x y : ℝ) (n : ℕ) :
    flux x y (n+1) - flux x y n =
      2*(cos x-cos y) * (wave x n * wave y n) := by
  simp only [flux,wave,Nat.cast_succ,add_mul,one_mul,add_sub_cancel_right,
    Real.cos_add,Real.cos_sub]
  ring

theorem orthogonal {x y : ℝ} {m : ℕ}
    (a : wave x m = -1) (b : wave y m = -1) (ne : cos x ≠ cos y) :
    overlap x y m = 0 := by
  have u : sin (m*x) = 0 := sin_eq_zero_iff_cos_eq.mpr (Or.inr a)
  have v : sin (m*y) = 0 := sin_eq_zero_iff_cos_eq.mpr (Or.inr b)
  have endpoint : flux x y m = flux x y 0 := by
    unfold flux wave
    unfold wave at a b
    simp only [cos_sub,a,b,u,v,Nat.cast_zero,zero_mul,cos_zero,sin_zero]
    ring
  have z : 2*(cos x-cos y) * overlap x y m = 0 := by
    rw [overlap,Finset.mul_sum]
    simp only [← diff,Finset.sum_range_sub,endpoint,sub_self]
  exact (mul_eq_zero.mp z).resolve_left (mul_ne_zero (by norm_num) (sub_ne_zero.mpr ne))

def grid (p : Plan V) (u : ℝ) (m : ℕ) :=
  ∀ n : ℕ, n ≤ m → F p (1-n*u) = 1-n*u

theorem grid_wave (p : Plan V) (h : pins p) {m : ℕ} {u : ℝ}
    (g : grid p u m) (n : ℕ) (hn : n ≤ m) :
    ∑ i, p.w i * wave ((p.B i).t*u) n = 1-n*u := by
  refine Eq.trans ?_ (g n hn)
  rw [F]
  apply Finset.sum_congr rfl
  intro i _
  rw [near_right _ (rigidity p h i),wave,mul_left_comm]

theorem wave_diff (x : ℝ) (n : ℕ) :
    loss x * wave x (n+1) =
      wave x (n+1) - (wave x (n+2) + wave x n)/2 := by
  unfold wave loss
  have e : ((n:ℝ)+1)*x-x=(n:ℝ)*x := by ring
  push_cast
  rw [show ((n:ℝ)+2)*x=((n:ℝ)+1)*x+x by ring,cos_add,← e,cos_sub]
  ring

theorem grid_diff (p : Plan V) (h : pins p) {m : ℕ} {u : ℝ}
    (g : grid p u m) (n : ℕ) (hn : n < m) :
    ∑ i, p.w i * loss ((p.B i).t*u) * wave ((p.B i).t*u) n =
      if n=0 then u else 0 := by
  cases n with
  | zero =>
    simp only [wave,Nat.cast_zero,zero_mul,cos_zero,mul_one,↓reduceIte]
    exact drop_exact p h u (by simpa using g 1 hn)
  | succ n =>
    have a := grid_wave p h g n (by omega)
    have b := grid_wave p h g (n+1) (by omega)
    have c := grid_wave p h g (n+2) (by omega)
    simp only [Nat.succ_ne_zero,↓reduceIte,mul_assoc,wave_diff]
    simp only [div_eq_mul_inv,mul_sub,←mul_assoc,mul_add,Finset.sum_sub_distrib,
      Finset.sum_add_distrib,←Finset.sum_mul,a,b,c]
    push_cast
    ring


theorem projected (p : Plan V) (h : pins p) {m : ℕ} {u : ℝ} (hm : 0 < m)
    (g : grid p u m) (y : ℝ) :
    ∑ i, p.w i * loss ((p.B i).t*u) * overlap ((p.B i).t*u) y m = u := by
  simp only [overlap,Finset.mul_sum]
  rw [Finset.sum_comm]
  have s (n : ℕ) (hn : n ∈ Finset.range m) :
      ∑ i, p.w i * loss ((p.B i).t*u) * (wave ((p.B i).t*u) n * wave y n) =
        if n=0 then u else 0 := by
    simp only [← mul_assoc,← Finset.sum_mul,grid_diff p h g n (Finset.mem_range.mp hn)]
    by_cases e : n = 0 <;> simp [e,wave]
  rw [Finset.sum_congr rfl s]
  simp [hm]

theorem root_of_pin (b : Branch) (h : rigid b) {m : ℕ} {u : ℝ}
    (edge : m*u = 2) : wave (b.t*u) m = -1 := by
  rw [wave,mul_left_comm,edge,← near_right b h 2]
  rw [show (1:ℝ)-2= -1 by norm_num,f,mul_neg_one,neg_add_eq_sub,h.1,h.2.1,h.2.2.2,
    one_mul,zero_add]

theorem grid_pins (p : Plan V) {m : ℕ} {u : ℝ} (edge : m*u = 2)
    (g : grid p u m) : pins p := by
  have s := g m le_rfl
  rw [edge,show (1:ℝ)-2= -1 by norm_num] at s
  exact ⟨by simpa using g 0 (Nat.zero_le _),s⟩

theorem every_class (p : Plan V) {m : ℕ} {u : ℝ} (edge : m*u = 2)
    (g : grid p u m) {y : ℝ} (hy : wave y m = -1) :
    ∃ i, cos ((p.B i).t*u) = cos y := by
  have h := grid_pins p edge g
  have hm : 0 < m := Nat.pos_of_ne_zero (by intro e; simp [e] at edge)
  have ne : u ≠ 0 := by intro e; simp [e] at edge
  have w := projected p h hm g y
  obtain ⟨i,_,a⟩ := Finset.exists_ne_zero_of_sum_ne_zero (w.trans_ne ne)
  refine ⟨i,?_⟩
  by_contra r
  rw [orthogonal (root_of_pin _ (rigidity p h i) edge) hy r,mul_zero] at a
  exact a rfl


def fringe (y : ℝ) (i : ℕ) := sin (2*(i*y)-y)

theorem fringe_diff (y : ℝ) (i : ℕ) :
    fringe y (i+1) - fringe y i = 2*sin y * (2*(wave y i * wave y i) - 1) := by
  unfold fringe wave
  rw [Nat.cast_succ,show 2*((i+1:ℝ)*y)-y=2*(i*y)+y by ring,sin_add,sin_sub,cos_two_mul]
  ring

theorem self_overlap {m : ℕ} {y : ℝ} (b : wave y m = -1) (nz : sin y ≠ 0) :
    overlap y y m = m/2 := by
  have v : sin (m*y) = 0 := sin_eq_zero_iff_cos_eq.mpr (Or.inr b)
  have endSame : fringe y m = fringe y 0 := by
    unfold fringe
    unfold wave at b
    simp only [sin_sub,sin_two_mul,cos_two_mul,v,b,Nat.cast_zero,zero_mul,sin_zero,cos_zero]
    ring
  have e : 2*sin y * (2 * overlap y y m - m) = 0 := by
    have h := Finset.sum_range_sub (fringe y) m
    simp only [fringe_diff,← Finset.mul_sum,Finset.sum_sub_distrib,Finset.sum_const,
      Finset.card_range,nsmul_eq_mul,mul_one,endSame,sub_self] at h
    exact h
  have r := (mul_eq_zero.mp e).resolve_left (mul_ne_zero (by norm_num) nz)
  linarith

theorem same_wave {x y : ℝ} (a : cos x = cos y) (i : ℕ) : wave x i = wave y i := by
  induction i using Nat.twoStepInduction with
  | zero => simp [wave]
  | one => simp [wave,a]
  | more n u v =>
    have e := wave_diff x n
    rw [loss,a,v,u] at e
    have h := wave_diff y n
    rw [loss] at h
    linarith

def classMass (p : Plan V) (u y : ℝ) :=
  ∑ i, if cos ((p.B i).t*u) = cos y then p.w i else 0

theorem class_identity (p : Plan V) {m : ℕ} {u : ℝ} (edge : m*u = 2)
    (g : grid p u m) {y : ℝ} (hy : wave y m = -1) (nz : sin y ≠ 0) :
    classMass p u y * loss y * (m/2) = u := by
  have h := grid_pins p edge g
  have hm : 0 < m := Nat.pos_of_ne_zero (by intro e; simp [e] at edge)
  refine Eq.trans ?_ (projected p h hm g y)
  simp only [classMass,Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  by_cases a : cos ((p.B i).t*u) = cos y
  · have d : overlap ((p.B i).t*u) y m = overlap y y m := by
      simp only [overlap,same_wave a]
    rw [ite_eq_left a,d,self_overlap hy nz,loss,loss,a]
  · rw [ite_eq_right a,zero_mul,zero_mul,
      orthogonal (root_of_pin _ (rigidity p h i) edge) hy a,mul_zero]


def theta (N j : ℕ) := ((2*j+1:ℝ)*π)/(2*N)
def calibrated (p : Plan V) (N : ℕ) := grid p (1/N) (2*N)

theorem ends {N : ℕ} (hn : 0 < N) : (↑(2*N:ℕ):ℝ)*(1/N) = 2 := by
  push_cast
  field_simp

theorem theta_root {N : ℕ} (hn : 0 < N) (j : ℕ) : wave (theta N j) (2*N) = -1 := by
  apply cos_eq_neg_one_iff.mpr
  refine ⟨j,?_⟩
  unfold theta
  push_cast
  field_simp
  ring

theorem theta_limits {N j : ℕ} (hj : j < N) : 0 < theta N j ∧ theta N j < π := by
  have h : 0 < N := by omega
  unfold theta
  refine ⟨by positivity,(div_lt_iff₀ (by positivity)).mpr ?_⟩
  have g : (j:ℝ)+1 ≤ N := by exact_mod_cast hj
  nlinarith [Real.pi_pos]

theorem loss_half (x : ℝ) : loss x = 2*(sin (x/2))^2 := by
  have a := cos_two_mul (x/2)
  rw [mul_div_cancel₀ _ (by norm_num : (2:ℝ) ≠ 0)] at a
  unfold loss
  linarith [sin_sq_add_cos_sq (x/2)]

/-- The total weight of each folded class is forced. At j the odd
    frequency index is 2j+1. The half-angle is (2j+1)π/(4N). -/
theorem required_weight (p : Plan V) {N j : ℕ} (g : calibrated p N) (hj : j < N) :
    classMass p (1/N) (theta N j) = 1/(2*(N:ℝ)^2*(sin (theta N j/2))^2) := by
  have n : 0 < N := by omega
  obtain ⟨a,b⟩ := theta_limits hj
  have e := class_identity p (ends n) g (theta_root n j) (sin_pos_of_pos_of_lt_pi a b).ne'
  rw [loss_half] at e
  push_cast at e
  have w : 0 < sin (theta N j/2) :=
    sin_pos_of_pos_of_lt_pi (by positivity) (by linarith)
  apply (eq_div_iff (by positivity)).mpr
  have v := congrArg (fun x : ℝ => x * N) e
  simp only [one_div,inv_mul_cancel₀ (show (N:ℝ) ≠ 0 by positivity)] at v
  rw [one_div]
  linarith

theorem min_angle {x y : ℝ} (hx : 0 ≤ x) (hy : y < π) (e : cos x = cos y) : y ≤ x := by
  by_contra! z
  exact (Real.strictAntiOn_cos ⟨hx,(z.trans hy).le⟩ ⟨hx.trans z.le,hy.le⟩ z).ne e.symm

/-- No calibrated plan on 2N+1 points can have all its delays shorter
    than (2N-1)π/2. -/
theorem longest (p : Plan V) {N : ℕ} (hn : 0 < N) (g : calibrated p N) :
    ∃ i, ((2*N-1:ℝ)*π)/2 ≤ (p.B i).t := by
  have r : N-1 < N := by omega
  obtain ⟨i,e⟩ := every_class p (ends hn) g (theta_root hn (N-1))
  have a := min_angle (mul_nonneg (p.B i).delay (by positivity)) (theta_limits r).2 e
  refine ⟨i,?_⟩
  unfold theta at a
  rw [Nat.cast_sub (by omega : 1 ≤ N),Nat.cast_one] at a
  field_simp at a
  linarith


theorem distinct {j k N : ℕ} (a : j < N) (b : k < N)
    (e : cos (theta N j) = cos (theta N k)) : j = k := by
  obtain ⟨u,v⟩ := theta_limits a
  obtain ⟨r,s⟩ := theta_limits b
  have eq := Real.strictAntiOn_cos.injOn ⟨u.le,v.le⟩ ⟨r.le,s.le⟩ e
  unfold theta at eq
  have n : 0 < N := by omega
  field_simp at eq
  have h : (j:ℝ) = k := by linarith
  exact_mod_cast h

def least (j : ℕ) := (2*j+1:ℝ)*π/2

theorem one_cost (b : Branch) (N : ℕ) :
    ∑ j ∈ Finset.range N, (if cos (b.t*(1/N)) = cos (theta N j) then least j else 0)
      ≤ b.t := by
  by_cases h : ∃ j < N, cos (b.t*(1/N)) = cos (theta N j)
  · obtain ⟨j,hj,e⟩ := h
    have a := min_angle (mul_nonneg b.delay (by positivity)) (theta_limits hj).2 e
    rw [Finset.sum_eq_single_of_mem j (Finset.mem_range.mpr hj),ite_eq_left e]
    · have n : 0 < N := by omega
      unfold theta at a
      unfold least
      field_simp at a
      linarith
    · intro k hk ne
      exact ite_eq_right (fun p => ne (distinct (Finset.mem_range.mp hk) hj (p.symm.trans e)))
  · push Not at h
    rw [Finset.sum_eq_zero (fun i hi => ite_eq_right (h i (Finset.mem_range.mp hi)))]
    exact b.delay

/-- Lower bound with the exact coefficient of every delay class.
    It coincides with the cost of choosing shortest representatives. -/
theorem minimum_mean (p : Plan V) {N : ℕ} (g : calibrated p N) :
    ∑ j ∈ Finset.range N, (1/(2*(N:ℝ)^2*(sin (theta N j/2))^2)) * least j ≤ cost p := by
  trans ∑ j ∈ Finset.range N, classMass p (1/N) (theta N j) * least j
  · exact le_of_eq (Finset.sum_congr rfl (fun j hj => by
      rw [required_weight p g (Finset.mem_range.mp hj)]))
  simp only [classMass,Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_le_sum
  intro i _
  have a := mul_le_mul_of_nonneg_left (one_cost (p.B i) N) (p.positive i).le
  simpa only [Finset.mul_sum,mul_ite,ite_mul,zero_mul,mul_zero] using a


theorem branch_count (p : Plan V) {N : ℕ} (hn : 0 < N) (g : calibrated p N) :
    N ≤ Fintype.card V := by
  have a (j : Fin N) := every_class p (ends hn) g (theta_root hn j.val)
  let f (j : Fin N) := (a j).choose
  have e (j : Fin N) : cos ((p.B (f j)).t*(1/N)) = cos (theta N j.val) :=
    (a j).choose_spec
  have inj : Function.Injective f := by
    intro i j eq
    apply Fin.ext
    apply distinct i.isLt j.isLt
    rw [← e i,← e j,eq]
  simpa using Fintype.card_le_of_injective _ inj


/- Converse by telescoping over frequency instead of sample number. -/
def weight (N j : ℕ) := 1/(2*(N:ℝ)^2*(sin (theta N j/2))^2)
def series (N n : ℕ) := ∑ j ∈ Finset.range N, weight N j * wave (theta N j) n

theorem uniform_moment {N j : ℕ} (hj : j < N) :
    weight N j * loss (theta N j) = 1/(N:ℝ)^2 := by
  obtain ⟨a,b⟩ := theta_limits hj
  have h : 0 < N := by omega
  have w : 0 < sin (theta N j/2) :=
    sin_pos_of_pos_of_lt_pi (by positivity) (by linarith)
  rw [weight,loss_half]
  field_simp

theorem wave_cancel {N n : ℕ} (hp : 0 < n) (hs : n < 2*N) :
    ∑ j ∈ Finset.range N, wave (theta N j) n = 0 := by
  have hn : 0 < N := by omega
  let x : ℝ := (n:ℝ)*π/(2*N)
  have a : 0 < x := by unfold x; positivity
  have b : x < π := by
    unfold x
    apply (div_lt_iff₀ (by positivity)).mpr
    have t : (n:ℝ) < 2*N := by exact_mod_cast hs
    nlinarith [Real.pi_pos]
  let v (j : ℕ) := sin (2*j*x)
  have diffV (j : ℕ) : v (j+1) - v j = 2*sin x * wave (theta N j) n := by
    have e : (n:ℝ)*theta N j = (2*j+1)*x := by unfold theta x; ring
    unfold v wave
    rw [e,Nat.cast_succ,show 2*((j:ℝ)+1)*x=(2*j+1)*x+x by ring,
      show 2*j*x=(2*j+1)*x-x by ring,sin_add,sin_sub]
    ring
  have endV : v N = v 0 := by
    have e : 2*N*x = (n:ℝ)*π := by unfold x; field_simp
    unfold v
    rw [e,Real.sin_nat_mul_pi]
    simp
  have c := Finset.sum_range_sub v N
  simp only [diffV,←Finset.mul_sum,endV,sub_self] at c
  exact (mul_eq_zero.mp c).resolve_left
    (mul_ne_zero (by norm_num) (sin_pos_of_pos_of_lt_pi a b).ne')

theorem series_first {N : ℕ} (hn : 0 < N) : series N 0 - series N 1 = 1/N := by
  rw [series,series,←Finset.sum_sub_distrib]
  have e (j : ℕ) (hj : j ∈ Finset.range N) :
      weight N j * wave (theta N j) 0 - weight N j * wave (theta N j) 1 = 1/(N:ℝ)^2 := by
    rw [←mul_sub]
    simpa [wave,loss] using uniform_moment (Finset.mem_range.mp hj)
  rw [Finset.sum_eq_card_nsmul e,Finset.card_range,nsmul_eq_mul]
  field_simp

theorem series_diff {N n : ℕ} (h : n+1 < 2*N) :
    series N (n+1) - series N (n+2) = series N n - series N (n+1) := by
  have e (j : ℕ) (hj : j ∈ Finset.range N) :
      2*(weight N j * wave (theta N j) (n+1)) - weight N j * wave (theta N j) (n+2) -
        weight N j * wave (theta N j) n = (2/(N:ℝ)^2) * wave (theta N j) (n+1) := by
    have a := uniform_moment (Finset.mem_range.mp hj)
    have b := wave_diff (theta N j) n
    have r := congrArg (fun x => weight N j * x) b
    rw [←mul_assoc,a] at r
    rw [show (2/(N:ℝ)^2) = 2*(1/N^2) by ring,mul_assoc 2 (1/(N:ℝ)^2),r]
    ring
  have d := Finset.sum_congr rfl e
  simp only [Finset.sum_sub_distrib,←Finset.mul_sum,wave_cancel (Nat.succ_pos n) h,
    mul_zero] at d
  unfold series
  linarith


theorem linear_series {N : ℕ} (hn : 0 < N) (n : ℕ) (small : n ≤ 2*N) :
    series N 0 - series N n = n * (1/N) := by
  have e (i : ℕ) (hi : i < 2*N) : series N i - series N (i+1) = 1/N := by
    induction i with
    | zero => exact series_first hn
    | succ m ih => exact (series_diff hi).trans (ih (by omega))
  have h := Finset.sum_eq_card_nsmul (s:=Finset.range n)
    (fun i hi => e i ((Finset.mem_range.mp hi).trans_le small))
  rw [Finset.sum_range_sub',Finset.card_range,nsmul_eq_mul] at h
  exact h

theorem series_zero {N : ℕ} (hn : 0 < N) : series N 0 = 1 := by
  have a : series N (2*N) = -series N 0 := by
    rw [series,series,← Finset.sum_neg_distrib]
    apply Finset.sum_congr rfl
    intro j _
    rw [theta_root hn]
    simp [wave]
  have e := linear_series hn (2*N) le_rfl
  rw [a,ends hn] at e
  linarith

theorem sum_weights {N : ℕ} (hn : 0 < N) : ∑ j : Fin N, weight N j.val = 1 := by
  rw [Fin.sum_univ_eq_sum_range]
  simpa [series,wave] using series_zero hn

theorem weight_pos {N j : ℕ} (hj : j < N) : 0 < weight N j := by
  obtain ⟨a,b⟩ := theta_limits hj
  have n : 0 < N := by omega
  have w : 0 < sin (theta N j/2) :=
    sin_pos_of_pos_of_lt_pi (by positivity) (by linarith)
  unfold weight
  positivity

def shortest (j : ℕ) : Branch where
  c := 0
  a := 1
  t := least j
  phase := -least j
  amp := zero_le_one
  delay := by unfold least; positivity
  bound := by simp

def optimal (N : ℕ) (hn : 0 < N) : Plan (Fin N) where
  B j := shortest j.val
  w j := weight N j.val
  positive j := weight_pos j.isLt
  total := sum_weights hn

theorem shortest_response (N j n : ℕ) :
    f (shortest j) (1 - n*(1/N)) = wave (theta N j) n := by
  simp only [f,shortest,least,zero_add,one_mul,wave,theta]
  rw [←cos_neg]
  congr 1
  ring

theorem works {N : ℕ} (hn : 0 < N) : calibrated (optimal N hn) N := by
  intro n h
  simp only [F,optimal,shortest_response]
  rw [Fin.sum_univ_eq_sum_range (fun j => weight N j * wave (theta N j) n)]
  change series N n = _
  linarith [linear_series hn n h,series_zero hn]

theorem cost_optimal (p : Plan V) {N : ℕ} (hn : 0 < N) (g : calibrated p N) :
    cost (optimal N hn) ≤ cost p := by
  simp only [cost,optimal,shortest]
  rw [Fin.sum_univ_eq_sum_range (fun j => weight N j * least j)]
  exact minimum_mean p g

theorem delay_optimal (p : Plan V) {N : ℕ} (hn : 0 < N) (g : calibrated p N) :
    ∃ i, ∀ j, ((optimal N hn).B j).t ≤ (p.B i).t := by
  obtain ⟨i,h⟩ := longest p hn g
  refine ⟨i,?_⟩
  intro j
  apply le_trans _ h
  change least j.val ≤ _
  unfold least
  have a : (j.val:ℝ) + 1 ≤ N := by exact_mod_cast j.isLt
  nlinarith [Real.pi_pos]


/-- This is the calibration hypothesis of Threshold.lean after
    unfolding its definitions. It applies also to longer aliases. -/
theorem for_threshold (p : Plan V) {N : ℕ} (hn : 0 < N) (g : calibrated p N) :
    ∀ j : ℕ, j ≤ 2*N → ∑ i, p.w i * cos ((p.B i).t*j/N) = 1 - (j:ℝ)/N := by
  intro j hj
  have h := grid_pins p (ends hn) g
  have e := grid_wave p h g j hj
  rw [show (j:ℝ)/N = j*(1/N) by ring,←e]
  apply Finset.sum_congr rfl
  intro i _
  unfold wave
  congr 2
  ring

/-- A single plan realizes all three optima against every calibrated
    finite competitor, including competitors with a different number
    of branches, different amplitudes, offsets or phases. -/
theorem simultaneous (p : Plan V) {N : ℕ} (hn : 0 < N) (g : calibrated p N) :
    calibrated (optimal N hn) N ∧
    Fintype.card (Fin N) ≤ Fintype.card V ∧ cost (optimal N hn) ≤ cost p ∧
    ∃ i, ∀ j, ((optimal N hn).B j).t ≤ (p.B i).t := by
  rw [Fintype.card_fin]
  exact ⟨works hn,branch_count p hn g,cost_optimal p hn g,delay_optimal p hn g⟩

end
end Clock355
#print axioms Clock355.low
#print axioms Clock355.high
#print axioms Clock355.gap
#print axioms Clock355.lock
#print axioms Clock355.extreme
#print axioms Clock355.rigidity
#print axioms Clock355.near_right
#print axioms Clock355.frequency
#print axioms Clock355.loss_nonneg
#print axioms Clock355.loss_small
#print axioms Clock355.drop_eq
#print axioms Clock355.drop_exact
#print axioms Clock355.quadratic
#print axioms Clock355.exact_moment
#print axioms Clock355.one_point
#print axioms Clock355.double_loss
#print axioms Clock355.negative_or_zero
#print axioms Clock355.two_points
#print axioms Clock355.score_bounds
#print axioms Clock355.gain
#print axioms Clock355.step_pos
#print axioms Clock355.step_next
#print axioms Clock355.budget
#print axioms Clock355.mean_budget
#print axioms Clock355.dyadic
#print axioms Clock355.loss_shift
#print axioms Clock355.robust_branch
#print axioms Clock355.robust_plan
#print axioms Clock355.stable_drop
#print axioms Clock355.stable_dyadic
#print axioms Clock355.no_identity
#print axioms Clock355.phase_error
#print axioms Clock355.short_phase
#print axioms Clock355.short_branch
#print axioms Clock355.short_plan
#print axioms Clock355.stable_max
#print axioms Clock355.diff
#print axioms Clock355.orthogonal
#print axioms Clock355.grid_wave
#print axioms Clock355.wave_diff
#print axioms Clock355.grid_diff
#print axioms Clock355.projected
#print axioms Clock355.root_of_pin
#print axioms Clock355.grid_pins
#print axioms Clock355.every_class
#print axioms Clock355.fringe_diff
#print axioms Clock355.self_overlap
#print axioms Clock355.same_wave
#print axioms Clock355.class_identity
#print axioms Clock355.ends
#print axioms Clock355.theta_root
#print axioms Clock355.theta_limits
#print axioms Clock355.loss_half
#print axioms Clock355.required_weight
#print axioms Clock355.min_angle
#print axioms Clock355.longest
#print axioms Clock355.distinct
#print axioms Clock355.one_cost
#print axioms Clock355.minimum_mean
#print axioms Clock355.branch_count
#print axioms Clock355.uniform_moment
#print axioms Clock355.wave_cancel
#print axioms Clock355.series_first
#print axioms Clock355.series_diff
#print axioms Clock355.linear_series
#print axioms Clock355.series_zero
#print axioms Clock355.sum_weights
#print axioms Clock355.weight_pos
#print axioms Clock355.shortest_response
#print axioms Clock355.works
#print axioms Clock355.cost_optimal
#print axioms Clock355.delay_optimal
#print axioms Clock355.for_threshold
#print axioms Clock355.simultaneous
