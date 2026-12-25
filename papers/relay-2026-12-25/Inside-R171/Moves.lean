import Gate
import Mathlib.Analysis.InnerProductSpace.Calculus

open Filter Set Gate
open scoped Topology RealInnerProductSpace
noncomputable section
namespace Moves
set_option maxHeartbeats 1300000

variable {E V : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [NormedAddCommGroup V] [InnerProductSpace ℝ V]

abbrev Op (V : Type*) [NormedAddCommGroup V] [InnerProductSpace ℝ V] := V →L[ℝ] V

structure Field (V : Type*) [NormedAddCommGroup V] [InnerProductSpace ℝ V] where
  F : V → ℝ
  K : Op V
  G : V → V
  A : V → Op V
  sym : ∀ u v, ⟪u,K v⟫ = ⟪v,K u⟫
  inv : ∀ u, K (K u) = u
  U : Set V
  opened : IsOpen U
  cost : ∀ x ∈ U, ∀ v, HasDerivAt (fun t : ℝ => F (x+t • v)) ⟪v,K (G x)⟫ 0
  deriv : ∀ x ∈ U, HasFDerivAt G (A x) x
  grad : ∀ x ∈ U, ∀ u v, ⟪u,K (A x v)⟫ = ⟪v,K (A x u)⟫
  flux : ∀ x ∈ U, ⟪G x,K (G x)⟫ = ⟪x,K x⟫

variable (D : Bench E) (P : Field V)

def rectangle (x y u v : V) : Prop :=
  ∃ L R : ℝ → ℝ, ∀ᶠ s : ℝ in 𝓝 0, ∀ᶠ t : ℝ in 𝓝 0,
    ∃ a b : E, D.P.e a ≤ D.P.r ∧ D.P.e b ≤ D.P.r ∧
    D.P.e a - D.P.e b = P.F (x+s • u+t • v) - P.F (y+s • u+t • v) ∧
    D.P.f a - D.P.f b = L s + R t

theorem along (x u : V) : HasDerivAt (fun r : ℝ => x+r • u) u 0 := by
  simpa using (((hasDerivAt_id' (0:ℝ)).smul_const u).const_add x)

theorem inside {x : V} (hx : x ∈ P.U) (u : V) :
    ∀ᶠ t : ℝ in 𝓝 0, x+t • u ∈ P.U := by
  have at0 : x+(0:ℝ) • u ∈ P.U := by simpa using hx
  exact (along x u).continuousAt (P.opened.mem_nhds at0)

theorem slope {x : V} (hx : x ∈ P.U) (u v : V) :
    HasDerivAt (fun t : ℝ => ⟪v,P.K (P.G (x+t • u))⟫) ⟪v,P.K (P.A x u)⟫ 0 := by
  have dx : HasFDerivAt P.G (P.A x) (x+(0:ℝ) • u) := by simpa using P.deriv x hx
  have b := dx.comp_hasDerivAt 0 (along x u)
  have c := (hasDerivAt_const (0:ℝ) v).inner ℝ (P.K.hasFDerivAt.comp_hasDerivAt 0 b)
  simp only [inner_zero_left,add_zero] at c
  exact c

theorem mixed (h : repeatable D) {x y : V} (hx : x ∈ P.U) (hy : y ∈ P.U)
    (u v : V) (r : rectangle D P x y u v) :
    ⟪v,P.K (P.A x u)⟫ = ⟪v,P.K (P.A y u)⟫ := by
  obtain ⟨L,R,w⟩ := r
  let d := fun z : V => ⟪v,P.K (P.G z)⟫
  have wt : ∀ᶠ t : ℝ in 𝓝 0, P.F (x+t • v) - P.F (y+t • v) = L 0 + R t := by
    filter_upwards [w.self_of_nhds] with t ht
    obtain ⟨a,b,ha,hb,i,o⟩ := ht
    rw [equal D h a ha,equal D h b hb,o] at i
    simpa using i.symm
  have dr : HasDerivAt R (d x - d y) 0 := by
    apply ((((P.cost x hx v).sub (P.cost y hy v)).sub_const (L 0))).congr_of_eventuallyEq
    filter_upwards [wt] with t ht
    change R t = P.F (x+t • v) - P.F (y+t • v) - L 0
    linarith
  have eq : ∀ᶠ s : ℝ in 𝓝 0, d (x+s • u) - d (y+s • u) = d x - d y := by
    filter_upwards [w,inside P hx u,inside P hy u] with s hs xs ys
    have k := (P.cost _ xs v).sub (P.cost _ ys v)
    apply k.unique
    apply (dr.const_add (L s)).congr_of_eventuallyEq
    filter_upwards [hs] with t ht
    obtain ⟨a,b,ha,hb,i,o⟩ := ht
    rw [equal D h a ha,equal D h b hb,o] at i
    exact i.symm
  have z := (slope P hx u v).sub (slope P hy u v)
  exact sub_eq_zero.mp (z.unique ((hasDerivAt_const (0:ℝ) (d x - d y)).congr_of_eventuallyEq eq))

end Moves
#print axioms Moves.along
#print axioms Moves.inside
#print axioms Moves.slope
#print axioms Moves.mixed
