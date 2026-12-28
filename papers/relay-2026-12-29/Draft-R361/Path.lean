import Mathlib

/-!
R361. A quantitative CHSH witness from two local path pairs.
A path is a real vector (complex amplitudes can be viewed over the reals).
Endpoints are stacked, with the second middle outcome rephased upon a flip.
The theorem assumes conditional product questions, fixed local answer tables
and a common preparation for the alternative path measurements.
-/
namespace Path361
noncomputable section
open scoped RealInnerProductSpace

structure Paths (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℝ E] where
  left : E
  right : E
  total : ‖left‖^2 + ‖right‖^2 = 1

variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]

def Paths.prob (x : Paths E) (a : Bool) : ℝ :=
  if a then ‖x.right‖^2 else ‖x.left‖^2
def Paths.bias (x : Paths E) : ℝ := |‖x.left‖^2 - ‖x.right‖^2|
def Paths.err (x : Paths E) : ℝ := ‖x.left - x.right‖^2 / 2

theorem disk (x : Paths E) : x.bias^2 + (1 - 2*x.err)^2 ≤ 1 := by
  have inner : 1 - 2*x.err = 2*⟪x.left, x.right⟫ := by
    unfold Paths.err
    rw [norm_sub_sq_real]
    linarith [x.total]
  rw [inner, Paths.bias, sq_abs]
  have cs := abs_real_inner_le_norm x.left x.right
  have sq := pow_le_pow_left₀ (abs_nonneg _) cs 2
  rw [sq_abs] at sq
  have one : (‖x.left‖^2 + ‖x.right‖^2)^2 = 1 := by rw [x.total]; norm_num
  nlinarith only [sq,one]

theorem prob_min (x : Paths E) (a : Bool) :
    0 ≤ (1-x.bias)/2 ∧ (1-x.bias)/2 ≤ x.prob a := by
  unfold Paths.bias Paths.prob
  have eq := x.total
  constructor
  · have le : |‖x.left‖^2 - ‖x.right‖^2| ≤ 1 := by
      rw [abs_le]
      constructor <;> nlinarith [sq_nonneg ‖x.left‖,sq_nonneg ‖x.right‖]
    linarith
  · split <;> linarith [le_abs_self (‖x.left‖^2 - ‖x.right‖^2),
      neg_le_abs (‖x.left‖^2 - ‖x.right‖^2)]

def fails (A B : Bool → Bool) (a b : Bool) : Prop :=
  (xor (A a) (B b)) ≠ (a && b)

instance (A B : Bool → Bool) (a b : Bool) : Decidable (fails A B a b) := by
  unfold fails
  infer_instance

def loss (x : Paths E) (y : Paths F) (A B : Bool → Bool) : ℝ :=
  ∑ a : Bool, ∑ b : Bool, if fails A B a b then x.prob a * y.prob b else 0

theorem parity (A B : Bool → Bool) : ∃ a b : Bool, fails A B a b := by
  by_contra! h
  have no (a b : Bool) : xor (A a) (B b) = (a && b) := by
    simpa [fails] using h a b
  have q := no false false
  have r := no false true
  have s := no true false
  have t := no true true
  cases p : A false <;> cases u : A true <;>
    cases v : B false <;> cases w : B true <;>
    simp_all

theorem least_loss (x : Paths E) (y : Paths F) (A B : Bool → Bool) :
    (1-x.bias)*(1-y.bias)/4 ≤ loss x y A B := by
  obtain ⟨a,b,bad⟩ := parity A B
  have nonneg (i j : Bool) :
      0 ≤ if fails A B i j then x.prob i * y.prob j else (0 : ℝ) := by
    split
    · exact mul_nonneg (le_trans (prob_min x i).1 (prob_min x i).2)
        (le_trans (prob_min y j).1 (prob_min y j).2)
    · exact le_rfl
  have hx := prob_min x a
  have hy := prob_min y b
  unfold loss
  calc
    _ = (1-x.bias)/2 * ((1-y.bias)/2) := by ring
    _ ≤ x.prob a * y.prob b := mul_le_mul hx.2 hy.2 hy.1 (hx.1.trans hx.2)
    _ = (if fails A B a b then x.prob a * y.prob b else 0) := by rw [ite_eq_left bad]
    _ ≤ _ := by
      apply le_trans (Finset.single_le_sum (fun j _ => nonneg a j) (Finset.mem_univ b))
      exact Finset.single_le_sum (fun i _ => Finset.sum_nonneg fun j _ => nonneg i j)
        (Finset.mem_univ a)

theorem tangent {m r a b u v : ℝ} (hm : 0 ≤ m) (half : 2*m ≤ 1)
    (unit : m^2+r^2=1) (ua : a^2+(1-2*u)^2 ≤ 1) (ub : b^2+(1-2*v)^2 ≤ 1) :
    m*((1-a)*(1-b)) + 2*r*(1-m)*(u+v) ≥
      m*(1-m)^2 + 2*r*(1-m)*(1-r) := by
  have h : 2*r*(u+v-(1-r)) ≥
      m*((a-m)+(b-m)) + ((a-m)^2+(b-m)^2)/2 := by
    nlinarith only [unit,ua,ub,sq_nonneg (r-(1-2*u)),sq_nonneg (r-(1-2*v))]
  have j := mul_le_mul_of_nonneg_left h (show 0 ≤ 1-m by linarith)
  have k := mul_nonneg (show 0 ≤ 1-2*m by linarith) (add_nonneg (sq_nonneg (a-m)) (sq_nonneg (b-m)))
  have l := mul_nonneg hm (sq_nonneg (a+b-2*m))
  linarith only [j,k,l]

theorem path_bound (x : Paths E) (y : Paths F) (A B : Bool → Bool)
    {m r : ℝ} (hm : 0 ≤ m) (half : 2*m ≤ 1) (unit : m^2+r^2=1) :
    m*(1-m)^2 + 2*r*(1-m)*(1-r) ≤
    4*m*loss x y A B + 2*r*(1-m)*(x.err+y.err) := by
  have l := mul_le_mul_of_nonneg_left (least_loss x y A B) hm
  linarith only [l,tangent hm half unit (disk x) (disk y)]

theorem mixed {ι : Type*} [Fintype ι] (x : ι → Paths E) (y : ι → Paths F)
    (A B : ι → Bool → Bool) (w : ι → ℝ) (pos : ∀ i, 0 ≤ w i) (sum : ∑ i, w i = 1)
    {m r : ℝ} (hm : 0 ≤ m) (half : 2*m ≤ 1) (unit : m^2+r^2=1) :
    m*(1-m)^2 + 2*r*(1-m)*(1-r) ≤
    4*m*(∑ i, w i * loss (x i) (y i) (A i) (B i)) +
      2*r*(1-m)*(∑ i, w i * ((x i).err+(y i).err)) := by
  have h := Finset.sum_le_sum (s := Finset.univ) fun i _ =>
    mul_le_mul_of_nonneg_left (path_bound (x i) (y i) (A i) (B i) hm half unit) (pos i)
  rw [← Finset.sum_mul,sum,one_mul] at h
  refine h.trans_eq ?_
  rw [Finset.mul_sum,Finset.mul_sum,← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i _ => by ring

theorem one_fifth (x : Paths E) (y : Paths F) (A B : Bool → Bool) :
    (1:ℝ)/5 ≤ loss x y A B + 2*(x.err+y.err) := by
  have h := path_bound x y A B (m:=20/101) (r:=99/101)
    (by norm_num) (by norm_num) (by norm_num)
  have u : 0 ≤ x.err := by unfold Paths.err; positivity
  have v : 0 ≤ y.err := by unfold Paths.err; positivity
  linarith only [h,u,v]

theorem floor_test {l u v w : ℝ} (hu : 0 ≤ u) (hv : 0 ≤ v)
    (bound : 1/5 ≤ l + 2*(u+v))
    (weight : 19/20 * (9/64*l + 5/16*(u+v)) ≤ w) :
    171/6400 ≤ w := by
  linarith

theorem audit (x : Paths E) (y : Paths F) (A B : Bool → Bool)
    (w : ℝ) (hw : 19/20 * (9/64*loss x y A B + 5/16*(x.err+y.err)) ≤ w) :
    171/6400 ≤ w := by
  apply floor_test (l := loss x y A B) (u := x.err) (v := y.err)
    (by unfold Paths.err; positivity) (by unfold Paths.err; positivity)
    (one_fifth x y A B) hw

end
end Path361

#print axioms Path361.disk
#print axioms Path361.prob_min
#print axioms Path361.parity
#print axioms Path361.least_loss
#print axioms Path361.tangent
#print axioms Path361.path_bound
#print axioms Path361.mixed
#print axioms Path361.one_fifth
#print axioms Path361.floor_test
#print axioms Path361.audit
