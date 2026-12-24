import Mathlib.Analysis.Complex.Basic
import Mathlib.Data.Matrix.Mul
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Algebraic certificates for ordered histories, the terminal pointer and latching.
   The finite matrix statements leave the explicit choice of chain and vector
   coefficients to the accompanying derivation. -/
namespace Clock
open Matrix Finset
noncomputable section
section Operators
variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable (H F W V : Matrix ι ι ℂ)

theorem dress (inv : V*W=1) (M : Matrix ι ι ℂ) :
    (W*H*V)*(W*M*V)-(W*M*V)*(W*H*V)=W*(H*M-M*H)*V := by
  have step : ∀ A B : Matrix ι ι ℂ, (W*A*V)*(W*B*V)=W*(A*B)*V := by
    intro A B
    rw [← mul_assoc, ← mul_assoc, mul_assoc (W*A) V W, inv, mul_one]
    simp only [mul_assoc]
  rw [step,step,mul_sub,sub_mul]

theorem stepPrefix (P X : Matrix ι ι ℂ) (inv : V*W=1) (step : F=W*P) :
    (F*V)*(W*X) = W*(P*X) := by
  rw [step,← mul_assoc,mul_assoc (W*P) V W,inv,mul_one,mul_assoc]

-- A commuting global test can be normalized even when it has a nonconstant
-- ready probability in the clock eigenspaces.
theorem normalize (M : Matrix ι ι ℂ) (inv : V*W=1) (fac : F=W*M) :
    V*F=M := by rw [fac,← mul_assoc,inv,one_mul]

-- First-site zero plus commutation propagate to every site in a finite path.
omit [DecidableEq ι] in
theorem noTerminal (x : ℕ → Matrix ι Unit ℂ) (n : ℕ)
    (comm : F*H=H*F) (zero : F*x 0=0)
    (first : H*x 0=x 1)
    (step : ∀ j, j+2≤n → H*x (j+1)=x j + x (j+2)) :
    F*x n=0 := by
  have aux (k : ℕ) (hk : k≤n) : F*x k=0 := by
    induction k using Nat.twoStepInduction with
    | zero => exact zero
    | one => rw [← first,← Matrix.mul_assoc,comm,Matrix.mul_assoc,zero,Matrix.mul_zero]
    | more j ih0 ih1 =>
      have h : F*(H*x (j+1))=0 := by
        rw [← Matrix.mul_assoc,comm,Matrix.mul_assoc,ih1 (by omega),Matrix.mul_zero]
      rwa [step j hk,Matrix.mul_add,ih0 (by omega),zero_add] at h
  exact aux n le_rfl

-- A row and column alternating on opposite parities evaluate the endpoint
-- difference, even if F has arbitrary entries between interior sites.
omit [DecidableEq ι] in
theorem cutOdd (e r : Matrix Unit ι ℂ) (o l : Matrix ι Unit ℂ)
    (left : e*H=r) (right : H*o=l) (pin : r*F=r) (off : F*l=0) :
    e*(H*F-F*H)*o=r*o := by
  rw [Matrix.mul_sub,← Matrix.mul_assoc,left,pin,Matrix.sub_mul,Matrix.mul_assoc e (F*H) o,
      Matrix.mul_assoc F H o,right,off,Matrix.mul_zero,sub_zero]

omit [DecidableEq ι] in
theorem cutEven (e : Matrix Unit ι ℂ) (o l r : Matrix ι Unit ℂ)
    (left : e*H=0) (right : H*o=l+r) (pin : F*r=r) (off : F*l=0) :
    e*(H*F-F*H)*o= -(e*r) := by
  rw [Matrix.mul_sub,← Matrix.mul_assoc,left,Matrix.zero_mul,zero_sub,Matrix.neg_mul, Matrix.mul_assoc,
      Matrix.mul_assoc F H o,right,Matrix.mul_add,off,pin,zero_add]
end Operators

theorem clockBudget (γ p q M : ℝ) (cap : γ^2≤p*q*M^2)
    (pos : 0<p*q) : γ^2/(p*q)≤M^2 :=
  (div_le_iff₀ pos).2 (by linarith only [cap])

-- Sharp diagonal ramp by alternating weights. k and j are real casts
-- of the integer parity counts.
theorem oddRamp (k : ℝ) (hk : 0<k) : k*(1/k)=1 := by field_simp
theorem evenRamp (k j : ℝ) (hk : 0<k) :
    (k-j)/(k*(k+1))+(j+1)/(k*(k+1))=1/k ∧
    j/(k*(k+1))+(k-j)/(k*(k+1))=1/(k+1) := by
  have h : 0<k+1 := by linarith
  constructor <;> field_simp <;> ring

theorem bipartite {ι κ : Type*} (I : Finset ι) (J : Finset κ)
    (x : ι → ℝ) (y : κ → ℝ) (w : ι → κ → ℝ) (p q : ℝ)
    (pos : ∀ i ∈ I, ∀ j ∈ J, 0≤w i j)
    (rows : ∀ i ∈ I, (∑ j ∈ J, w i j)*p^2=1)
    (cols : ∀ j ∈ J, (∑ i ∈ I, w i j)*q^2=1) :
    2*p*q*(∑ i ∈ I, ∑ j ∈ J, w i j*x i*y j) ≤
      (∑ i ∈ I, (x i)^2)+(∑ j ∈ J, (y j)^2) := by
  have a : (∑ i ∈ I, ∑ j ∈ J, w i j*(p*x i)^2) = ∑ i ∈ I, (x i)^2 := by
    apply sum_congr rfl
    intro i hi
    rw [← sum_mul,mul_pow,← mul_assoc,rows i hi,one_mul]
  have b : (∑ i ∈ I, ∑ j ∈ J, w i j*(q*y j)^2) = ∑ j ∈ J, (y j)^2 := by
    rw [sum_comm]
    apply sum_congr rfl
    intro j hj
    rw [← sum_mul,mul_pow,← mul_assoc,cols j hj,one_mul]
  rw [← a,← b,← sum_add_distrib,mul_sum]
  apply sum_le_sum
  intro i hi
  rw [← sum_add_distrib,mul_sum]
  apply sum_le_sum
  intro j hj
  linarith only [mul_nonneg (pos i hi j hj) (sq_nonneg (p*x i-q*y j))]

-- From a state-independent timing law on a common plateau.
theorem terminalLaw {ι : Type*} (J : Finset ι) (p : ι → ℝ) (r : ℝ)
    (ok : 0<∑ i ∈ J,p i) :
    (∑ i ∈ J,p i*r)/(∑ i ∈ J,p i)=r := by
  rw [← sum_mul]
  exact mul_div_cancel_left₀ r ok.ne'

theorem echo (w p q e : ℝ) (ok : 0<w)
    (trace : p-q=e) : (w*p-w*q)/w=e := by
  rw [← mul_sub,trace]
  exact mul_div_cancel_left₀ e ok.ne'

theorem interference (r s : ℝ) (unit : r^2+s^2=1) :
    (r+s)^2-(r-s)^2=4*r*s ∧
    (r+s)^2+(r-s)^2=2 := by
  constructor <;> linarith

theorem detuning (A B p : ℝ) (norm : A+B=1) :
    (A*(1-p)+B*p)-(A*p+B*(1-p))=(A-B)*(1-2*p) ∧
    (A*(1-p)+B*p)+(A*p+B*(1-p))=1 := by
  constructor <;> linarith

theorem jumpConservation (x y h : ℝ) : (x-h)+(y+h)=x+y := by ring

-- A directed sector cannot have a stationary positive mass before the latch.
theorem latch (r p : ℕ → ℝ) (n : ℕ)
    (rate : ∀ j, 0<r j) (start : r 0*p 0=0)
    (current : ∀ j, j+1≤n → r (j+1)*p (j+1) = r j*p j) :
    p n=0 := by
  have eq (j : ℕ) (hj : j≤n) : r j*p j=0 := by
    induction j with
    | zero => exact start
    | succ k ih => rw [current k hj]; exact ih (by omega)
  exact (mul_eq_zero.mp (eq n le_rfl)).resolve_left (rate n).ne'

theorem reverseLeak (s π : ℝ) (rate : 0<s) (terminal : 0<π) :
    0<s*π := mul_pos rate terminal

-- Equal-weight bins for simplicity. P is the ready probability; m and n
-- count unfinished and finished sites. The ratio of any two weights is ≤ b.
theorem odds {ι κ : Type*} (I : Finset ι) (J : Finset κ)
    (x : ι → ℝ) (y : κ → ℝ) (b : ℝ)
    (ratio : ∀ i ∈ I, ∀ j ∈ J, y j ≤ b*x i) :
    (I.card : ℝ)*(∑ j ∈ J,y j) ≤ b*(J.card : ℝ)*(∑ i ∈ I,x i) := by
  have e : (∑ i ∈ I, ∑ j ∈ J, y j) ≤ ∑ i ∈ I, ∑ _j ∈ J, b*x i :=
    sum_le_sum fun i hi => sum_le_sum fun j hj => ratio i hi j hj
  simp only [sum_const,nsmul_eq_mul,← mul_sum] at e
  linarith only [e]

theorem occupancy (m n b P : ℝ) (positive : 0<m+n*b)
    (ratio : m*P≤b*n*(1-P)) :
    P≤n*b/(m+n*b) := (le_div_iff₀ positive).2 (by linarith only [ratio])

theorem tail {ι : Type*} (J : Finset ι) (w k : ι → ℝ) (m t : ℝ)
    (ht : 0<t) (mass : ∑ i ∈ J,(w i)^2 ≤ 1/2)
    (cap : ∀ i ∈ J, (k i)^2≤m^2) :
    ∑ i ∈ J, (k i * w i/t)^2 ≤ m^2/(2*t^2) := by
  have h : ∑ i ∈ J, (k i*w i)^2 ≤ m^2*(1/2) := by
    calc
      _ ≤ ∑ i ∈ J, m^2*(w i)^2 := by
        apply sum_le_sum
        intro i hi
        rw [mul_pow]
        exact mul_le_mul_of_nonneg_right (cap i hi) (sq_nonneg _)
      _ ≤ _ := by rw [← mul_sum]; exact mul_le_mul_of_nonneg_left mass (sq_nonneg _)
  have hh : 0 < t^2 := sq_pos_of_pos ht
  calc
    _ = (∑ i ∈ J, (k i*w i)^2) / t^2 := by
      simp only [div_pow]
      simp only [div_eq_mul_inv, Finset.sum_mul]
    _ ≤ (m^2*(1/2))/ t^2 := div_le_div_of_nonneg_right h hh.le
    _ = m^2/(2*t^2) := by ring

-- A steady source replacing used tapes at the last bond has a rate limit.
theorem throughput {ι : Type*} (I : Finset ι) (w r : ι → ℝ) (P R J : ℝ)
    (mass : ∑ i ∈ I, w i = 1 - P)
    (pos : ∀ i ∈ I, 0 ≤ w i)
    (bound : ∀ i ∈ I, r i ≤ R)
    (flux : ∀ i ∈ I, r i * w i = J) :
    (I.card : ℝ) * J ≤ R * (1 - P) := by
  have h : ∑ _i ∈ I, J ≤ ∑ i ∈ I, R * w i :=
    sum_le_sum fun i hi => by
      rw [← flux i hi]
      exact mul_le_mul_of_nonneg_right (bound i hi) (pos i hi)
  simpa only [sum_const,nsmul_eq_mul,← mul_sum,mass] using h

end
end Clock

#print axioms Clock.dress
#print axioms Clock.stepPrefix
#print axioms Clock.normalize
#print axioms Clock.noTerminal
#print axioms Clock.cutOdd
#print axioms Clock.cutEven
#print axioms Clock.clockBudget
#print axioms Clock.oddRamp
#print axioms Clock.evenRamp
#print axioms Clock.bipartite
#print axioms Clock.terminalLaw
#print axioms Clock.echo
#print axioms Clock.interference
#print axioms Clock.detuning
#print axioms Clock.jumpConservation
#print axioms Clock.latch
#print axioms Clock.reverseLeak
#print axioms Clock.odds
#print axioms Clock.occupancy
#print axioms Clock.tail
#print axioms Clock.throughput
