import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

namespace Inside550
noncomputable section
open Finset

variable {X : Type*} (F : X → X → ℝ)

/-- A finite partition of the records at each resolution, using only their scores. -/
def FiniteResolution : Prop :=
  ∀ a : ℝ, 0 < a → a < 1 →
    ∃ (m : ℕ) (c : X → Fin m), 0 < m ∧ ∀ x y, c x = c y → a ≤ F x y

def Reach : Prop := ∀ s : ℝ, 0 < s → s < 1 → ∃ x y, F x y < -s

def energy {N : ℕ} (w : Fin N → X) (k : ℕ) : ℝ :=
  ∑ i, ∑ j, (F (w i) (w j)) ^ k

def Small : Prop := ∀ k : ℕ, Odd k →
  ∀ ε : ℝ, 0 < ε → ∃ (N : ℕ) (w : Fin N → X),
    0 < N ∧ energy F w k < ε * (N : ℝ) ^ 2

def hit {m : ℕ} (v w : Fin m) : ℝ := if v = w then 1 else 0

theorem hit_total {m : ℕ} (b : Fin m) : ∑ a, hit a b = 1 := by
  simp [hit]

theorem hit_product {m : ℕ} (b c : Fin m) :
    ∑ a, hit a b * hit a c = hit b c := by
  simp [hit,eq_comm]

theorem square_count {m N : ℕ} (c : Fin N → Fin m) :
    ∑ i, ∑ j, hit (c i) (c j) =
    ∑ a : Fin m, (∑ i, hit a (c i)) ^ 2 := by
  calc
    _ = ∑ i, ∑ j, ∑ a : Fin m, hit a (c i) * hit a (c j) := by simp_rw [hit_product]
    _ = ∑ i, ∑ a : Fin m, ∑ j, hit a (c i) * hit a (c j) := by
      exact sum_congr rfl fun i _ => sum_comm
    _ = _ := by
      rw [sum_comm]
      simp_rw [← Finset.mul_sum, ← Finset.sum_mul, sq]

theorem in_cells {m N : ℕ} (c : Fin N → Fin m) (hm : 0 < m) :
    (N : ℝ) ^ 2 ≤ (m : ℝ) * ∑ i, ∑ j, hit (c i) (c j) := by
  let p (a : Fin m) : ℝ := ∑ i, hit a (c i)
  have h : ∑ a, p a = N := by
    unfold p
    rw [sum_comm]
    simp [hit_total]
  have e : 0 ≤ ∑ a, ((m : ℝ) * p a - N) ^ 2 := sum_nonneg fun a _ => sq_nonneg _
  have id : ∑ a, ((m : ℝ) * p a - N) ^ 2 =
      (m : ℝ) ^ 2 * (∑ a, p a ^ 2) - 2 * m * N * (∑ a, p a) + ∑ _a : Fin m, (N : ℝ) ^ 2 := by
    rw [Finset.mul_sum, Finset.mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
    exact sum_congr rfl fun a _ => by ring
  rw [id,h] at e
  simp only [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul] at e
  rw [square_count]
  have mp : (0 : ℝ) < m := by positivity
  apply (mul_le_mul_iff_right₀ mp).mp
  change (m : ℝ) * (N : ℝ) ^ 2 ≤ m * ((m : ℝ) * ∑ a, p a ^ 2)
  linarith

theorem large_odd {s a m : ℝ} (hs : 0 < s) (ha : s < a) (hm : 0 < m) :
    ∃ k : ℕ, Odd k ∧ m * s ^ k < a ^ k := by
  have pa : 0 < a := hs.trans ha
  have r : s/a < 1 := (div_lt_one pa).mpr ha
  obtain ⟨n,hn⟩ := exists_pow_lt_of_lt_one (one_div_pos.mpr hm) r
  refine ⟨2*n+1,⟨n,rfl⟩,?_⟩
  have h : (s/a) ^ (2*n+1) < 1/m := by
    apply lt_of_le_of_lt _ hn
    exact pow_le_pow_of_le_one (by positivity) r.le (by omega)
  rw [div_pow] at h
  have g := (div_lt_div_iff₀ (by positivity : 0 < a ^ (2*n+1)) hm).mp h
  simpa only [mul_comm, one_mul, mul_one] using g

theorem count_bound {m N k : ℕ} {a s : ℝ}
    (w : Fin N → X) (c : X → Fin m) (hm : 0 < m)
    (ha : 0 < a) (hs : 0 < s) (hk : Odd k)
    (hc : ∀ x y, c x = c y → a ≤ F x y)
    (hn : ∀ i j, -s ≤ F (w i) (w j)) :
    ((a^k+s^k)/m-s^k) * (N : ℝ)^2 ≤ energy F w k := by
  let b := a^k+s^k
  let d (i : Fin N) := c (w i)
  have pm : (0:ℝ) < m := by positivity
  have cb : (N:ℝ)^2 / m ≤ ∑ i, ∑ j, hit (d i) (d j) := by
    rw [div_le_iff₀ pm, mul_comm]
    exact in_cells d hm
  have pos : 0 ≤ b := by unfold b; positivity
  calc
    _ = b * ((N:ℝ)^2 / m) - s^k * (N:ℝ)^2 := by unfold b; ring
    _ ≤ b * (∑ i, ∑ j, hit (d i) (d j)) - s^k * (N:ℝ)^2 :=
      sub_le_sub (mul_le_mul_of_nonneg_left cb pos) le_rfl
    _ = ∑ i, ∑ j, (b * hit (d i) (d j) - s^k) := by
      simp_rw [Finset.sum_sub_distrib, ← Finset.mul_sum]
      simp [sq]; ring
    _ ≤ _ := by
      apply Finset.sum_le_sum
      intro i _
      apply Finset.sum_le_sum
      intro j _
      by_cases he : d i = d j
      · rw [hit, ite_eq_left he, mul_one]
        have h := pow_le_pow_left₀ ha.le (hc (w i) (w j) he) k
        simpa [b] using h
      · rw [hit, ite_eq_right he, mul_zero, zero_sub, ← hk.neg_pow]
        exact hk.strictMono_pow.monotone (hn i j)

theorem bernoulli {t : ℝ} (ht : 0 ≤ t) (u : t ≤ 1) (k : ℕ) :
    1 - t ^ k ≤ k * (1-t) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have g : t ^ k * (1-t) ≤ 1 * (1-t) :=
      mul_le_mul_of_nonneg_right (pow_le_one₀ ht u) (sub_nonneg.mpr u)
    rw [pow_succ, Nat.cast_succ]
    nlinarith

theorem two_return (diag : ∀ x, F x x = 1) (symm : ∀ x y, F x y = F y x)
    (h : Reach F) : Small F := by
  intro k hk ε hε
  have pk : 0 < k := hk.pos
  have rk : (0:ℝ) < k := by positivity
  let δ := min (1/2 : ℝ) (ε / k)
  have pd : 0 < δ := by unfold δ; positivity
  have top : δ ≤ 1/2 := min_le_left _ _
  have low : δ ≤ ε / k := min_le_right _ _
  have sm : (k:ℝ) * δ ≤ ε := by rw [mul_comm]; exact (le_div_iff₀ rk).mp low
  obtain ⟨x,y,xy⟩ := h (1-δ) (by linarith) (by linarith)
  have small : 1 + F x y ^ k ≤ ε := by
    have g : F x y ^ k < (-(1-δ)) ^ k := hk.strictMono_pow xy
    rw [hk.neg_pow] at g
    have r := bernoulli (t:=1-δ) (by linarith) (by linarith) k
    linarith
  let w (i : Fin 2) := if i = 0 then x else y
  refine ⟨2,w,by decide,?_⟩
  simp [energy, Fin.sum_univ_two, w, diag, symm y x]
  linarith

theorem small_reaches (fin : FiniteResolution F) (h : Small F) : Reach F := by
  intro s hs h1
  let a := (1+s)/2
  have ha : s < a := by unfold a; linarith
  have pa : 0 < a := hs.trans ha
  obtain ⟨m,c,hm,hc⟩ := fin a pa (by unfold a; linarith)
  have pm : (0:ℝ) < m := by positivity
  obtain ⟨k,hk,he⟩ := large_odd hs ha pm
  have eps : 0 < (a^k+s^k)/m - s^k := by
    rw [sub_pos, lt_div_iff₀ pm]
    have ps : 0 < s ^ k := by positivity
    linarith
  obtain ⟨N,w,_,small⟩ := h k hk _ eps
  by_contra! no
  exact (not_lt_of_ge (count_bound F w c hm pa hs hk hc (fun i j => no (w i) (w j)))) small

theorem criterion (diag : ∀ x, F x x = 1) (symm : ∀ x y, F x y = F y x)
    (fin : FiniteResolution F) : Reach F ↔ Small F :=
  ⟨two_return F diag symm, small_reaches F fin⟩

/-- Only the first record is compressed. The same message must work against every second record. -/
def EncodableScores : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ (m : ℕ) (c : X → Fin m) (r : Fin m → X → ℝ),
    0 < m ∧ ∀ x y, |F x y - r (c x) y| ≤ ε

theorem finite_messages (diag : ∀ x, F x x = 1) (h : EncodableScores F) :
    FiniteResolution F := by
  intro a _ ha
  obtain ⟨m,c,r,hm,ok⟩ := h ((1-a)/2) (by linarith)
  refine ⟨m,c,hm,?_⟩
  intro x y e
  have p := (abs_le.mp (ok x y)).1
  have q := (abs_le.mp (ok y y)).2
  rw [e] at p
  rw [diag] at q
  linarith

theorem message_criterion (diag : ∀ x, F x x = 1) (symm : ∀ x y, F x y = F y x)
    (h : EncodableScores F) : Reach F ↔ Small F :=
  criterion F diag symm (finite_messages F diag h)

def fresh (x y : ℕ) : ℝ := if x = y then 1 else 0

theorem fresh_cannot : ¬ Reach fresh := by
  intro h
  obtain ⟨x,y,hxy⟩ := h (1/2) (by norm_num) (by norm_num)
  unfold fresh at hxy
  split at hxy <;> norm_num at hxy

theorem fresh_small : Small fresh := by
  intro k hk ε hε
  obtain ⟨N,hN⟩ := exists_nat_gt (1/ε)
  have pp : (0:ℝ) < N := lt_trans (by positivity) hN
  have pn : 0 < N := by exact_mod_cast pp
  refine ⟨N,fun i => i.val,pn,?_⟩
  have h1 : 1 < N * ε := (div_lt_iff₀ hε).mp hN
  have h2 : (N:ℝ) < ε * N^2 := by
    have g := mul_lt_mul_of_pos_right h1 pp
    linarith
  have eq (i j : Fin N) :
      (fresh i.val j.val)^k = hit i j := by
    by_cases e : i = j
    · simp [fresh,hit,e]
    · have ne : i.val ≠ j.val := fun h => e (Fin.ext h)
      simp [fresh,hit,e,ne,zero_pow hk.pos.ne']
  have r (i : Fin N) : ∑ j, hit i j = 1 := by simp [hit]
  simpa only [energy, eq, r, sum_const, card_univ, Fintype.card_fin,
    nsmul_eq_mul, mul_one] using h2

end
end Inside550

#print axioms Inside550.hit_total
#print axioms Inside550.hit_product
#print axioms Inside550.square_count
#print axioms Inside550.in_cells
#print axioms Inside550.large_odd
#print axioms Inside550.count_bound
#print axioms Inside550.bernoulli
#print axioms Inside550.two_return
#print axioms Inside550.small_reaches
#print axioms Inside550.criterion
#print axioms Inside550.finite_messages
#print axioms Inside550.message_criterion
#print axioms Inside550.fresh_cannot
#print axioms Inside550.fresh_small
