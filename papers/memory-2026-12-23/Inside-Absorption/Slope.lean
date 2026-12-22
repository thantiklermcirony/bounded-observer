import Mathlib
noncomputable section
namespace Slope

def slots (n : ℝ) := n*(n-1)
def rise (n q j : ℝ) := ((n-j)^2-q^2)/4
def drop (j : ℝ) := j*(j-1)
def step (n q j u v w : ℝ) :=
    v + (drop j*(u-v) + rise n q j*(w-v))/slots n

/-- A single 11 pair always leaves the all-1 state at a full turn.
Hence the central coefficient must be bounded in absolute value. -/
theorem mass {n q j : ℝ} (left : 0 ≤ j) (right : j+2 ≤ n) :
    drop j + |slots n - rise n q j - drop (j+2)| + rise n q (j+2) ≤
      slots n - (n-1) := by
  unfold drop slots rise
  cases le_total 0 (n*(n-1)-((n-j)^2-q^2)/4-(j+2)*(j+2-1)) with
  | inl a => rw [abs_of_nonneg a]; linarith
  | inr a =>
    rw [abs_of_nonpos a]
    have t : 0 ≤ n-j-2 := by linarith
    nlinarith [sq_nonneg q, sq_nonneg (n-j-2), mul_nonneg t left]

theorem gradient {n q j u v w z b : ℝ} (hn : 2 ≤ n)
    (left : 0 ≤ j) (right : j+2 ≤ n)
    (d : 0 ≤ drop j) (a : 0 ≤ rise n q (j+2))
    (hb : 0 ≤ b) (l : drop j = 0 ∨ |v-u| ≤ b) (c : |w-v| ≤ b)
    (r : rise n q (j+2) = 0 ∨ |z-w| ≤ b) :
    |step n q (j+2) v w z - step n q j u v w| ≤ (1-1/n)*b := by
  have p : 0 < slots n := by unfold slots; nlinarith
  have hp : 0 < n := by linarith
  let h := slots n - rise n q j - drop (j+2)
  have X : |drop j*(v-u)| ≤ drop j*b := by
    rcases l with l|l
    · simp [l]
    · rw [abs_mul,abs_of_nonneg d]
      exact mul_le_mul_of_nonneg_left l d
  have Y : |h*(w-v)| ≤ |h| * b := by
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left c (abs_nonneg _)
  have Z : |rise n q (j+2)*(z-w)| ≤ rise n q (j+2)*b := by
    rcases r with r|r
    · simp [r]
    · rw [abs_mul,abs_of_nonneg a]
      exact mul_le_mul_of_nonneg_left r a
  have e : slots n*(step n q (j+2) v w z - step n q j u v w) =
      drop j*(v-u) + h*(w-v) + rise n q (j+2)*(z-w) := by
    unfold step h
    field_simp
    ring
  apply le_of_mul_le_mul_left _ p
  rw [← abs_of_pos p,← abs_mul,abs_of_pos p,e]
  have eq : slots n*((1-1/n)*b) = (slots n - (n-1))*b := by
    unfold slots
    field_simp
  rw [eq]
  refine (abs_add_le _ _).trans ?_
  apply le_trans (add_le_add ((abs_add_le _ _).trans (add_le_add X Y)) Z)
  rw [← add_mul,← add_mul]
  exact mul_le_mul_of_nonneg_right (mass left right) hb


def level (p : ℝ) (i : ℕ) := p+2*(i:ℝ)

/-- Enumerate a single total from the smallest middle population p
to the largest at index N. Fields outside the interval have zero rate. -/
structure Line (n q p : ℝ) (N : ℕ) : Prop where
  sites : 2 ≤ n
  zero : drop (level p 0) = 0
  last : rise n q (level p N) = 0
  valid : ∀ i ≤ N, 0 ≤ level p i ∧ level p i ≤ n ∧
    0 ≤ drop (level p i) ∧ 0 ≤ rise n q (level p i)

def act (n q p : ℝ) (f : ℕ → ℝ) (i : ℕ) :=
  step n q (level p i) (f (i-1)) (f i) (f (i+1))

def after (n q p : ℝ) : ℕ → ℕ → ℝ
  | 0 => fun i => level p i/n
  | t+1 => act n q p (after n q p t)

variable {n q p : ℝ} {N : ℕ}

theorem shrink (h : Line n q p N) (t : ℕ) (i : ℕ) (hi : i < N) :
    |after n q p t (i+1) - after n q p t i| ≤ (1-1/n)^t*(2/n) := by
  have big := h.sites
  have pos : 0 < n := by linarith
  have hp : 0 ≤ 1-1/n := sub_nonneg.mpr ((div_le_iff₀ pos).mpr (by linarith))
  induction t generalizing i with
  | zero =>
    simp only [after,level,Nat.cast_add,Nat.cast_one,pow_zero,one_mul]
    rw [← sub_div,show p+2*((i:ℝ)+1)-(p+2*i) = 2 by ring,abs_of_pos (by positivity)]
  | succ t ih =>
    have e : level p (i+1) = level p i + 2 := by
      simp only [level,Nat.cast_add,Nat.cast_one]
      ring
    obtain ⟨a,_,d,_⟩ := h.valid i hi.le
    obtain ⟨_,b,_,r⟩ := h.valid (i+1) hi
    rw [e] at b r
    simp only [after,act,e,Nat.add_sub_cancel,pow_succ',mul_assoc]
    apply gradient big a b d r (by positivity) _ (ih i hi)
    · by_cases top : i+1=N
      · left
        rw [← e,top,h.last]
      · exact Or.inr (ih (i+1) (by omega))
    · by_cases bot : i=0
      · left; rw [bot,h.zero]
      · right
        have v := ih (i-1) (by omega)
        rw [Nat.sub_add_cancel (by omega : 1 ≤ i)] at v
        exact v

theorem span (h : Line n q p N) (t : ℕ) (i j : ℕ) (le : i ≤ j) (hj : j ≤ N) :
    |after n q p t j - after n q p t i| ≤ ((j:ℝ)-i)*((1-1/n)^t*(2/n)) := by
  induction j,le using Nat.le_induction with
  | base => simp
  | succ j _ ih =>
    rw [Nat.cast_succ]
    refine (abs_sub_le _ (after n q p t j) _).trans ?_
    linarith [shrink h t j hj,ih (by omega)]

theorem oscillation (h : Line n q p N) (t : ℕ) (i j : ℕ) (hi : i ≤ N) (hj : j ≤ N) :
    |after n q p t j - after n q p t i| ≤ (1-1/n)^t := by
  have big := h.sites
  have pos : 0 < n := by linarith
  have hp : 0 ≤ 1-1/n := sub_nonneg.mpr ((div_le_iff₀ pos).mpr (by linarith))
  wlog le : i ≤ j generalizing i j
  · rw [abs_sub_comm]
    exact this j i hj hi (by omega)
  apply (span h t i j le hj).trans
  have low := (h.valid i hi).1
  have high := (h.valid j hj).2.1
  unfold level at low high
  rw [mul_left_comm,← mul_div_assoc]
  exact mul_le_of_le_one_right (by positivity) ((div_le_iff₀ pos).mpr (by linarith))

end Slope

#print axioms Slope.mass
#print axioms Slope.gradient
#print axioms Slope.shrink
#print axioms Slope.span
#print axioms Slope.oscillation
