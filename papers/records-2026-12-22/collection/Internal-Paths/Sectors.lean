import Inside

noncomputable section
open Matrix Kronecker NormedSpace
open InsideKernel.Reconstruction ObserverClosure InternalReader

namespace ThermalPath

variable {X Y Z : Type*} [Fintype X] [DecidableEq X] [Fintype Y] [DecidableEq Y]
    [Fintype Z] [DecidableEq Z]

/-- Negative inverse-temperature times the energy (up to a scalar shift),
in the frame that follows the gates at each step. -/
def sectors (A B : Matrix X X ℝ) (P : Matrix Z Z ℂ) :=
  Complex.ofRealHom.mapMatrix A ⊗ₖ P + Complex.ofRealHom.mapMatrix B ⊗ₖ (1 - P)

theorem sector_pow (A B : Matrix X X ℝ) (P : Matrix Z Z ℂ) (h : P * P = P) (k : ℕ) :
    sectors A B P ^ k = sectors (A^k) (B^k) P := by
  have u : P * (1-P) = 0 := by rw [mul_sub,mul_one,h,sub_self]
  have v : (1-P) * P = 0 := by rw [sub_mul,one_mul,h,sub_self]
  have w : (1-P) * (1-P) = 1-P := by rw [mul_sub,mul_one,v,sub_zero]
  induction k with
  | zero =>
    simp only [pow_zero,sectors,map_one,← Matrix.kronecker_add,add_sub_cancel,
      Matrix.one_kronecker_one]
  | succ k ih =>
    rw [pow_succ,ih,pow_succ,pow_succ]
    simp only [sectors,map_mul,add_mul,mul_add,← Matrix.mul_kronecker_mul,h,u,v,w,
      Matrix.kronecker_zero,add_zero,zero_add]

open scoped Matrix.Norms.Operator in
theorem endpoint (A B : Matrix X X ℝ) (P : Matrix Z Z ℂ) (h : P * P = P) (o : X) :
    (exp (sectors A B P)).submatrix (Prod.mk o) (Prod.mk o) =
      (↑(exp B o o) : ℂ) • 1 + (↑(exp A o o - exp B o o) : ℂ) • P := by
  ext i j
  have t := Matrix.hasSum_iff.mp (expSeries_hasSum_exp (𝕂 := ℂ) (sectors A B P)) (o,i) (o,j)
  have a := (Complex.hasSum_ofReal.mpr (InternalClock.at_site A o)).mul_right (P i j)
  have b := (Complex.hasSum_ofReal.mpr (InternalClock.at_site B o)).mul_right ((1 - P) i j)
  have c := a.add b
  simp only [expSeries_apply_eq,Matrix.smul_apply,smul_eq_mul,sector_pow A B P h] at t
  simp only [sectors,Matrix.add_apply,Matrix.kronecker_apply,RingHom.mapMatrix_apply,Matrix.map_apply,
    Complex.ofRealHom_eq_coe] at t
  simp only [Complex.ofReal_mul,Complex.ofReal_inv,Complex.ofReal_natCast] at c
  simp only [Matrix.submatrix_apply,Matrix.add_apply,Matrix.smul_apply,smul_eq_mul]
  simp only [mul_add,← mul_assoc] at t
  refine (t.unique c).trans ?_
  rw [Complex.ofReal_sub,Matrix.sub_apply]
  ring

variable {M I O : Type*} [Monoid M] [StarMul M] {n : ℕ} {W V : M → ℂ}
abbrev Data (n : ℕ) := Fin n × Fin n

/-- J embeds the balanced live input. U and V select the two live terminal
arms in the transported frame. Their action on J specifies which gates
were applied. The hypotheses here are supplied by the apparatus. -/
structure Ports (Q : QuantumWeb M n) (Z : Type*) [Fintype Z] [DecidableEq Z] (x y : M) where
  J : Matrix Z (Data n) ℂ
  U : Matrix (Data n) Z ℂ
  V : Matrix (Data n) Z ℂ
  r : ℝ
  iso : Jᴴ * J = 1
  leftIso : U * Uᴴ = 1
  rightIso : V * Vᴴ = 1
  cross : U * Vᴴ = 0
  balancedInput : r * r = 1 / 2
  left : U * J = (r : ℂ) • (Q.act x ⊗ₖ (1 : Mat n))
  right : V * J = (r : ℂ) • ((1 : Mat n) ⊗ₖ Q.act y)

variable {Q : QuantumWeb M n} {x y : M}

theorem projection (p : Ports Q Z x y) :
    (p.J * p.Jᴴ) * (p.J * p.Jᴴ) = p.J * p.Jᴴ := by
  rw [Matrix.mul_assoc, ← Matrix.mul_assoc p.Jᴴ, p.iso,Matrix.one_mul]

theorem overlap (p : Ports Q Z x y) :
    p.U * (p.J * p.Jᴴ) * p.Vᴴ =
    (1/2 : ℂ) • ((Q.act x ⊗ₖ (1 : Mat n)) * ((1 : Mat n) ⊗ₖ Q.act y)ᴴ) := by
  have h : (p.r : ℂ) * p.r = 1/2 := by
    rw [← Complex.ofReal_mul,p.balancedInput,Complex.ofReal_div,Complex.ofReal_one,
      Complex.ofReal_ofNat]
  rw [← Matrix.mul_assoc, Matrix.mul_assoc (p.U * p.J), ← Matrix.conjTranspose_mul,
    p.left,p.right,Matrix.conjTranspose_smul,Matrix.smul_mul,Matrix.mul_smul,smul_smul,
    Complex.star_def,Complex.conj_ofReal,h]

def raw (D : Reader X) (p : Ports Q Z x y) :=
  (1 / ((D.partition : ℂ) * (n : ℂ)^2)) •
    (p.U * (exp (sectors D.free D.pinned (p.J * p.Jᴴ))).submatrix
      (Prod.mk D.out) (Prod.mk D.out) * p.Vᴴ)

theorem live_block (D : Reader X) (p : Ports Q Z x y) :
    raw D p = block Q (gain D) x y := by
  rw [raw,endpoint _ _ _ (projection p), Matrix.mul_add,Matrix.add_mul,
    Matrix.mul_smul,Matrix.mul_smul,Matrix.smul_mul,Matrix.smul_mul,Matrix.mul_one,
    p.cross,smul_zero,zero_add,overlap,smul_smul,smul_smul,block,gain,Complex.ofReal_div]
  congr 1
  simp only [div_eq_mul_inv, _root_.mul_inv_rev]
  ring

/-- Only the pairs used by the two finite tests need to be physically accessible. -/
def requested (a : I × O → M) (d : ℕ) (x y : M) : Prop :=
  (x = 1 ∧ y = 1) ∨
  (∃ i z, x = effect a i z ∧ y = 1) ∨
  (∃ i z t, x = effect a i z * effect a i t ∧ y = 1) ∨
  (∃ u v, List.length u < d ∧ List.length v < d ∧ x = trip a u ∧ y = trip a v)

def reports (D : Reader X) (Q : QuantumWeb M n) (R : M → M → ℝ)
    (ask : M → M → Prop) : Prop :=
  ∀ x y, ask x y → ∃ (Z : Type) (_ : Fintype Z) (_ : DecidableEq Z)
    (p : Ports Q Z x y), R x y = 2 * (trace (raw D p)).re

def ratio (R : M → M → ℝ) (x y : M) := R x y / R 1 1

variable {a : I × O → M} {d : ℕ} {R S : M → M → ℝ} {D : Reader X}

theorem measured (h : reports D Q R (requested a d)) (req : requested a d x y) :
    R x y = signal Q (gain D) x y := by
  obtain ⟨Z,_,_,p,e⟩ := h x y req
  rw [e,live_block,signal]

theorem calibrated (h : reports D Q R (requested a d)) (req : requested a d x y) :
    ratio R x y = normalized Q (gain D) x y := by
  rw [ratio,measured h req,measured h (.inl ⟨rfl,rfl⟩),normalized]

theorem measured_check [Fintype O] (h : reports D Q R (requested a d)) (i : I) :
    check (fun g => ratio R g 1) a i = check (fun g => normalized Q (gain D) g 1) a i := by
  have single (z : O) := calibrated (x := effect a i z) (y := 1) h
    (.inr (.inl ⟨i,z,rfl,rfl⟩))
  have double (z t : O) := calibrated (x := effect a i z * effect a i t) (y := 1) h
    (.inr (.inr (.inl ⟨i,z,t,rfl,rfl⟩)))
  simp only [check,single,double,calibrated (x := 1) (y := 1) h (.inl ⟨rfl,rfl⟩)]

theorem measured_pairs {m : ℕ} {P : QuantumWeb M m} {F : Reader Y}
    (h : reports D Q R (requested a d)) (j : reports F P S (requested a d)) :
    paired (ratio R) (ratio S) a d ↔
    paired (normalized Q (gain D)) (normalized P (gain F)) a d := by
  unfold paired
  have eq (u v : List (I × O)) (hu : u.length < d) (hv : v.length < d) :
      requested a d (trip a u) (trip a v) :=
    .inr (.inr (.inr ⟨u,v,hu,hv,rfl,rfl⟩))
  constructor <;> intro e u v hu hv
  · rw [← calibrated h (eq u v hu hv),← calibrated j (eq u v hu hv)]
    exact e u v hu hv
  · rw [calibrated h (eq u v hu hv),calibrated j (eq u v hu hv)]
    exact e u v hu hv

/-- One implication in both directions, from the exchange laws and specified
finite reader architecture to the exact empirical equivalence relation.
The quantifier over reports is conditional on physically available ports. -/
theorem in_the_world [Fintype O] (hw : Law W) (hv : Law V)
    (w0 : W 1 ≠ 0) (v0 : V 1 ≠ 0) (a : I × O → M)
    (gen : ∀ g, ∃ w, trip a w = g) (D : Reader X) (F : Reader Y) :
    ∃ (n m : ℕ) (Q : QuantumWeb M n) (P : QuantumWeb M m),
      W 1 = (n : ℂ) ∧ V 1 = (m : ℂ) ∧ 0 < n ∧ 0 < m ∧
      (∀ g, (Q.act g).trace = W g) ∧ (∀ g, (P.act g).trace = V g) ∧
      ∀ R S, reports D Q R (requested a (n^2 + m^2)) →
        reports F P S (requested a (n^2 + m^2)) →
        0 < R 1 1 ∧ 0 < S 1 1 ∧
        (((∀ i, check (fun g => ratio R g 1) a i = 0) ∧
            paired (ratio R) (ratio S) a (n^2 + m^2)) ↔
         (Book (record W a) ∧ Book (record V a) ∧ record W a = record V a ∧
          stable W V n m ∧ complete Q a ∧ complete P a)) := by
  obtain ⟨n,m,Q,P,en,em,hn,hm,hQ,hP,tw,tv,e⟩ := inside hw hv w0 v0 a gen D F
  refine ⟨n,m,Q,P,en,em,hn,hm,hQ,hP,?_⟩
  intro R S h j
  refine ⟨?_,?_,?_⟩
  · rw [measured h (.inl ⟨rfl,rfl⟩)]
    exact tw
  · rw [measured j (.inl ⟨rfl,rfl⟩)]
    exact tv
  · simp only [measured_check h,measured_pairs h j]
    exact e

end ThermalPath

#print axioms ThermalPath.sector_pow
#print axioms ThermalPath.endpoint
#print axioms ThermalPath.projection
#print axioms ThermalPath.overlap
#print axioms ThermalPath.live_block
#print axioms ThermalPath.measured
#print axioms ThermalPath.calibrated
#print axioms ThermalPath.measured_check
#print axioms ThermalPath.measured_pairs
#print axioms ThermalPath.in_the_world
