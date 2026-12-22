import WaitMap
noncomputable section
open Module Sector WaitMap
open scoped InnerProductSpace
namespace RandomDelay

variable {V ι : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V] [Fintype ι]

def support (u : ι → V) := Submodule.span ℂ (Set.range u)
def pair (u : ι → V) (X Y : Op V) : ℝ :=
  ∑ i, RCLike.re ⟪X (u i), Y (u i)⟫_ℂ

def loss (u : ι → V) (X Z : Op V) : ℝ :=
  pair u Z Z - 2*pair u Z X + pair u X X

theorem square (u : ι → V) (X Z : Op V) :
    loss u X Z = ∑ i, ‖(Z-X) (u i)‖^2 := by
  unfold loss pair
  rw [Finset.mul_sum,← Finset.sum_sub_distrib,← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [LinearMap.sub_apply,norm_sub_sq (𝕜 := ℂ)]
  simp [pow_two]

theorem nonneg (u : ι → V) (X Z : Op V) : 0 ≤ loss u X Z := by
  rw [square]
  exact Finset.sum_nonneg (fun _ _ => sq_nonneg _)

theorem zero (u : ι → V) (X Z : Op V) :
    loss u X Z = 0 ↔ Z-X ∈ dark (support u) := by
  rw [square, Finset.sum_eq_zero_iff_of_nonneg (fun _ _ => sq_nonneg _)]
  constructor
  · intro h
    have e : support u ≤ LinearMap.ker (Z-X) := by
      apply Submodule.span_le.mpr
      rintro _ ⟨i,rfl⟩
      apply LinearMap.mem_ker.mpr
      exact norm_eq_zero.mp (sq_eq_zero_iff.mp (h i (Finset.mem_univ i)))
    exact fun _ hv => e hv
  · intro h i _
    rw [h (u i) (Submodule.subset_span (Set.mem_range_self i)),norm_zero]
    norm_num

variable [FiniteDimensional ℂ V]

/-- The two correlators are inputs. The cross term has a reading at zero
    and one waiting time. The square term uses two independent waiting times. -/
def test (cross twice : Op V → Op V → ℝ) (H X : Op V) :=
  twice (back H X) (back H X) - 2 * cross (back H X) X + 1

/-- Algebraic certificate on the dynamically generated support. K and H are
    skew generators. The operator integral giving R and the statistical
    interpretation of both correlators are separate physical hypotheses. -/
theorem one (u : ι → V) (S : Submodule ℂ V) (A : Subalgebra ℂ (Op V))
    (G : Set (Op V)) (K H : Op V) (R : Op V → Op V)
    (cross twice : Op V → Op V → ℝ)
    (clock : ∀ Y, back K (R Y) = Y)
    (initial : ∀ X ∈ A, stable S X)
    (delay : generated S (support u) K) (generators : A = Algebra.adjoin ℂ G)
    (lab : H ∈ A)
    (norm : ∀ X ∈ G, pair u X X = 1)
    (first : ∀ X ∈ G, cross (back H X) X = pair u (R (back H X)) X)
    (both : ∀ X ∈ G, twice (back H X) (back H X) = pair u (R (back H X)) (R (back H X))) :
    (∀ X ∈ G, test cross twice H X = 0) ↔
      ∀ X ∈ A, stable (support u) X ∧ acts (support u) (K-H) X := by
  have claim : ∀ X ∈ G, test cross twice H X = 0 ↔ acts (support u) (K-H) X := by
    intro X x
    unfold test
    rw [both X x, first X x, ← norm X x]
    exact (zero u X (R (back H X))).trans (reads clock delay.2.1)
  constructor
  · intro h
    exact inside initial delay generators lab fun X x => (claim X x).mp (h X x)
  · intro h X x
    have g : X ∈ A := by rw [generators]; exact Algebra.subset_adjoin x
    exact (claim X x).mpr (h X g).2

end RandomDelay

#print axioms RandomDelay.square
#print axioms RandomDelay.nonneg
#print axioms RandomDelay.zero
#print axioms RandomDelay.one
