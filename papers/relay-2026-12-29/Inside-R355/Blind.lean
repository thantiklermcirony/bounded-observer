import Mathlib.Analysis.Normed.Algebra.MatrixExponential
import Mathlib.Analysis.Matrix.Normed
import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
open Matrix NormedSpace
open scoped Matrix.Norms.Operator

/-! Two obstructions to identifying position with energy.

The first uses the equal split of energy between endpoints. Exact
operator proportionality of all changes forces a square to be block
diagonal. The second uses the sign symmetry of a real bipartite
hopping matrix. A pair of states have the same position data along
every finite branch of passive observations but opposite hopping
energies. Both conclusions are conditional on their respective
hypotheses.

Main results are sharp, no_travel, no_escape, twins, witness and
estimate. The theorem active gives a contrasting intervention for
arbitrary Hermitian hopping between consecutive levels. The finite
pulse spectral calculation and the norm error estimates from Local.md
are outside these statements. -/

namespace Blind355
noncomputable section
abbrev Mat (V : Type*) := Matrix V V ℂ
variable {V : Type*} [Fintype V] [DecidableEq V] {H K P Q X Y : Mat V}

def tick (H : Mat V) (t : ℝ) := NormedSpace.exp (t • ((-Complex.I) • H))
def change (H X : Mat V) (t : ℝ) := (tick H t)ᴴ * X * tick H t - X
def localE (H P : Mat V) := (1/2 : ℂ) • (H*P + P*H)
def shift (H : Mat V) (a : ℝ) := H - (a:ℂ) • (1 : Mat V)
def exactLaw (H P : Mat V) (a : ℝ) :=
  ∀ t : ℝ, change H (localE H P) t = (a:ℂ) • change H P t

theorem tick_deriv (H : Mat V) :
    HasDerivAt (tick H) ((-Complex.I) • H) 0 := by
  simpa only [zero_smul,NormedSpace.exp_zero,one_mul] using!
    hasDerivAt_exp_smul_const ((-Complex.I) • H) (0:ℝ)

omit [Fintype V] [DecidableEq V] in
theorem anti (h : Hᴴ = H) (t : ℝ) :
    (t • ((-Complex.I) • H))ᴴ = -(t • ((-Complex.I) • H)) := by
  rw [conjTranspose_smul,conjTranspose_smul,h,star_trivial,←starRingEnd_apply,
    map_neg,Complex.conj_I,neg_neg,neg_smul,smul_neg,neg_neg]

theorem unitL (h : Hᴴ = H) (t : ℝ) : (tick H t)ᴴ * tick H t = 1 := by
  rw [tick,←Matrix.exp_conjTranspose,anti h,
    ←Matrix.exp_add_of_commute _ _ (Commute.refl (t • ((-Complex.I) • H))).neg_left,neg_add_cancel,
      NormedSpace.exp_zero]

theorem unitR (h : Hᴴ = H) (t : ℝ) : tick H t * (tick H t)ᴴ = 1 := by
  rw [tick,←Matrix.exp_conjTranspose,anti h,
    ←Matrix.exp_add_of_commute _ _ (Commute.refl (t • ((-Complex.I) • H))).neg_right,add_neg_cancel,
      NormedSpace.exp_zero]

theorem ticks_iff : (∀ t, Commute X (tick H t)) ↔ Commute X H := by
  constructor
  · intro h
    have e : (fun t => X * tick H t) = (fun t => tick H t * X) := funext fun t => (h t).eq
    have left := (tick_deriv H).const_mul X
    rw [e] at left
    have r := left.unique ((tick_deriv H).mul_const X)
    rw [Matrix.mul_smul,Matrix.smul_mul] at r
    exact (smul_right_inj (neg_ne_zero.mpr Complex.I_ne_zero)).mp r
  · intro h t
    exact ((h.smul_right (-Complex.I)).smul_right t).exp_right

theorem unchanged_iff (h : Hᴴ = H) : (∀ t, change H X t = 0) ↔ Commute X H := by
  rw [←ticks_iff]
  constructor
  · intro f t
    have e := congrArg (fun Y => tick H t * Y) (sub_eq_zero.mp (f t))
    simp only [←mul_assoc,unitR h,one_mul] at e
    exact e
  · intro f t
    rw [change,mul_assoc,(f t).eq,←mul_assoc,unitL h,one_mul,sub_self]

theorem change_sub (H X Y : Mat V) (a : ℂ) (t : ℝ) :
    change H (X - a • Y) t = change H X t - a • change H Y t := by
  simp only [change,mul_sub,sub_mul,Matrix.mul_smul,Matrix.smul_mul,smul_sub]
  abel

theorem centered (H P : Mat V) (a : ℝ) :
    (2:ℂ) • (localE H P - (a:ℂ) • P) = shift H a * P + P * shift H a := by
  rw [localE,smul_sub,smul_smul,show (2:ℂ)*(1/2)=1 by norm_num,one_smul,
    shift,sub_mul,mul_sub,Matrix.smul_mul,Matrix.mul_smul,one_mul,mul_one,two_smul]
  abel

theorem square_iff (K P : Mat V) : Commute (K*P+P*K) K ↔ Commute P (K^2) := by
  unfold Commute SemiconjBy
  rw [add_mul,mul_add,mul_assoc K P K,←mul_assoc K K P,mul_assoc P K K,
    add_comm (K*K*P)]
  simp only [sq,add_left_cancel_iff]

theorem sharp (h : Hᴴ = H) (P : Mat V) (a : ℝ) :
    exactLaw H P a ↔ Commute P (shift H a ^ 2) := by
  have e : exactLaw H P a ↔ ∀ t, change H (localE H P - (a:ℂ) • P) t = 0 := by
    simp only [exactLaw,change_sub,sub_eq_zero]
  rw [e,unchanged_iff h,←square_iff,← centered]
  have u (X : Mat V) : Commute X H ↔ Commute X (shift H a) := by
    have z := (Commute.one_right X).smul_right (a:ℂ)
    constructor
    · intro f
      exact f.sub_right z
    · intro f
      have g := f.add_right z
      rwa [shift,sub_add_cancel] at g
  rw [u]
  unfold Commute SemiconjBy
  rw [Matrix.smul_mul,Matrix.mul_smul,smul_right_inj (show (2:ℂ) ≠ 0 by norm_num)]


def offset (a : ℝ) : Mat V := (a:ℂ) • (1 : Mat V)

omit [Fintype V] in
theorem offset_adj (a : ℝ) : (offset a : Mat V)ᴴ = offset a := by
  rw [offset,conjTranspose_smul,conjTranspose_one,← starRingEnd_apply,Complex.conj_ofReal]

theorem offset_comm (X : Mat V) (a : ℝ) (t : ℝ) :
    Commute X (tick (offset a) t) :=
  ticks_iff.mpr ((Commute.one_right X).smul_right (a:ℂ)) t

theorem offset_tick (K : Mat V) (a : ℝ) (t : ℝ) :
    tick (offset a + K) t = tick (offset a) t * tick K t := by
  have c : Commute (offset a) K := (Commute.one_left K).smul_left (a:ℂ)
  rw [tick,smul_add,smul_add]
  exact Matrix.exp_add_of_commute _ _
    ((((c.smul_left (-Complex.I)).smul_right (-Complex.I)).smul_left t).smul_right t)

theorem absent_exp (h : ∀ n : ℕ, Q * K^n * P = 0) (t : ℝ) :
    Q * tick K t * P = 0 := by
  let A := t • ((-Complex.I) • K)
  have e := (((expSeries_summable' (𝕂:=ℂ) A).hasSum.mul_left Q).mul_right P).tsum_eq
  rw [tick,NormedSpace.exp_eq_tsum ℂ]
  refine e.symm.trans ?_
  simp only [A,smul_pow,Matrix.mul_smul,Matrix.smul_mul,h,smul_zero,tsum_zero]

theorem absent_shift (a : ℝ) (h : ∀ n : ℕ, Q * (shift H a)^n * P = 0) (t : ℝ) :
    Q * tick H t * P = 0 := by
  have r : H = offset a + shift H a := by rw [shift,offset,add_sub_cancel]
  rw [r,offset_tick,←mul_assoc,(offset_comm Q a t).eq,mul_assoc,mul_assoc (tick (offset a) t),
    ←mul_assoc Q,absent_exp h t,mul_zero]

/-- The destination is disjoint and has no direct matrix element.
    Vanishing follows for every time, with no bound on rank. -/
theorem no_travel (h : Hᴴ = H) (a : ℝ) (law : exactLaw H P a)
    (separate : Q * P = 0) (hop : Q * H * P = 0) (t : ℝ) :
    Q * tick H t * P = 0 := by
  have block := (sharp h P a).mp law
  apply absent_shift a _ t
  intro n
  induction n using Nat.twoStepInduction with
  | zero => rw [pow_zero,mul_one,separate]
  | one => rw [pow_one,shift,mul_sub,sub_mul,Matrix.mul_smul,mul_one,Matrix.smul_mul,
      separate,hop,smul_zero,sub_zero]
  | more n ih _ =>
    rw [pow_add,←mul_assoc,mul_assoc (Q * shift H a ^ n),←block.eq,←mul_assoc,ih,zero_mul]

/-- A nonzero two-hop amplitude beyond the direct neighbourhood rules
    out every coefficient, without sampling the propagator. -/
theorem two_hops (h : Hᴴ = H) (separate : Q * P = 0) (hop : Q * H * P = 0)
    (reach : Q * H^2 * P ≠ 0) (a : ℝ) : ¬ exactLaw H P a := by
  intro law
  have e : Q * (shift H a)^2 * P = 0 := by
    rw [mul_assoc,←((sharp h P a).mp law).eq,←mul_assoc,separate,zero_mul]
  rw [sq,shift,sub_mul,mul_sub,sub_mul] at e
  simp only [mul_sub,sub_mul,Matrix.mul_smul,Matrix.smul_mul,one_mul,mul_one] at e
  rw [←mul_assoc Q H H,hop,separate,smul_zero,smul_zero,sub_zero,sub_zero,sub_zero] at e
  exact reach (by rw [sq,←mul_assoc]; exact e)

/-- An arbitrary local energy assignment can be handled by its two
    support identities. X is the assigned observable minus a times
    the position observable on a neighbourhood of P. -/
theorem no_escape (h : Hᴴ = H) (a : ℝ) (fixed : ∀ t, change H X t = 0)
    (inside : X * P = shift H a * P) (outside : Q * X = 0)
    (separate : Q * P = 0) (t : ℝ) : Q * tick H t * P = 0 := by
  have c := ((unchanged_iff h).mp fixed).sub_right ((Commute.one_right X).smul_right (a:ℂ))
  apply absent_shift a _ t
  intro n
  cases n with
  | zero => rw [pow_zero,mul_one,separate]
  | succ m =>
    have d : Commute X ((shift H a)^m) := c.pow_right m
    rw [pow_succ,←mul_assoc,mul_assoc (Q * shift H a ^ m),←inside,←mul_assoc,
      mul_assoc Q,←d.eq,←mul_assoc,outside,zero_mul,zero_mul]


/- Real sign times complex conjugation on states and operators. -/
structure Sign (V : Type*) where
  val : V → ℂ
  fixed : ∀ i, star (val i) = val i
  unit : ∀ i, val i * val i = 1

def mask (s : Sign V) := diagonal s.val
def bar (X : Mat V) := Xᴴᵀ
def twin (s : Sign V) (X : Mat V) := mask s * bar X * mask s
def hopOnly (s : Sign V) (K : Mat V) :=
  ∀ i j, K i j ≠ 0 → s.val i = -s.val j

theorem mask_unit (s : Sign V) : mask s * mask s = 1 := by
  simp only [mask,diagonal_mul_diagonal,s.unit,diagonal_one]

omit [Fintype V] [DecidableEq V] in
theorem bar_entry (X : Mat V) (i j : V) : bar X i j = star (X i j) := rfl

omit [DecidableEq V] in
theorem bar_mul (X Y : Mat V) : bar (X*Y) = bar X * bar Y := by
  rw [bar,conjTranspose_mul,transpose_mul]
  rfl

theorem twin_entry (s : Sign V) (X : Mat V) (i j : V) :
    twin s X i j = s.val i * star (X i j) * s.val j := by
  rw [twin,mask,mul_diagonal,diagonal_mul,bar_entry]

theorem twin_fixed (s : Sign V) (d : V → ℝ) :
    twin s (diagonal (fun i => (d i : ℂ))) = diagonal (fun i => (d i : ℂ)) := by
  ext i j
  rw [twin_entry]
  by_cases h : i=j
  · subst j
    rw [diagonal_apply_eq,←starRingEnd_apply,Complex.conj_ofReal,mul_right_comm,s.unit,one_mul]
  · simp [h]

theorem twin_odd (s : Sign V) (realK : ∀ i j, star (K i j) = K i j)
    (edges : hopOnly s K) : twin s K = -K := by
  ext i j
  rw [twin_entry,Matrix.neg_apply,realK]
  by_cases h : K i j = 0
  · simp [h]
  · rw [edges i j h,neg_mul,neg_mul,mul_right_comm,s.unit,one_mul]

theorem twin_mul (s : Sign V) (X Y : Mat V) :
    twin s (X*Y) = twin s X * twin s Y := by
  simp only [twin,bar_mul,mul_assoc]
  rw [←mul_assoc (mask s) (mask s),mask_unit,one_mul]

theorem twin_adj (s : Sign V) (X : Mat V) : twin s Xᴴ = (twin s X)ᴴ := by
  ext i j
  simp only [twin_entry,conjTranspose_apply,star_mul,star_star,s.fixed,mul_assoc]

theorem twin_exp (s : Sign V) (X : Mat V) :
    twin s (NormedSpace.exp X) = NormedSpace.exp (twin s X) := by
  let D : (Mat V)ˣ := ⟨mask s,mask s,mask_unit s,mask_unit s⟩
  rw [twin,bar,←Matrix.exp_conjTranspose,←Matrix.exp_transpose]
  exact (Matrix.exp_units_conj D (bar X)).symm

theorem twin_tick (s : Sign V) (odd : twin s K = -K) (t : ℝ) :
    twin s (tick K t) = tick K t := by
  rw [tick,twin_exp]
  have u : twin s (t • ((-Complex.I) • K)) = t • (Complex.I • twin s K) := by
    rw [twin,bar,conjTranspose_smul,conjTranspose_smul,star_trivial,←starRingEnd_apply,
      map_neg,Complex.conj_I,neg_neg,transpose_smul,transpose_smul,Matrix.mul_smul,
      Matrix.mul_smul,Matrix.smul_mul,Matrix.smul_mul]
    rfl
  rw [u,odd,smul_neg,neg_smul]


/- An outcome operator is left unnormalized. The branch trace is its
   joint probability if the input and instrument are normalized. -/
def act (M X : Mat V) := M * X * Mᴴ

theorem offset_cancels (K X : Mat V) (a t : ℝ) :
    act (tick (offset a + K) t) X = act (tick K t) X := by
  rw [offset_tick,act,conjTranspose_mul,←mul_assoc,
    mul_assoc (tick (offset a) t),mul_assoc (tick (offset a) t),
    ← (offset_comm _ a t).eq,mul_assoc,unitR (offset_adj a),mul_one]
  rfl

theorem twin_act (s : Sign V) (f : twin s Y = Y) (X : Mat V) :
    twin s (act Y X) = act Y (twin s X) := by
  rw [act,twin_mul,twin_mul,twin_adj,f]
  rfl

inductive Step (V : Type*) where
  | fly (time : ℝ)
  | outcome (weights : V → ℝ)

def update (H : Mat V) (X : Mat V) : Step V → Mat V
  | .fly t => act (tick H t) X
  | .outcome d => act (diagonal (fun i => (d i : ℂ))) X

def run (H X : Mat V) (path : List (Step V)) := path.foldl (update H) X

theorem branch (s : Sign V) (odd : twin s K = -K) (a : ℝ) (path : List (Step V))
    (X : Mat V) : run (offset a + K) (twin s X) path =
      twin s (run (offset a + K) X path) := by
  induction path generalizing X with
  | nil => rfl
  | cons u path ih =>
    cases u with
    | fly t =>
      simp only [run,List.foldl_cons,update,offset_cancels]
      rw [←twin_act s (twin_tick s odd t)]
      exact ih _
    | outcome d =>
      simp only [run,List.foldl_cons,update]
      rw [←twin_act s (twin_fixed s d)]
      exact ih _

def read (X : Mat V) (i : V) := (X i i).re
def energy (K X : Mat V) := (K * X).trace.re

theorem diag (s : Sign V) (X : Mat V) (i : V) :
    twin s X i i = star (X i i) := by
  rw [twin_entry,mul_right_comm,s.unit,one_mul]

theorem same (s : Sign V) (X : Mat V) : read (twin s X) = read X := by
  funext i
  rw [read,diag,←starRingEnd_apply,Complex.conj_re]
  rfl

theorem same_mass (s : Sign V) (X : Mat V) :
    (twin s X).trace.re = X.trace.re := by
  have e : (twin s X).trace = star X.trace := by
    simp only [trace,Matrix.diag_apply,diag,star_sum]
  rw [e,←starRingEnd_apply,Complex.conj_re]

theorem opposite (s : Sign V) (odd : twin s K = -K) (X : Mat V) :
    energy K (twin s X) = -energy K X := by
  have e := same_mass s (K * X)
  rw [twin_mul,odd,neg_mul,trace_neg,Complex.neg_re] at e
  unfold energy
  rw [←e,neg_neg]

theorem blind (s : Sign V) (odd : twin s K = -K) (a : ℝ) (path : List (Step V))
    (X : Mat V) :
    let Y := run (offset a + K) X path
    let Z := run (offset a + K) (twin s X) path
    read Z = read Y ∧ Z.trace.re = Y.trace.re ∧ energy K Z = -energy K Y := by
  dsimp only
  rw [branch s odd]
  exact ⟨same s _,same_mass s _,opposite s odd _⟩


def ket (x : V → ℂ) := vecMulVec x (star x)
def partner (s : Sign V) (x : V → ℂ) (i : V) := s.val i * star (x i)

theorem twin_ket (s : Sign V) (x : V → ℂ) :
    twin s (ket x) = ket (partner s x) := by
  ext i j
  simp only [twin_entry,ket,vecMulVec_apply,Pi.star_apply,star_mul,star_star,
    partner,s.fixed]
  ring

omit [Fintype V] [DecidableEq V] in
theorem paired (s : Sign V) (x : V → ℂ) : partner s (partner s x) = x := by
  funext i
  rw [partner,partner,star_mul,s.fixed,star_star,mul_comm (x i),←mul_assoc,s.unit,one_mul]

theorem twins (s : Sign V) (realK : ∀ i j, star (K i j) = K i j)
    (edges : hopOnly s K) (a : ℝ) (path : List (Step V)) (x : V → ℂ) :
    let Y := run (offset a + K) (ket x) path
    let Z := run (offset a + K) (ket (partner s x)) path
    read Z = read Y ∧ Z.trace.re = Y.trace.re ∧ energy K Z = -energy K Y := by
  rw [←twin_ket]
  exact blind s (twin_odd s realK edges) a path (ket x)

def records (H X : Mat V) (path : List (Step V)) := read (run H X path)

theorem indistinguishable (s : Sign V) (odd : twin s K = -K) (a : ℝ) (X : Mat V) :
    records (offset a + K) (twin s X) = records (offset a + K) X := by
  funext path
  exact (blind s odd a path X).1

theorem energy_offset (K X : Mat V) (a : ℝ) :
    energy (offset a + K) X = a * X.trace.re + energy K X := by
  rw [energy,offset,add_mul,Matrix.smul_mul,one_mul,trace_add,trace_smul,smul_eq_mul,
    Complex.add_re,Complex.re_ofReal_mul]
  rfl

/-- Any scalar estimator supplied with the entire family of records
    misses at least one initial energy by at least the magnitude of
    the hopping contribution. This is a pairwise lower bound. -/
theorem estimate (s : Sign V) (odd : twin s K = -K) (a : ℝ) (X : Mat V)
    (guess : (List (Step V) → V → ℝ) → ℝ) :
    let H := offset a + K
    let err := fun Y => |guess (records H Y) - energy H Y|
    |energy K X| ≤ max (err X) (err (twin s X)) := by
  dsimp only
  rw [indistinguishable s odd,energy_offset,energy_offset,same_mass,opposite s odd]
  apply abs_le.mpr
  have lo := le_max_left |guess (records (offset a + K) X) -
    (a * X.trace.re + energy K X)| |guess (records (offset a + K) X) -
    (a * X.trace.re + -energy K X)|
  have hi := le_max_right |guess (records (offset a + K) X) -
    (a * X.trace.re + energy K X)| |guess (records (offset a + K) X) -
    (a * X.trace.re + -energy K X)|
  have e := abs_le.mp lo
  have f := abs_le.mp hi
  constructor <;> linarith


/- The phase control below is outside the class of passive records. -/
def phase (j : V → ℕ) : Mat V := diagonal fun x => (-Complex.I)^(j x)
def high (j : V → ℕ) (r : ℕ) : Mat V := diagonal fun x => if r < j x then 1 else 0
def bond (j : V → ℕ) (r : ℕ) (K : Mat V) : Mat V := Matrix.of fun x y =>
  if (j x = r ∧ j y = r+1) ∨ (j y = r ∧ j x = r+1) then K x y else 0

theorem readback (H P : Mat V) :
    localE H P = (1/2 : ℂ) • (H + P*H*P - (1-P)*H*(1-P)) := by
  rw [localE]
  congr 1
  noncomm_ring

theorem tick_zero (H : Mat V) : tick H 0 = 1 := by
  rw [tick,zero_smul,NormedSpace.exp_zero]

theorem adj_deriv (h : Hᴴ = H) :
    HasDerivAt (fun t : ℝ => (tick H t)ᴴ) (Complex.I • H) 0 := by
  have e (t : ℝ) : (tick H t)ᴴ = NormedSpace.exp (t • (Complex.I • H)) := by
    rw [tick,← Matrix.exp_conjTranspose,anti h,neg_smul,smul_neg,neg_neg]
  simp only [e]
  simpa only [zero_smul,NormedSpace.exp_zero,one_mul] using!
    hasDerivAt_exp_smul_const (Complex.I • H) (0:ℝ)

theorem current (h : Hᴴ = H) (P : Mat V) :
    HasDerivAt (fun t : ℝ => (tick H t)ᴴ * P * tick H t)
      (Complex.I • (H*P - P*H)) 0 := by
  apply (((adj_deriv h).mul_const P).mul (tick_deriv H)).congr_deriv
  rw [tick_zero,mul_one,conjTranspose_one,one_mul,Matrix.smul_mul,
    Matrix.mul_smul,neg_smul,smul_sub,sub_eq_add_neg]

theorem unit_phase (n : ℕ) :
    star ((-Complex.I)^n) * (-Complex.I)^n = 1 := by
  rw [star_pow,←mul_pow,←starRingEnd_apply,map_neg,Complex.conj_I,neg_neg,
    mul_neg,Complex.I_mul_I,neg_neg,one_pow]

theorem phase_unit (j : V → ℕ) : (phase j)ᴴ * phase j = 1 := by
  ext x y
  rw [phase,mul_diagonal,conjTranspose_apply]
  by_cases h : x=y
  · subst y
    rw [diagonal_apply_eq,unit_phase,one_apply_eq]
  · simp [h,Ne.symm h]

omit [Fintype V] [DecidableEq V] in
theorem quarter (l m r : ℕ) (near : m = l+1 ∨ l = m+1) (z : ℂ) :
    star ((-Complex.I)^l) *
      (Complex.I * (z * (if r<m then 1 else 0) - (if r<l then 1 else 0) * z)) *
      (-Complex.I)^m =
      if (l=r ∧ m=r+1) ∨ (m=r ∧ l=r+1) then z else 0 := by
  rcases near with rfl | rfl
  · by_cases h : l = r
    · subst r
      simp only [lt_self_iff_false,Nat.lt_succ_self,↓reduceIte,mul_one,zero_mul,
        sub_zero,true_and,true_or,pow_succ]
      calc
        _ = (star ((-Complex.I)^l) * (-Complex.I)^l) * (-(Complex.I^2)) * z := by ring
        _ = _ := by rw [unit_phase,Complex.I_sq,neg_neg,one_mul,one_mul]
    · have a : r<l+1 ↔ r<l := by omega
      have b : ¬(l+1=r ∧ l=r+1) := by omega
      simp [h,a,b]
  · by_cases h : m = r
    · subst r
      simp only [lt_self_iff_false,Nat.lt_succ_self,↓reduceIte,one_mul,mul_zero,
        zero_sub,true_and,or_true,pow_succ,star_mul,star_neg]
      rw [←starRingEnd_apply Complex.I,Complex.conj_I]
      calc
        _ = (star ((-Complex.I)^m) * (-Complex.I)^m) * (-(Complex.I^2)) * z := by ring
        _ = _ := by rw [unit_phase,Complex.I_sq,neg_neg,one_mul,one_mul]
    · have a : r<m+1 ↔ r<m := by omega
      have b : ¬(m+1=r ∧ m=r+1) := by omega
      simp [h,a,b]


omit [Fintype V] in
theorem phase_adj (j : V → ℕ) :
    (phase j)ᴴ = diagonal (fun i => star ((-Complex.I) ^ (j i))) := by
  ext x y
  by_cases h : x=y
  · subst y
    rw [phase,conjTranspose_apply,diagonal_apply_eq,diagonal_apply_eq]
  · simp [phase,h,Ne.symm h]

theorem assay (j : V → ℕ) (r : ℕ)
    (edges : ∀ x y, K x y ≠ 0 → j y = j x+1 ∨ j x = j y+1) :
    (phase j)ᴴ * (Complex.I • (K * high j r - high j r * K)) * phase j = bond j r K := by
  ext x y
  rw [phase_adj,phase,mul_diagonal,diagonal_mul,Matrix.smul_apply,smul_eq_mul,
    Matrix.sub_apply,high,mul_diagonal,diagonal_mul,bond,Matrix.of_apply]
  by_cases h : K x y = 0
  · simp [h]
  · exact quarter (j x) (j y) r (edges x y h) _

/-- The initial slope after a known quarter-turn is the original
    hopping energy across that cut. All microscopic basis states are
    allowed. No real-valuedness of the hopping entries is needed. -/
theorem active (j : V → ℕ) (r : ℕ) (a : ℝ) (adj : Kᴴ = K)
    (edges : ∀ x y, K x y ≠ 0 → j y = j x+1 ∨ j x = j y+1) :
    HasDerivAt (fun t : ℝ => (phase j)ᴴ *
        ((tick (offset a + K) t)ᴴ * high j r * tick (offset a + K) t) * phase j)
      (bond j r K) 0 := by
  have h : (offset a + K)ᴴ = offset a + K := by rw [conjTranspose_add,offset_adj,adj]
  apply (((current h (high j r)).const_mul (phase j)ᴴ).mul_const (phase j)).congr_deriv
  have e : Commute (offset a) (high j r) := (Commute.one_left _).smul_left (a:ℂ)
  rw [add_mul,mul_add,e.eq,add_sub_add_left_eq_sub,assay j r edges]


/-- A diagonal launch has no hopping contribution to the regional
    energy even after passive measurements. This explains how a
    passive calibration on a special input can pass. -/
theorem launch (s : Sign V) (odd : twin s K = -K) (a : ℝ) (path : List (Step V))
    (initial : twin s X = X) (region : twin s P = P) :
    let Y := run (offset a + K) X path
    energy (localE (offset a + K) P) Y = a * energy P Y := by
  let Y := run (offset a + K) X path
  have symY : twin s Y = Y := by
    unfold Y
    rw [←branch s odd,initial]
  have e : twin s (localE K P) = -localE K P := by
    have half : star (1/2:ℂ) = 1/2 := by simp
    have add (A B : Mat V) : twin s (A+B) = twin s A + twin s B := by
      simp only [twin,bar,conjTranspose_add,transpose_add,mul_add,add_mul]
    have scale (A : Mat V) : twin s ((1/2:ℂ) • A) = (1/2:ℂ) • twin s A := by
      rw [twin,bar,conjTranspose_smul,half,transpose_smul,Matrix.mul_smul,Matrix.smul_mul]
      rfl
    rw [localE,scale,add,twin_mul,twin_mul,odd,region,neg_mul,mul_neg,←neg_add,smul_neg]
  have z := opposite s e Y
  rw [symY] at z
  have zero : energy (localE K P) Y = 0 := by linarith
  have split : localE (offset a+K) P = (a:ℂ) • P + localE K P := by
    rw [localE,localE,offset,add_mul,mul_add,Matrix.mul_smul,Matrix.smul_mul,
      one_mul,mul_one,add_add_add_comm,←two_smul ℂ,smul_add,smul_smul]
    norm_num
  change energy (localE (offset a+K) P) Y = _
  rw [split,energy,add_mul,trace_add,Complex.add_re,Matrix.smul_mul,trace_smul,
    smul_eq_mul,Complex.re_ofReal_mul]
  exact congrArg (a * energy P Y + ·) zero |>.trans (add_zero _)

/- Account for an arbitrary choice of energy on the boundary of a
   receiving region, provided the state begins wholly outside and
   ends wholly inside. -/
omit [DecidableEq V] in
theorem energy_compressed (X P E : Mat V) (h : P*X*P=X) :
    energy E X = energy (P*E*P) X := by
  have e : E * (P*X*P) = E*P*X*P := by simp only [mul_assoc]
  rw [energy,energy,←h,e,trace_mul_comm]
  rw [h]
  simp only [mul_assoc]

theorem conserved (h : Hᴴ = H) (X : Mat V) (t : ℝ) :
    energy H (act (tick H t) X) = energy H X := by
  have e := ticks_iff.mpr (Commute.refl H) t
  rw [energy,act,←mul_assoc,←mul_assoc,e.eq,mul_assoc (tick H t) H X,
    trace_mul_comm,←mul_assoc,unitL h,one_mul]
  rfl

theorem delivery (h : Hᴴ = H) (X E P : Mat V) (t : ℝ)
    (left : (1-P)*X*(1-P) = X)
    (right : P * act (tick H t) X * P = act (tick H t) X)
    (empty : (1-P)*E*(1-P) = 0) (full : P*E*P = P*H*P) :
    energy E (act (tick H t) X) - energy E X = energy H X := by
  rw [energy_compressed _ _ E left,empty,energy_compressed _ _ E right,full,
    ←energy_compressed _ _ H right,conserved h]
  simp [energy]


/- An explicit normalized two-site input. A common phase lets both
   nonzero amplitudes be written using only the rational value 1/2. -/
def half : ℂ := (1 + Complex.I)/2
def packet (i j : V) (x : V) : ℂ :=
  (if x=i then half else 0) + (if x=j then half else 0)

theorem half_sq : half * star half = 1/2 := by
  rw [half,←starRingEnd_apply,map_div₀,map_add,map_one,map_ofNat,Complex.conj_I]
  calc
    _ = (1 - Complex.I^2)/4 := by ring
    _ = _ := by rw [Complex.I_sq]; ring

theorem packet_trace (i j : V) (ne : i ≠ j) : (ket (packet i j)).trace = 1 := by
  rw [ket,trace_vecMulVec,dotProduct]
  simp only [packet,Pi.star_apply,add_mul,ite_mul,zero_mul,Finset.sum_add_distrib]
  simp [ne,Ne.symm ne]
  rw [starRingEnd_apply,half_sq]
  norm_num

theorem packet_energy (i j : V) (z : ℂ) (h : K i i = 0) (e : K j j = 0)
    (p : K i j = z) (q : K j i = z) : energy K (ket (packet i j)) = z.re := by
  have f (x : V) :
      (K *ᵥ packet i j) x = K x i * half + K x j * half := by
    simp [Matrix.mulVec,dotProduct,packet,mul_add,mul_ite,Finset.sum_add_distrib]
  rw [energy,ket,mul_vecMulVec,trace_vecMulVec,dotProduct]
  simp only [Pi.star_apply,packet,star_add,apply_ite star,star_zero,mul_add,mul_ite,mul_zero,
    Finset.sum_add_distrib]
  simp only [Finset.sum_ite_eq',Finset.mem_univ,↓reduceIte]
  change (((K *ᵥ packet i j) i * star half) + ((K *ᵥ packet i j) j * star half)).re = _
  rw [f,f,h,e,p,q,zero_mul,zero_add,add_zero,mul_assoc,half_sq]
  congr 1
  ring

theorem witness (s : Sign V) (odd : twin s K = -K) (a : ℝ)
    (i j : V) (ne : i ≠ j) (z : ℝ) (h : K i i = 0) (e : K j j = 0)
    (p : K i j = z) (q : K j i = z) :
    let X := ket (packet i j)
    let Y := ket (partner s (packet i j))
    X.trace.re = 1 ∧ Y.trace.re = 1 ∧
    records (offset a + K) X = records (offset a + K) Y ∧
    energy K X = z ∧ energy K Y = -z := by
  dsimp only
  rw [← twin_ket,same_mass,packet_trace i j ne,indistinguishable s odd,opposite s odd,
    packet_energy i j z h e p q]
  simp

end
end Blind355
#print axioms Blind355.tick_deriv
#print axioms Blind355.anti
#print axioms Blind355.unitL
#print axioms Blind355.unitR
#print axioms Blind355.ticks_iff
#print axioms Blind355.unchanged_iff
#print axioms Blind355.change_sub
#print axioms Blind355.centered
#print axioms Blind355.square_iff
#print axioms Blind355.sharp
#print axioms Blind355.offset_adj
#print axioms Blind355.offset_comm
#print axioms Blind355.offset_tick
#print axioms Blind355.absent_exp
#print axioms Blind355.absent_shift
#print axioms Blind355.no_travel
#print axioms Blind355.two_hops
#print axioms Blind355.no_escape
#print axioms Blind355.mask_unit
#print axioms Blind355.bar_entry
#print axioms Blind355.bar_mul
#print axioms Blind355.twin_entry
#print axioms Blind355.twin_fixed
#print axioms Blind355.twin_odd
#print axioms Blind355.twin_mul
#print axioms Blind355.twin_adj
#print axioms Blind355.twin_exp
#print axioms Blind355.twin_tick
#print axioms Blind355.offset_cancels
#print axioms Blind355.twin_act
#print axioms Blind355.branch
#print axioms Blind355.diag
#print axioms Blind355.same
#print axioms Blind355.same_mass
#print axioms Blind355.opposite
#print axioms Blind355.blind
#print axioms Blind355.twin_ket
#print axioms Blind355.paired
#print axioms Blind355.twins
#print axioms Blind355.indistinguishable
#print axioms Blind355.energy_offset
#print axioms Blind355.estimate
#print axioms Blind355.readback
#print axioms Blind355.tick_zero
#print axioms Blind355.adj_deriv
#print axioms Blind355.current
#print axioms Blind355.unit_phase
#print axioms Blind355.phase_unit
#print axioms Blind355.quarter
#print axioms Blind355.phase_adj
#print axioms Blind355.assay
#print axioms Blind355.active
#print axioms Blind355.launch
#print axioms Blind355.energy_compressed
#print axioms Blind355.conserved
#print axioms Blind355.delivery
#print axioms Blind355.half_sq
#print axioms Blind355.packet_trace
#print axioms Blind355.packet_energy
#print axioms Blind355.witness
