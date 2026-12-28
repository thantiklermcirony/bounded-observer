import Mathlib.Analysis.Complex.Norm

/-!
R336. Multiplicative transport on oriented edges.

The chosen edges may be traversed in either direction and must reach
every vertex from the root. A spanning tree is sufficient. The normalized
transport on these edges is supplied. No surface or face equations enter.
The phase converse allows an independent unit complex number on each edge.
-/

namespace Transport336
noncomputable section

variable {V E : Type*}

/-- A row with nonzero head coefficient gives a transfer ratio. -/
theorem row {x y a b : ℂ} (hy : y ≠ 0) :
    x*a + y*b = 0 ↔ b = (-x/y)*a := by
  rw [div_mul_eq_mul_div, eq_div_iff hy, neg_mul, mul_comm b y]
  exact add_eq_zero_iff_eq_neg'

theorem ratio_nonzero {x y : ℂ} (hx : x ≠ 0) (hy : y ≠ 0) : -x/y ≠ 0 :=
  div_ne_zero (neg_ne_zero.mpr hx) hy

/-- Connectivity along chosen edges, including backwards traversal. -/
inductive Reach (tail head : E → V) (chosen : E → Prop) (root : V) : V → Prop
  | start : Reach tail head chosen root root
  | forward (e : E) (he : chosen e) :
      Reach tail head chosen root (tail e) → Reach tail head chosen root (head e)
  | backward (e : E) (he : chosen e) :
      Reach tail head chosen root (head e) → Reach tail head chosen root (tail e)

def Parallel {K : Type*} [Mul K] (tail head : E → V) (r : E → K) (u : V → K) : Prop :=
  ∀ e, u (head e) = r e * u (tail e)

variable {tail head : E → V} {chosen : E → Prop} {root : V}

/-- This argument works for complex transports and for real amplitudes. -/
theorem along {K : Type*} [Field K] {r : E → K} {t u : V → K}
    (hn : ∀ e, r e ≠ 0) (one : t root = 1)
    (tree : ∀ e, chosen e → t (head e) = r e * t (tail e))
    (par : Parallel tail head r u) {v : V} (path : Reach tail head chosen root v) :
    u v = t v * u root := by
  induction path with
  | start => rw [one, one_mul]
  | forward e he _ ih => rw [par e, ih, tree e he, mul_assoc]
  | backward e he _ ih =>
    apply mul_left_cancel₀ (hn e)
    rw [← par e, ih, tree e he, mul_assoc]

def residual (tail head : E → V) (r : E → ℂ) (t : V → ℂ) (e : E) : ℂ :=
  r e * t (tail e) / t (head e)

variable {r w : E → ℂ} {t u : V → ℂ}

theorem holonomy (reach : ∀ v, Reach tail head chosen root v)
    (hn : ∀ e, r e ≠ 0) (ht : ∀ v, t v ≠ 0) (one : t root = 1)
    (tree : ∀ e, chosen e → t (head e) = r e * t (tail e)) :
    (∃ u : V → ℂ, (∀ v, u v ≠ 0) ∧ Parallel tail head r u) ↔
    ∀ e, residual tail head r t e = 1 := by
  constructor
  · rintro ⟨s, hs, par⟩ e
    rw [residual, div_eq_iff (ht _), one_mul]
    apply mul_right_cancel₀ (hs root)
    rw [mul_assoc, ← along hn one tree par (reach (tail e)),
      ← along hn one tree par (reach (head e)), par e]
  · intro h
    refine ⟨t, ht, fun e => ?_⟩
    exact ((div_eq_one_iff_eq (ht _)).mp (h e)).symm

/-- Independent unit twists cannot change the normalized amplitude
transport on any chosen path. -/
theorem amplitudes (reach : ∀ v, Reach tail head chosen root v)
    (hn : ∀ e, r e ≠ 0) (one : t root = 1)
    (tree : ∀ e, chosen e → t (head e) = r e * t (tail e))
    (unit : ∀ e, ‖w e‖ = 1)
    (par : Parallel tail head (fun e => w e * r e) u) (v : V) :
    ‖u v‖ = ‖t v‖ * ‖u root‖ := by
  refine along (r := fun e => ‖r e‖) (t := fun i => ‖t i‖)
    (u := fun i => ‖u i‖) (fun e => norm_ne_zero_iff.mpr (hn e))
    (by rw [one]; simpa using (Complex.norm_mul 1 Complex.I).symm) ?_ ?_ (reach v)
  · intro e he
    rw [tree e he,Complex.norm_mul]
  · intro e
    change ‖u (head e)‖ = ‖r e‖ * ‖u (tail e)‖
    simp only [par e,Complex.norm_mul,unit e,one_mul]

theorem modulus (reach : ∀ v, Reach tail head chosen root v)
    (hn : ∀ e, r e ≠ 0) (one : t root = 1)
    (tree : ∀ e, chosen e → t (head e) = r e * t (tail e))
    (unit : ∀ e, ‖w e‖ = 1)
    (par : Parallel tail head (fun e => w e * r e) u) (hu : u ≠ 0) :
    ∀ e, ‖t (head e)‖ = ‖r e‖ * ‖t (tail e)‖ := by
  have amp := amplitudes reach hn one tree unit par
  have hroot : ‖u root‖ ≠ 0 := by
    intro hz
    apply hu
    funext v
    change u v = 0
    apply norm_eq_zero.mp
    rw [amp v,hz,mul_zero]
  intro e
  apply mul_right_cancel₀ hroot
  rw [mul_assoc, ← amp (tail e), ← amp (head e)]
  simp only [par e, Complex.norm_mul, unit e, one_mul]

theorem obstruction (reach : ∀ v, Reach tail head chosen root v)
    (hn : ∀ e, r e ≠ 0) (one : t root = 1)
    (tree : ∀ e, chosen e → t (head e) = r e * t (tail e))
    (bad : ∃ e, ‖t (head e)‖ ≠ ‖r e‖ * ‖t (tail e)‖)
    (unit : ∀ e, ‖w e‖ = 1)
    (par : Parallel tail head (fun e => w e * r e) u) : u = 0 := by
  obtain ⟨e, he⟩ := bad
  by_contra hu
  exact he (modulus reach hn one tree unit par hu e)

/-- Sufficiency here requires freedom to choose the phases edge by edge. -/
theorem free_twists (hn : ∀ e, r e ≠ 0) (ht : ∀ v, t v ≠ 0)
    (h : ∀ e, ‖t (head e)‖ = ‖r e‖ * ‖t (tail e)‖) :
    ∃ w : E → ℂ, (∀ e, ‖w e‖ = 1) ∧ Parallel tail head (fun e => w e * r e) t := by
  refine ⟨fun e => t (head e) / (r e * t (tail e)), ?_, ?_⟩
  · intro e
    rw [Complex.norm_div, Complex.norm_mul, ← h e, div_self (norm_ne_zero_iff.mpr (ht _))]
  · intro e
    rw [mul_assoc,div_mul_cancel₀ _ (mul_ne_zero (hn e) (ht _))]

end

#print axioms row
#print axioms ratio_nonzero
#print axioms along
#print axioms holonomy
#print axioms amplitudes
#print axioms modulus
#print axioms obstruction
#print axioms free_twists

end Transport336
