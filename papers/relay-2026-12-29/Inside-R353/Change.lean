import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Trace
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
open scoped ComplexOrder
open Matrix

/-! R353. Two ticks and a sharp binary test.
The branch operators are measured in composition order. The input label a
is read, the middle label b is either read, ignored without a read, or
phase-flipped. The operator identity precedes every scalar assertion.
The scalar test uses any preparation Z of nonzero mass, with density
Z Z† / tr(Z† Z). Only the converse for all blocks requires full support. -/

namespace Change353
noncomputable section
abbrev Mat (d : ℕ) := Matrix (Fin d) (Fin d) ℂ
variable {d : ℕ} {P U Z : Mat d}

def side (P : Mat d) (a : Bool) := if a then P else 1-P
def sign (P : Mat d) := P-(1-P)
def phase (P U : Mat d) := U * sign P * U
def gram (X : Mat d) := Xᴴ * X

def branch (P U : Mat d) (a b : Bool) :=
  side P (!a) * U * side P b * U * side P a
def flip (P W : Mat d) (a : Bool) := side P (!a) * W * side P a
def stay (P D : Mat d) (a : Bool) := side P a * D * side P a

def readSide (P U : Mat d) (a : Bool) :=
  gram (branch P U a true) + gram (branch P U a false)
def measured (P U : Mat d) := readSide P U true + readSide P U false
def unread (P U : Mat d) :=
  gram (flip P (U*U) true) + gram (flip P (U*U) false)
def returned (P U : Mat d) :=
  gram (stay P (phase P U) true) + gram (stay P (phase P U) false)

theorem sign_eq (P : Mat d) : sign P = 2*P-1 := by
  rw [sign,two_mul]
  abel

theorem complete (P : Mat d) (a : Bool) : side P (!a) + side P a = 1 := by
  cases a <;> simp [side]

theorem side_gram (sharp : Pᴴ=P) (proj : P*P=P) (a : Bool) :
    gram (side P a) = side P a := by
  cases a <;> simp [gram,side,sharp,mul_sub,sub_mul,proj]

theorem sign_unit (sharp : Pᴴ=P) (proj : P*P=P) :
    gram (sign P) = 1 := by
  simp only [gram,sign,conjTranspose_sub,sharp,conjTranspose_one]
  have a : P*(1-P)=0 := by rw [mul_sub,mul_one,proj,sub_self]
  have b : (1-P)*P=0 := by rw [sub_mul,one_mul,proj,sub_self]
  have c : (1-P)*(1-P)=1-P := by rw [sub_mul,one_mul,a,sub_zero]
  rw [sub_mul,mul_sub,mul_sub (1-P) P,proj,a,b,c]
  abel

theorem gram_mul (X Y : Mat d) :
    gram (X*Y) = Yᴴ * gram X * Y := by
  simp only [gram,conjTranspose_mul,mul_assoc]

theorem preserve (unit : gram U=1) (Y : Mat d) : gram (U * Y) = gram Y := by
  rw [gram_mul,unit,mul_one]
  rfl

theorem phase_unit (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) :
    gram (phase P U) = 1 := by
  rw [phase,mul_assoc,preserve (show gram U=1 from unit),
      preserve (sign_unit sharp proj)]
  exact unit

theorem parallelogram (X Y : Mat d) :
    gram (X+Y) + gram (X-Y) = (gram X+gram Y) + (gram X+gram Y) := by
  simp only [gram,conjTranspose_add,conjTranspose_sub,add_mul,mul_add,sub_mul,mul_sub]
  abel

theorem plus (P U : Mat d) (a : Bool) :
    branch P U a true + branch P U a false = flip P (U*U) a := by
  unfold branch flip
  rw [← add_mul,← add_mul,← mul_add]
  simp [side,mul_assoc]

theorem minus (P U : Mat d) (a : Bool) :
    branch P U a true - branch P U a false = flip P (phase P U) a := by
  unfold branch flip
  rw [← sub_mul,← sub_mul,← mul_sub]
  simp [side,phase,sign,mul_assoc]

theorem resolution (sharp : Pᴴ=P) (proj : P*P=P) {D : Mat d} (unit : gram D = 1)
    (a : Bool) :
    gram (flip P D a) + gram (stay P D a) = side P a := by
  unfold flip stay
  rw [mul_assoc,mul_assoc (side P a) D,gram_mul,gram_mul (side P a),
    side_gram sharp proj,side_gram sharp proj,←add_mul,←mul_add,complete,mul_one]
  exact (preserve unit (side P a)).trans (side_gram sharp proj a)

theorem balance_side (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) (a : Bool) :
    readSide P U a + readSide P U a + gram (stay P (phase P U) a) =
      gram (flip P (U*U) a) + side P a := by
  unfold readSide
  rw [← parallelogram,plus,minus,add_assoc,resolution sharp proj (phase_unit sharp proj unit)]

theorem balance (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) :
    measured P U + measured P U + returned P U = unread P U + 1 := by
  unfold measured returned unread
  calc
    _ = (readSide P U true + readSide P U true + gram (stay P (phase P U) true))
        + (readSide P U false + readSide P U false + gram (stay P (phase P U) false)) := by abel
    _ = _ := by
      rw [balance_side sharp proj unit,balance_side sharp proj unit,add_add_add_comm,
          show side P true + side P false = 1 from complete P false]

def mass (X : Mat d) : ℝ := (gram X).trace.re

def prob (Z A : Mat d) : ℝ := (Zᴴ*A*Z).trace.re / mass Z

theorem mass_nonneg (X : Mat d) : 0 ≤ mass X :=
  (Complex.nonneg_iff.mp (Matrix.posSemidef_conjTranspose_mul_self X).trace_nonneg).1

theorem mass_zero (X : Mat d) : mass X = 0 ↔ X = 0 := by
  constructor
  · intro h
    apply Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp
    exact Complex.ext h
      (Complex.nonneg_iff.mp (Matrix.posSemidef_conjTranspose_mul_self X).trace_nonneg).2.symm
  · intro h
    simp [h,mass,gram]

theorem mass_one (d : ℕ) : mass (1 : Mat d) = d := by
  simp [mass,gram,trace_one]

theorem prob_add (Z X Y : Mat d) :
    prob Z (X+Y) = prob Z X + prob Z Y := by
  simp only [prob,mul_add,add_mul,trace_add,Complex.add_re,add_div]

theorem prob_gram (Z X : Mat d) : prob Z (gram X) = mass (X*Z) / mass Z := by
  unfold prob
  rw [show mass (X*Z) = (Zᴴ*gram X*Z).trace.re by rw [mass,gram_mul]]

theorem prob_nonneg (Z X : Mat d) : 0 ≤ prob Z (gram X) := by
  rw [prob_gram]
  exact div_nonneg (mass_nonneg _) (mass_nonneg _)

theorem prob_zero (nz : Z ≠ 0) (X : Mat d) :
    prob Z (gram X) = 0 ↔ X*Z = 0 := by
  rw [prob_gram,div_eq_zero_iff,mass_zero,mass_zero,or_iff_left nz]

theorem prob_one (nz : Z ≠ 0) : prob Z 1 = 1 := by
  unfold prob
  rw [mul_one]
  exact div_self (mt (mass_zero Z).mp nz)

theorem prob_trace (X : Mat d) : prob 1 X = X.trace.re / d := by
  simp [prob,mass_one]

theorem pair_zero (nz : Z ≠ 0) (X : Bool → Mat d) :
    prob Z (gram (X true) + gram (X false)) = 0 ↔ ∀ a, X a * Z = 0 := by
  rw [prob_add,add_eq_zero_iff_of_nonneg (prob_nonneg _ _) (prob_nonneg _ _),
    prob_zero nz,prob_zero nz]
  constructor
  · intro h a
    cases a
    · exact h.2
    · exact h.1
  · exact fun h => ⟨h true,h false⟩

theorem pair_nonneg (Z : Mat d) (X : Bool → Mat d) :
    0 ≤ prob Z (gram (X true) + gram (X false)) := by
  rw [prob_add]
  exact add_nonneg (prob_nonneg _ _) (prob_nonneg _ _)

/-- Three procedures on the same preparation. -/
def m (P U Z : Mat d) := prob Z (measured P U)
def u (P U Z : Mat d) := prob Z (unread P U)
def v (P U Z : Mat d) := prob Z (returned P U)

theorem u_nonneg (P U Z : Mat d) : 0 ≤ u P U Z := pair_nonneg Z (flip P (U*U))
theorem v_nonneg (P U Z : Mat d) : 0 ≤ v P U Z := pair_nonneg Z (stay P (phase P U))

theorem gap (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) (nz : Z ≠ 0) :
    m P U Z - u P U Z = (1-u P U Z-v P U Z)/2 := by
  have h := congrArg (prob Z) (balance sharp proj unit)
  simp only [prob_add,prob_one nz] at h
  unfold m u v
  linarith only [h]

theorem ceiling (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) (nz : Z ≠ 0) :
    m P U Z - u P U Z ≤ 1/2 := by
  rw [gap sharp proj unit nz]
  linarith only [u_nonneg P U Z,v_nonneg P U Z]

theorem stability (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) (nz : Z ≠ 0)
    (ε : ℝ) : 1/2 - ε ≤ m P U Z - u P U Z ↔ u P U Z + v P U Z ≤ 2*ε := by
  rw [gap sharp proj unit nz]
  constructor <;> intro h <;> linarith only [h]

theorem equality (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) (nz : Z ≠ 0) :
    m P U Z - u P U Z = 1/2 ↔ u P U Z = 0 ∧ v P U Z = 0 := by
  rw [gap sharp proj unit nz,← add_eq_zero_iff_of_nonneg (u_nonneg P U Z) (v_nonneg P U Z)]
  constructor <;> intro h <;> linarith only [h]

/-- Without full support, equality detects only the tested input range. -/
theorem local_test (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) (nz : Z ≠ 0) :
    m P U Z - u P U Z = 1/2 ↔
      (∀ a, flip P (U*U) a * Z = 0) ∧ (∀ a, stay P (phase P U) a * Z = 0) := by
  rw [equality sharp proj unit nz]
  exact and_congr (pair_zero nz (flip P (U*U))) (pair_zero nz (stay P (phase P U)))

theorem full_test (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) (nz : Z ≠ 0)
    (faithful : IsUnit Z) :
    m P U Z - u P U Z = 1/2 ↔
      (∀ a, flip P (U*U) a = 0) ∧ (∀ a, stay P (phase P U) a = 0) := by
  have cancel (X : Mat d) : X*Z=0 ↔ X=0 := by
    constructor
    · intro h
      exact faithful.mul_right_cancel (h.trans (zero_mul _).symm)
    · intro h
      rw [h,zero_mul]
  simp only [local_test sharp proj unit nz,cancel]

/-- A single scalar equality for the uniform trace preparation detects all
    four forbidden blocks on the full space. -/
theorem trace_test (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) (hd : 0 < d) :
    (measured P U).trace.re / d - (unread P U).trace.re / d = 1/2 ↔
      (∀ a, side P (!a) * (U*U) * side P a = 0) ∧
      (∀ a, side P a * (U*(2*P-1)*U) * side P a = 0) := by
  have nz : (1 : Mat d) ≠ 0 := by
    apply mt (mass_zero _).mpr
    rw [mass_one]
    exact_mod_cast hd.ne'
  simpa only [m,u,prob_trace,flip,stay,phase,sign_eq] using
    full_test sharp proj unit nz isUnit_one

theorem trace_blocks (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) (hd : 0 < d) :
    m P U 1 - u P U 1 = 1/2 ↔
      (∀ a, side P (!a) * (U*U) * side P a = 0) ∧
      (∀ a, side P a * (U*(P+P-1)*U) * side P a = 0) := by
  simpa only [m,u,prob_trace,two_mul] using trace_test sharp proj unit hd

/-- When the middle side is read, return and flip exhaust the outcomes. -/
def returnPath (P U : Mat d) (a b : Bool) :=
  side P a * U * side P b * U * side P a

def returnSide (P U : Mat d) (a : Bool) :=
  gram (returnPath P U a true) + gram (returnPath P U a false)

def recordedReturn (P U Z : Mat d) :=
  prob Z (returnSide P U true + returnSide P U false)

theorem sum_gram (sharp : Pᴴ=P) (proj : P*P=P) (a : Bool) (X : Mat d) :
    gram (side P (!a) * X) + gram (side P a * X) = gram X := by
  rw [gram_mul,gram_mul (side P a),side_gram sharp proj,side_gram sharp proj,
    ←add_mul,←mul_add,complete,mul_one]
  rfl

theorem read_pair (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) (a b : Bool) :
    gram (branch P U a b) + gram (returnPath P U a b) =
      gram (side P b * (U * side P a)) := by
  simp only [branch,returnPath,mul_assoc]
  rw [sum_gram sharp proj,preserve (show gram U=1 from unit)]

theorem both_ends (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) (a : Bool) :
    readSide P U a + returnSide P U a = side P a := by
  unfold readSide returnSide
  rw [add_add_add_comm,read_pair sharp proj unit,read_pair sharp proj unit]
  exact (sum_gram sharp proj false (U * side P a)).trans
    ((preserve (show gram U=1 from unit) _).trans (side_gram sharp proj a))

theorem complementary (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) (nz : Z ≠ 0) :
    m P U Z + recordedReturn P U Z = 1 := by
  unfold m measured recordedReturn
  rw [←prob_add,add_add_add_comm,both_ends sharp proj unit,both_ends sharp proj unit,
    show side P true + side P false = 1 from complete P false,prob_one nz]

theorem measured_return (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) (nz : Z ≠ 0) :
    2 * recordedReturn P U Z = 1-u P U Z+v P U Z := by
  linarith only [gap sharp proj unit nz, complementary sharp proj unit nz]

/-- Row and column totals for uniform trace calibration. -/
theorem mass_adj (X : Mat d) : mass Xᴴ = mass X := by
  simp only [mass,gram,conjTranspose_conjTranspose]
  rw [trace_mul_comm]

theorem flux (sharp : Pᴴ=P) (proj : P*P=P) {W : Mat d} (unit : gram W = 1)
    (a : Bool) :
    mass (flip P W a) + mass (stay P W a) = (side P a).trace.re := by
  simp only [mass,← Complex.add_re,← trace_add,resolution sharp proj unit]

theorem reverse_flux (sharp : Pᴴ=P) (proj : P*P=P) {W : Mat d} (unit : gram W = 1) :
    mass (flip P W true) = mass (flip P W false) := by
  have rev : gram Wᴴ = 1 := by
    rw [gram,conjTranspose_conjTranspose]
    exact mul_eq_one_comm.mp unit
  have a := flux sharp proj unit true
  have b := flux sharp proj rev true
  have f : flip P Wᴴ true = (flip P W false)ᴴ := by
    simp [flip,side,sharp,mul_assoc]
  have s : stay P Wᴴ true = (stay P W true)ᴴ := by
    simp [stay,side,sharp,mul_assoc]
  rw [f,s,mass_adj,mass_adj] at b
  exact add_right_cancel (a.trans b.symm)

theorem diagonal_defect (sharp : Pᴴ=P) (proj : P*P=P) {D : Mat d} (unit : gram D = 1) :
    mass (stay P D true) - mass (stay P D false) =
      (side P true).trace.re - (side P false).trace.re := by
  linarith only [flux sharp proj unit true,flux sharp proj unit false,
    reverse_flux sharp proj unit]

theorem pair_sum (hd : 0 < d) (X : Bool → Mat d) :
    d * prob 1 (gram (X true) + gram (X false)) =
      mass (X true) + mass (X false) := by
  have hd' : (d : ℝ) ≠ 0 := by exact_mod_cast hd.ne'
  rw [prob_trace,mul_div_cancel₀ _ hd',trace_add,Complex.add_re]
  rfl

theorem flip_cost (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) (hd : 0 < d)
    (a : Bool) : mass (flip P (U*U) a) = d * u P U 1 / 2 := by
  have w : gram (U*U) = 1 := (preserve (show gram U=1 from unit) U).trans unit
  unfold u unread
  rw [pair_sum hd (flip P (U*U))]
  cases a <;> linarith only [reverse_flux sharp proj w]

theorem return_cost (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) (hd : 0 < d)
    (balanced : (side P true).trace.re = (side P false).trace.re)
    (a : Bool) : mass (stay P (phase P U) a) = d * v P U 1 / 2 := by
  unfold v returned
  rw [pair_sum hd (stay P (phase P U))]
  cases a <;> linarith only [diagonal_defect sharp proj (phase_unit sharp proj unit),balanced]

theorem integral_trace (proj : P*P=P) : ∃ n : ℕ, P.trace.re = n := by
  have idem : IsIdempotentElem P.mulVecLin := by
    change (Matrix.toLinAlgEquiv' P) * (Matrix.toLinAlgEquiv' P) = Matrix.toLinAlgEquiv' P
    rw [← map_mul,proj]
  refine ⟨Module.finrank ℂ (LinearMap.range P.mulVecLin),?_⟩
  rw [← P.trace_mulVecLin_eq,(LinearMap.isProj_range_iff_isIdempotentElem _).mpr idem |>.trace,
    Complex.natCast_re]

theorem small_return_balances (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1) (hd : 0 < d)
    (small : d * v P U 1 < 1) :
    (side P true).trace.re = (side P false).trace.re := by
  have integral (a : Bool) : ∃ n : ℕ, (side P a).trace.re = n := by
    apply integral_trace
    cases a <;> simp [side,proj,mul_sub,sub_mul]
  obtain ⟨j,jh⟩ := integral true
  obtain ⟨k,kh⟩ := integral false
  have diff := diagonal_defect sharp proj (phase_unit sharp proj unit)
  have sum : d * v P U 1 =
      mass (stay P (phase P U) true) + mass (stay P (phase P U) false) :=
    pair_sum hd (stay P (phase P U))
  rw [jh,kh] at diff ⊢
  have left : (j:ℝ) < (k:ℝ) + 1 := by
    linarith only [diff,sum,small,mass_nonneg (stay P (phase P U) false)]
  have right : (k:ℝ) < (j:ℝ) + 1 := by
    linarith only [diff,sum,small,mass_nonneg (stay P (phase P U) true)]
  have a : j < k+1 := by exact_mod_cast left
  have b : k < j+1 := by exact_mod_cast right
  exact_mod_cast (show j=k by omega)

theorem trace_calibration (sharp : Pᴴ=P) (proj : P*P=P) (unit : Uᴴ*U=1)
    (hd : 0 < d) (small : d * v P U 1 < 1) (a : Bool) :
    mass (flip P (U*U) a) = d * u P U 1 / 2 ∧
    mass (stay P (phase P U) a) = d * v P U 1 / 2 :=
  ⟨flip_cost sharp proj unit hd a,
    return_cost sharp proj unit hd (small_return_balances sharp proj unit hd small) a⟩

end
end Change353
#print axioms Change353.sign_eq
#print axioms Change353.complete
#print axioms Change353.side_gram
#print axioms Change353.sign_unit
#print axioms Change353.gram_mul
#print axioms Change353.preserve
#print axioms Change353.phase_unit
#print axioms Change353.parallelogram
#print axioms Change353.plus
#print axioms Change353.minus
#print axioms Change353.resolution
#print axioms Change353.balance_side
#print axioms Change353.balance
#print axioms Change353.mass_nonneg
#print axioms Change353.mass_zero
#print axioms Change353.mass_one
#print axioms Change353.prob_add
#print axioms Change353.prob_gram
#print axioms Change353.prob_nonneg
#print axioms Change353.prob_zero
#print axioms Change353.prob_one
#print axioms Change353.prob_trace
#print axioms Change353.pair_zero
#print axioms Change353.pair_nonneg
#print axioms Change353.u_nonneg
#print axioms Change353.v_nonneg
#print axioms Change353.gap
#print axioms Change353.ceiling
#print axioms Change353.stability
#print axioms Change353.equality
#print axioms Change353.local_test
#print axioms Change353.full_test
#print axioms Change353.trace_test
#print axioms Change353.trace_blocks
#print axioms Change353.sum_gram
#print axioms Change353.read_pair
#print axioms Change353.both_ends
#print axioms Change353.complementary
#print axioms Change353.measured_return
#print axioms Change353.mass_adj
#print axioms Change353.flux
#print axioms Change353.reverse_flux
#print axioms Change353.diagonal_defect
#print axioms Change353.pair_sum
#print axioms Change353.flip_cost
#print axioms Change353.return_cost
#print axioms Change353.integral_trace
#print axioms Change353.small_return_balances
#print axioms Change353.trace_calibration
