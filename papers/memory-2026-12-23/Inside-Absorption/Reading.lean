import Slope
import Room
noncomputable section
open Slope Prepare
namespace Reading

variable {ι : Type*} [Fintype ι]

theorem average (w z : ι → ℝ) {a b : ℝ} (pos : ∀ i, 0 ≤ w i) (sum : ∑ i, w i = 1)
    (localBound : ∀ i, |z i-a| ≤ b) : |(∑ i, w i*z i)-a| ≤ b := by
  have rew : (∑ i, w i*z i)-a = ∑ i, w i*(z i-a) := by
    simp_rw [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, sum,one_mul]
  rw [rew]
  apply (Finset.abs_sum_le_sum_abs _ _).trans
  calc
    _ ≤ ∑ i, w i*b := Finset.sum_le_sum fun i _ => by
      rw [abs_mul,abs_of_nonneg (pos i)]
      exact mul_le_mul_of_nonneg_left (localBound i) (pos i)
    _ = b := by rw [← Finset.sum_mul,sum,one_mul]

/-- The response is expectation against the actual count law. Only its
initial data and one-step action on count functions are used. The defect
e is per unit change between successive feasible counts. -/
structure Run (n q p e : ℝ) (N : ℕ) where
  line : Line n q p N
  init : Fin (N+1) → ℝ
  initPos : ∀ i, 0 ≤ init i
  initSum : ∑ i, init i = 1
  eq : Fin (N+1) → ℝ
  eqPos : ∀ i, 0 ≤ eq i
  eqSum : ∑ i, eq i = 1
  inv : ∀ f, ∑ i, eq i * act n q p f i = ∑ i, eq i * f i.val
  response : ℕ → (ℕ → ℝ) → ℝ
  start : ∀ f, response 0 f = ∑ i, init i * f i.val
  bound : ∀ (r : ℕ) (f : ℕ → ℝ) (b : ℝ), (∀ i : ℕ, i < N → |f (i+1)-f i| ≤ b) → 0 ≤ b →
      |response (r+1) f - response r (act n q p f)| ≤ e*b

variable {n q p e : ℝ} {N : ℕ}

def eqMean (R : Run n q p e N) := ∑ i, R.eq i * after n q p 0 i.val

theorem steady (R : Run n q p e N) (r : ℕ) :
    ∑ i, R.eq i * after n q p r i.val = eqMean R := by
  induction r with
  | zero => rfl
  | succ r ih => simp only [after]; exact (R.inv _).trans ih

theorem spread (R : Run n q p e N) (r : ℕ) :
    |R.response 0 (after n q p r) - eqMean R| ≤ (1-1/n)^r := by
  rw [R.start]
  apply average R.init (fun i => after n q p r i.val) R.initPos R.initSum
  intro i
  rw [abs_sub_comm, ← steady R r]
  exact average R.eq (fun j => after n q p r j.val) R.eqPos R.eqSum
    fun j => oscillation R.line r i.val j.val (by omega) (by omega)

theorem accumulate (R : Run n q p e N) (r k : ℕ) :
    |R.response r (after n q p k) - R.response 0 (after n q p (r+k))| ≤
      2*e*((1-1/n)^k-(1-1/n)^(r+k)) := by
  have big := R.line.sites
  have pos : 0 < n := by linarith
  have hp : 0 ≤ 1-1/n := sub_nonneg.mpr ((div_le_iff₀ pos).mpr (by linarith))
  induction r generalizing k with
  | zero => simp
  | succ r ih =>
    rw [show r+1+k = r+(k+1) by omega]
    refine (abs_sub_le _ (R.response r (after n q p (k+1))) _).trans ?_
    have a := R.bound r _ _ (shrink R.line k) (by positivity)
    apply (add_le_add a (ih (k+1))).trans
    rw [pow_succ]
    exact le_of_eq (by ring)

def read (R : Run n q p e N) (r : ℕ) := R.response r (after n q p 0)

theorem finite (R : Run n q p e N) (r : ℕ) :
    |read R r - eqMean R| ≤ (1-1/n)^r + 2*e*(1-(1-1/n)^r) := by
  have h := accumulate R r 0
  rw [Nat.add_zero,pow_zero] at h
  rw [add_comm]
  exact (abs_sub_le _ _ _).trans (add_le_add h (spread R r))

end Reading

#print axioms Reading.average
#print axioms Reading.steady
#print axioms Reading.spread
#print axioms Reading.accumulate
#print axioms Reading.finite
