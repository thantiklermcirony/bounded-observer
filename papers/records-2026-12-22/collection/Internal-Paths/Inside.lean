import WholeLaw
import Heat

noncomputable section
open Matrix ComplexOrder
open InsideKernel.Reconstruction ObserverClosure

namespace InternalReader

variable {M I O : Type*} [Monoid M] [StarMul M] {W V : M → ℂ} {n m : ℕ}

section Balance
variable [Fintype O]

def effect (a : I × O → M) (i : I) (y : O) := star (a (i,y)) * a (i,y)

/-- The observable quadratic defect. Four letters suffice if an adjoint counts as one. -/
def check (r : M → ℝ) (a : I × O → M) (i : I) : ℝ :=
  (∑ y, ((∑ z, r (effect a i y * effect a i z)) - r (effect a i y))) -
  ((∑ y, r (effect a i y)) - r 1)

def residual (Q : QuantumWeb M n) (a : I × O → M) (i : I) : Mat n :=
  (∑ y, Q.act (effect a i y)) - 1

theorem hermitian_residual (Q : QuantumWeb M n) (a : I × O → M) (i : I) :
    (residual Q a i)ᴴ = residual Q a i := by
  simp [residual,effect,map_mul,Q.echo,Matrix.conjTranspose_sum]

theorem check_identity (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (a : I × O → M) (i : I) :
    check (fun g => (unitReturn W g).re) a i =
      (trace ((residual Q a i)ᴴ * residual Q a i)).re / (n : ℝ) := by
  have base (g : M) : (unitReturn W g).re = (trace (Q.act g)).re / (n : ℝ) := by
    rw [unitReturn,dim_read Q hQ,← hQ]
    rw [← Complex.ofReal_natCast, Complex.div_ofReal_re]
  rw [hermitian_residual]
  unfold check residual
  simp only [base,map_mul,map_one,sub_mul,one_mul,Matrix.sum_mul,mul_sub,mul_one,
    Matrix.mul_sum,Matrix.trace_sub,Matrix.trace_sum,Complex.sub_re,Complex.re_sum,
    sub_div,Finset.sum_div,Finset.sum_sub_distrib]
  rw [Finset.sum_comm]

theorem zero_check_iff (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (w0 : W 1 ≠ 0) (a : I × O → M) :
    (∀ i, check (fun g => (unitReturn W g).re) a i = 0) ↔ complete Q a := by
  have hn : (n : ℂ) ≠ 0 := (dim_read Q hQ) ▸ w0
  have nn : (n : ℝ) ≠ 0 := by exact_mod_cast hn
  change _ ↔ ∀ i, _
  apply forall_congr'
  intro i
  rw [check_identity Q hQ, div_eq_zero_iff, or_iff_left nn]
  have h := (Complex.nonneg_iff.mp (Matrix.posSemidef_conjTranspose_mul_self
    (residual Q a i)).trace_nonneg).2
  have key : (trace ((residual Q a i)ᴴ * residual Q a i)).re = 0 ↔
      trace ((residual Q a i)ᴴ * residual Q a i) = 0 := by
    exact ⟨fun e => Complex.ext e h.symm, fun e => by rw [e]; rfl⟩
  rw [key, Matrix.trace_conjTranspose_mul_self_eq_zero_iff, residual, sub_eq_zero]
  simp only [effect,map_mul,Q.echo]

theorem book_from_complete (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (w0 : W 1 ≠ 0) (a : I × O → M) (h : complete Q a) : Book (record W a) := by
  refine ⟨starts w0 a,positive Q hQ a,?_⟩
  intro i w
  have row (y : O) : trace (state Q a ((i,y)::w)) =
      trace ((Q.act (a (i,y)))ᴴ * Q.act (a (i,y)) * state Q a w) := by
    rw [step_state]
    change trace (Q.act (a (i,y)) * state Q a w * (Q.act (a (i,y)))ᴴ) = _
    rw [Matrix.trace_mul_comm (Q.act (a (i,y)) * state Q a w), Matrix.mul_assoc]
  simp only [← observed Q hQ,ObserverClosure.read,LinearMap.smul_apply,smul_eq_mul,
    Matrix.traceLinearMap_apply,row, ← Finset.mul_sum,← Matrix.trace_sum,
    ← Matrix.sum_mul,h i,one_mul]

theorem short_balance (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (w0 : W 1 ≠ 0) (a : I × O → M) (gen : ∀ g, ∃ w, trip a w = g) :
    (∀ i, check (fun g => (unitReturn W g).re) a i = 0) ↔
    balanced (record W a) (n^2) := by
  rw [zero_check_iff Q hQ w0,finite_book Q hQ w0]
  exact ⟨book_from_complete Q hQ w0 a,all_states Q hQ w0 a gen⟩

end Balance

section Score
open Kronecker
/-- The live off-diagonal block in a two-rail endpoint state. The identity
background has no such block. c includes the scalar clock response and the
partition factor per data dimension. -/
def block (Q : QuantumWeb M n) (c : ℝ) (x y : M) :
    Matrix (Fin n × Fin n) (Fin n × Fin n) ℂ :=
  ((c : ℂ) / (2 * (n : ℂ)^2)) •
    ((Q.act x ⊗ₖ (1 : Mat n)) * ((1 : Mat n) ⊗ₖ Q.act y)ᴴ)

def signal (Q : QuantumWeb M n) (c : ℝ) (x y : M) : ℝ :=
  2 * (trace (block Q c x y)).re

theorem signal_value (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (c : ℝ) (x y : M) :
    signal Q c x y = c * pairReading (unitReturn W) x y := by
  have e : trace (block Q c x y) =
      ((c : ℂ) / 2) * (unitReturn W x * star (unitReturn W y)) := by
    rw [block, Matrix.trace_smul, smul_eq_mul, Matrix.conjTranspose_kronecker,
      Matrix.conjTranspose_one, ← Matrix.mul_kronecker_mul, mul_one, one_mul,
      Matrix.trace_kronecker, Matrix.trace_conjTranspose, hQ, hQ]
    simp only [unitReturn,dim_read Q hQ,star_div₀,star_natCast]
    simp only [div_eq_mul_inv,_root_.mul_inv_rev,pow_two]
    ring
  rw [signal,e,pairReading]
  simp [Complex.mul_re]
  ring

def normalized (Q : QuantumWeb M n) (c : ℝ) (x y : M) : ℝ :=
  signal Q c x y / signal Q c 1 1

theorem cancel (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (w0 : W 1 ≠ 0) {c : ℝ} (hc : 0 < c) :
    normalized Q c = pairReading (unitReturn W) := by
  have h : pairReading (unitReturn W) 1 1 = 1 := by
    simp [pairReading,unitReturn,w0]
  funext x y
  rw [normalized, signal_value Q hQ, signal_value Q hQ, h,mul_one,
    mul_div_cancel_left₀ _ hc.ne']

def paired {A : Type*} (S T : M → M → ℝ) (a : A → M) (d : ℕ) : Prop :=
  ∀ u v : List A, u.length < d → v.length < d →
    S (trip a u) (trip a v) = T (trip a u) (trip a v)

omit [StarMul M] in
theorem first_reading (w0 : W 1 ≠ 0) :
    (fun g => pairReading (unitReturn W) g 1) = fun g => (unitReturn W g).re := by
  funext g
  simp [pairReading,unitReturn,w0]
end Score

/-- Each apparatus can have a different clock and temperature. The clock
matrices are the shifted negative energies multiplied by inverse temperature.
The partition factor is supplied per bare data dimension with the same shift. -/
structure Reader (X : Type*) [Fintype X] [DecidableEq X] where
  free : Matrix X X ℝ
  pinned : Matrix X X ℝ
  out : X
  root : X
  depth : ℕ
  partition : ℝ
  positive : 0 < partition
  entries : InternalClock.nn pinned
  order : InternalClock.below pinned free
  inPath : 0 < (free^depth) out root
  outPath : 0 < (free^depth) root out
  difference : pinned root root < free root root

variable {X Y : Type*} [Fintype X] [DecidableEq X] [Fintype Y] [DecidableEq Y]

def gain (D : Reader X) : ℝ :=
  (NormedSpace.exp D.free D.out D.out - NormedSpace.exp D.pinned D.out D.out) / D.partition

theorem gain_positive (D : Reader X) : 0 < gain D :=
  div_pos (InternalClock.warm_contrast D.entries D.order D.out D.root D.depth
    D.inPath D.outPath D.difference) D.positive

theorem reference_positive (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (w0 : W 1 ≠ 0) (D : Reader X) : 0 < signal Q (gain D) 1 1 := by
  rw [signal_value Q hQ]
  simpa [pairReading,unitReturn,w0] using gain_positive D

/-- One finite reconstruction test. The inputs on the left are normalized
signed endpoint traces, including four-letter comparisons of branch effects.
The conditions on accessible words and the form of the meter are explicit. -/
theorem inside [Fintype O] (hw : Law W) (hv : Law V)
    (w0 : W 1 ≠ 0) (v0 : V 1 ≠ 0) (a : I × O → M)
    (gen : ∀ g, ∃ w, trip a w = g) (D : Reader X) (F : Reader Y) :
    ∃ (n m : ℕ) (Q : QuantumWeb M n) (P : QuantumWeb M m),
      W 1 = (n : ℂ) ∧ V 1 = (m : ℂ) ∧ 0 < n ∧ 0 < m ∧
      (∀ g, (Q.act g).trace = W g) ∧ (∀ g, (P.act g).trace = V g) ∧
      0 < signal Q (gain D) 1 1 ∧ 0 < signal P (gain F) 1 1 ∧
      (((∀ i, check (fun g => normalized Q (gain D) g 1) a i = 0) ∧
         paired (normalized Q (gain D)) (normalized P (gain F)) a (n^2 + m^2)) ↔
       (Book (record W a) ∧ Book (record V a) ∧ record W a = record V a ∧
        stable W V n m ∧ complete Q a ∧ complete P a)) := by
  obtain ⟨n,m,en,em,hn,hm,eq⟩ := bounded_observer hw hv w0 v0 a gen
  obtain ⟨r,Q,hQ⟩ := (one_law_iff_quantum W).mp hw
  obtain ⟨t,P,hP⟩ := (one_law_iff_quantum V).mp hv
  have er : r = n := by exact_mod_cast (dim_read Q hQ).symm.trans en
  have et : t = m := by exact_mod_cast (dim_read P hP).symm.trans em
  subst r
  subst t
  refine ⟨n,m,Q,P,en,em,hn,hm,hQ,hP,reference_positive Q hQ w0 D,
    reference_positive P hP v0 F,?_⟩
  rw [cancel Q hQ w0 (gain_positive D),cancel P hP v0 (gain_positive F),
    first_reading w0, short_balance Q hQ w0 a gen]
  constructor
  · intro e
    obtain ⟨bw,bv,h,s,_,_⟩ := eq.mp e
    exact ⟨bw,bv,h,s,all_states Q hQ w0 a gen bw,all_states P hP v0 a gen bv⟩
  · rintro ⟨bw,bv,h,s,hc,hd⟩
    exact eq.mpr ⟨bw,bv,h,s,⟨Q,hQ,hc⟩,⟨P,hP,hd⟩⟩

end InternalReader

#print axioms InternalReader.hermitian_residual
#print axioms InternalReader.check_identity
#print axioms InternalReader.zero_check_iff
#print axioms InternalReader.book_from_complete
#print axioms InternalReader.short_balance
#print axioms InternalReader.signal_value
#print axioms InternalReader.cancel
#print axioms InternalReader.first_reading
#print axioms InternalReader.gain_positive
#print axioms InternalReader.reference_positive
#print axioms InternalReader.inside
