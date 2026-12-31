import Returns
import Echo

namespace Inside525.Mark

open InsideKernel.Reconstruction Matrix Finset Inside524.Returns Inside525.Echo
open scoped ComplexOrder

variable {M A : Type*} [Monoid M] [StarMul M] [Fintype A]

noncomputable def normW (W : M → ℂ) (x : M) := (W (x * star x)).re

def ready (W : M → ℂ) (b : A → M) : Prop :=
  2 * (∑ i, ∑ j, normW W (b i * star (b j))) + (W 1).re ≤
  2 * (∑ i, normW W (b i)) + ∑ i, normW W (b i * b i)

variable {n : ℕ}

set_option maxHeartbeats 1800000

theorem sides (W : M → ℂ) (Q : QuantumWeb M n) (t : ∀ g, (Q.act g).trace = W g)
    (b : A → M) (pass : ready W b) :
    (∑ i, (Q.act (b i))ᴴ * Q.act (b i)) = 1 ∧
    (∑ i, Q.act (b i) * (Q.act (b i))ᴴ) = 1 := by
  apply resolution (fun i => Q.act (b i))
  have massW (x : M) : normW W x = mass (Q.act x) := by
    unfold normW mass
    rw [← t,map_mul,Q.echo]
  unfold ready at pass
  simp only [massW,← t 1,map_one,map_mul,Q.echo,trace_one,Complex.natCast_re] at pass
  exact pass

theorem calibrate (W : M → ℂ) (law : Law W) (b : A → M)
    (pass : ready W b) (u : A → M) (reverse : ∀ i, u i * star (u i) = 1) :
    calibrated W (fun i => b i * u i) := by
  obtain ⟨n,Q,t⟩ := (one_law_iff_quantum W).mp law
  have side := (sides W Q t b pass).2
  have h (i : A) : b i * u i * star (b i * u i) = b i * star (b i) := by
    rw [star_mul, mul_assoc, ← mul_assoc (u i),reverse,one_mul]
  unfold calibrated
  simp only [h,← t,map_mul,Q.echo,map_one]
  simp only [← trace_sum,← Finset.mul_sum,side,mul_one,sub_self,zero_sub,
    neg_add_cancel]

theorem bound (W : M → ℂ) (law : Law W) (b : A → M) (pass : ready W b)
    (u : A → M) (reverse : ∀ i, u i * star (u i) = 1)
    (r : Bool → M) (launch : ready W r) (T : ℕ) :
    weight W (fun i => b i * u i) (r true) T 1 ≤ W 1 := by
  have inCal : calibrated W r := by
    simpa using calibrate W law r launch (fun _ => 1) (fun _ => by simp)
  exact fromLaw W law _ (calibrate W law b pass u reverse) r inCal T

end Inside525.Mark

#print axioms Inside525.Mark.sides
#print axioms Inside525.Mark.calibrate
#print axioms Inside525.Mark.bound
