import Mathlib

/-!
A three-state nonnegative miss operator has a testable polynomial
constraint on its first six survival values. A click need not reset
the hidden variables. The proof uses no stochastic normalization.
-/
noncomputable section
namespace MissTest

structure Row where
  x : ℝ
  y : ℝ
  z : ℝ

structure Op where
  a : Row
  b : Row
  c : Row

def dot (u v : Row) := u.x*v.x + u.y*v.y + u.z*v.z
def act (A : Op) (v : Row) : Row := ⟨dot A.a v, dot A.b v, dot A.c v⟩
def tr (A : Op) := A.a.x + A.b.y + A.c.z
def minor (A : Op) := A.a.x*A.b.y + A.a.x*A.c.z + A.b.y*A.c.z -
  A.a.y*A.b.x - A.a.z*A.c.x - A.b.z*A.c.y
def det (u v w : Row) :=
  u.x*(v.y*w.z-v.z*w.y) - v.x*(u.y*w.z-u.z*w.y) + w.x*(u.y*v.z-u.z*v.y)
def nonneg (A : Op) : Prop :=
  0 ≤ A.a.y ∧ 0 ≤ A.b.x ∧ 0 ≤ A.a.z ∧ 0 ≤ A.c.x ∧ 0 ≤ A.b.z ∧ 0 ≤ A.c.y

theorem trace_bound (A : Op) (h : nonneg A) : 0 ≤ tr A ^ 2 - 3*minor A := by
  obtain ⟨h1,h2,h3,h4,h5,h6⟩ := h
  unfold tr minor
  linarith [sq_nonneg (A.a.x - A.b.y), sq_nonneg (A.a.x - A.c.z),
    sq_nonneg (A.b.y - A.c.z), mul_nonneg h1 h2, mul_nonneg h3 h4, mul_nonneg h5 h6]

def col (A : Op) (v : Row) : ℕ → Row
  | 0 => v
  | n+1 => act A (col A v n)

def seq (A : Op) (u v : Row) (n : ℕ) := dot u (col A v n)

set_option maxHeartbeats 900000 in
theorem recurrence (A : Op) (u v : Row) (n : ℕ) :
    seq A u v (n+3) = tr A * seq A u v (n+2) -
    minor A * seq A u v (n+1) + det A.a A.b A.c * seq A u v n := by
  simp only [seq, col, act, dot, tr, minor, det]
  ring

def window (s : ℕ → ℝ) (n : ℕ) : Row := ⟨s n, s (n+1), s (n+2)⟩
def test (s : ℕ → ℝ) : ℝ :=
  let p := window s 0
  let q := window s 1
  let r := window s 2
  let w := window s 3
  det p q w ^ 2 - 3 * det p q r * det p r w

theorem factor (p q r : Row) (t b d : ℝ) :
    let w : Row := ⟨t*r.x-b*q.x+d*p.x,t*r.y-b*q.y+d*p.y,t*r.z-b*q.z+d*p.z⟩
    det p q w ^ 2 - 3 * det p q r * det p r w =
      det p q r ^ 2 * (t^2 - 3*b) := by
  let w : Row := ⟨t*r.x-b*q.x+d*p.x,t*r.y-b*q.y+d*p.y,t*r.z-b*q.z+d*p.z⟩
  have ht : det p q w = t * det p q r := by unfold w det; ring
  have hb : det p r w = b * det p q r := by unfold w det; ring
  change det p q w ^ 2 - 3 * det p q r * det p r w = _
  rw [ht,hb]
  ring

theorem test_nonneg (A : Op) (u v : Row) (h : nonneg A) :
    0 ≤ test (seq A u v) := by
  let s := seq A u v
  let p := window s 0
  let q := window s 1
  let r := window s 2
  let t := tr A
  let b := minor A
  let d := det A.a A.b A.c
  have eq : window s 3 =
      ⟨t*r.x-b*q.x+d*p.x,t*r.y-b*q.y+d*p.y,t*r.z-b*q.z+d*p.z⟩ := by
    exact congr (congr (congrArg Row.mk (recurrence A u v 0)) (recurrence A u v 1)) (recurrence A u v 2)
  change 0 ≤ det p q (window s 3) ^ 2 - 3 * det p q r * det p r (window s 3)
  rw [eq]
  exact (factor p q r t b d).symm ▸ mul_nonneg (sq_nonneg _) (trace_bound A h)

theorem no_three (A : Op) (u v : Row) (h : nonneg A)
    (s0 : seq A u v 0 = 1) (s1 : seq A u v 1 = 3/4)
    (s2 : seq A u v 2 = 11/16) (s3 : seq A u v 3 = 19/64)
    (s4 : seq A u v 4 = 27/256) (s5 : seq A u v 5 = 99/1024) : False := by
  have ht := test_nonneg A u v h
  norm_num [test,window,det,s0,s1,s2,s3,s4,s5] at ht

end MissTest

#print axioms MissTest.trace_bound
#print axioms MissTest.recurrence
#print axioms MissTest.factor
#print axioms MissTest.test_nonneg
#print axioms MissTest.no_three
