import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Law
noncomputable section

-- Each scalar is ANY additive record conserved by each of the five reactions.
structure Cell (x y z w a c b : ℝ) : Prop where
  first : a=x+y
  second : c=z+w
  left : b=a+x
  right : b=c+w
  split : b=z+y

variable {x y z w a c b : ℝ}

theorem normal (h : Cell x y z w a c b) :
    z=2*x ∧ y=2*w ∧ a=x+2*w ∧ c=2*x+w ∧ b=2*x+2*w := by
  obtain ⟨_,_,_,_,_⟩ := h
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem realize (x w : ℝ) :
    Cell x (2*w) (2*x) w (x+2*w) (2*x+w) (2*x+2*w) := by
  constructor <;> ring

-- In a matching of the six labels, the two composites can pair together,
-- both take children of one composite, both take the other's, or both take their own.
theorem parentsImpossible (ha : a=x+y) (hc : c=z+w) (hu : b=a+c)
    (h : 2*b=x+y+z+w) (hp : 0 < b) : False := by linarith

theorem sameSideImpossible (_ha : a=x+y) (hc : c=z+w)
    (_h1 : b=a+x) (h2 : b=c+y) (h3 : b=z+w) (hy : 0 < y) : False := by linarith

theorem crossed (ha : a=x+y) (hc : c=z+w)
    (h1 : b=a+z) (h2 : b=c+x) : y=w := by linarith

theorem stability {e : ℝ} (ha : |a-(x+y)| ≤ e) (hc : |c-(z+w)| ≤ e)
    (h1 : |b-(a+x)| ≤ e) (h2 : |b-(c+w)| ≤ e) (h3 : |b-(z+y)| ≤ e) :
    |z-2*x| ≤ 3*e ∧ |y-2*w| ≤ 3*e := by
  simp only [abs_le] at *
  constructor <;> constructor <;> linarith

structure Table where
  r : ℕ → ℝ
  l : ℕ → ℝ
  m : ℕ → ℝ
  h : ℕ → ℝ

def Net (q : Table) (N : ℕ) : Prop :=
  (∀ i, i ≤ N → q.m i=q.r i+q.l i) ∧
  ∀ i, i < N → Cell (q.r i) (q.l i) (q.r (i+1)) (q.l (i+1)) (q.m i) (q.m (i+1)) (q.h i)

variable {q g : Table} {N i k : ℕ}

theorem path (h : Net q N) (endpt : i+k ≤ N) :
    q.r (i+k) = 2^k*q.r i ∧ q.l i=2^k*q.l (i+k) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have t : i+k < N := endpt
    obtain ⟨r,l⟩ := ih t.le
    obtain ⟨r',l',_⟩ := normal (h.2 (i+k) t)
    rw [Nat.add_succ,pow_succ]
    constructor
    · rw [r',r]
      ring
    · rw [l,l']
      ring

theorem rigid (h : Net q N) (f : Net g N) (r : q.r i=g.r i) (l : q.l i=g.l i)
    (p : i+k ≤ N) : q.m (i+k)=g.m (i+k) := by
  obtain ⟨u,v⟩ := path h p
  obtain ⟨s,t⟩ := path f p
  rw [h.1 _ p,f.1 _ p,u,s,r]
  rw [l,t] at v
  rw [mul_left_cancel₀ (by positivity : (2:ℝ)^k≠0) v]

-- In the units of each lab the two portions at its own station agree.
theorem twoReaders (h : Net q N) (f : Net g N) (p : i+k ≤ N)
    (same : q.r i=q.l i) (other : g.r (i+k)=g.l (i+k)) :
    2*(2:ℝ)^k*q.m (i+k) = (((2:ℝ)^k)^2+1)*q.m i ∧
    2*(2:ℝ)^k*g.m i = (((2:ℝ)^k)^2+1)*g.m (i+k) ∧
    q.m (i+k)*g.m (i+k) = g.m i*q.m i := by
  have pi : i ≤ N := Nat.le_trans (Nat.le_add_right _ _) p
  obtain ⟨u,v⟩ := path h p
  obtain ⟨s,t⟩ := path f p
  have ca : 2*(2:ℝ)^k*q.m (i+k) = (((2:ℝ)^k)^2+1)*q.m i := by
    rw [h.1 _ p,h.1 _ pi,u,same]
    linear_combination -2*v
  have cb : 2*(2:ℝ)^k*g.m i = (((2:ℝ)^k)^2+1)*g.m (i+k) := by
    rw [f.1 _ p,f.1 _ pi,t,←other]
    linear_combination -2*s
  refine ⟨ca,cb,?_⟩
  apply mul_left_cancel₀ (by positivity : 2*(2:ℝ)^k≠0)
  linear_combination g.m (i+k)*ca - q.m i*cb

-- Calibration on the two daughters of station zero. No momentum rule at later stations.
def Cal (q g : Table) : Prop := q.r 0=q.l 0 ∧ 0<q.r 0 ∧ g.r 0=q.r 0 ∧ g.l 0= -q.l 0

theorem directions (h : Net q N) (f : Net g N) (cal : Cal q g) (p : i ≤ N) :
    g.r i=q.r i ∧ g.l i= -q.l i ∧ 0<q.r i ∧ 0<q.l i ∧
    4*q.r i*q.l i=(q.m 0)^2 := by
  obtain ⟨s,a,r,l⟩ := cal
  have hv : 0+i ≤ N := by simpa
  obtain ⟨u,v⟩ := path h hv
  obtain ⟨b,c⟩ := path f hv
  simp only [zero_add] at u v b c
  have lt : 0<q.l 0 := s ▸ a
  refine ⟨by rw [b,u,r],?_,by rw [u]; positivity,?_,?_⟩
  · apply mul_left_cancel₀ (by positivity : (2:ℝ)^i ≠ 0)
    rw [←c,l,mul_neg,←v]
  · apply pos_of_mul_pos_right _ (by positivity : (0:ℝ) ≤ 2^i)
    rwa [←v]
  · rw [h.1 0 (Nat.zero_le _),u,s]
    linear_combination -4*q.l 0*v

theorem shell (h : Net q N) (f : Net g N) (cal : Cal q g) (p : i ≤ N) :
    (q.m i)^2-(g.m i)^2=(q.m 0)^2 ∧ q.m 0 ≤ q.m i ∧ |g.m i| < q.m i := by
  obtain ⟨u,v,r,l,a⟩ := directions h f cal p
  rw [h.1 _ p,f.1 _ p,u,v]
  refine ⟨by linarith,?_,abs_lt.mpr ⟨by linarith,by linarith⟩⟩
  nlinarith [sq_nonneg (q.r i-q.l i)]

theorem evolution (h : Net q N) (f : Net g N) (cal : Cal q g) (p : i<N) :
    4*q.m (i+1)=5*q.m i+3*g.m i ∧ 4*g.m (i+1)=3*q.m i+5*g.m i ∧
    (q.h i)^2-(g.h i)^2=2*(q.m 0)^2 ∧
    (q.m (i+1)-q.m i)*q.h i=(g.m (i+1)-g.m i)*g.h i := by
  obtain ⟨u,v,_,_,prod⟩ := directions h f cal p.le
  have k := h.2 i p
  have j := f.2 i p
  obtain ⟨_,s,_,a,b⟩ := normal k
  obtain ⟨_,t,_,c,d⟩ := normal j
  rw [k.first,j.first,u,v,a,b,c,d,u]
  rw [v] at t
  have s1 : q.l (i+1) = q.l i/2 := by linarith
  have t1 : g.l (i+1) = -q.l i/2 := by linarith
  rw [s1,t1]
  refine ⟨by ring,by ring,?_,by ring⟩
  linear_combination 2*prod

theorem fromReactions (h : Net q N) (f : Net g N) (cal : Cal q g)
    (p : 2 ≤ N) : 0 < q.m 0 ∧ 0 < q.m 1-q.m 0 ∧
    2*(q.m 2-q.m 0)=9*(q.m 1-q.m 0) ∧
    (∀ j, j≤N → (q.m j)^2-(g.m j)^2=(q.m 0)^2 ∧ q.m 0 ≤ q.m j ∧ |g.m j| < q.m j) ∧
    (∀ j, j<N → (q.h j)^2-(g.h j)^2=2*(q.m 0)^2) := by
  obtain ⟨u,v,_,_⟩ := evolution (i:=0) h f cal (by omega)
  obtain ⟨w,_⟩ := evolution (i:=1) h f cal p
  obtain ⟨s,r,a,b⟩ := cal
  have m0 := h.1 0 (Nat.zero_le _)
  have n0 := f.1 0 (Nat.zero_le _)
  norm_num at u v w
  refine ⟨by linarith,by linarith,by linarith,fun _ j => shell h f ⟨s,r,a,b⟩ j,?_⟩
  exact fun _ j => (evolution h f ⟨s,r,a,b⟩ j).2.2.1

-- The second roster has the same boundary readings, with a smaller middle parent.
structure Low (x y z w a c b : ℝ) : Prop where
  first : a=x+y
  second : c=z+w
  left : a=b+w
  right : c=b+x
  split : b=x+w

theorem lowNormal (h : Low x y z w a c b) :
    z=2*x ∧ y=2*w ∧ a=x+2*w ∧ c=2*x+w ∧ b=x+w := by
  obtain ⟨_,_,_,_,_⟩ := h
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem lowToHigh (h : Low x y z w a c b) : Cell x y z w a c (2*b) := by
  obtain ⟨_,_,_,_,_⟩ := h
  constructor <;> linarith

theorem highToLow (h : Cell x y z w a c b) : Low x y z w a c (b/2) := by
  obtain ⟨_,_,_,_,_⟩ := h
  constructor <;> linarith

theorem fold {u v d h : ℝ}
    (left : Cell x y z w a c b) (back : Cell w z u v c d h) :
    d=a ∧ u=y ∧ v=x := by
  obtain ⟨_,_,_,_,_⟩ := left
  obtain ⟨_,_,_,_,_⟩ := back
  refine ⟨?_,?_,?_⟩ <;> linarith

-- Distinguish kinetic cost from squared distance.
theorem triangle {r s t : ℝ}
    (hu : 0 < r^2) (eq : s^2=r^2) (big : 2*t^2=9*r^2) :
    |r|+|s| < |t| := by
  nlinarith [sq_abs r,sq_abs s,sq_abs t,sq_nonneg (|r|-|s|),abs_nonneg t]

end
end Law

#print axioms Law.normal
#print axioms Law.realize
#print axioms Law.parentsImpossible
#print axioms Law.sameSideImpossible
#print axioms Law.crossed
#print axioms Law.stability
#print axioms Law.path
#print axioms Law.rigid
#print axioms Law.twoReaders
#print axioms Law.directions
#print axioms Law.shell
#print axioms Law.evolution
#print axioms Law.fromReactions
#print axioms Law.lowNormal
#print axioms Law.lowToHigh
#print axioms Law.highToLow
#print axioms Law.fold
#print axioms Law.triangle
