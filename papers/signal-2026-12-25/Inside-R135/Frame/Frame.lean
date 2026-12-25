import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Frame
noncomputable section

/-- K,P are the sum and difference of signed transfers in two channels.
    T,X are the half sum and half difference of their gains. -/
structure Row where
  K : ℝ
  P : ℝ
  T : ℝ
  X : ℝ

def reverse (a : Row) : Row := ⟨a.K,-a.P,a.T,-a.X⟩
def read (a b : Row) := a.T*(b.K-a.K)-a.X*(b.P-a.P)
def rest (a : Row) := (a.T+1)*a.K-a.X*a.P
def reciprocal (a b : Row) := read a b = read b a
def pair (a b : Row) := (a.T-1)*b.K-a.X*b.P-((b.T-1)*a.K-b.X*a.P)
def right (a : Row) := a.T-a.X
def left (a : Row) := a.T+a.X
def good (M : ℝ) (a : Row) : Prop := a.K=M*(a.T-1) ∧ a.P=M*a.X
def unit (a : Row) : Prop := a.T^2-a.X^2=1

theorem energy (a b : Row) :
    read a b =
    right a*((b.K+b.P)/2-(a.K+a.P)/2) +
    left a*((b.K-b.P)/2-(a.K-a.P)/2) := by
  unfold read right left
  ring

theorem diff (a b : Row) :
    pair a b = read a b-read b a+rest a-rest b := by
  unfold read rest pair
  ring

theorem mirror (a : Row) : rest (reverse a)=rest a := by
  simp [rest,reverse]

theorem align (a b : Row) (ra : rest a=0) (rb : rest b=0)
    (agree : reciprocal a b) : pair a b=0 := by
  unfold reciprocal at agree
  rw [diff,agree,ra,rb]
  ring

theorem anchor (a : Row) (ka : 0 < a.K) (ta : 1 < a.T) (xa : a.X ≠ 0)
    (r : rest a=0) (c : right a*left a=1) :
    ∃ M : ℝ, 0 < M ∧ good M a := by
  let M := a.K/(a.T-1)
  have z : M*(a.T-1)=a.K := div_mul_cancel₀ _ (sub_pos.mpr ta).ne'
  refine ⟨M,div_pos ka (sub_pos.mpr ta),z.symm,?_⟩
  apply mul_left_cancel₀ xa
  unfold rest at r
  unfold right left at c
  linear_combination -r - (a.T+1)*z + M*c

theorem projections (a b : Row) (M : ℝ) (h : good M a) :
    pair a b = (a.T-1)*(b.K-M*(b.T-1))-a.X*(b.P-M*b.X) ∧
    pair (reverse a) b = (a.T-1)*(b.K-M*(b.T-1))+a.X*(b.P-M*b.X) := by
  unfold pair reverse
  simp only [h.1,h.2]
  constructor <;> ring

theorem identify (a b : Row) (M : ℝ) (h : good M a)
    (ta : 1 < a.T) (xa : a.X ≠ 0)
    (p : pair a b=0) (q : pair (reverse a) b=0) : good M b := by
  obtain ⟨e,f⟩ := projections a b M h
  rw [e] at p
  rw [f] at q
  constructor
  · apply mul_left_cancel₀ (sub_pos.mpr ta).ne'
    linarith
  · apply mul_left_cancel₀ xa
    linarith

theorem recover (M : ℝ) (b : Row) (g : good M b) (mp : 0 < M)
    (rb : rest b=0) : unit b := by
  unfold rest at rb
  rw [g.1,g.2] at rb
  unfold unit
  apply mul_left_cancel₀ mp.ne'
  linarith

theorem kinematics (M : ℝ) (b : Row) (g : good M b) (u : unit b) :
    (M+b.K)^2-b.P^2=M^2 ∧ (M+b.K)*b.T-b.P*b.X=M := by
  unfold unit at u
  rw [g.1,g.2]
  constructor
  · linear_combination M^2 * u
  · linear_combination M * u

theorem measured (M : ℝ) (a b : Row) (ga : good M a) (gb : good M b)
    (ua : unit a) : read a b=M*(a.T*b.T-a.X*b.X-1) := by
  unfold unit at ua
  unfold read
  rw [ga.1,ga.2,gb.1,gb.2]
  linear_combination -M * ua


/-- Only three reference comparisons per additional state. -/
def checks (a b : Row) :=
  rest b=0 ∧ reciprocal a b ∧ reciprocal (reverse a) b

theorem general (a b : Row) (ra : rest a=0) (h : checks a b)
    (alpha beta : ℝ) (e : a.T-1=alpha*a.K) (p : a.X=beta*a.P)
    (k0 : a.K ≠ 0) (p0 : a.P ≠ 0) :
    b.T-1=alpha*b.K ∧ b.X=beta*b.P ∧ 2*b.K+alpha*b.K^2=beta*b.P^2 := by
  obtain ⟨r,u,v⟩ := h
  have m := align a b ra r u
  have n := align (reverse a) b (by rw [mirror,ra]) r v
  unfold pair at m n
  simp only [reverse] at n
  rw [e,p] at m n
  have t : b.T-1=alpha*b.K := by
    apply mul_left_cancel₀ k0
    linarith
  have x : b.X=beta*b.P := by
    apply mul_left_cancel₀ p0
    linarith
  refine ⟨t,x,?_⟩
  unfold rest at r
  rw [x,show b.T=alpha*b.K+1 by linarith] at r
  linarith

theorem solved (a : Row) (ka : 0 < a.K) (ta : 1 < a.T) (xa : a.X ≠ 0)
    (ra : rest a=0) (c : right a*left a=1) :
    ∃ M : ℝ, 0 < M ∧ good M a ∧
      ∀ b : Row, checks a b →
        good M b ∧ unit b ∧ (M+b.K)^2-b.P^2=M^2 ∧
        (M+b.K)*b.T-b.P*b.X=M := by
  obtain ⟨M,mp,ga⟩ := anchor a ka ta xa ra c
  refine ⟨M,mp,ga,?_⟩
  rintro b ⟨r,u,v⟩
  have gb := identify a b M ga ta xa (align a b ra r u)
    (align _ _ (by rw [mirror,ra]) r v)
  have ub := recover M b gb mp r
  exact ⟨gb,ub,kinematics M b gb ub⟩

theorem stability (a b : Row) (M ε : ℝ) (g : good M a)
    (p : |pair a b| ≤ ε) (q : |pair (reverse a) b| ≤ ε) :
    |(a.T-1)*(b.K-M*(b.T-1))| ≤ ε ∧ |a.X*(b.P-M*b.X)| ≤ ε := by
  obtain ⟨e,f⟩ := projections a b M g
  rw [e,abs_le] at p
  rw [f,abs_le] at q
  rw [abs_le,abs_le]
  constructor <;> constructor <;> linarith

theorem three (M : ℝ) (mp : 0 < M) (b c d : Row)
    (h : good M b) (i : good M c) (j : good M d)
    (balance : b.P+c.P+d.P=0) : b.X+c.X+d.X=0 := by
  apply mul_left_cancel₀ mp.ne'
  rw [mul_add,mul_add,← h.2,← i.2,← j.2,mul_zero,balance]


/-- No moving beam calibration is assumed in the next implications. -/
theorem opposite (a : Row) (ra : rest a=0) :
    read a (reverse a)=4*a.K+2*(a.T-1)*a.K := by
  unfold rest at ra
  unfold read reverse
  dsimp
  linarith

theorem triangle (a : Row) (ka : 0 < a.K)
    (ra : rest a=0) (large : 4*a.K < read a (reverse a)) :
    1 < a.T ∧ 0 < 2*a.K^2/(read a (reverse a)-4*a.K) ∧
    a.K = (2*a.K^2/(read a (reverse a)-4*a.K))*(a.T-1) := by
  have e := opposite a ra
  have t : 1 < a.T := by
    by_contra! h
    linarith [mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr h) ka.le]
  refine ⟨t,div_pos (by positivity) (sub_pos.mpr large),?_⟩
  rw [div_mul_eq_mul_div]
  apply (eq_div_iff (sub_pos.mpr large).ne').mpr
  rw [e]
  ring

/-- With only energy reciprocity the effective momentum unit is free. -/
theorem calibrated (a b : Row) (ra : rest a=0) (h : checks a b)
    (M N : ℝ) (e : a.K=M*(a.T-1)) (p : a.P=N*a.X)
    (t : 1 < a.T) (x : a.X ≠ 0) :
    b.K=M*(b.T-1) ∧ b.P=N*b.X ∧ M*(b.T^2-1)=N*b.X^2 := by
  obtain ⟨r,u,v⟩ := h
  have q := align a b ra r u
  have w := align (reverse a) b (by rw [mirror,ra]) r v
  unfold pair at q w
  simp only [reverse] at w
  rw [e,p] at q w
  have k : b.K=M*(b.T-1) := by
    apply mul_left_cancel₀ (sub_pos.mpr t).ne'
    linarith
  have j : b.P=N*b.X := by
    apply mul_left_cancel₀ x
    linarith
  unfold rest at r
  rw [k,j] at r
  exact ⟨k,j,by linarith⟩

/-- Two sums of signed transfers compared in two frames. Includes
    apparatus, binding, radiation and other supports in the signed totals. -/
theorem conversion (T X E P offset : ℝ) (move : X ≠ 0)
    (conserve : E+offset=0) (momentum : P=0)
    (other : T*P-X*E=0) : offset=0 := by
  rw [momentum,mul_zero,zero_sub,neg_eq_zero] at other
  linarith [(mul_eq_zero.mp other).resolve_left move]

theorem reaction_bound (T X E P offset r s t : ℝ)
    (first : |E+offset| ≤ r) (p : |P| ≤ s)
    (second : |T*P-X*E| ≤ t) :
    |X*offset| ≤ |X| * r+|T| * s+t := by
  have a : |X*(E+offset)| ≤ |X| * r := by
    rw [abs_mul]; exact mul_le_mul_of_nonneg_left first (abs_nonneg _)
  have b : |T*P| ≤ |T| * s := by
    rw [abs_mul]; exact mul_le_mul_of_nonneg_left p (abs_nonneg _)
  rw [abs_le]
  constructor <;> linarith [abs_le.mp a,abs_le.mp b,abs_le.mp second]

def scale (a : Row) := a.K/(a.T-1)

def standard (a : Row) := 0 < a.K ∧ 1 < a.T ∧ a.X ≠ 0 ∧
    rest a=0 ∧ right a*left a=1

theorem useScale (a : Row) (std : standard a) :
    0 < scale a ∧ ∀ b : Row, checks a b → good (scale a) b ∧ unit b ∧
      (scale a+b.K)^2-b.P^2=(scale a)^2 ∧ (scale a+b.K)*b.T-b.P*b.X=scale a := by
  obtain ⟨k,t,x,r,c⟩ := std
  obtain ⟨M,mp,g,w⟩ := solved a k t x r c
  have eq : scale a=M := (div_eq_iff (sub_pos.mpr t).ne').mpr g.1
  rw [eq]
  exact ⟨mp,w⟩

/-- Conditional finite closure on accessible rows. The mass symbols m
    denote the gravitationally active rest energies. The signed body
    counts nu include every carrier with a disputed energy offset. -/
theorem joined {I : Type} [Fintype I] (a : I → Row) (m nu : I → ℝ)
    (G g T X E P : ℝ)
    (cal : ∀ i, standard (a i))
    (force : G ≠ 0)
    (fall : ∀ i, G*m i = g*scale (a i))
    (defect : ∑ i, nu i*scale (a i) ≠ 0)
    (move : X ≠ 0)
    (energy0 : E+(∑ i, nu i*(m i-scale (a i)))=0)
    (momentum0 : P=0) (momentum1 : T*P-X*E=0) :
    (∀ i, m i=scale (a i)) ∧
    ∀ i b, checks (a i) b →
      good (m i) b ∧ unit b ∧ (m i+b.K)^2-b.P^2=(m i)^2 ∧
      (m i+b.K)*b.T-b.P*b.X=m i := by
  have z := conversion _ _ _ _ _ move energy0 momentum0 momentum1
  have t : (g-G)*(∑ i, nu i*scale (a i))=G*(∑ i, nu i*(m i-scale (a i))) := by
    rw [Finset.mul_sum,Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    linear_combination -nu i * fall i
  rw [z,mul_zero] at t
  have e := sub_eq_zero.mp ((mul_eq_zero.mp t).resolve_right defect)
  have c (i : I) : m i=scale (a i) := by
    apply mul_left_cancel₀ force
    rw [fall,e]
  refine ⟨c,?_⟩
  intro i b h
  rw [c]
  exact (useScale _ (cal i)).2 b h

end
end Frame

#print axioms Frame.energy
#print axioms Frame.diff
#print axioms Frame.mirror
#print axioms Frame.align
#print axioms Frame.anchor
#print axioms Frame.projections
#print axioms Frame.identify
#print axioms Frame.recover
#print axioms Frame.kinematics
#print axioms Frame.measured
#print axioms Frame.general
#print axioms Frame.solved
#print axioms Frame.stability
#print axioms Frame.three
#print axioms Frame.opposite
#print axioms Frame.triangle
#print axioms Frame.calibrated
#print axioms Frame.conversion
#print axioms Frame.reaction_bound
#print axioms Frame.useScale
#print axioms Frame.joined
