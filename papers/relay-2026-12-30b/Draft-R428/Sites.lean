import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith


namespace Sites428

structure AxisBlock where
  a : ℝ
  b : ℝ
  c : ℝ
  d : ℝ
  e : ℝ
  f : ℝ
  g : ℝ
  h : ℝ
  i : ℝ

def cof (m : AxisBlock) : AxisBlock :=
  ⟨m.e*m.i-m.f*m.h, m.f*m.g-m.d*m.i, m.d*m.h-m.e*m.g,
   m.c*m.h-m.b*m.i, m.a*m.i-m.c*m.g, m.b*m.g-m.a*m.h,
   m.b*m.f-m.c*m.e, m.c*m.d-m.a*m.f, m.a*m.e-m.b*m.d⟩

def det (m : AxisBlock) : ℝ := m.a*(cof m).a + m.b*(cof m).b + m.c*(cof m).c

def scale (s : ℝ) (m : AxisBlock) : AxisBlock :=
  ⟨s*m.a,s*m.b,s*m.c,s*m.d,s*m.e,s*m.f,s*m.g,s*m.h,s*m.i⟩

theorem twice (m : AxisBlock) : cof (cof m) = scale (det m) m := by
  simp only [cof, det, scale, AxisBlock.mk.injEq]
  repeat' first | apply And.intro | ring

theorem determinant (m : AxisBlock) : det (cof m) = (det m)^2 := by
  simp only [det, cof]
  ring

theorem cancel (m n : AxisBlock) (z : ℝ) (hz : z ≠ 0) (h : scale z m = scale z n) :
    m = n := by
  cases m
  cases n
  simpa only [scale, AxisBlock.mk.injEq, mul_right_inj' hz] using h

theorem recover (m n : AxisBlock) (h : cof m = cof n) (hm : det m ≠ 0) :
    m = n ∨ m = scale (-1) n := by
  have h1 := congrArg det h
  rw [determinant, determinant] at h1
  have h2 := congrArg cof h
  rw [twice, twice] at h2
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp h1 with he|he
  · left
    rw [← he] at h2
    exact cancel _ _ _ hm h2
  · right
    apply cancel _ _ _ hm
    rw [h2, he]
    simp only [scale, AxisBlock.mk.injEq]
    repeat' first | apply And.intro | ring

theorem growth (start terminal extra adds deletes steps : ℕ)
    (h1 : start + adds = terminal + deletes) (h2 : deletes ≥ extra)
    (h3 : steps ≥ adds + deletes) :
    steps + start ≥ terminal + 2*extra := by omega

theorem firstAppearance (d m : ℕ) (hd : 1 ≤ d) (length : m = 1+2*(d-1)) :
    m+1 = 2*d := by omega

theorem evenShort (a b : ℕ) (ha : a = 0 ∨ 2 ≤ a) (hb : b = 0 ∨ 2 ≤ b)
    (h : a+b ≤ 5) (h0 : (a+b)%2 = 0) : a%2 = 0 ∧ b%2 = 0 := by omega

theorem sixUses (a b : ℕ) (ha : 2 ≤ a) (hb : 2 ≤ b)
    (h : a+b ≤ 6) (h0 : a%2 = 1) (h1 : b%2 = 1) : a = 3 ∧ b = 3 := by omega

end Sites428

#print axioms Sites428.twice
#print axioms Sites428.determinant
#print axioms Sites428.cancel
#print axioms Sites428.recover
#print axioms Sites428.growth
#print axioms Sites428.firstAppearance
#print axioms Sites428.evenShort
#print axioms Sites428.sixUses
