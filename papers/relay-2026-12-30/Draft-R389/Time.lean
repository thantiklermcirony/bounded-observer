import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Choose

/-! A duration from ordered, repeatable records with finite packing counts. -/
namespace Time389
noncomputable section
variable {X : Type*} [LinearOrder X]

structure Counts (e : X) (p : X → X → X) (N : ℕ → X → ℕ) : Prop where
  first : ∀ x, e ≤ x
  start : ∀ j, N j e = 0
  left : ∀ x, p e x = x
  reach : ∀ x y, x < y → ∃ z, e < z ∧ p x z = y
  visible : ∀ x, e < x → ∃ j, 0 < N j x
  ordered : ∀ j, Monotone (N j)
  lower : ∀ j x y, N j x + N j y ≤ N j (p x y)
  upper : ∀ j x y, N j (p x y) ≤ N j x + N j y + 1

variable {e : X} {p : X → X → X} {N : ℕ → X → ℕ}
def rep (e : X) (p : X → X → X) (x : X) : ℕ → X
  | 0 => e
  | n+1 => p (rep e p x n) x

variable (c : Counts e p N)
include c in
theorem repeats (j : ℕ) (x : X) (n : ℕ) :
    n * N j x ≤ N j (rep e p x n) ∧
    N j (rep e p x n) ≤ n * (N j x + 1) ∧
    (0 < n → N j (rep e p x n) < n * (N j x + 1)) := by
  induction n with
  | zero => simp [rep,c.start]
  | succ n ih =>
    rw [rep,Nat.succ_mul,Nat.succ_mul]
    have l := c.lower j (rep e p x n) x
    have h := c.upper j (rep e p x n) x
    by_cases hn : n = 0
    · subst n
      simp [rep,c.left]
    · omega

def ratios (e : X) (p : X → X → X) (u x : X) : Set ℝ :=
  {r | ∃ m n : ℕ, 0 < n ∧ rep e p u m ≤ rep e p x n ∧ r = (m:ℝ)/n}

def duration (e : X) (p : X → X → X) (u x : X) : ℝ :=
  sSup (ratios e p u x)

include c in
theorem zero_ratio (u x : X) : (0:ℝ) ∈ ratios e p u x :=
  ⟨0,1,by decide,c.first _,by simp⟩

include c in
theorem bound_ratio {j : ℕ} {u x : X} (pos : 0 < N j u) :
    (↑(N j x)+1 : ℝ) / ↑(N j u) ∈ upperBounds (ratios e p u x) := by
  rintro r ⟨m,n,hn,hm,rfl⟩
  have v := (repeats c j u m).1.trans ((c.ordered j hm).trans (repeats c j x n).2.1)
  rw [div_le_div_iff₀ (by positivity) (by positivity),mul_comm _ (n:ℝ)]
  exact_mod_cast v

include c in
theorem read (u x : X) (hu : e < u) (j : ℕ) :
    (N j x : ℝ) ≤ duration e p u x * (↑(N j u)+1) ∧
    duration e p u x * ↑(N j u) ≤ ↑(N j x)+1 := by
  obtain ⟨l,hl⟩ := c.visible u hu
  have bd : BddAbove (ratios e p u x) := ⟨_,bound_ratio c hl⟩
  have v : rep e p u (N j x) ≤ rep e p x (N j u+1) := by
    by_cases hz : N j x = 0
    · rw [hz,rep]; exact c.first _
    have a := (repeats c j u (N j x)).2.2 (by omega)
    have b := (repeats c j x (N j u+1)).1
    by_contra! h
    have d := c.ordered j (le_of_lt h)
    rw [mul_comm] at b
    omega
  constructor
  · rw [← div_le_iff₀ (by positivity)]
    exact le_csSup bd ⟨N j x,N j u+1,by omega,v,by push_cast; rfl⟩
  by_cases h : N j u = 0
  · simp [h]; positivity
  rw [← le_div_iff₀ (by positivity)]
  exact csSup_le ⟨0,zero_ratio c u x⟩ (bound_ratio c (by omega))

theorem squeeze {y d : ℝ} {a : ℕ → ℕ}
    (rich : ∀ r : ℝ, ∃ j, r < (a j : ℝ))
    (h : ∀ j, y * (a j : ℝ) ≤ d) : y ≤ 0 := by
  by_contra! pos
  obtain ⟨j,hj⟩ := rich (d/y)
  rw [div_lt_iff₀ pos,mul_comm] at hj
  exact (h j).not_gt hj

include c in
theorem add (u : X) (hu : e < u) (rich : ∀ r : ℝ, ∃ j, r < (N j u : ℝ)) (x y : X) :
    duration e p u (p x y) = duration e p u x + duration e p u y := by
  have b (j : ℕ) := read c u (p x y) hu j
  have l (j : ℕ) := read c u x hu j
  have r (j : ℕ) := read c u y hu j
  apply le_antisymm
  · apply sub_nonpos.mp
    refine squeeze (a := fun j => N j u)
      (d := duration e p u x + duration e p u y + 2) rich ?_
    intro j
    have h : (N j (p x y) : ℝ) ≤ (N j x:ℝ)+N j y+1 := by exact_mod_cast c.upper j x y
    linarith [(b j).2,(l j).1,(r j).1]
  · apply sub_nonpos.mp
    refine squeeze (a := fun j => N j u) (d := duration e p u (p x y)+2) rich ?_
    intro j
    have h : (N j x : ℝ) + N j y ≤ N j (p x y) := by exact_mod_cast c.lower j x y
    linarith [(b j).1,(l j).2,(r j).2]

include c in
theorem scale (u : X) (hu : e < u) (rich : ∀ r : ℝ, ∃ j, r < (N j u : ℝ)) :
    StrictMono (duration e p u) ∧ duration e p u e = 0 ∧ duration e p u u = 1 ∧
    ∀ x y, duration e p u (p x y) = duration e p u x + duration e p u y := by
  have a := add c u hu rich
  refine ⟨?_,?_,?_,a⟩
  · intro x y h
    obtain ⟨z,hz,rfl⟩ := c.reach x y h
    rw [a,lt_add_iff_pos_right]
    obtain ⟨j,hj⟩ := c.visible z hz
    have t : 0 < duration e p u z * (↑(N j u)+1) :=
      lt_of_lt_of_le (by exact_mod_cast hj) (read c u z hu j).1
    exact pos_of_mul_pos_left t (by positivity)
  · have t := a e e
    rw [c.left] at t
    linarith
  · apply le_antisymm
    · apply sub_nonpos.mp
      refine squeeze (a := fun j => N j u) (d := 1) rich ?_
      intro j
      linarith [(read c u u hu j).2]
    · apply sub_nonpos.mp
      refine squeeze (a := fun j => N j u) (d := duration e p u u) rich ?_
      intro j
      linarith [(read c u u hu j).1]

theorem unique {e : X} {p : X → X → X} (first : ∀ y, e ≤ y) (u : X) (t : X → ℝ) (mono : StrictMono t)
    (empty : t e = 0) (unit : t u = 1) (plus : ∀ x y, t (p x y) = t x + t y) (x : X) :
    t x = duration e p u x := by
  have v (y : X) (n : ℕ) : t (rep e p y n) = n * t y := by
    induction n with
    | zero => simp [rep,empty]
    | succ n ih => rw [rep,plus,ih]; push_cast; ring
  have upper : t x ∈ upperBounds (ratios e p u x) := by
    rintro r ⟨m,n,hn,h,rfl⟩
    have k := mono.monotone h
    rw [v,v,unit,mul_one,mul_comm] at k
    exact (div_le_iff₀ (by positivity)).mpr k
  have hn : (ratios e p u x).Nonempty := by
    refine ⟨0,0,1,by decide,?_,by simp⟩
    exact first _
  apply le_antisymm
  · by_contra! h
    obtain ⟨q,hq,hx⟩ := exists_rat_btwn h
    have h0 : (0:ℝ) ≤ duration e p u x := by
      apply le_csSup (show BddAbove (ratios e p u x) from ⟨_,upper⟩)
      exact ⟨0,1,by decide,first _,by simp⟩
    have qpos : 0 < q := by exact_mod_cast (lt_of_le_of_lt h0 hq)
    have de : (q:ℝ) = (q.num.natAbs:ℝ) / q.den := by
      have n := Rat.num_pos.mpr qpos
      rw [Rat.cast_def]
      congr 1
      rw [← Int.cast_natCast, Int.natAbs_of_nonneg n.le]
    have mem : (q:ℝ) ∈ ratios e p u x := by
      refine ⟨_,_,q.den_pos,?_,de⟩
      apply mono.le_iff_le.mp
      rw [v,v,unit,mul_one,mul_comm]
      rw [de,div_lt_iff₀ (by exact_mod_cast q.den_pos)] at hx
      exact hx.le
    exact hq.not_ge (le_csSup (show BddAbove (ratios e p u x) from ⟨_,upper⟩) mem)
  · exact csSup_le hn upper

end
end Time389
#print axioms Time389.repeats
#print axioms Time389.zero_ratio
#print axioms Time389.bound_ratio
#print axioms Time389.read
#print axioms Time389.squeeze
#print axioms Time389.add
#print axioms Time389.scale
#print axioms Time389.unique
