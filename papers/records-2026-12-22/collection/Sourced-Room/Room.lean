import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.NormNum

namespace Room
open Set

theorem tangentialStrain (x y : ℝ) : x^2+y^2-2*x*y=(x-y)^2 := by ring

theorem rootExists (a P : ℝ) (ha : 0 < a) :
    ∃ u : ℝ, a ≤ u ∧ u^4-a^3*u=P^2 := by
  let b := a + 1 + P^2
  have h : a ≤ b := by dsimp [b]; nlinarith
  have hb : 1 ≤ b := by dsimp [b]; nlinarith
  have h1 : 1 ≤ b^3 := by nlinarith [mul_nonneg (sub_nonneg.mpr hb) (sq_nonneg b)]
  have h2 : 0 ≤ (b-a)*(a*b^2+a^2*b) := by
    have b0 : 0 < b := by linarith
    exact mul_nonneg (sub_nonneg.mpr h) (by positivity)
  have h3 : b-a=1+P^2 := by dsimp [b]; ring
  have h4 : P^2 ≤ b^4-a^3*b := by
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr h1)]
  have co : Continuous (fun u : ℝ => u^4-a^3*u) := by fun_prop
  obtain ⟨u,hu,eq⟩ := intermediate_value_Icc h co.continuousOn
    (show P^2 ∈ Icc (a^4-a^3*a) (b^4-a^3*b) from ⟨by nlinarith [sq_nonneg P],h4⟩)
  exact ⟨u,hu.1,eq⟩

theorem rootIncreasing (a x y : ℝ) (ha : 0 < a) (hx : a ≤ x) (hy : x < y) :
    x^4-a^3*x < y^4-a^3*y := by
  have xp : 0 < x := by linarith
  have yp : 0 < y := by linarith
  have h : 0 ≤ (x-a)*(x^2+x*a+a^2) :=
    mul_nonneg (sub_nonneg.mpr hx) (by positivity)
  have hp : 0 < y^3+y^2*x+y*x^2 := by positivity
  have h1 : 0 < y^3+y^2*x+y*x^2+x^3-a^3 := by nlinarith
  nlinarith [mul_pos (sub_pos.mpr hy) h1]

theorem rootUnique (a P x y : ℝ) (ha : 0 < a) (hx : a ≤ x) (hy : a ≤ y)
    (ex : x^4-a^3*x=P^2) (ey : y^4-a^3*y=P^2) : x=y := by
  rcases lt_trichotomy x y with h|h|h
  · linarith [rootIncreasing a x y ha hx h]
  · exact h
  · linarith [rootIncreasing a y x ha hy h]

noncomputable def gap (J U P u b : ℝ) : ℝ :=
  (u^2+b^2)/2+J/u-(U^2+J/(2*U))-(P/U^2)*(u*b-P)

theorem gapIdentity (J U P u b : ℝ) (hU : 0 < U) (hu : 0 < u)
    (root : U^4-J*U=P^2) :
    gap J U P u b =
    (b-(P/U^2)*u)^2/2+J*(u-U)^2*(u+2*U)/(2*U^3*u) := by
  unfold gap
  field_simp
  linear_combination (u^3-2*U^2*u) * root

theorem gapNonneg (J U P u b : ℝ) (hJ : 0 < J) (hU : 0 < U) (hu : 0 < u)
    (root : U^4-J*U=P^2) : 0 ≤ gap J U P u b := by
  rw [gapIdentity J U P u b hU hu root]
  positivity

theorem gapEquality (J U P u b : ℝ) (hJ : 0 < J) (hU : 0 < U) (hu : 0 < u)
    (root : U^4-J*U=P^2) :
    gap J U P u b = 0 ↔ u=U ∧ b=P/U := by
  rw [gapIdentity J U P u b hU hu root]
  constructor
  · intro h
    have eq : u=U := by
      by_contra ne
      have h1 := sq_pos_of_ne_zero (sub_ne_zero.mpr ne)
      have h2 : 0 < J*(u-U)^2*(u+2*U)/(2*U^3*u) := by positivity
      linarith [sq_nonneg (b-P/U^2*u)]
    subst u
    refine ⟨rfl, ?_⟩
    have e : P/U^2*U=P/U := by field_simp
    rw [e, sub_self, zero_pow (by decide : 2 ≠ 0)] at h
    simp only [mul_zero, zero_mul, zero_div, add_zero] at h
    by_contra ne
    linarith [sq_pos_of_ne_zero (sub_ne_zero.mpr ne)]
  · rintro ⟨rfl,rfl⟩
    field_simp
    ring


theorem weightedLevel {ι : Type*} (I : Finset ι) (mass u b : ι → ℝ)
    (J U P : ℝ) (hJ : 0 < J) (hU : 0 < U) (root : U^4-J*U=P^2)
    (hm : ∀ i ∈ I, 0 ≤ mass i) (hu : ∀ i ∈ I, 0 < u i)
    (flux : ∑ i ∈ I, mass i*(u i*b i-P)=0) :
    (∑ i ∈ I, mass i)*(U^2+J/(2*U)) ≤
      ∑ i ∈ I, mass i*((u i^2+b i^2)/2+J/u i) := by
  have g : 0 ≤ ∑ i ∈ I, mass i*gap J U P (u i) (b i) :=
    Finset.sum_nonneg fun i hi => mul_nonneg (hm i hi)
      (gapNonneg J U P (u i) (b i) hJ hU (hu i hi) root)
  have e : ∑ i ∈ I, mass i*gap J U P (u i) (b i) =
      (∑ i ∈ I, mass i*((u i^2+b i^2)/2+J/u i)) -
      (∑ i ∈ I, mass i)*(U^2+J/(2*U)) -
      P/U^2*(∑ i ∈ I, mass i*(u i*b i-P)) := by
    rw [Finset.sum_mul, Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro i _
    unfold gap
    ring
  rw [e,flux,mul_zero,sub_zero] at g
  exact sub_nonneg.mp g

theorem gradientDensity (u J P : ℝ) (hu : 0 < u)
    (root : u^4-J*u=P^2) :
    (u^2+(P/u)^2)/2+J/u=u^2+J/(2*u) := by
  field_simp
  nlinarith

theorem supportingSlope (U J P : ℝ) (hU : 0 < U) (hJ : 0 < J)
    (root : U^4-J*U=P^2) : |P/U^2| < 1 := by
  rw [abs_div, abs_of_pos (sq_pos_of_pos hU), div_lt_one (sq_pos_of_pos hU)]
  rw [abs_lt]
  constructor <;> nlinarith [mul_pos hU hJ]

theorem densityIncreasing (a x y : ℝ) (ha : 0 < a) (hx : a ≤ x) (hy : x < y) :
    x^2+a^3/(2*x)<y^2+a^3/(2*y) := by
  have xp : 0 < x := by linarith
  have yp : 0 < y := by linarith
  have p : 0 < 2*x*y*(x+y)-a^3 := by
    have z : a^3 ≤ x^3 := by
      nlinarith [mul_nonneg (sub_nonneg.mpr hx) (show 0 ≤ x^2+x*a+a^2 by positivity)]
    nlinarith [mul_pos (sub_pos.mpr hy) (sq_pos_of_pos xp), show 0 < x*y^2 by positivity]
  field_simp
  nlinarith [mul_pos (sub_pos.mpr hy) p]

theorem budgetThreshold (s b P : ℝ) (hb : 0 < b) (hp : 0 < P) :
    |s| / (2*b) ≤ P ↔ |s| / (2*P) ≤ b := by
  rw [div_le_iff₀ (by positivity : 0 < 2*b),div_le_iff₀ (by positivity : 0 < 2*P)]
  rw [show P*(2*b)=b*(2*P) by ring]

theorem targetCut (J c s V A : ℝ) (hJ : 0 < J)
    (cal : |s| * V/J ≤ (c/J)*A) : |s| * V ≤ c*A := by
  field_simp at cal
  exact cal

theorem geometryRatio (y : ℝ) (hy : 1 ≤ y) :
    1 ≤ (5*y-2)/(4*y-1) := by
  rw [le_div_iff₀ (by linarith : 0 < 4*y-1)]
  linarith

theorem negativeTangential (r p : ℝ) (hr : 0 < r) (hp : 1 < p) :
    (1-p^2)/r^2 < 0 := by
  exact div_neg_of_neg_of_pos (by nlinarith) (sq_pos_of_pos hr)

theorem massDerivative (r p dp v dv rho : ℝ) (hr : 0 < r)
    (m : 1-p^2-2*r*p*dp+3*r^2*v^2+2*r^3*v*dv=rho*r^2) :
    (1-p^2-2*r*p*dp)/r^2 + v^2 + 2*v*(v+r*dv)=rho := by
  field_simp
  nlinarith

theorem joinVacuum (r m ψ : ℝ) (hr : 0 < r) :
    r*(1-(1-m/r*(1-ψ^2))+r^2*(m/r^3)*ψ^2)=m := by
  field_simp
  ring

theorem flatEmbedding (r s rho k v : ℝ)
    (square : v^2 = rho/3+s^2*r^2/90) (change : v*(k-v)=s^2*r^2/90) :
    v^2+2*v*k=rho+s^2*r^2/18 := by nlinarith

theorem areaExpansions (r p v m : ℝ) (hr : 0 < r) (mass : m = r*(1-p^2+r^2*v^2)) :
    2*(v+p/r)*(2*(v-p/r))=4/r^2*(m/r-1) := by
  rw [mass]
  field_simp
  ring

theorem shapeSign (rho scalar theta tf : ℝ)
    (constraint : rho=scalar/2+theta^2/3-tf/2) (h : 0 ≤ tf) :
    3*(rho-scalar/2) ≤ theta^2 := by linarith

theorem eliminateK (R K2 θ k z M rho strain gauge force acc : ℝ)
    (constraint : R+θ^2-K2=2*rho)
    (density : 2*rho=z+strain+gauge)
    (ray : k= -K2-z-gauge/2)
    (jet : acc=M-R-force-k-θ^2) :
    acc= -strain-gauge/2+M-force := by linarith

theorem centreCancellation (a2 C Q d k w2 θ2 : ℝ)
    (density : 15*d=C-k)
    (constraint : 3*k+θ2/3=(3*a2+w2)/2) :
    3*(10*d+4*(C-k)/3-Q/3)+w2-2*θ2/3 =
      -3*a2-Q+6*C := by linarith

theorem identify (a2 D k C Q : ℝ) (clock : D=3*a2+Q-6*C)
    (space : k=C-5*Q/27) :
    Q=9*(3*a2-D-6*k) ∧ C=k+5*Q/27 := by constructor <;> linarith

theorem feasibility (a2 D k C Q : ℝ) (clock : D=3*a2+Q-6*C)
    (space : k=C-5*Q/27) (charge : 0 ≤ Q) : D+6*k ≤ 3*a2 := by linarith

theorem oppositeSign (θ J : ℝ) (h : 0 < J) (rate : θ ≠ 0) :
    -θ*J ≠ θ*J := by
  intro e
  have z : θ*J=0 := by linarith
  exact rate ((mul_eq_zero.mp z).resolve_right h.ne')

end Room

#print axioms Room.tangentialStrain
#print axioms Room.rootExists
#print axioms Room.rootIncreasing
#print axioms Room.rootUnique
#print axioms Room.gapIdentity
#print axioms Room.gapNonneg
#print axioms Room.gapEquality
#print axioms Room.weightedLevel
#print axioms Room.gradientDensity
#print axioms Room.supportingSlope
#print axioms Room.densityIncreasing
#print axioms Room.budgetThreshold
#print axioms Room.targetCut
#print axioms Room.geometryRatio
#print axioms Room.negativeTangential
#print axioms Room.massDerivative
#print axioms Room.joinVacuum
#print axioms Room.flatEmbedding
#print axioms Room.areaExpansions
#print axioms Room.shapeSign
#print axioms Room.eliminateK
#print axioms Room.centreCancellation
#print axioms Room.identify
#print axioms Room.feasibility
#print axioms Room.oppositeSign
