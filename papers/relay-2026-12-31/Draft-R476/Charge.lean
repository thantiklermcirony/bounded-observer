import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Transport charges, square-root reference weights and
leading minors for the uniform endpoint problem. -/
namespace Charge476

theorem hop (link matter changes : Bool) :
    xor (xor link changes) (xor matter changes) = xor link matter := by
  cases link <;> cases matter <;> cases changes <;> decide

theorem joint_charge (site : Type*) (x b e : site → Bool) :
    (fun i => xor (xor (x i) (e i)) (xor (b i) (e i))) =
    (fun i => xor (x i) (b i)) := by
  funext i
  exact hop _ _ _

theorem closed_endpoint (x y p : Bool) (h : xor x p = xor y p) :
    x = y := by cases x <;> cases y <;> cases p <;> simp_all

theorem separated (x p : Bool) : xor x p ≠ xor (!x) p := by
  cases x <;> cases p <;> decide

theorem matched (x p d : Bool) :
    xor x p = xor (xor x d) (xor p d) := (hop x p d).symm

theorem conserve {S T : Type*} (g : S → T) (moves : ℕ → S → S)
    (inv : ∀ i s, g (moves i s) = g s) (x : ℕ → S)
    (evol : ∀ i, x (i+1) = moves i (x i)) (n : ℕ) :
    g (x n) = g (x 0) := by
  induction n with
  | zero => rfl
  | succ i ih => rw [evol,inv,ih]

section
variable {ι : Type*} [Fintype ι]

theorem defect (a : ι → ℝ) (f : Equiv.Perm ι)
    (norm : ∑ i, (a i)^2 = 1) :
    ∑ i, (a i - a (f i))^2 = 2 - 2 * ∑ i, a i * a (f i) := by
  have h : ∑ i, (a (f i))^2 = 1 :=
    (Equiv.sum_comp f (fun i => (a i)^2)).trans norm
  simp_rw [sub_sq, mul_assoc]
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib,
      ← Finset.mul_sum, norm, h]
  ring

theorem overlap (a : ι → ℝ) (f : Equiv.Perm ι)
    (norm : ∑ i, (a i)^2 = 1) :
    ∑ i, a i * a (f i) ≤ 1 := by
  have h : 0 ≤ ∑ i, (a i-a (f i))^2 :=
    Finset.sum_nonneg (by intro i _; exact sq_nonneg _)
  rw [defect a f norm] at h
  linarith

theorem perfect (a : ι → ℝ) (f : Equiv.Perm ι)
    (norm : ∑ i, (a i)^2 = 1) :
    ∑ i, a i * a (f i) = 1 ↔ ∀ i, a i = a (f i) := by
  constructor
  · intro h i
    have val := defect a f norm
    rw [h] at val
    have bound : (a i - a (f i))^2 ≤ ∑ j, (a j - a (f j))^2 :=
      Finset.single_le_sum (f := fun j => (a j-a (f j))^2)
        (fun j _ => sq_nonneg _) (Finset.mem_univ i)
    nlinarith
  · intro h
    apply Eq.trans _ norm
    apply Finset.sum_congr rfl
    intro i _
    rw [← h i, sq]

theorem minimax_bound (p : ι → ℝ) (b t : ℝ)
    (all : ∀ i, t ≤ p i) (avg : ∑ i, p i ≤ Fintype.card ι * b)
    (nonempty : 0 < Fintype.card ι) : t ≤ b := by
  have eq : ∑ _i : ι, t = Fintype.card ι * t := by simp
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => all i)
  rw [eq] at h
  exact le_of_mul_le_mul_left (h.trans avg) (by positivity)

end

theorem two_step (n j : ℝ) :
    j*(n-j+1)+(j+1)*(n-j)=n+2*j*(n-j) := by ring

theorem off_diagonal (n j : ℝ) :
    (j+1)*(n-j)*(j+2)*(n-j-1)=
      4*((j+1)*(j+2)/2)*((n-j)*(n-j-1)/2) := by ring

theorem limiting_bias (x : ℝ) :
    1/2 + 2*x*(1-x) = 1-2*(1/2-x)^2 := by ring

theorem one_carrier (n : ℝ) (hn : 1 < n) :
    (1+(n-1)/(n*(n-1)/2))/2 = 1/2 + 1/n := by
  have : 0 < n-1 := by linarith
  have : 0 < n := by linarith
  field_simp

def steps : ℕ → ℤ → ℤ → ℤ → Bool
  | 0, _, _, _ => true
  | m+1, j, a, b =>
    let k := j*(j-1)*(37-j)*(36-j)
    let v := (5831-10*j*(35-j))*b - 25*k*a
    decide (0 < v) && steps m (j+2) b v

-- The off-diagonal product leading to layer j is
-- choose(j,2)*choose(35-j+2,2), times 10² for the denominator.
theorem below_target : steps 11 0 0 1 = true := by decide
theorem reaches_target : steps 11 1 0 1 = false := by decide

end Charge476

#print axioms Charge476.hop
#print axioms Charge476.joint_charge
#print axioms Charge476.closed_endpoint
#print axioms Charge476.separated
#print axioms Charge476.matched
#print axioms Charge476.conserve
#print axioms Charge476.defect
#print axioms Charge476.overlap
#print axioms Charge476.perfect
#print axioms Charge476.minimax_bound
#print axioms Charge476.two_step
#print axioms Charge476.off_diagonal
#print axioms Charge476.limiting_bias
#print axioms Charge476.one_carrier
#print axioms Charge476.below_target
#print axioms Charge476.reaches_target
