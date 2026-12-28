import Trial
import Envelope

/-! A changed mode distribution and a deliberately correlated target.
The apparatus, independence of mode selection and interpretation of tree
nodes remain physical premises. Scores are recorded in half units. -/
namespace Plan362
open Trial361 Path361
noncomputable section
set_option maxHeartbeats 800000

variable {I : Type} [Fintype I]

theorem shared {E F : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [NormedAddCommGroup F] [InnerProductSpace ℝ F]
    (x : I → Paths E) (y : I → Paths F) (A B : I → Bool → Bool)
    (w : I → ℝ) (pos : ∀ i, 0 ≤ w i) (tot : ∑ i, w i = 1) :
    (4689:ℝ)/100000 ≤ 19/20 * (256/625 * (∑ i, w i * loss (x i) (y i) (A i) (B i)) +
       9/50 * (∑ i, w i * ((x i).err+(y i).err))) := by
  let r : ℝ := Real.sqrt (3/4)
  have hr : r^2 = 3/4 := Real.sq_sqrt (by norm_num)
  have pr : 0 ≤ r := Real.sqrt_nonneg _
  have up : r ≤ 225/256 := by nlinarith only [hr]
  have low : 86602/100000 ≤ r := by nlinarith only [hr,pr]
  have h := mixed x y A B w pos tot (m:=1/2) (r:=r)
    (by norm_num) (by norm_num) (by linarith)
  have d : 0 ≤ ∑ i, w i * ((x i).err+(y i).err) :=
    Finset.sum_nonneg fun i _ => mul_nonneg (pos i) (by unfold Paths.err; positivity)
  linarith only [h,hr,low,mul_le_mul_of_nonneg_right up d]

theorem independent {q d : ℝ} (hq : q ≤ Real.sqrt (1/2)) (hd : 0 ≤ d) :
    (4689:ℝ)/100000 ≤ 19/20 * (128/625 * (1-q) + 9/50 * d) := by
  have ub : Real.sqrt (1/2) ≤ 71/100 := by
    nlinarith only [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 1/2)]
  linarith only [hq,hd,ub]

theorem target :
    (128:ℝ)/625 * (1-17/13 * Real.sqrt (1/2)) + 9/50 * (1/13) ≤ 293/10000 := by
  have lo : (7071:ℝ)/10000 ≤ Real.sqrt (1/2) := by
    nlinarith only [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 1/2),
      Real.sqrt_nonneg (1/2)]
  linarith only [lo]

def factor (z m : ℝ) := 1+(z-1)*m

theorem local_bound {p : I → ℝ} {y : I → ℕ} (pos : ∀ i, 0 ≤ p i)
    (tot : ∑ i, p i = 1) (size : ∀ i, y i ≤ 2) {z m r : ℝ}
    (h : (z-1)*mean p y ≤ (z-1)*m) (hr : r^2=z) :
    ∑ i, p i*r^(y i) ≤ factor z m := by
  have hsum := Finset.sum_le_sum (s:=Finset.univ) fun i _ =>
    mul_le_mul_of_nonneg_left (chord r (y i) (size i)) (pos i)
  apply hsum.trans
  have eq : (∑ i, p i * (1+(r^2-1)*((y i : ℝ)/2))) =
      1 + (z-1)*mean p y := by
    rw [mean,hr,Finset.mul_sum]
    conv_rhs => lhs; rw [← tot]
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [eq]
  exact add_le_add_right h _

inductive Tail (I : Type) [Fintype I] (t : ℕ) (z m : ℝ) : ℕ → ℕ → ℝ → Prop where
  | stop (k : ℕ) (s : ℝ) (cert : (Real.sqrt z)^t*s ≤ (Real.sqrt z)^k) :
      Tail I t z m 0 k s
  | step {n k : ℕ} (p : I → ℝ) (y : I → ℕ) (u : I → ℝ)
      (pos : ∀ i, 0 ≤ p i) (total : ∑ i, p i = 1) (size : ∀ i, y i ≤ 2)
      (h : (z-1)*mean p y ≤ (z-1)*m)
      (children : ∀ i, Tail I t z m n (k+y i) (u i)) :
      Tail I t z m (n+1) k (∑ i, p i * u i)

theorem lower_flag (k : ℕ) (m : ℝ) :
    Tail I 720 (4/5) m 0 k (if k ≤ 720 then 1 else 0) := by
  apply Tail.stop
  split
  · rename_i h
    rw [mul_one]
    exact pow_le_pow_of_le_one (by positivity)
      (by nlinarith only [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 4/5)]) h
  · rw [mul_zero]; positivity

theorem upper_flag (k : ℕ) (m : ℝ) :
    Tail I 720 (13/10) m 0 k (if 720 < k then 1 else 0) := by
  apply Tail.stop
  split
  · rename_i h
    rw [mul_one]
    apply pow_le_pow_right₀ _ h.le
    nlinarith only [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 13/10),Real.sqrt_nonneg (13/10)]
  · rw [mul_zero]; positivity

theorem adaptive_tail {t : ℕ} {z m s : ℝ} {n k : ℕ} (tree : Tail I t z m n k s)
    (hz : 0 < z) (hm : 0 ≤ factor z m) :
    (Real.sqrt z)^t*s ≤ (factor z m)^n*(Real.sqrt z)^k := by
  induction tree with
  | stop k s cert => simpa only [pow_zero,one_mul] using cert
  | @step n k p y u pos total size h _ ih =>
    let r := Real.sqrt z
    have sub (i : I) : r^t*(p i*u i) ≤
        ((factor z m)^n*r^k)*(p i*r^(y i)) := by
      have h0 := mul_le_mul_of_nonneg_left (ih i) (pos i)
      rw [pow_add] at h0
      unfold r
      linarith only [h0]
    calc
      _ = ∑ i, r^t*(p i*u i) := Finset.mul_sum _ _ _
      _ ≤ ∑ i, ((factor z m)^n*r^k) * (p i*r^(y i)) :=
        Finset.sum_le_sum (fun i _ => sub i)
      _ = ((factor z m)^n*r^k) * (∑ i, p i*r^(y i)) := (Finset.mul_sum _ _ _).symm
      _ ≤ ((factor z m)^n*r^k)*factor z m :=
        mul_le_mul_of_nonneg_left (local_bound pos total size h (Real.sq_sqrt hz.le))
          (mul_nonneg (pow_nonneg hm _) (pow_nonneg (Real.sqrt_nonneg _) _))
      _ = _ := by rw [pow_succ]; unfold r; ring

theorem chance {z m s : ℝ} (tree : Tail I 720 z m 9600 0 s)
    (hz : 0 < z) (hm : 0 ≤ factor z m) :
    s ≤ (factor z m)^9600 / z^360 := by
  have h := adaptive_tail tree hz hm
  rw [show (720:ℕ)=2*360 from rfl,pow_mul, Real.sq_sqrt hz.le,pow_zero,mul_one] at h
  exact (le_div_iff₀ (by positivity)).mpr (by rw [mul_comm]; exact h)

theorem sound {s : ℝ} (tree : Tail I 720 (4/5) (4689/100000) 9600 0 s) :
    s < 41/1000000 := by
  have pos : 0 ≤ factor (4/5) (4689/100000) := by unfold factor; norm_num
  have blockA : (factor (4/5) (4689/100000))^80 ≤ (4/5:ℝ)^3*(9192/10000) := by
    unfold factor
    norm_num
  exact chunk (m:=80) (k:=3) (n:=120) (chance tree (by norm_num) pos)
    pos (by norm_num) blockA (by norm_num)

theorem power {s : ℝ} (tree : Tail I 720 (13/10) (293/10000) 9600 0 s) :
    s < 31/1000000 := by
  have pos : 0 ≤ factor (13/10) (293/10000) := by unfold factor; norm_num
  have blockB : (factor (13/10) (293/10000))^80 ≤ (13/10:ℝ)^3*(917/1000) := by
    unfold factor
    norm_num
  exact chunk (m:=80) (k:=3) (n:=120) (chance tree (by norm_num) pos)
    pos (by norm_num) blockB (by norm_num)


theorem floor_quantum {q d : ℝ}
    (h : (256*q+225*(1-d))^2 ≤ 116161 + 57600*Real.sqrt 2) :
    (277:ℝ)/10000 ≤ 19/20 * (128/625*(1-q)+9/50*d) := by
  have ub : Real.sqrt 2 ≤ 141422/100000 := by
    nlinarith only [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
  have k : 256*q+225*(1-d) ≤ 44455/100 := by
    nlinarith only [h,ub]
  linarith only [k]

theorem excess_flag (k : ℕ) (m : ℝ) :
    Tail I 384 (7/10) m 0 k (if k ≤ 384 then 1 else 0) := by
  apply Tail.stop
  split
  · rename_i h
    rw [mul_one]
    exact pow_le_pow_of_le_one (by positivity)
      (by nlinarith only [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 7/10)]) h
  · rw [mul_zero]; positivity

theorem excess {s : ℝ} (tree : Tail I 384 (7/10) (277/10000) 9600 0 s) :
    s < 9/1000000 := by
  have pos : 0 ≤ factor (7/10) (277/10000) := by unfold factor; norm_num
  have h := adaptive_tail tree (by norm_num) pos
  rw [show (384:ℕ)=2*192 from rfl,pow_mul, Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 7/10),
       pow_zero,mul_one] at h
  have rat : s ≤ (factor (7/10) (277/10000))^9600 / (7/10)^192 :=
    (le_div_iff₀ (by positivity)).mpr (by rw [mul_comm]; exact h)
  have blockC : (factor (7/10) (277/10000))^50 ≤ (7/10:ℝ)^1*(94125/100000) := by
    unfold factor
    norm_num
  exact chunk (m:=50) (k:=1) (n:=192) rat pos (by norm_num) blockC (by norm_num)

theorem protected_quantum {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (r : Envelope362.Signs E) (x y z t : E)
    (total : ‖x‖^2 + ‖y‖^2 + ‖z‖^2 + ‖t‖^2 = 1) :
    (277:ℝ)/10000 ≤ 19/20 * (128/625*(1-Envelope362.score r x y z t) +
      9/50*(1-Envelope362.visibility x y z t)) := by
  apply floor_quantum
  rw [sub_sub_cancel]
  exact Envelope362.for_trial r x y z t total

end
end Plan362

#print axioms Plan362.shared
#print axioms Plan362.independent
#print axioms Plan362.target
#print axioms Plan362.local_bound
#print axioms Plan362.lower_flag
#print axioms Plan362.upper_flag
#print axioms Plan362.adaptive_tail
#print axioms Plan362.chance
#print axioms Plan362.sound
#print axioms Plan362.power
#print axioms Plan362.floor_quantum
#print axioms Plan362.excess_flag
#print axioms Plan362.excess
#print axioms Plan362.protected_quantum
