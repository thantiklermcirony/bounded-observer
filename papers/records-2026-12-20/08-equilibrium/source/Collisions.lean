import Mathlib

/-! Finite detailed-balance test and the two calculus steps in the
shell argument. Existence of the paths and the linearized collision
interpretation of their derivatives are geometric inputs. -/
noncomputable section
namespace Thermal
variable {ι : Type} [Fintype ι]

def diss (w f : ι → ℝ) := ∑ i, w i * (f i)^2

theorem diss_nonneg (w f : ι → ℝ) (h : ∀ i, 0 ≤ w i) :
    0 ≤ diss w f :=
  Finset.sum_nonneg (fun i _ => mul_nonneg (h i) (sq_nonneg _))

theorem vanishing (w f : ι → ℝ) (h : ∀ i, 0 < w i) :
    diss w f = 0 ↔ ∀ i, f i = 0 := by
  constructor
  · intro hn i
    have x : w i * f i ^ 2 ≤ 0 := by
      rw [← hn]
      exact Finset.single_le_sum (f := fun j => w j * f j ^ 2)
        (fun j _ => mul_nonneg (h j).le (sq_nonneg _)) (Finset.mem_univ i)
    by_contra ne
    exact (not_lt_of_ge x) (mul_pos (h i) (sq_pos_of_ne_zero ne))
  · intro hz
    simp [diss,hz]

theorem static_balance (a b c d β : ℝ) (h : a+b = c+d) :
    Real.exp (-β*a) * Real.exp (-β*b) =
      Real.exp (-β*c) * Real.exp (-β*d) := by
  rw [← Real.exp_add, ← Real.exp_add, ← mul_add, ← mul_add, h]

omit [Fintype ι] in
theorem reset [DecidableEq ι] (p : ι → ℝ) (a : ℝ) (i j : ι) :
    p i * ((1-a) * (if i=j then (1:ℝ) else 0) + a * p j) =
    p j * ((1-a) * (if j=i then (1:ℝ) else 0) + a * p i) := by
  classical
  by_cases h : i=j
  · subst j
    rfl
  · simp [h,Ne.symm h]
    ring

/-- The derivative of the incident and outgoing sums gives equality
along a supported tangent direction. -/
theorem grazing (a b : ℝ → ℝ) (x y : ℝ)
    (ha : HasDerivAt a x 0) (hb : HasDerivAt b (-y) 0)
    (bal : HasDerivAt (fun t => a t + b t) 0 0) : x = y := by
  have h : x + -y = 0 := (ha.add hb).unique bal
  linarith

theorem constant (f : ℝ → ℝ) (hf : ∀ t, HasDerivAt f 0 t) (a b : ℝ) :
    f a = f b :=
  is_const_of_deriv_eq_zero (fun t => (hf t).differentiableAt)
    (fun t => (hf t).deriv) a b

/-- The functions are one coordinate of the current and the linear
comparison on a periodic constant-energy path joining opposite momenta. -/
theorem antipodes (j b s : ℝ → ℝ)
    (hj : ∀ t, HasDerivAt j (s t) t)
    (hb : ∀ t, HasDerivAt b (s t) t)
    (oj : j 1 = -j 0) (ob : b 1 = -b 0) :
    j 0 = b 0 := by
  have h := constant (fun t => j t - b t) (fun t => by
    have r := (hj t).sub (hb t)
    rw [sub_self] at r
    exact r) 1 0
  linarith

/-- Two nonparallel normals force the derivative with respect to
the shell label to vanish. This is the parity-free step. -/
theorem normals (x y a b c d : ℝ) (hn : a*d-b*c ≠ 0)
    (h : x*b=y*a) (k : x*d=y*c) : x=0 ∧ y=0 := by
  constructor
  · apply (mul_eq_zero.mp (show (a*d-b*c)*x=0 from by
      linear_combination a*k-c*h)).resolve_left hn
  · apply (mul_eq_zero.mp (show (a*d-b*c)*y=0 from by
      linear_combination b*k-d*h)).resolve_left hn

/-- E(t) is the energy at t p, q=pᵀCp. The input is the chain
rule for the current restricted to a straight radial line. -/
theorem dispersion (E : ℝ → ℝ) (q : ℝ)
    (d : ∀ t, HasDerivAt (fun s => E s ^ 2) (2*t*q) t) :
    E 1 ^ 2 = E 0 ^ 2 + q := by
  have h := constant (fun t => E t ^ 2 - t^2*q) (fun t => by
    have qd : HasDerivAt (fun s : ℝ => s^2*q) (2*t*q) t := by
      simpa using ((hasDerivAt_id' t).pow 2).mul_const q
    have r := (d t).sub qd
    rw [sub_self] at r
    exact r) 1 0
  linarith

#print axioms diss_nonneg
#print axioms vanishing
#print axioms static_balance
#print axioms reset
#print axioms grazing
#print axioms constant
#print axioms antipodes
#print axioms normals
#print axioms dispersion
end Thermal
