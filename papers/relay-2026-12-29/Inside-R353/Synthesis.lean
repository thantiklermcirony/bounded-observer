import Echo
import Change

/-! R353. From the record law to an exact question for two chosen records.
All extra hypotheses of the final theorem are equalities or inequalities
on F alone. The operations on expressions expand into finite sums and
differences of record values. No matrix representation is used to define
the score. The one law supplies a representation, not the score or the
existence of records attaining it. -/

open Matrix InsideKernel.Reconstruction

namespace Synthesis353
noncomputable section

abbrev Mat (d : ℕ) := Matrix (Fin d) (Fin d) ℂ
variable {M : Type*} [Monoid M] [StarMul M] {F : M → ℂ} {d : ℕ}

abbrev Expr (M : Type*) := (M → ℂ) → ℂ

def atom (a : M) : Expr M := fun f => f a
def diff (x y : Expr M) : Expr M := fun f => x f - y f
def prod (x y : Expr M) : Expr M := fun f => x (fun a => y (fun b => f (a*b)))
def adj (x : Expr M) : Expr M := fun f => x (fun a => f (star a))

def side (p : M) (a : Bool) : Expr M := if a then atom p else diff (atom 1) (atom p)

def readPath (p u : M) (a b : Bool) : Expr M :=
  prod (prod (prod (prod (side p (!a)) (atom u)) (side p b)) (atom u)) (side p a)

def noRead (p u : M) (a : Bool) : Expr M :=
  prod (prod (side p (!a)) (prod (atom u) (atom u))) (side p a)

def energy (F : M → ℂ) (x : Expr M) : ℝ :=
  (prod (adj x) x F).re / (F 1).re

def withRead (F : M → ℂ) (p u : M) (a : Bool) :=
  energy F (readPath p u a true) + energy F (readPath p u a false)

def score (F : M → ℂ) (p u : M) : ℝ :=
  (withRead F p u true + withRead F p u false) -
    (energy F (noRead p u true) + energy F (noRead p u false))

/-- Quantifying over subtractive maps permits multiplication and adjoint
    without assuming complex linearity of adjoint. -/
def Represents (Q : QuantumWeb M d) (x : Expr M) (X : Mat d) : Prop :=
  ∀ T : Mat d → ℂ, (∀ a b, T (a-b) = T a - T b) →
    x (fun a => T (Q.act a)) = T X

variable {Q : QuantumWeb M d} {x y : Expr M} {X Y : Mat d}

theorem atom_ok (Q : QuantumWeb M d) (p : M) : Represents Q (atom p) (Q.act p) :=
  fun _ _ => rfl

theorem diff_ok (hx : Represents Q x X) (hy : Represents Q y Y) :
    Represents Q (diff x y) (X-Y) := by
  intro T h
  rw [diff,hx T h,hy T h,h]

theorem prod_ok (hx : Represents Q x X) (hy : Represents Q y Y) :
    Represents Q (prod x y) (X*Y) := by
  intro T h
  have step (a : M) : y (fun b => T (Q.act (a*b))) = T (Q.act a * Y) := by
    simp only [map_mul]
    exact hy (fun B => T (Q.act a * B)) (fun A B => by rw [mul_sub,h])
  rw [prod]
  simp only [step]
  exact hx (fun A => T (A*Y)) (fun A B => by rw [sub_mul,h])

theorem adj_ok (hx : Represents Q x X) : Represents Q (adj x) (Xᴴ) := by
  intro T h
  simp only [adj,Q.echo]
  exact hx (fun A => T Aᴴ) (fun A B => by rw [conjTranspose_sub,h])

theorem side_ok (Q : QuantumWeb M d) (p : M) (a : Bool) :
    Represents Q (side p a) (Change353.side (Q.act p) a) := by
  cases a with
  | true => exact atom_ok Q p
  | false =>
    have x := diff_ok (atom_ok Q 1) (atom_ok Q p)
    rw [map_one] at x
    exact x

theorem read_ok (Q : QuantumWeb M d) (p u : M) (a b : Bool) :
    Represents Q (readPath p u a b) (Change353.branch (Q.act p) (Q.act u) a b) :=
  prod_ok (prod_ok (prod_ok (prod_ok (side_ok Q p (!a)) (atom_ok Q u))
    (side_ok Q p b)) (atom_ok Q u)) (side_ok Q p a)

theorem unread_ok (Q : QuantumWeb M d) (p u : M) (a : Bool) :
    Represents Q (noRead p u a) (Change353.flip (Q.act p) (Q.act u * Q.act u) a) :=
  prod_ok (prod_ok (side_ok Q p (!a)) (prod_ok (atom_ok Q u) (atom_ok Q u))) (side_ok Q p a)

theorem dimension (h : ∀ g, (Q.act g).trace = F g) : (F 1).re = d := by
  rw [← h,map_one,trace_one,Fintype.card_fin,Complex.natCast_re]

theorem energy_ok (h : ∀ g, (Q.act g).trace = F g) (hx : Represents Q x X) :
    energy F x = Change353.prob 1 (Change353.gram X) := by
  have a := prod_ok (adj_ok hx) hx Matrix.trace Matrix.trace_sub
  rw [show (fun g => (Q.act g).trace) = F from funext h] at a
  rw [energy,a,dimension h,Change353.prob_trace]
  rfl

theorem score_ok (h : ∀ g, (Q.act g).trace = F g) (p u : M) :
    score F p u = Change353.m (Q.act p) (Q.act u) 1 - Change353.u (Q.act p) (Q.act u) 1 := by
  simp only [score,withRead,energy_ok h (read_ok Q p u _ _),energy_ok h (unread_ok Q p u _),
    Change353.m,Change353.u,Change353.measured,Change353.unread,
    Change353.readSide,Change353.prob_add]

/-- Nonempty trace, sharp binary question, fixed isometric step.
    Each equality is an observable word test on the starting functional. -/
structure Tests (F : M → ℂ) (p u : M) : Prop where
  nonempty : 0 < (F 1).re
  sharp : Echo353.defect F (star p) p = 0
  proj : Echo353.defect F (p*p) p = 0
  unit : Echo353.defect F (star u * u) 1 = 0

def Blocks (P U : Mat d) : Prop :=
  (∀ a, Echo353.side P (!a) * (U*U) * Echo353.side P a = 0) ∧
  (∀ a, Echo353.side P a * (U*(P+P-1)*U) * Echo353.side P a = 0)

/-- The two signs are exchanged and anticommute. The remaining factor L
    commutes with each sign. The factorisation is stated without radicals. -/
def Pair (P U : Mat d) : Prop :=
  let A := P+P-1
  let B := Uᴴ * A * U
  let L := U * (A+B)
  Uᴴ * B * U = A ∧ A * B = -B * A ∧
  B*B = 1 ∧ (A+B)*(A+B) = 1+1 ∧
  A*L = L*A ∧ B*L = L*B ∧ L*(A+B) = U+U

theorem extract {P U : Mat d} (idem : P*P=P) (unit : Uᴴ*U=1) (blocks : Blocks P U) :
    Pair P U := by
  obtain ⟨unread,signed⟩ := blocks
  have quiet : (P+P-1)*(U*U) = (U*U)*(P+P-1) := by
    rw [sub_mul,add_mul,one_mul,mul_sub,mul_add,mul_one,(Echo353.both P U idem).mp unread]
  have cross := Echo353.stop (P:=P) (signed true) (signed false)
  obtain ⟨a,b⟩ := Echo353.signedEcho unit quiet cross
  exact ⟨a,b,Echo353.from_blocks idem unit unread signed⟩

variable {p u : M}

theorem transfer (h : ∀ g, (Q.act g).trace = F g) (t : Tests F p u) :
    0 < d ∧ (Q.act p)ᴴ = Q.act p ∧ Q.act p * Q.act p = Q.act p ∧
    (Q.act u)ᴴ * Q.act u = 1 := by
  have hd := t.nonempty
  rw [dimension h] at hd
  have a := (Echo353.detect Q h _ _).mp t.sharp
  have b := (Echo353.detect Q h _ _).mp t.proj
  have c := (Echo353.detect Q h _ _).mp t.unit
  rw [Q.echo] at a
  rw [map_mul] at b
  rw [map_mul,Q.echo,map_one] at c
  exact ⟨by exact_mod_cast hd,a,b,c⟩

theorem test_iff (h : ∀ g, (Q.act g).trace = F g) (t : Tests F p u) :
    score F p u = 1/2 ↔ Blocks (Q.act p) (Q.act u) := by
  obtain ⟨hd,sharp,idem,unit⟩ := transfer h t
  rw [score_ok h]
  exact Change353.trace_blocks sharp idem unit hd

theorem law_bound (law : Law F) (t : Tests F p u) :
    score F p u ≤ 1/2 := by
  obtain ⟨n,R,h⟩ := (one_law_iff_quantum F).mp law
  obtain ⟨hd,sharp,idem,unit⟩ := transfer h t
  have nz : (1 : Mat n) ≠ 0 := by
    apply mt (Change353.mass_zero _).mpr
    rw [Change353.mass_one]
    exact_mod_cast hd.ne'
  rw [score_ok h]
  exact Change353.ceiling sharp idem unit nz

theorem parity (h : ∀ g, (Q.act g).trace = F g) (t : Tests F p u)
    (peak : score F p u = 1/2) : ∃ k : ℕ, d = k+k ∧ (F p).re = k := by
  obtain ⟨hd,sharp,idem,unit⟩ := transfer h t
  have nz : (1 : Mat d) ≠ 0 := by
    apply mt (Change353.mass_zero _).mpr
    rw [Change353.mass_one]
    exact_mod_cast hd.ne'
  rw [score_ok h] at peak
  have zero := ((Change353.equality sharp idem unit nz).mp peak).2
  have small : d * Change353.v (Q.act p) (Q.act u) 1 < 1 := by
    rw [zero,mul_zero]
    exact zero_lt_one
  have sides := Change353.small_return_balances sharp idem unit hd small
  obtain ⟨k,hk⟩ := Change353.integral_trace idem
  simp only [Change353.side,ite_true,Bool.false_eq_true,ite_false,trace_sub,
    trace_one,Fintype.card_fin,Complex.sub_re,Complex.natCast_re,hk] at sides
  refine ⟨k,?_,by rw [← h,hk]⟩
  exact_mod_cast (show (d:ℝ) = (k:ℝ)+k by linarith only [sides])

theorem cancel_double {X Y : Mat d} (e : X+X=Y+Y) : X=Y := by
  ext i j
  have k := congrArg (fun A : Mat d => A i j) e
  apply mul_left_cancel₀ (show (2 : ℂ) ≠ 0 by norm_num)
  rw [two_mul,two_mul]
  exact k

theorem off_diagonal {P D : Mat d} (idem : P*P=P)
    (cross : (P+P-1)*D = -D*(P+P-1)) :
    ∀ a, Echo353.side P a * D * Echo353.side P a = 0 := by
  rw [sub_mul,one_mul,add_mul,neg_mul,mul_sub,mul_one,mul_add] at cross
  have k : P*D = D-D*P := by
    apply cancel_double
    calc
      _ = -(D*P+D*P-D)+D := (sub_eq_iff_eq_add.mp cross)
      _ = _ := by abel
  intro a
  cases a with
  | true =>
    change P*D*P=0
    rw [k,sub_mul,mul_assoc,idem,sub_self]
  | false =>
    change (1-P)*D*(1-P)=0
    rw [sub_mul,one_mul,k,sub_sub_cancel,mul_sub,mul_one,mul_assoc,idem,sub_self]

theorem recover {P U : Mat d} (idem : P*P=P) (unit : Uᴴ*U=1) (pair : Pair P U) :
    Blocks P U := by
  let A := P+P-1
  let B := Uᴴ*A*U
  have right := mul_eq_one_comm.mp unit
  have first : Uᴴ*B*U=A := pair.1
  have anti : A*B = -B*A := pair.2.1
  have b : U*B=A*U := by
    unfold B
    rw [←mul_assoc,←mul_assoc,right,one_mul]
  have a : U*A=B*U := by
    calc
      _ = U*(Uᴴ*B*U) := congrArg (U*·) first.symm
      _ = _ := by rw [←mul_assoc,←mul_assoc,right,one_mul]
  have quiet : A*(U*U) = U*U*A := by
    rw [←mul_assoc,←b,mul_assoc U B,←a,mul_assoc]
  have commute : P*(U*U) = U*U*P := by
    unfold A at quiet
    rw [sub_mul,add_mul,one_mul,mul_sub,mul_add,mul_one] at quiet
    exact cancel_double (sub_left_inj.mp quiet)
  refine ⟨(Echo353.both P U idem).mpr commute,?_⟩
  have d_eq : U*A*U = (U*U)*B := by rw [mul_assoc, mul_assoc U U B,b]
  apply off_diagonal idem
  change A*(U*A*U) = -(U*A*U)*A
  rw [d_eq,←mul_assoc,quiet,mul_assoc _ A B,anti,neg_mul,neg_mul,mul_neg,mul_assoc (U*U) B A]

theorem pair_iff (h : ∀ g, (Q.act g).trace = F g) (t : Tests F p u) :
    score F p u = 1/2 ↔ Pair (Q.act p) (Q.act u) := by
  obtain ⟨_,_,idem,unit⟩ := transfer h t
  rw [test_iff h t]
  exact ⟨extract idem unit,recover idem unit⟩

theorem full_support {P U Z : Mat d} (sharp : Pᴴ=P) (idem : P*P=P)
    (unit : Uᴴ*U=1) (nz : Z ≠ 0) (faithful : IsUnit Z) :
    Change353.m P U Z - Change353.u P U Z = 1/2 ↔ Pair P U := by
  have a : Change353.m P U Z - Change353.u P U Z = 1/2 ↔ Blocks P U := by
    simpa only [Blocks,Change353.flip,Change353.stay,Change353.phase,
      Change353.sign_eq,two_mul,Change353.side,Echo353.side] using
      Change353.full_test sharp idem unit nz faithful
  exact a.trans ⟨extract idem unit,recover idem unit⟩

def path (P U : Mat d) (a c b : Bool) :=
  Echo353.side P c * U * Echo353.side P b * U * Echo353.side P a

theorem endpoints {P U : Mat d} (blocks : Blocks P U) (a c : Bool) :
    path P U a c true = path P U a c false ∨
    path P U a c true = -path P U a c false := by
  by_cases h : c=a
  · subst c
    left
    apply sub_eq_zero.mp
    unfold path
    rw [←sub_mul,←sub_mul,←mul_sub]
    have k : Echo353.side P true - Echo353.side P false = P+P-1 := by
      change P-(1-P)=P+P-1
      abel
    rw [k,mul_assoc (Echo353.side P a) U, mul_assoc (Echo353.side P a) _ U]
    exact blocks.2 a
  · have q : c=(!a) := by cases c <;> cases a <;> simp_all
    subst c
    right
    apply add_eq_zero_iff_eq_neg.mp
    exact (Echo353.together P U a).trans (blocks.1 a)

open scoped Kronecker
def lifted (P U : Mat d) (a c b : Bool) (k : ℕ) :=
  path P U a c b ⊗ₖ (1 : Mat k)

/-- Equal unnormalised endpoint states, with arbitrary finite reference.
    This compares the two recorded branches without dividing by their mass. -/
theorem reference {P U : Mat d} (blocks : Blocks P U) (a c : Bool) (k : ℕ)
    (ρ : Matrix (Fin d × Fin k) (Fin d × Fin k) ℂ) :
    lifted P U a c true k * ρ * (lifted P U a c true k)ᴴ =
    lifted P U a c false k * ρ * (lifted P U a c false k)ᴴ := by
  rcases endpoints blocks a c with e|e
  · simp only [lifted,e]
  · have h : lifted P U a c true k = -lifted P U a c false k := by
      unfold lifted
      rw [e]
      ext i j
      change -(path P U a c false i.1 j.1) * (1 : Mat k) i.2 j.2 =
        -(path P U a c false i.1 j.1 * (1 : Mat k) i.2 j.2)
      rw [neg_mul]
    rw [h,conjTranspose_neg,neg_mul,neg_mul_neg]

/-- Every reconstruction agrees on both iff statements. -/
theorem synthesis (law : Law F) (t : Tests F p u) :
    score F p u ≤ 1/2 ∧
    ∃ n : ℕ, ∃ R : QuantumWeb M n, (∀ g, (R.act g).trace = F g) ∧
      0 < n ∧ (R.act p)ᴴ = R.act p ∧ R.act p * R.act p = R.act p ∧
      (R.act u)ᴴ * R.act u = 1 ∧
      (score F p u = 1/2 ↔ Blocks (R.act p) (R.act u)) ∧
      (score F p u = 1/2 ↔ Pair (R.act p) (R.act u)) ∧
      (score F p u = 1/2 → ∃ k : ℕ, n=k+k ∧ (F p).re=k) := by
  obtain ⟨n,R,h⟩ := (one_law_iff_quantum F).mp law
  obtain ⟨hd,a,b,c⟩ := transfer h t
  exact ⟨law_bound law t,n,R,h,hd,a,b,c,test_iff h t,pair_iff h t,parity h t⟩

/-- The extra scalar equality forces the same branch state even against a
    reference. It is a hypothesis to test, not a consequence of Law. -/
theorem at_peak (law : Law F) (t : Tests F p u) (peak : score F p u = 1/2) :
    ∃ n k : ℕ, ∃ R : QuantumWeb M n, (∀ g, (R.act g).trace = F g) ∧
      0 < n ∧ n=k+k ∧ (F p).re=k ∧
      Pair (R.act p) (R.act u) ∧
      ∀ (a c : Bool) (r : ℕ) (ρ : Matrix (Fin n × Fin r) (Fin n × Fin r) ℂ),
        let K := lifted (R.act p) (R.act u) a c
        K true r * ρ * (K true r)ᴴ = K false r * ρ * (K false r)ᴴ := by
  obtain ⟨_,n,R,h,hd,_,_,_,blocks,pair,even⟩ := synthesis law t
  obtain ⟨k,nk,fk⟩ := even peak
  exact ⟨n,k,R,h,hd,nk,fk,pair.mp peak,reference (blocks.mp peak)⟩

end
end Synthesis353
#print axioms Synthesis353.atom_ok
#print axioms Synthesis353.diff_ok
#print axioms Synthesis353.prod_ok
#print axioms Synthesis353.adj_ok
#print axioms Synthesis353.side_ok
#print axioms Synthesis353.read_ok
#print axioms Synthesis353.unread_ok
#print axioms Synthesis353.dimension
#print axioms Synthesis353.energy_ok
#print axioms Synthesis353.score_ok
#print axioms Synthesis353.extract
#print axioms Synthesis353.transfer
#print axioms Synthesis353.test_iff
#print axioms Synthesis353.law_bound
#print axioms Synthesis353.parity
#print axioms Synthesis353.cancel_double
#print axioms Synthesis353.off_diagonal
#print axioms Synthesis353.recover
#print axioms Synthesis353.pair_iff
#print axioms Synthesis353.full_support
#print axioms Synthesis353.endpoints
#print axioms Synthesis353.reference
#print axioms Synthesis353.synthesis
#print axioms Synthesis353.at_peak
