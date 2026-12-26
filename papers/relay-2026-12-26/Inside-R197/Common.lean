import Profiles
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

open Filter Topology
open scoped InnerProductSpace

namespace Common

-- A low line gives zeros of one analytic determinant inside a connected domain.
structure Band where
  U : Set ℂ
  f : ℂ → ℂ
  z : ℂ
  hol : AnalyticOnNhd ℂ f U
  conn : IsPreconnected U
  inside : z ∈ U
  band : ∃ᶠ w in 𝓝[≠] z, f w = 0

-- Data needed at a real momentum just beyond a soft opening.
def Soft (b : Band) : Prop :=
  ∃ (a : ℕ → ℂ) (L : ℂ), (∀ n, a n ∈ b.U) ∧
    Tendsto (fun n => b.f (a n)) atTop (𝓝 L) ∧ L.im < 0

theorem soft (b : Band) (h : Soft b) : False := by
  obtain ⟨a,L,u,v,n⟩ := h
  have hz := Continuation.boundary b.hol b.conn b.inside b.band u v
  rw [hz,Complex.zero_im] at n
  exact (lt_irrefl _ n)

variable {X Y : Type*} [NormedAddCommGroup X] [InnerProductSpace ℂ X]
    [NormedAddCommGroup Y] [InnerProductSpace ℂ Y]

-- A second analytic function describes the odd current differences.
-- It must reach the diagonal charge evaluation at zero.
structure Pair (X Y : Type*) [NormedAddCommGroup X] [InnerProductSpace ℂ X]
    [NormedAddCommGroup Y] [InnerProductSpace ℂ Y] (b : Band) where
  G : Set ℂ
  J : ℂ → ℂ
  Q : ℂ
  charge : Q ≠ 0
  value : J 0 = 4*Q^2
  hol : AnalyticOnNhd ℂ J G
  conn : IsPreconnected G
  origin : 0 ∈ G
  t : ℂ
  point : t ∈ G
  tests : ∃ᶠ w in 𝓝[≠] t, ∃ B : Profiles.Boundary X Y b.U b.f,
    ∀ d, d ≠ 0 → (⟪d,B.M d⟫_ℂ).im = 0 → J w = 0

theorem reverse (b : Band) (h : Pair X Y b) : False := by
  have zeros : ∃ᶠ w in 𝓝[≠] h.t, h.J w = 0 := by
    refine h.tests.mono ?_
    rintro w ⟨B,link⟩
    obtain ⟨d,u,v⟩ := Profiles.cancel b.hol b.conn b.inside b.band B
    exact link d u v
  have k := h.hol.eqOn_zero_of_preconnected_of_frequently_eq_zero h.conn h.point zeros
  have j : h.J 0 = 0 := k h.origin
  rw [h.value] at j
  exact (mul_ne_zero (by norm_num : (4 : ℂ) ≠ 0) (pow_ne_zero _ h.charge)) j

-- h is the positive square root of the matter form in a unit radiation direction.
structure Compare (X Y : Type*) [NormedAddCommGroup X] [InnerProductSpace ℂ X]
    [NormedAddCommGroup Y] [InnerProductSpace ℂ Y] (d h : ℝ) where
  matter : Band
  radiation : Band
  forward : 1 < d+h → Soft matter
  back : d+h < 1 → Pair X Y radiation

theorem direction {d h : ℝ} (m : Compare X Y d h) : d+h = 1 := by
  rcases lt_trichotomy (d+h) 1 with l|e|r
  · exact (reverse m.radiation (m.back l)).elim
  · exact e
  · exact (soft m.matter (m.forward r)).elim

theorem both {d h : ℝ} (f : Compare X Y d h) (b : Compare X Y (-d) h) :
    d = 0 ∧ h = 1 := by
  constructor <;> linarith [direction f,direction b]

theorem geometry {d h : Fin 3 → ℝ} {g A : Fin 3 → Fin 3 → ℝ}
    (axis : ∀ i, Compare X Y (d i) (h i))
    (rev : ∀ i, Compare X Y (-(d i)) (h i))
    (diag : ∀ i, A i i = (h i)^2)
    (off : ∀ i j, i ≠ j → Compare X Y 0 (g i j))
    (polar : ∀ i j, i ≠ j → 2*(g i j)^2 = A i i + A j j + 2*A i j) :
    (∀ i, d i = 0) ∧ (∀ i j, A i j = if i = j then 1 else 0) := by
  have e (i) := both (axis i) (rev i)
  have di (i) : A i i = 1 := by rw [diag,(e i).2,one_pow]
  refine ⟨fun i => (e i).1,?_⟩
  intro i j
  by_cases eq : i = j
  · subst j
    simpa using di i
  · simp only [eq, ite_false]
    have u := direction (off i j eq)
    rw [zero_add] at u
    have v := polar i j eq
    rw [u,di,di] at v
    linarith

theorem finite {a d u l : ℝ}
    (f : -l ≤ a-(1-d)^2 ∧ a-(1-d)^2 ≤ u)
    (r : -l ≤ a-(1+d)^2 ∧ a-(1+d)^2 ≤ u) :
    |d| ≤ (u+l)/4 ∧ -l ≤ a-1-d^2 ∧ a-1-d^2 ≤ u := by
  rw [abs_le]
  constructor
  · constructor <;> linarith
  · constructor <;> linarith

end Common

#print axioms Common.soft
#print axioms Common.reverse
#print axioms Common.direction
#print axioms Common.both
#print axioms Common.geometry
#print axioms Common.finite
