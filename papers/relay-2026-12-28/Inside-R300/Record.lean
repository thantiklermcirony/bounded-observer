import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

open Finset
open scoped RealInnerProductSpace
namespace Record300
noncomputable section
set_option maxHeartbeats 1200000

variable {W Q E : Type*} [Fintype W] [Fintype Q]
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]

def decode (s : W → Q → ℝ) (v : Q → ℝ) (A : Q → E) (x : W) : E :=
  ∑ i, (s x i * v i) • A i

def advantage (s : W → Q → ℝ) (Y : W → E) (A : Q → E) (i : Q) : ℝ :=
  ∑ x, s x i * ⟪Y x,A i⟫

theorem energy [DecidableEq Q] (s : W → Q → ℝ) (v : Q → ℝ) (A : Q → E)
    (h : ∀ i j, ∑ x, s x i * s x j = if i=j then (Fintype.card W : ℝ) else 0) :
    ∑ x, ‖decode s v A x‖^2 = (Fintype.card W : ℝ) * ∑ i, v i^2 * ‖A i‖^2 := by
  simp only [← real_inner_self_eq_norm_sq,decode,sum_inner,inner_sum,
    real_inner_smul_left,real_inner_smul_right]
  rw [sum_comm,mul_sum]
  apply sum_congr rfl
  intro i _
  rw [sum_comm]
  trans ∑ j, (∑ x, s x i * s x j) * (v i * v j * ⟪A j,A i⟫)
  · apply sum_congr rfl
    intro j _
    rw [sum_mul]
    apply sum_congr rfl
    intro x _
    ring
  · simp [h,ite_mul,sq,mul_assoc]

theorem pairing (s : W → Q → ℝ) (v : Q → ℝ) (Y : W → E) (A : Q → E) :
    ∑ x, ⟪Y x,decode s v A x⟫ = ∑ i, v i * advantage s Y A i := by
  simp only [advantage,decode,inner_sum,real_inner_smul_right,mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro x _
  ring

theorem deficit [DecidableEq Q] (s : W → Q → ℝ) (v : Q → ℝ) (Y : W → E) (A : Q → E)
    (h : ∀ i j, ∑ x, s x i * s x j = if i=j then (Fintype.card W : ℝ) else 0)
    (hv : ∑ i, v i^2 = 1) :
    2*((Fintype.card W : ℝ) - ∑ i, v i * advantage s Y A i) =
    (∑ x, (1 - ‖Y x‖^2)) +
    Fintype.card W * (∑ i, v i^2 * (1 - ‖A i‖^2)) +
    ∑ x, ‖Y x - decode s v A x‖^2 := by
  simp only [norm_sub_sq_real,mul_sub,mul_one,sum_sub_distrib,sum_add_distrib,sum_const,
    card_univ,nsmul_eq_mul,← mul_sum,energy s v A h,pairing,hv]
  ring

theorem late_bound [DecidableEq Q] (s : W → Q → ℝ) (v : Q → ℝ) (Y : W → E) (A : Q → E)
    (h : ∀ i j, ∑ x, s x i * s x j = if i=j then (Fintype.card W : ℝ) else 0)
    (hv : ∑ i, v i^2 = 1) (hy : ∀ x, ‖Y x‖^2 ≤ 1) (ha : ∀ i, ‖A i‖^2 ≤ 1) :
    (∑ i, v i * advantage s Y A i) ≤ (Fintype.card W : ℝ) ∧
    ((∑ i, v i * advantage s Y A i) = (Fintype.card W : ℝ) →
    ∀ x, Y x = decode s v A x) := by
  have he := deficit s v Y A h hv
  have ht : 0 ≤ ∑ x, (1 - ‖Y x‖^2) := sum_nonneg fun x _ => sub_nonneg.mpr (hy x)
  have hu : 0 ≤ (Fintype.card W : ℝ) * (∑ i, v i^2 * (1 - ‖A i‖^2)) :=
    mul_nonneg (by positivity) (sum_nonneg fun i _ =>
      mul_nonneg (sq_nonneg _) (sub_nonneg.mpr (ha i)))
  have hr : 0 ≤ ∑ x, ‖Y x - decode s v A x‖^2 := sum_nonneg fun _ _ => sq_nonneg _
  constructor
  · linarith
  intro hhit x
  have hb := single_le_sum (s:=univ)
    (f:=fun y => ‖Y y - decode s v A y‖^2) (fun y _ => sq_nonneg _) (mem_univ x)
  have hz : ‖Y x - decode s v A x‖^2 ≤ 0 := by linarith
  exact sub_eq_zero.mp (norm_eq_zero.mp (by nlinarith [norm_nonneg (Y x - decode s v A x)]))

variable {R : Type*} [Ring R]

theorem four_flips (L A B : R)
    (h1 : (L+A+B)^2=1) (h2 : (L+A-B)^2=1)
    (h3 : (L-A+B)^2=1) (h4 : (L-A-B)^2=1)
    (hz : ∀ x : R, 4*x=0 → x=0) :
    A*B+B*A=0 := by
  apply hz
  calc
    _ = (L+A+B)^2-(L+A-B)^2-(L-A+B)^2+(L-A-B)^2 := by noncomm_ring
    _ = 0 := by rw [h1,h2,h3,h4]; simp

theorem reflection (U L A : R) (hp : U*(L+A) = (L-A)*U)
    (hm : U*(L-A)=(L+A)*U) (hz : ∀ x : R, 2*x=0 → x=0) :
    U*L=L*U ∧ U*A + A*U=0 := by
  constructor
  · apply sub_eq_zero.mp
    apply hz
    calc
      _ = U*(L+A)-(L-A)*U + (U*(L-A)-(L+A)*U) := by noncomm_ring
      _ = 0 := by rw [hp,hm]; simp
  · apply hz
    calc
      _ = U*(L+A)-(L-A)*U - (U*(L-A)-(L+A)*U) := by noncomm_ring
      _ = 0 := by rw [hp,hm]; simp

theorem mirror (J A B : R) (hj : J*A= -(A*J)) (hk : J*B=B*J) (hb : B*A= -(A*B)) :
    (J*A)*B= -(B*(J*A)) ∧ (J*A)*A= -(A*(J*A)) := by
  constructor
  · rw [← mul_assoc B,← hk,mul_assoc J B,hb,mul_neg,neg_neg,mul_assoc]
  · rw [← mul_assoc A,← neg_eq_iff_eq_neg.mpr hj,neg_mul,neg_neg]

theorem axial_square (A B : R) (ha : A^2=1) :
    (B+A)^2=B^2+1+(B*A+A*B) := by
  calc
    _ = B^2+A^2+(B*A+A*B) := by noncomm_ring
    _ = _ := by rw [ha]

theorem square_of_sum (A B : R) (h : A*B+B*A=0) :
    (A+B)^2=A^2+B^2 := by
  calc
    _ = A^2+B^2+(A*B+B*A) := by noncomm_ring
    _ = _ := by rw [h,add_zero]

theorem mirror_square (J A : R) (hj : J*A= -(A*J)) (h1 : J^2=1) (h2 : A^2=1) :
    (J*A)^2= -1 := by
  rw [sq,mul_assoc,← mul_assoc A,← neg_eq_iff_eq_neg.mpr hj,neg_mul,mul_neg,
    mul_assoc J A,← sq A,h2,mul_one,← sq J,h1]

omit [Fintype Q] in
theorem shell (B : R) (A : Q → R)
    (hb : ∀ i, B*A i+A i*B=0)
    (ha : ∀ i j, i≠j → A i*A j+A j*A i=0) (S : Finset Q) :
    (B+∑ i ∈ S,A i)^2=B^2+∑ i ∈ S,(A i)^2 := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | @insert i S hi ih =>
    have h : (B+∑ j ∈ S,A j)*A i + A i*(B+∑ j ∈ S,A j) = 0 := by
      rw [add_mul,mul_add,add_add_add_comm,hb,zero_add,sum_mul,mul_sum,← sum_add_distrib]
      exact sum_eq_zero fun j hj => ha j i (by intro he; exact hi (he ▸ hj))
    rw [sum_insert hi,sum_insert hi,add_comm (A i),← add_assoc,square_of_sum _ _ h,
      ih,add_assoc,add_comm _ (A i ^ 2)]

theorem plane_rival (B A C : R) (hb : B^2=1) (ha : A^2=1)
    (hc : B*C+C*B=0) (ht : B*A=A*B) :
    (B+C)^2=1+C^2 ∧ (B+A)^2=1+1+2*(B*A) := by
  rw [square_of_sum _ _ hc,axial_square A B ha,hb,← ht,two_mul]
  exact ⟨rfl,rfl⟩

theorem anchor {t d w residual : Q → ℝ} {c e f : ℝ}
    (h0 : |c| ≤ e) (hp : ∀ i, |c+d i| ≤ e)
    (ht : ∀ i, t i = w i * (c+d i)) (hz : ∀ i, residual i = w i * d i)
    (hf : f = c + ∑ i, residual i) :
    |f| ≤ |1 - ∑ i, w i| * e + ∑ i, |w i| * e := by
  have hi : f = (1 - ∑ i, w i)*c + ∑ i, t i := by
    rw [hf,sub_mul,one_mul,sum_mul]
    simp only [ht,hz,mul_add,sum_add_distrib]
    ring
  rw [hi]
  refine (abs_add_le _ _).trans (add_le_add ?_ ?_)
  · rw [abs_mul]
    exact mul_le_mul_of_nonneg_left h0 (abs_nonneg _)
  · refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum ?_)
    intro i _
    rw [ht,abs_mul]
    exact mul_le_mul_of_nonneg_left (hp i) (abs_nonneg _)

theorem rigidity {a b : ℝ} (h : ∀ r : ℝ, 0 ≤ a + r*b) : b=0 := by
  by_contra hb
  have he := h (-(a+1)/b)
  rw [div_mul_cancel₀ _ hb] at he
  linarith

theorem norm_bound (b : Q → ℝ)
    (hc : ∀ v : Q → ℝ, ∑ i, v i^2 = 1 → ∑ i, v i*b i ≤ 1) :
    ∑ i, b i^2 ≤ 1 := by
  by_contra! hx
  let t := ∑ i, b i^2
  have ht : 1 < t := hx
  have hz : 0 < t := by linarith
  have hs : 0 < Real.sqrt t := Real.sqrt_pos.mpr hz
  have hs2 := Real.sq_sqrt hz.le
  have h := hc (fun i => b i / Real.sqrt t) (by
    simp only [div_pow,← sum_div,hs2]
    exact div_self hz.ne')
  simp only [div_mul_eq_mul_div,← sq,← sum_div] at h
  have he : t ≤ Real.sqrt t := by simpa only [one_mul] using (div_le_iff₀ hs).mp h
  nlinarith

theorem three_questions {a b c : ℝ} (h : a^2+b^2+c^2 ≤ 1) :
    (a+b+c)^2 ≤ 3 := by
  nlinarith [sq_nonneg (a-b),sq_nonneg (b-c),sq_nonneg (c-a)]

theorem one_list {score whole : ℝ} (hl : 3*score ≤ 2+whole) (hw : whole ≤ 1/4) :
    score ≤ 3/4 := by linarith

theorem cone_interval (t x : ℝ) :
    0 ≤ t-x ∧ 0 ≤ t+x ↔ |x| ≤ t := by
  rw [abs_le]
  constructor <;> rintro ⟨h,k⟩ <;> constructor <;> linarith

theorem error_bar (M p err z : ℝ) (hp : 0 < p)
    (h1 : -err ≤ M + p*z) (h2 : -err ≤ M - p*z) :
    |z| ≤ (M+err)/p := by
  rw [abs_le]
  constructor
  · rw [← neg_div,div_le_iff₀ hp]
    linarith
  · rw [le_div_iff₀ hp]
    linarith

end

#print axioms energy
#print axioms pairing
#print axioms deficit
#print axioms late_bound
#print axioms four_flips
#print axioms reflection
#print axioms mirror
#print axioms axial_square
#print axioms square_of_sum
#print axioms mirror_square
#print axioms shell
#print axioms plane_rival
#print axioms anchor
#print axioms rigidity
#print axioms norm_bound
#print axioms three_questions
#print axioms one_list
#print axioms cone_interval
#print axioms error_bar
end Record300
