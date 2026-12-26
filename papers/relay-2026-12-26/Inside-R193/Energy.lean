import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Energy
noncomputable section

open Finset
variable {S E I : Type*} [Fintype S]

def Spans (e : E → S → ℝ) : Prop :=
  ∀ f : S → ℝ, (∀ x, ∑ s, e x s * f s = 0) → ∀ a b, f a = f b

def Balanced (e : E → S → ℝ) : Prop := ∀ x, ∑ s, e x s = 0

def once (c u p : ℝ) (e : ℝ) := c*e + u*p

def twice (ci cj g u pi pj : ℝ) (e : ℝ) :=
  cj * once ci u pi e + u*(pj + g*pi/(1+ci) + u*g*e)

theorem evenOnce (c p e : ℝ) :
    once c 1 p e + once c (-1) p e = 2*(e*c) := by
  unfold once
  ring

theorem evenTwice (ci cj g pi pj e : ℝ) :
    twice ci cj g 1 pi pj e + twice ci cj g (-1) pi pj e =
      2*(e*(ci*cj+g)) := by
  unfold twice once
  ring

theorem evenReadings (e : E → S → ℝ) (f : S → ℝ) (u v : E → S → ℝ)
    (a : Balanced u) (b : Balanced v)
    (rule : ∀ x s, u x s + v x s = 2*(e x s * f s)) :
    ∀ x, ∑ s, e x s * f s = 0 := by
  intro x
  have r : 2 * ∑ s, e x s * f s = 0 := by
    rw [mul_sum]
    simp_rw [← rule x]
    rw [sum_add_distrib, a x,b x,add_zero]
  exact (mul_eq_zero.mp r).resolve_left (by norm_num)

theorem recoverOne (e p : E → S → ℝ) (c : S → ℝ)
    (rk : Spans e)
    (a : Balanced (fun x s => once (c s) 1 (p x s) (e x s)))
    (b : Balanced (fun x s => once (c s) (-1) (p x s) (e x s))) :
    (∀ i j, c i = c j) ∧ Balanced p := by
  have z := evenReadings e c _ _ a b (fun x s => evenOnce _ _ _)
  refine ⟨rk c z, ?_⟩
  intro x
  have w := a x
  simp only [once, one_mul, sum_add_distrib] at w
  have t := z x
  simp_rw [mul_comm (e x _) (c _)] at t
  exact (eq_neg_of_add_eq_zero_right w).trans (by rw [t,neg_zero])

theorem recoverPair (e p q : E → S → ℝ) (c d g : S → ℝ)
    (rk : Spans e) (kc : ∀ i j, c i = c j) (kd : ∀ i j, d i = d j)
    (a : Balanced (fun x s => twice (c s) (d s) (g s) 1 (p x s) (q x s) (e x s)))
    (b : Balanced (fun x s => twice (c s) (d s) (g s) (-1) (p x s) (q x s) (e x s))) :
    ∀ i j, g i = g j := by
  have z := evenReadings e (fun s => c s*d s+g s) _ _ a b (fun x s => evenTwice _ _ _ _ _ _)
  intro i j
  have eq := rk _ z i j
  rw [kc i j,kd i j] at eq
  exact add_left_cancel eq

theorem twoSectors (e : E → Bool → ℝ) (bal : Balanced e) (x : E)
    (positive : e x true ≠ 0) : Spans e := by
  intro f vanish a b
  have u := bal x
  have v := vanish x
  have z : (univ : Finset Bool) = {true,false} := by decide
  rw [z,sum_pair (by decide)] at u v
  have eq : f true = f false := by
    apply mul_left_cancel₀ positive
    rw [← sub_eq_zero]
    have t : e x false = -e x true := eq_neg_of_add_eq_zero_right u
    rw [t,neg_mul] at v
    exact v
  cases a <;> cases b <;> simp [eq]

theorem energyToGeometry [LinearOrder I] (e : E → S → ℝ) (p : I → E → S → ℝ)
    (c : I → S → ℝ) (g : I → I → S → ℝ) (rk : Spans e)
    (diag : ∀ i a, g i i a = (c i a)^2 - 1)
    (symm : ∀ i j a, g i j a = g j i a)
    (single : ∀ i u, u = 1 ∨ u = -1 →
      Balanced (fun x a => once (c i a) u (p i x a) (e x a)))
    (pair : ∀ i j, i < j → ∀ u, u = 1 ∨ u = -1 →
      Balanced (fun x a => twice (c i a) (c j a) (g i j a) u (p i x a) (p j x a) (e x a))) :
    (∀ i a b, c i a = c i b) ∧ (∀ i, Balanced (p i)) ∧
    (∀ i j a b, g i j a = g i j b) := by
  have h (i : I) := recoverOne e (p i) (c i) rk
    (single i 1 (Or.inl rfl)) (single i (-1) (Or.inr rfl))
  have k (i j : I) (lt : i < j) :=
    recoverPair e (p i) (p j) (c i) (c j) (g i j) rk (h i).1 (h j).1
      (pair i j lt 1 (Or.inl rfl)) (pair i j lt (-1) (Or.inr rfl))
  refine ⟨fun i => (h i).1,fun i => (h i).2,?_⟩
  intro i j a b
  rcases lt_trichotomy i j with lt|eq|gt
  · exact k i j lt a b
  · subst j
    rw [diag,diag,(h i).1 a b]
  · rw [symm i j a,symm i j b]
    exact k j i gt a b

end
end Energy

#print axioms Energy.evenOnce
#print axioms Energy.evenTwice
#print axioms Energy.evenReadings
#print axioms Energy.recoverOne
#print axioms Energy.recoverPair
#print axioms Energy.twoSectors
#print axioms Energy.energyToGeometry
