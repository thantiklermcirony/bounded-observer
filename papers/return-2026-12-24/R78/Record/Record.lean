import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Algebra.Module.Prod
import Mathlib.Algebra.Module.Submodule.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Six separate implications. No relation between different experimental
   assumptions is introduced by importing this file. -/
namespace Record
open Filter
open scoped Topology
noncomputable section

-- I. Finite skew arrays. Fixing one base index gives the potential.
section Circulations
variable {ι : Type*} (A : ι → ι → ℝ)

theorem potential (skew : ∀ i j, A i j = -A j i)
    (flat : ∀ i j k, A i j + A j k + A k i = 0) (o i j : ι) :
    A i j = A i o - A j o := by
  linarith only [flat i j o, skew o i]

variable [Fintype ι]

theorem flatZero (skew : ∀ i j, A i j = -A j i)
    (rows : ∀ i, ∑ j, A i j = 0)
    (flat : ∀ i j k, A i j + A j k + A k i = 0) :
    A = 0 := by
  funext i j
  let : Nonempty ι := ⟨i⟩
  have h : (Fintype.card ι : ℝ) * A i j = 0 := by
    calc
      _ = ∑ _k : ι, A i j := by simp
      _ = ∑ k, (A i k - A j k) :=
        Finset.sum_congr rfl (fun k _ => potential A skew flat k i j)
      _ = 0 := by rw [Finset.sum_sub_distrib, rows, rows, sub_self]
  exact (mul_eq_zero.mp h).resolve_left (by positivity)

-- The triangle defect controls entries without a dimension-dependent loss.
theorem triangleBound (skew : ∀ i j, A i j = -A j i)
    (rows : ∀ i, ∑ j, A i j = 0) (ε : ℝ)
    (bound : ∀ i j k, |A i j + A j k + A k i| ≤ ε) (i j : ι) :
    |A i j| ≤ ε := by
  let : Nonempty ι := ⟨i⟩
  have mass : (0 : ℝ) < Fintype.card ι := by positivity
  have total : (∑ k, (A i j + A j k + A k i)) = (Fintype.card ι : ℝ) * A i j := by
    rw [Finset.sum_add_distrib, Finset.sum_add_distrib, rows]
    simp_rw [show ∀ k, A k i = -A i k from fun k => skew k i]
    simp [Finset.sum_neg_distrib, rows]
  apply le_of_mul_le_mul_left _ mass
  calc
    _ = |∑ k, (A i j + A j k + A k i)| := by rw [total, abs_mul, abs_of_pos mass]
    _ ≤ ∑ k, |A i j + A j k + A k i| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _k : ι, ε := Finset.sum_le_sum (fun k _ => bound i j k)
    _ = _ := by simp

end Circulations

-- II. A strict contraction and a finite-time error certificate.
theorem contracts (δ δ' : ℝ) (pos : 0<δ) (half : δ<1/2)
    (step : δ'≤2*δ^2) : δ'<δ := by
  nlinarith [mul_lt_mul_of_pos_left half pos]

theorem repeated (δ : ℕ → ℝ) (nonneg : ∀ n, 0≤δ n)
    (step : ∀ n, δ (n+1)≤2*(δ n)^2) (n : ℕ) :
    2*δ n ≤ (2*δ 0)^(2^n) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, pow_mul]
    have h := pow_le_pow_left₀ (mul_nonneg (by norm_num : (0:ℝ)≤2) (nonneg n)) ih 2
    nlinarith [step n]

-- III. Two-sided positivity at a pure product. Four times the joint
-- probability for one fixed opposite direction and a signed coordinate.
section Tangency
variable {ι κ : Type*}

def test [Fintype ι] (x : ι → ℝ) (u : ℝ → ι → ℝ) (v : ℝ → κ → ℝ)
    (T : ℝ → ι → κ → ℝ) (j : κ) (s t : ℝ) :=
  1 - (∑ i, x i*u t i) + s*(v t j - ∑ i, x i*T t i j)

theorem saturated [Fintype ι]
    (x : ι → ℝ) (u : ℝ → ι → ℝ) (v : ℝ → κ → ℝ) (T : ℝ → ι → κ → ℝ)
    (unit : ∑ i, x i^2 = 1) (start : u 0=x)
    (product : ∀ i j, T 0 i j=x i*v 0 j) (j : κ) (s : ℝ) :
    test x u v T j s 0=0 := by
  have h : (∑ i, x i*T 0 i j) = v 0 j := by
    calc
      _ = ∑ i, x i^2*v 0 j := by
        apply Finset.sum_congr rfl
        intro i _
        rw [product]; ring
      _ = _ := by rw [← Finset.sum_mul, unit, one_mul]
  unfold test
  rw [h, start]
  simp [← sq, unit]

theorem dotDerivative [Fintype ι]
    (x : ι → ℝ) (u : ℝ → ι → ℝ) (X : ι → ℝ)
    (du : ∀ i, HasDerivAt (fun t => u t i) (X i) 0) :
    HasDerivAt (fun t => ∑ i, x i*u t i) (∑ i, x i*X i) 0 :=
  HasDerivAt.fun_sum fun i _ => (du i).const_mul (x i)

theorem zeroSlope [Fintype ι]
    (x : ι → ℝ) (u : ℝ → ι → ℝ) (v : ℝ → κ → ℝ) (T : ℝ → ι → κ → ℝ)
    (X : ι → ℝ) (Y : κ → ℝ) (U : ι → κ → ℝ)
    (du : ∀ i, HasDerivAt (fun t => u t i) (X i) 0)
    (dv : ∀ j, HasDerivAt (fun t => v t j) (Y j) 0)
    (dT : ∀ i j, HasDerivAt (fun t => T t i j) (U i j) 0)
    (j : κ) (s : ℝ) (zero : test x u v T j s 0=0)
    (pos : ∀ᶠ t in 𝓝 (0:ℝ), 0≤test x u v T j s t) :
    -(∑ i, x i*X i) + s*(Y j - ∑ i, x i*U i j) = 0 := by
  have low : IsLocalMin (test x u v T j s) 0 := by
    change ∀ᶠ t in 𝓝 (0:ℝ), test x u v T j s 0 ≤ test x u v T j s t
    rw [zero]
    exact pos
  have h := dotDerivative x (fun t i => T t i j) (fun i => U i j) (fun i => dT i j)
  exact low.hasDerivAt_eq_zero (((dotDerivative x u X du).const_sub 1).add
    (((dv j).sub h).const_mul s))

theorem tangentOne [Fintype ι] [Nonempty κ]
    (u : ℝ → ι → ℝ) (v : ℝ → κ → ℝ) (T : ℝ → ι → κ → ℝ)
    (X : ι → ℝ) (Y : κ → ℝ) (U : ι → κ → ℝ)
    (du : ∀ i, HasDerivAt (fun t => u t i) (X i) 0)
    (dv : ∀ j, HasDerivAt (fun t => v t j) (Y j) 0)
    (dT : ∀ i j, HasDerivAt (fun t => T t i j) (U i j) 0)
    (unit : ∑ i, u 0 i^2=1) (product : ∀ i j, T 0 i j=u 0 i*v 0 j)
    (pos : ∀ j s, s^2=1 → ∀ᶠ t in 𝓝 (0:ℝ), 0≤test (u 0) u v T j s t) :
    (∑ i, u 0 i*X i)=0 ∧ ∀ j, Y j = ∑ i, u 0 i*U i j := by
  have h (j : κ) (s : ℝ) (sign : s^2=1) :=
    zeroSlope (u 0) u v T X Y U du dv dT j s
      (saturated (u 0) u v T unit rfl product j s) (pos j s sign)
  obtain ⟨j⟩ := ‹Nonempty κ›
  constructor
  · linarith only [h j 1 (by norm_num), h j (-1) (by norm_num)]
  · intro k
    linarith only [h k 1 (by norm_num), h k (-1) (by norm_num)]

theorem productTangent [Fintype ι] [Fintype κ] [Nonempty ι] [Nonempty κ]
    (u : ℝ → ι → ℝ) (v : ℝ → κ → ℝ) (T : ℝ → ι → κ → ℝ)
    (X : ι → ℝ) (Y : κ → ℝ) (U : ι → κ → ℝ)
    (du : ∀ i, HasDerivAt (fun t => u t i) (X i) 0)
    (dv : ∀ j, HasDerivAt (fun t => v t j) (Y j) 0)
    (dT : ∀ i j, HasDerivAt (fun t => T t i j) (U i j) 0)
    (ux : ∑ i, u 0 i^2=1) (vy : ∑ j, v 0 j^2=1)
    (product : ∀ i j, T 0 i j=u 0 i*v 0 j)
    (left : ∀ j s, s^2=1 → ∀ᶠ t in 𝓝 (0:ℝ), 0≤test (u 0) u v T j s t)
    (right : ∀ i s, s^2=1 → ∀ᶠ t in 𝓝 (0:ℝ),
      0≤test (v 0) v u (fun t j k => T t k j) i s t) :
    (∑ i, u 0 i*X i)=0 ∧ (∑ j, v 0 j*Y j)=0 ∧
    (∀ i, X i = ∑ j, U i j*v 0 j) ∧ (∀ j, Y j = ∑ i, U i j*u 0 i) := by
  obtain ⟨h₁,h₂⟩ := tangentOne u v T X Y U du dv dT ux product left
  obtain ⟨h₃,h₄⟩ := tangentOne v u (fun t j i => T t i j) Y X (fun j i => U i j)
    dv du (fun j i => dT i j) vy (fun j i => (product i j).trans (mul_comm _ _)) right
  refine ⟨h₁,h₃,?_,?_⟩
  · intro i
    simpa only [mul_comm] using h₄ i
  · intro j
    simpa only [mul_comm] using h₂ j

end Tangency

-- IV. W is indexed by output i,j and input k,l.
section Tensor
variable {ι κ : Type*} (W : ι → κ → ι → κ → ℝ)

theorem doubleSkew (first : ∀ i j k l, W i j k l = -W k j i l)
    (second : ∀ i j k l, W i j k l = -W i l k j) (i j k l) :
    W i j k l = W k l i j := by
  rw [first i j k l, second k j i l, neg_neg]

theorem blockZero (first : ∀ i j k l, W i j k l = -W k j i l)
    (second : ∀ i j k l, W i j k l = -W i l k j)
    (skew : ∀ i j k l, W i j k l = -W k l i j) :
    W = 0 := by
  funext i j k l
  change W i j k l=0
  linarith only [doubleSkew W first second i j k l, skew i j k l]

end Tensor

-- Project the generator space onto one fixed left coefficient (plane i,j)
-- and all right coefficients indexed by a singleton k and a further label r.
-- A rotation reversing axes p,q changes the left sign by the plane character.
-- The following elimination uses only subtractions and half-turns.
section Characters
variable {ι κ : Type*} [DecidableEq ι]

def turn (p q k : ι) : ℝ := if k=p ∨ k=q then -1 else 1

theorem separated (i j : ι) (ij : i≠j) [Fintype ι] (large : 3<Fintype.card ι)
    (k : ι) : ∃ p q, p≠q ∧ turn p q i*turn p q j ≠ turn p q k := by
  by_cases eq : k=i ∨ k=j
  · refine ⟨i,j,ij,?_⟩
    norm_num [turn,eq]
  have kn := not_or.mp eq
  obtain ⟨l,li,lj,lk⟩ : ∃ l : ι, l≠i ∧ l≠j ∧ l≠k := by
    by_contra! all
    have sub : (Finset.univ : Finset ι) ⊆ {i,j,k} := by
      intro l _
      simp only [Finset.mem_insert, Finset.mem_singleton]
      by_cases a : l=i
      · exact Or.inl a
      by_cases b : l=j
      · exact Or.inr (Or.inl b)
      exact Or.inr (Or.inr (all l a b))
    have card := Finset.card_le_card sub
    simp [Finset.card_insert_of_notMem, ij, Ne.symm kn.1, Ne.symm kn.2] at card
    exact (not_lt_of_ge card) large
  refine ⟨i,l,li.symm,?_⟩
  norm_num [turn,ij.symm,lj.symm,kn.1,lk.symm]

variable (M : Submodule ℝ (ℝ × (ι → κ → ℝ))) (i j : ι)

def Stable : Prop :=
  ∀ (p q : ι), p≠q → ∀ (z : ℝ) (w : ι → κ → ℝ), (z,w) ∈ M →
    (turn p q i*turn p q j*z, fun k r => turn p q k*w k r) ∈ M

theorem removeRight [Fintype ι] (large : 3<Fintype.card ι)
    (ij : i≠j) (stable : Stable M i j)
    (active : ∃ (z : ℝ) (w : ι → κ → ℝ), (z,w) ∈ M ∧ z≠0)
    (s : Finset ι) : ∃ (z : ℝ) (w : ι → κ → ℝ),
      (z,w) ∈ M ∧ z≠0 ∧ ∀ k ∈ s, ∀ r, w k r=0 := by
  induction s using Finset.induction_on with
  | empty =>
    obtain ⟨z,w,h,z0⟩ := active
    exact ⟨z,w,h,z0,by simp⟩
  | @insert k s _ ih =>
    obtain ⟨z,w,h,z0,killed⟩ := ih
    obtain ⟨p,q,pq,diff⟩ := separated i j ij large k
    have h' := M.sub_mem (stable p q pq z w h) (M.smul_mem (turn p q k) h)
    refine ⟨_,_,h',?_,?_⟩
    · change turn p q i * turn p q j * z - turn p q k*z ≠ 0
      rw [← sub_mul]
      exact mul_ne_zero (sub_ne_zero.mpr diff) z0
    · intro l hl r
      change turn p q l*w l r - turn p q k*w l r = 0
      rcases Finset.mem_insert.mp hl with hkl|hs
      · rw [hkl,sub_self]
      · rw [killed l hs r,mul_zero,mul_zero,sub_zero]

theorem interactionDimension [Fintype ι] (min : 3≤Fintype.card ι)
    (ij : i≠j) (stable : Stable M i j)
    (active : ∃ (z : ℝ) (w : ι → κ → ℝ), (z,w) ∈ M ∧ z≠0)
    (noLeft : ∀ z : ℝ, (z,0) ∈ M → z=0) : Fintype.card ι=3 := by
  apply le_antisymm _ min
  by_contra! large
  obtain ⟨z,w,h,z0,vanish⟩ := removeRight M i j large ij stable active Finset.univ
  have eq : w=0 := by
    funext k r
    exact vanish k (Finset.mem_univ _) r
  rw [eq] at h
  exact z0 (noLeft z h)

end Characters

-- V. The allowed coefficient pairs form a real subspace.
section Interaction
variable (L : Submodule ℝ (ℝ × ℝ))

theorem isolateLeft (a b c d : ℝ) (p : (a,b) ∈ L) (q : (c,d) ∈ L) :
    (a*d-b*c, (0:ℝ)) ∈ L := by
  have h := L.sub_mem (L.smul_mem d p) (L.smul_mem b q)
  convert h using 1
  apply Prod.ext <;> simp [smul_eq_mul] <;> ring

theorem swapSquares (noLeft : ∀ z : ℝ, (z,0) ∈ L → z=0)
    (a b : ℝ) (pair : (a,b) ∈ L) (swapped : (b,a) ∈ L) :
    a^2=b^2 ∧ (a=b ∨ a= -b) := by
  have eq : a^2=b^2 := by
    linarith only [noLeft _ (isolateLeft L a b b a pair swapped)]
  exact ⟨eq,sq_eq_sq_iff_eq_or_eq_neg.mp eq⟩

-- One nonzero pair and its swap pin the entire subspace, with one global sign.
theorem interactionLine (noLeft : ∀ z : ℝ, (z,0) ∈ L → z=0)
    (a b : ℝ) (pair : (a,b) ∈ L) (swapped : (b,a) ∈ L) (active : a≠0 ∨ b≠0) :
    ∃ e : ℝ, (e=1 ∨ e= -1) ∧ ∀ x y : ℝ, (x,y) ∈ L ↔ y=e*x := by
  obtain ⟨sq,sign⟩ := swapSquares L noLeft a b pair swapped
  have ha : a≠0 := by
    intro h
    apply active.resolve_left (not_not.mpr h)
    nlinarith
  obtain ⟨e,he,hb⟩ : ∃ e : ℝ, (e=1 ∨ e= -1) ∧ b=e*a := by
    rcases sign with h|h
    · exact ⟨1,Or.inl rfl,by linarith⟩
    · exact ⟨-1,Or.inr rfl,by linarith⟩
  refine ⟨e,he,?_⟩
  intro x y
  constructor
  · intro h
    have z := noLeft _ (isolateLeft L a b x y pair h)
    rw [hb] at z
    apply mul_left_cancel₀ ha
    linear_combination z
  · intro h
    have t := L.smul_mem (x/a) pair
    convert t using 1
    apply Prod.ext <;> simp [smul_eq_mul, h, hb] <;> field_simp

end Interaction

-- VI. Joint record. A,B,C are the s, t and s*t responses in one state.
def cell (A B C s t : ℝ) := (1+s*A+t*B+s*t*C)/4

theorem marginals (A B C : ℝ) :
    let p := cell A B C
    p 1 1+p 1 (-1)+p (-1) 1+p (-1) (-1)=1 ∧
    p 1 1+p 1 (-1)-p (-1) 1-p (-1) (-1)=A ∧
    p 1 1-p 1 (-1)+p (-1) 1-p (-1) (-1)=B ∧
    p 1 1-p 1 (-1)-p (-1) 1+p (-1) (-1)=C := by
  dsimp only [cell]
  refine ⟨?_,?_,?_,?_⟩ <;> ring

theorem cycleMeans (A B C D E F : ℝ)
    (cycle : ∀ s t : ℝ, s^2=1 → t^2=1 → cell D E F s t=cell A B C t (s*t)) :
    D=C ∧ E=A ∧ F=B := by
  have h₁ := cycle 1 1 (by norm_num) (by norm_num)
  have h₂ := cycle 1 (-1) (by norm_num) (by norm_num)
  have h₃ := cycle (-1) 1 (by norm_num) (by norm_num)
  have h₄ := cycle (-1) (-1) (by norm_num) (by norm_num)
  unfold cell at h₁ h₂ h₃ h₄
  refine ⟨?_,?_,?_⟩ <;> linarith

-- A one-way transformation of preparations suffices. No invertibility or
-- spatial metric is assumed. Each coordinate must attain its unit bound.
def Calibrated {Ω : Type*} (u : Ω → ℝ) :=
  (∀ x, |u x|≤1) ∧ ∃ x, |u x|=1

theorem readBound {Ω : Type*} (u v : Ω → ℝ) (R : Ω → Ω)
    (hu : Calibrated u) (hv : Calibrated v) (a b : ℝ)
    (carried : ∀ x, b*v (R x)=a*u x) : |a|≤|b| := by
  obtain ⟨x,hx⟩ := hu.2
  calc
    |a| = |a*u x| := by rw [abs_mul,hx,mul_one]
    _ = |b| * |v (R x)| := by rw [← carried x,abs_mul]
    _ ≤ |b| * 1 := mul_le_mul_of_nonneg_left (hv.1 _) (abs_nonneg b)
    _ = _ := mul_one _

def Cyclic {Ω : Type*} (Z X Y : Ω → ℝ) (R : Ω → Ω) (a v b : ℝ) :=
  ∀ w s t, s^2=1 → t^2=1 →
    cell (a*Z (R w)) (v*X (R w)) (b*Y (R w)) s t =
    cell (a*Z w) (v*X w) (b*Y w) t (s*t)

theorem equalContrasts {Ω : Type*} (Z X Y : Ω → ℝ) (R : Ω → Ω) (a v b : ℝ)
    (hz : Calibrated Z) (hx : Calibrated X) (hy : Calibrated Y)
    (cycle : Cyclic Z X Y R a v b) : |a|=|b| ∧ |b|=|v| := by
  have h (w : Ω) := cycleMeans _ _ _ _ _ _ (cycle w)
  have ba := readBound Y Z R hy hz b a (fun w => (h w).1)
  have av := readBound Z X R hz hx a v (fun w => (h w).2.1)
  have vb := readBound X Y R hx hy v b (fun w => (h w).2.2)
  exact ⟨le_antisymm (av.trans vb) ba, le_antisymm (ba.trans av) vb⟩

theorem signedGain {Ω : Type*} (Z X Y : Ω → ℝ) (R : Ω → Ω) (a v b g : ℝ)
    (hz : Calibrated Z) (hx : Calibrated X) (hy : Calibrated Y)
    (cycle : Cyclic Z X Y R a v b) (active : a≠0) (gain : b=g*a) :
    g=1 ∨ g= -1 := by
  have eq := (equalContrasts Z X Y R a v b hz hx hy cycle).1
  rw [gain,abs_mul] at eq
  have h : |g|=1 := mul_right_cancel₀ (abs_ne_zero.mpr active)
    (eq.symm.trans (one_mul _).symm)
  exact abs_eq_abs.mp (h.trans abs_one.symm)

-- On the full ball, positivity of all four joint effects is equivalent
-- to a squared-radius budget. The converse tests the antipodal state.
def Valid (a v b : ℝ) :=
  ∀ z x y s t : ℝ, z^2+x^2+y^2≤1 → s^2=1 → t^2=1 →
      0≤cell (a*z) (v*x) (b*y) s t

theorem positivityIff (a v b : ℝ) : Valid a v b ↔ a^2+v^2+b^2≤1 := by
  constructor
  · intro h
    by_contra! high
    let r := Real.sqrt (a^2+v^2+b^2)
    have hr : 0<r := Real.sqrt_pos.2 (by linarith)
    have rr : r^2=a^2+v^2+b^2 := Real.sq_sqrt (by linarith)
    have unit : (-a/r)^2+(-v/r)^2+(-b/r)^2≤1 := by
      apply le_of_eq
      field_simp
      linarith
    have neg := h _ _ _ 1 1 unit (by norm_num) (by norm_num)
    unfold cell at neg
    field_simp at neg
    nlinarith
  · intro cap z x y s t unit hs ht
    have sizes : (s*a)^2+(t*v)^2+(s*t*b)^2≤1 := by
      simp only [mul_pow,hs,ht,one_mul]
      exact cap
    unfold cell
    nlinarith [sq_nonneg (z+s*a),sq_nonneg (x+t*v),sq_nonneg (y+s*t*b)]

theorem equalBudget (a v b : ℝ) (equal : |a|=|b| ∧ |b|=|v|) :
    Valid a v b ↔ 3*a^2≤1 := by
  have ab : a^2=b^2 := by rw [← sq_abs a,equal.1,sq_abs]
  have bv : b^2=v^2 := by rw [← sq_abs b,equal.2,sq_abs]
  rw [positivityIff]
  constructor <;> intro h <;> linarith

#print axioms potential
#print axioms flatZero
#print axioms triangleBound
#print axioms contracts
#print axioms repeated
#print axioms saturated
#print axioms dotDerivative
#print axioms zeroSlope
#print axioms tangentOne
#print axioms productTangent
#print axioms doubleSkew
#print axioms blockZero
#print axioms separated
#print axioms removeRight
#print axioms interactionDimension
#print axioms isolateLeft
#print axioms swapSquares
#print axioms interactionLine
#print axioms marginals
#print axioms cycleMeans
#print axioms readBound
#print axioms equalContrasts
#print axioms signedGain
#print axioms positivityIff
#print axioms equalBudget

end
end Record
