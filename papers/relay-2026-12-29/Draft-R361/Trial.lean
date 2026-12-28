import Path
import Reserve

/-! R361. A conditional false rejection theorem for a finite, adaptive tree.
Each branch score counts half-units, so two means a full point.
The path interpretation, isolated instruments, block dephasing and energy
operator are physical hypotheses. Each node can have a different experiment. -/

namespace Trial361
noncomputable section
open Path361

variable {I : Type} [Fintype I]

def mean (p : I → ℝ) (y : I → ℕ) : ℝ := ∑ i, p i * ((y i : ℝ)/2)

def protectedMean (s : ℝ) : Prop :=
  ∃ (n d : ℕ) (x y : Fin n → Paths (EuclideanSpace ℝ (Fin d)))
    (A B : Fin n → Bool → Bool) (w : Fin n → ℝ)
    (g e a bad : ℝ), (∀ i, 0 ≤ w i) ∧ (∑ i, w i) = 1 ∧
    0 < g ∧ g*(1-a) ≤ e ∧ 20*e ≤ g ∧ a ≤ 1 ∧ 0 ≤ bad ∧
    s ≥ a*(9/64*(∑ i, w i * loss (x i) (y i) (A i) (B i)) +
      5/16*(∑ i, w i * ((x i).err + (y i).err))) + (1-a)*bad

theorem node_bound {s : ℝ} (h : protectedMean s) : 171/6400 ≤ s := by
  obtain ⟨n,d,x,y,A,B,w,g,e,a,bad,pos,tot,hg,he,hc,ha,hb,cost⟩ := h
  apply le_trans _ cost
  apply Reserve361.average (Reserve361.gap hg he hc) ha _ hb
  have f (i : Fin n) :
      9/320*w i ≤ 9/64*(w i * loss (x i) (y i) (A i) (B i)) +
        5/16*(w i * ((x i).err + (y i).err)) := by
    have low := mul_le_mul_of_nonneg_left (one_fifth (x i) (y i) (A i) (B i)) (pos i)
    have h0 : 0 ≤ (x i).err + (y i).err := by unfold Paths.err; positivity
    linarith only [low,mul_nonneg (pos i) h0]
  have hsum := Finset.sum_le_sum (s:=Finset.univ) (fun i _ => f i)
  rw [← Finset.mul_sum,tot,mul_one,Finset.sum_add_distrib,
      ← Finset.mul_sum,← Finset.mul_sum] at hsum
  exact hsum

theorem chord (r : ℝ) (k : ℕ) (h : k ≤ 2) :
    r^k ≤ 1 + (r^2-1)*((k:ℝ)/2) := by
  interval_cases k <;> norm_num
  nlinarith [sq_nonneg (r-1)]

theorem local_factor {p : I → ℝ} {y : I → ℕ} (pos : ∀ i, 0 ≤ p i)
    (total : ∑ i, p i = 1) (size : ∀ i, y i ≤ 2) (h : protectedMean (mean p y))
    {r : ℝ} (r2 : r^2 = 7/8) :
    (∑ i, p i * r^(y i)) ≤ 1 + (7/8-1)*(171/6400) := by
  have hsum := Finset.sum_le_sum (s:=Finset.univ) (fun i _ =>
    mul_le_mul_of_nonneg_left (chord r (y i) (size i)) (pos i))
  apply hsum.trans
  have eq : (∑ i, p i * (1+(r^2-1)*((y i : ℝ)/2))) =
      1 + (7/8-1)*mean p y := by
    rw [mean,r2,Finset.mul_sum]
    conv_rhs => lhs; rw [← total]
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [eq]
  linarith only [node_bound h]

inductive Achieves (I : Type) [Fintype I] (target : ℕ) : ℕ → ℕ → ℝ → Prop where
  | stop (k : ℕ) : Achieves I target 0 k (if k ≤ target then 1 else 0)
  | step {n k : ℕ} (p : I → ℝ) (y : I → ℕ) (u : I → ℝ)
      (pos : ∀ i, 0 ≤ p i) (total : ∑ i, p i = 1) (size : ∀ i, y i ≤ 2)
      (h : protectedMean (mean p y))
      (children : ∀ i, Achieves I target n (k+y i) (u i)) :
      Achieves I target (n+1) k (∑ i, p i * u i)

def multiplier : ℝ := 1 + (7/8-1)*(171/6400)

theorem adaptive {t n k : ℕ} {s r : ℝ} (tree : Achieves I t n k s)
    (pr : 0 < r) (r2 : r^2 = 7/8) :
    r^t * s ≤ multiplier^n * r^k := by
  have small : r ≤ 1 := by nlinarith
  have mm : 0 < multiplier := by unfold multiplier; norm_num
  induction tree with
  | stop k =>
    simp only [pow_zero,one_mul]
    split
    · rename_i h
      rw [mul_one]
      exact pow_le_pow_of_le_one pr.le small h
    · rw [mul_zero]; positivity
  | @step n k p y u pos total size h _ ih =>
    have sub (i : I) : r^t * (p i * u i) ≤
        (multiplier^n*r^k) * (p i * r^(y i)) := by
      have h0 := mul_le_mul_of_nonneg_left (ih i) (pos i)
      rw [pow_add] at h0
      linarith only [h0]
    calc
      _ = ∑ i, r^t*(p i*u i) := Finset.mul_sum _ _ _
      _ ≤ ∑ i, (multiplier^n*r^k) * (p i * r^(y i)) :=
        Finset.sum_le_sum (fun i _ => sub i)
      _ = (multiplier^n*r^k) * (∑ i, p i*r^(y i)) := (Finset.mul_sum _ _ _).symm
      _ ≤ (multiplier^n*r^k) * multiplier :=
        mul_le_mul_of_nonneg_left (local_factor pos total size h r2) (by positivity)
      _ = _ := by rw [pow_succ]; ring

theorem risk {n t : ℕ} {s : ℝ} (tree : Achieves I (2*t) n 0 s) :
    s ≤ multiplier^n / (7/8)^t := by
  have h := adaptive tree (r:=Real.sqrt (7/8)) (by positivity)
    (Real.sq_sqrt (by norm_num))
  rw [pow_mul,Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 7/8),pow_zero,mul_one] at h
  exact (le_div_iff₀ (by positivity)).mpr (by rw [mul_comm]; exact h)

theorem block : multiplier^2000 ≤ (7/8:ℝ)^47 * (6605/10000) := by
  have pos : 0 ≤ multiplier := by unfold multiplier; norm_num
  have h₁ : multiplier^20 ≤ 9352806171/10000000000 := by
    unfold multiplier
    norm_num
  have h₂ : multiplier^200 ≤ 2560880687/5000000000 := by
    rw [show (200:ℕ) = 20*10 from rfl, pow_mul]
    exact (pow_le_pow_left₀ (by positivity) h₁ 10).trans (by norm_num)
  rw [show (2000:ℕ) = 200*10 from rfl,pow_mul]
  exact (pow_le_pow_left₀ (by positivity) h₂ 10).trans (by norm_num)

theorem divide {s a b c d : ℝ} (h : s ≤ a/b) (hp : 0 < b)
    (u : a ≤ b*c) (v : c < d) : s < d := by
  exact lt_of_le_of_lt h ((div_lt_iff₀ hp).mpr
    (lt_of_le_of_lt u (by rw [mul_comm d]; exact mul_lt_mul_of_pos_left v hp)))

theorem chunk {s a b c d : ℝ} {m k n : ℕ}
    (h : s ≤ a^(m*n)/b^(k*n)) (ap : 0 ≤ a) (bp : 0 < b)
    (one : a^m ≤ b^k*c) (small : c^n < d) : s < d := by
  have bnd := pow_le_pow_left₀ (pow_nonneg ap m) one n
  rw [← pow_mul,mul_pow,← pow_mul] at bnd
  exact divide h (pow_pos bp _) bnd small

theorem controlled_trial {s : ℝ} (tree : Achieves I 2256 48000 0 s) :
    s < 48/1000000 := by
  have pos : 0 ≤ multiplier := by unfold multiplier; norm_num
  have small : (6605/10000:ℝ)^24 < 48/1000000 := by norm_num
  exact chunk (m:=2000) (k:=47) (n:=24) (a:=multiplier) (b:=7/8)
    (risk (n:=2000*24) (t:=47*24) tree) pos (by norm_num) block small

end
end Trial361

#print axioms Trial361.node_bound
#print axioms Trial361.chord
#print axioms Trial361.local_factor
#print axioms Trial361.adaptive
#print axioms Trial361.risk
#print axioms Trial361.block
#print axioms Trial361.divide
#print axioms Trial361.chunk
#print axioms Trial361.controlled_trial
