import InsideKernel.Law
import Mathlib.LinearAlgebra.Matrix.PosDef

namespace Inside533.Return

open InsideKernel.Reconstruction Matrix Finset
open scoped ComplexOrder
set_option maxHeartbeats 1200000

variable {M : Type*} [Monoid M] [StarMul M]

def balance (W : M → ℂ) (b c : M) : Prop :=
  W (b*star b) + W (b*star c) + (W (c*star b) + W (c*star c)) -
  (W (star b) + W (star c)) - (W b + W c - W 1) = 0

def fork (W : M → ℂ) (x y : M) : Prop :=
  ∃ a b c d : M, x = d*b*a ∧ y = d*c*a ∧ balance W b c ∧ W (d*a*star (d*a)) = 0

variable {n : ℕ} (Q : QuantumWeb M n) (W : M → ℂ)

theorem calibration (t : ∀ x, W x = (Q.act x).trace) (b c : M)
    (h : balance W b c) : Q.act b + Q.act c = 1 := by
  apply sub_eq_zero.mp
  apply trace_mul_conjTranspose_self_eq_zero_iff.mp
  unfold balance at h
  simp only [t,map_mul,map_one,Q.echo] at h
  simp only [conjTranspose_sub,conjTranspose_add,conjTranspose_one,
    mul_sub,sub_mul,one_mul,mul_one,add_mul,mul_add,trace_add,trace_sub]
  rw [← h]
  abel

theorem opposed (t : ∀ x, W x = (Q.act x).trace) {x y : M}
    (h : fork W x y) : Q.act x = -Q.act y := by
  rcases h with ⟨a,b,c,d,rfl,rfl,eq,zero⟩
  have hh := calibration Q W t b c eq
  rw [t,map_mul,Q.echo] at zero
  have z := trace_mul_conjTranspose_self_eq_zero_iff.mp zero
  apply eq_neg_of_add_eq_zero_left
  rw [map_mul,map_mul _ (d*c),map_mul _ d b,map_mul _ d c,
    ← add_mul,← mul_add,hh,mul_one,← map_mul]
  exact z

def twins (W : M → ℂ) (p : M × M) : Prop :=
  p.1 = p.2 ∨ fork W p.1 p.2

theorem signs (t : ∀ x, W x = (Q.act x).trace) (ps : List (M × M))
    (h : ∀ p ∈ ps, twins W p) :
    Q.act (ps.map Prod.fst).prod = Q.act (ps.map Prod.snd).prod ∨
    Q.act (ps.map Prod.fst).prod = -Q.act (ps.map Prod.snd).prod := by
  induction ps with
  | nil => exact Or.inl rfl
  | cons p ps ih =>
    have step : Q.act p.1 = Q.act p.2 ∨ Q.act p.1 = -Q.act p.2 :=
      (h p (by simp)).imp (congrArg Q.act) (opposed Q W t)
    have tail := ih (fun a ha => h a (List.mem_cons_of_mem p ha))
    simp only [List.map_cons,List.prod_cons,map_mul]
    rcases step with h1 | h1 <;> rcases tail with h2 | h2 <;> simp [h1,h2]

theorem sameFuture (law : Law W) (ps : List (M × M))
    (h : ∀ p ∈ ps, twins W p) (g r : M) :
    W ((g*(ps.map Prod.fst).prod*r)*star (g*(ps.map Prod.fst).prod*r)) =
    W ((g*(ps.map Prod.snd).prod*r)*star (g*(ps.map Prod.snd).prod*r)) := by
  obtain ⟨m,D,t⟩ := (one_law_iff_quantum W).mp law
  have pair := signs D W (fun x => (t x).symm) ps h
  simp only [← t,map_mul,D.echo]
  rcases pair with e|e <;> simp [e]

end Inside533.Return

#print axioms Inside533.Return.calibration
#print axioms Inside533.Return.opposed
#print axioms Inside533.Return.signs
#print axioms Inside533.Return.sameFuture
