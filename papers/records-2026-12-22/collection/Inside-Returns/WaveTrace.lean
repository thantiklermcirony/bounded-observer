import Delay
noncomputable section
open QuietLift ReadBack Matrix
namespace WaveTrace
variable {X : Type*} [Fintype X] [DecidableEq X]
def test (r : Matrix Unit X ℂ) (c : Matrix X Unit ℂ) (M : Sq X) := (r * M * c) () ()
def shifted (r : Matrix Unit X ℂ) (c : Matrix X Unit ℂ) (K : Sq X) (n k : ℕ) :=
  test r c (poly K n * K^k)
def lead : ℕ → ℂ
| 0 => 1
| 1 => 1
| n+2 => lead (n+1) + lead (n+1)

theorem factor (n : ℕ) : lead (n+1) = 2^n := by
  induction n with
  | zero => simp [lead]
  | succ n ih => rw [lead,ih,pow_succ]; ring

variable {r : Matrix Unit X ℂ} {c : Matrix X Unit ℂ} {K : Sq X}

theorem recurse (n k : ℕ) :
    shifted r c K (n+2) k =
    shifted r c K (n+1) (k+1) + shifted r c K (n+1) (k+1) - shifted r c K n k := by
  simp only [shifted,poly,pow_succ',test,Matrix.mul_assoc,
    Matrix.add_mul,Matrix.sub_mul,Matrix.mul_sub,Matrix.mul_add,Matrix.add_apply,Matrix.sub_apply]

theorem constantUntil (n k : ℕ) (z : ℂ)
    (h : ∀ a, a ≤ n+k → test r c (K^a) = z) : shifted r c K n k = z := by
  induction n using Nat.twoStepInduction generalizing k with
  | zero => simpa [shifted,poly] using h k (by omega)
  | one => simpa [shifted,poly,pow_succ'] using h (k+1) (by omega)
  | more n ih il =>
    rw [recurse,il _ (fun a p => h a (by omega)),ih _ (fun a p => h a (by omega))]
    ring

theorem initialChange (n k : ℕ) (z : ℂ)
    (h : ∀ a, a < n+k → test r c (K^a) = z) :
    shifted r c K n k - z = lead n * (test r c (K^(n+k))-z) := by
  induction n using Nat.twoStepInduction generalizing k with
  | zero => simp [shifted,poly,lead]
  | one => rw [Nat.add_comm 1];simp [shifted,poly,pow_succ',lead]
  | more n ih il =>
    have q := il (k+1) (fun a p => h a (by omega))
    rw [show n+1+(k+1)=n+2+k by omega] at q
    rw [recurse,constantUntil n k z (fun a p => h a (by omega)),lead]
    linear_combination 2*q

end WaveTrace

#print axioms WaveTrace.factor
#print axioms WaveTrace.recurse
#print axioms WaveTrace.constantUntil
#print axioms WaveTrace.initialChange
