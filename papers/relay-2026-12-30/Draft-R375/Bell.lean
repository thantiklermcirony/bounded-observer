import Mathlib

/-!
R375. The exponential-wait identity over a noncommutative real algebra.
Only the needed resolvent equations enter as assumptions.
-/
namespace Bell375

noncomputable section

variable {E : Type*} [Ring E] [Algebra ℝ E]

def jordan (A B : E) : E := (2:ℝ)⁻¹ • (A*B + B*A)

/-- Signed projective read in the Heisenberg picture. -/
theorem binary_read (A B : E) :
    let P := (2:ℝ)⁻¹ • (1 + A)
    let Q := (2:ℝ)⁻¹ • (1 - A)
    P * B * P - Q * B * Q = jordan A B := by
  dsimp only [jordan]
  simp only [smul_mul_assoc, mul_smul_comm, add_mul, sub_mul, mul_add, mul_sub,
    one_mul, mul_one]
  module

def Leibniz (D : E →ₗ[ℝ] E) : Prop :=
  ∀ X Y, D (X * Y) = D X * Y + X * D Y

def Resolves (R D : E →ₗ[ℝ] E) (r : ℝ) : Prop :=
  ∀ X, R (D X) = r • (R X - X)

variable {A B : E} {D R : E →ₗ[ℝ] E} {l m : ℝ}

theorem square_derivative (hd : Leibniz D) (hb : D B = m • (B - A)) :
    D (B * B) = (2*m) • (B*B - jordan A B) := by
  rw [hd, hb, smul_mul_assoc, mul_smul_comm, sub_mul, mul_sub, jordan]
  module

theorem identity (hd : Leibniz D) (hb : D B = m • (B - A)) (hr : Resolves R D l) :
    (2*m) • R (jordan A B) = l • (B*B) + (2*m-l) • R (B*B) := by
  have e := hr (B*B)
  rw [square_derivative hd hb, map_smul, map_sub] at e
  linear_combination (norm := module) -e

theorem expectation (hd : Leibniz D) (hb : D B = m • (B - A))
    (hr : Resolves R D l) (φ : E →ₗ[ℝ] ℝ) :
    (2*m) * φ (R (jordan A B)) = l * φ (B*B) + (2*m-l) * φ (R (B*B)) := by
  have e := congrArg φ (identity hd hb hr)
  simpa only [map_smul, map_add, smul_eq_mul] using e

theorem boundary (hd : Leibniz D) (hb : D B = m • (B - A))
    (hr : Resolves R D (2*m)) (hm : 0 < m) :
    R (jordan A B) = B*B := by
  have e := identity hd hb hr
  rw [sub_self, zero_smul, add_zero] at e
  exact smul_right_injective E (show (2:ℝ)*m ≠ 0 by positivity) e

/-- In finite dimension, the right resolvent equation gives the left one. -/
theorem reverse_equation [FiniteDimensional ℝ E] {S : E →ₗ[ℝ] E}
    (hs : Resolves S D m) (hm : 0 < m) (X : E) :
    D (S X) = m • (S X - X) := by
  have surj : Function.Surjective S := by
    intro Y
    have he : S (m • Y - D Y) = m • Y := by
      rw [map_sub, map_smul, hs]
      module
    refine ⟨m⁻¹ • (m • Y - D Y), ?_⟩
    rw [map_smul, he, inv_smul_smul₀ hm.ne']
  apply (LinearMap.injective_iff_surjective.mpr surj)
  rw [hs, map_smul, map_sub]

variable [StarRing E]

def SquarePositive (φ : E →ₗ[ℝ] ℝ) : Prop :=
  ∀ X, star X = X → 0 ≤ φ (X*X)

/-- The two positivity hypotheses hold for a positive state and its average. -/
theorem sign (hd : Leibniz D) (hb : D B = m • (B - A)) (hr : Resolves R D l)
    (hs : star B = B) {φ : E →ₗ[ℝ] ℝ}
    (hp : SquarePositive φ) (hq : SquarePositive (φ.comp R))
    (hm : 0 < m) (hl : 0 ≤ l) (hc : l ≤ 2*m) :
    0 ≤ φ (R (jordan A B)) := by
  have e := expectation hd hb hr φ
  have h1 := mul_nonneg hl (hp B hs)
  have h2 : 0 ≤ (2*m-l) * φ (R (B*B)) :=
    mul_nonneg (sub_nonneg.mpr hc) (hq B hs)
  exact nonneg_of_mul_nonneg_right (e.symm ▸ add_nonneg h1 h2) (by positivity : 0 < 2*m)

/-- Apply the same form of resolvent equation at each of the two rates. -/
theorem agreement [FiniteDimensional ℝ E] {S : E →ₗ[ℝ] E}
    (hd : Leibniz D) (hs : Resolves S D m) (hr : Resolves R D l)
    (ha : star (S A) = S A) {φ : E →ₗ[ℝ] ℝ}
    (hp : SquarePositive φ) (hq : SquarePositive (φ.comp R))
    (hm : 0 < m) (hl : 0 ≤ l) (hc : l ≤ 2*m) :
    1/2 ≤ (1 + φ (R (jordan A (S A))))/2 := by
  linarith only [sign hd (reverse_equation hs hm A) hr ha hp hq hm hl hc]

#print axioms binary_read
#print axioms square_derivative
#print axioms identity
#print axioms expectation
#print axioms boundary
#print axioms reverse_equation
#print axioms sign
#print axioms agreement

/-! Exact finite binary decision trees. At each node h, p h is the
conditional probability of the next match. Child 2*h+1 is a match,
2*h a mismatch. Start the history index at 1. -/

def run (p F : ℕ → ℝ) : ℕ → ℕ → ℕ → ℝ
  | 0, _, k => F k
  | n+1, h, k => p h * run p F n (2*h+1) (k+1) +
                 (1-p h) * run p F n (2*h) k

/-- Compare the terminal score to a geometric product. -/
theorem tree_bound (N : ℕ) (p F : ℕ → ℝ) (r b c : ℝ)
    (hp : ∀ h, 0 ≤ p h ∧ p h ≤ 1)
    (hr : 0 ≤ r) (hb : 0 ≤ b)
    (hstep : ∀ h, b * (p h * r + (1-p h)) ≤ 1)
    (hend : ∀ k ≤ N, c * F k ≤ r^k * b^N) :
    ∀ n h k : ℕ, k+n ≤ N → c * run p F n h k ≤ r^k * b^(N-n) := by
  intro n
  induction n with
  | zero =>
    intro h k hk
    rw [run,Nat.sub_zero]
    exact hend k hk
  | succ n ih =>
    intro h k hk
    have h1 := ih (2*h+1) (k+1) (by omega)
    have h0 := ih (2*h) k (by omega)
    have h2 := mul_le_mul_of_nonneg_left h1 (hp h).1
    have h3 := mul_le_mul_of_nonneg_left h0 (sub_nonneg.mpr (hp h).2)
    rw [run]
    calc
      _ = p h * (c * run p F n (2*h+1) (k+1)) +
          (1-p h) * (c * run p F n (2*h) k) := by ring
      _ ≤ p h * (r^(k+1)*b^(N-n)) + (1-p h) * (r^k*b^(N-n)) := add_le_add h2 h3
      _ = (b * (p h*r + (1-p h))) * (r^k*b^(N-(n+1))) := by
        rw [show N-n = N-(n+1)+1 by omega, pow_succ, pow_succ]
        ring
      _ ≤ 1 * (r^k*b^(N-(n+1))) := mul_le_mul_of_nonneg_right (hstep h) (by positivity)
      _ = _ := one_mul _

theorem endpoint (r b : ℝ) (h : (106453:ℝ)/100000 ≤ r^15 * b^32) :
    (544:ℝ)/5 ≤ r^1125 * b^2400 := by
  calc
    _ ≤ ((106453:ℝ)/100000)^75 := by norm_num
    _ ≤ (r^15 * b^32)^75 := pow_le_pow_left₀ (by positivity) h 75
    _ = _ := by rw [mul_pow, ←pow_mul, ←pow_mul]

def below (k : ℕ) : ℝ := if k < 1125 then 1 else 0
def above (k : ℕ) : ℝ := if 1125 ≤ k then 1 else 0

/-- A false rejection when every conditional match probability is at least half. -/
theorem false_rejection (p : ℕ → ℝ) (hp : ∀ h, 1/2 ≤ p h ∧ p h ≤ 1) :
    run p below 2400 1 0 ≤ 5/544 := by
  have ht : ∀ k ≤ 2400, (544:ℝ)/5 * below k ≤ (15/17:ℝ)^k * (17/16:ℝ)^2400 := by
    intro k _
    unfold below
    split_ifs with hk
    · rw [mul_one]
      exact (endpoint (15/17) (17/16) (by norm_num)).trans
        (mul_le_mul_of_nonneg_right
          (pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)) (by positivity))
    · rw [mul_zero]
      positivity
  have h := tree_bound 2400 p below (15/17) (17/16) (544/5)
    (fun i => ⟨by linarith [(hp i).1], (hp i).2⟩) (by norm_num) (by norm_num)
    (fun i => by linarith [(hp i).1]) ht 2400 1 0 (by decide)
  rw [Nat.sub_self, pow_zero, pow_zero, one_mul] at h
  linarith only [h]

/-- A false acceptance when every conditional match probability is at most 7/16. -/
theorem false_acceptance (p : ℕ → ℝ) (hp : ∀ h, 0 ≤ p h ∧ p h ≤ 7/16) :
    run p above 2400 1 0 ≤ 5/544 := by
  have ht : ∀ k ≤ 2400, (544:ℝ)/5 * above k ≤ (135/119:ℝ)^k * (17/18:ℝ)^2400 := by
    intro k _
    unfold above
    split_ifs with hk
    · rw [mul_one]
      exact (endpoint (135/119) (17/18) (by norm_num)).trans
        (mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) hk) (by positivity))
    · rw [mul_zero]
      positivity
  have h := tree_bound 2400 p above (135/119) (17/18) (544/5)
    (fun i => ⟨(hp i).1, by linarith [(hp i).2]⟩) (by norm_num) (by norm_num)
    (fun i => by linarith [(hp i).2]) ht 2400 1 0 (by decide)
  rw [Nat.sub_self, pow_zero, pow_zero, one_mul] at h
  linarith only [h]

#print axioms tree_bound
#print axioms endpoint
#print axioms false_rejection
#print axioms false_acceptance

end
end Bell375
