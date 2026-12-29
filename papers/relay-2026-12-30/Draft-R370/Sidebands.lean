import Mathlib

/-!
R370. A two-step amplitude obstruction. The order (a,b) means that a
acts first, so the tested product is Y b * Y a. A local spectral
calculation below derives the commutation hypothesis for sums of sites.
-/

namespace Sidebands370
open Finset

section Order
variable {R M : Type*} [Semiring R] [Zero M]

def Separated (Y : ℝ → R) : Prop :=
  ∀ a b : ℝ, a ≠ 0 → b ≠ 0 → a^2 ≠ b^2 → Commute (Y a) (Y b)

def Supported (f δ : ℝ) (Y : ℝ → R) (m : R → M) : Prop :=
  ∀ a b : ℝ, m (Y b * Y a) ≠ 0 →
    (a = -2*f ∧ b = 2*f+δ) ∨ (a = δ-2*f ∧ b = 2*f)

/-- The first path has two different nonzero absolute frequencies. -/
theorem gap {f δ : ℝ} (h : 0 < f*δ) :
    -2*f ≠ 0 ∧ 2*f+δ ≠ 0 ∧ (-2*f)^2 ≠ (2*f+δ)^2 := by
  have hf : f ≠ 0 := left_ne_zero_of_mul (ne_of_gt h)
  refine ⟨mul_ne_zero (by norm_num) hf,?_,?_⟩
  · intro hz
    nlinarith [congrArg (fun x => f*x) hz,sq_nonneg f]
  · nlinarith [sq_nonneg δ]

/-- No linearity of the readout is needed for the order test. -/
theorem cancellation {f δ : ℝ} {Y : ℝ → R} {m : R → M}
    (h : 0 < f*δ) (comm : Separated Y) (support : Supported f δ Y m) :
    m (Y (2*f+δ) * Y (-2*f)) = 0 := by
  obtain ⟨ha,hb,hne⟩ := gap h
  rw [← (comm _ _ ha hb hne).eq]
  by_contra hn
  rcases support _ _ hn with ⟨he,_⟩ | ⟨_,he⟩
  · exact hne (congrArg (fun t : ℝ => t^2) he.symm)
  · exact ha (by linarith)

theorem obstruction {f δ : ℝ} {Y : ℝ → R} {m : R → M} {p : M}
    (h : 0 < f*δ) (comm : Separated Y) (support : Supported f δ Y m)
    (first : m (Y (2*f+δ) * Y (-2*f)) = p) (hp : p ≠ 0) : False :=
  hp (first.symm.trans (cancellation h comm support))

/-- Each site can have at most one nonzero squared transition frequency.
Cross-site commutation then gives commutation of different absolute bands. -/
theorem sum_separated {ι : Type*} (s : Finset ι) (Z : ι → ℝ → R) (g : ι → ℝ)
    (single : ∀ i ∈ s, ∀ w : ℝ, w ≠ 0 → Z i w ≠ 0 → w^2 = g i)
    (cross : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ∀ a b : ℝ, a ≠ 0 → b ≠ 0 →
      Commute (Z i a) (Z j b)) :
    Separated (fun w => ∑ i ∈ s, Z i w) := by
  intro a b ha hb hne
  apply Commute.sum_left
  intro i hi
  apply Commute.sum_right
  intro j hj
  by_cases h : i = j
  · subst j
    by_cases hia : Z i a = 0
    · rw [hia]; exact Commute.zero_left _
    by_cases hib : Z i b = 0
    · rw [hib]; exact Commute.zero_right _
    exact False.elim (hne ((single i hi a ha hia).trans (single i hi b hb hib).symm))
  · exact cross i hi j hj h a b ha hb

end Order

section Sites
variable {ι R : Type*} [Ring R] [Algebra ℝ R]

def ad (H x : R) := H*x - x*H

/-- The raw commutator with a generator of scalar square obeys a cubic. -/
theorem cubic {h : R} {r : ℝ} (hs : h^2 = r • (1:R)) (x : R) :
    ad h (ad h (ad h x)) = (4*r) • ad h x := by
  have hu : h * (ad h x) * h = -(r • ad h x) := by
    calc
      _ = h^2*(x*h) - (h*x)*h^2 := by unfold ad; noncomm_ring
      _ = _ := by
        rw [hs,smul_mul_assoc,one_mul,mul_smul_comm,mul_one]
        unfold ad
        rw [smul_sub,neg_sub]
  calc
    _ = h^2 * (ad h x) + (ad h x) * h^2 -
        (h * (ad h x) * h + h * (ad h x) * h) := by unfold ad; noncomm_ring
    _ = _ := by
      rw [hs,smul_mul_assoc,one_mul,mul_smul_comm,mul_one,hu,
        show (4:ℝ)*r = (r+r)+(r+r) by ring,add_smul,add_smul]
      abel

/-- The two spectral identities used below. Existence of such a family
is a premise. No completeness or simple spectrum is assumed. -/
structure Extraction (H : R) (P : ℝ → R →ₗ[ℝ] R) : Prop where
  read : ∀ (w : ℝ) (x : R), P w (ad H x) = w • P w x
  fix : ∀ (w : ℝ) (x : R), ad H x = w • x → P w x = x

theorem active_band {H x : R} {P : ℝ → R →ₗ[ℝ] R} {g w : ℝ}
    (spec : Extraction H P) (hc : ad H (ad H (ad H x)) = g • ad H x)
    (hw : w ≠ 0) (hp : P w x ≠ 0) : w^2 = g := by
  have he := congrArg (P w) hc
  rw [spec.read,spec.read,spec.read,map_smul,spec.read,smul_smul,smul_smul,
    smul_smul] at he
  have hz : (w*w*w-g*w) • P w x = 0 := by rw [sub_smul,he,sub_self]
  have hm := (smul_eq_zero.mp hz).resolve_right hp
  rw [← sub_mul] at hm
  exact (pow_two w).trans (sub_eq_zero.mp ((mul_eq_zero.mp hm).resolve_right hw))

/-- On a nonzero active band the eigenpart can be expressed using only
the first two commutators. This keeps its support in the original site. -/
theorem local_band {H x : R} {P : ℝ → R →ₗ[ℝ] R} {g w : ℝ}
    (spec : Extraction H P) (hc : ad H (ad H (ad H x)) = g • ad H x)
    (hw : w ≠ 0) {A : Subalgebra ℝ R}
    (h1 : ad H x ∈ A) (h2 : ad H (ad H x) ∈ A) : P w x ∈ A := by
  by_cases hp : P w x = 0
  · rw [hp]; exact A.zero_mem
  have he := active_band spec hc hw hp
  have hu : ad H (ad H (ad H x) + w • ad H x) =
      w • (ad H (ad H x) + w • ad H x) := by
    have hadd (a b : R) : ad H (a + w • b) = ad H a + w • ad H b := by
      unfold ad
      rw [mul_add,add_mul,mul_smul_comm,smul_mul_assoc,smul_sub]
      abel
    rw [hadd,hc,← he,pow_two,smul_add,smul_smul,add_comm]
  have hfix := spec.fix _ _ hu
  rw [map_add,spec.read,spec.read,map_smul,spec.read,smul_smul,← add_smul] at hfix
  have hn : w*w + w*w ≠ 0 := by nlinarith [sq_pos_of_ne_zero hw]
  apply (A.toSubmodule.smul_mem_iff hn).mp
  rw [hfix]
  exact A.add_mem h2 (A.smul_mem h1 _)

/-- Commuting site algebras and on-site generators of scalar square. -/
structure Sites (s : Finset ι) (A : ι → Subalgebra ℝ R) (h : ι → R) (r : ι → ℝ) : Prop where
  own : ∀ i ∈ s, h i ∈ A i
  square : ∀ i ∈ s, (h i)^2 = r i • (1:R)
  separate : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ∀ x ∈ A i, ∀ y ∈ A j, Commute x y

variable {s : Finset ι} {A : ι → Subalgebra ℝ R} {h : ι → R} {r : ι → ℝ}

theorem site_ad (sites : Sites s A h r) {i : ι} (hi : i ∈ s) {x : R} (hx : x ∈ A i) :
    ad (∑ j ∈ s, h j) x = ad (h i) x ∧ ad (∑ j ∈ s, h j) x ∈ A i := by
  classical
  have hsum : Commute (∑ j ∈ s.erase i, h j) x := by
    apply Commute.sum_left
    intro j hj
    obtain ⟨hne,hj'⟩ := mem_erase.mp hj
    exact sites.separate j hj' i hi hne _ (sites.own j hj') _ hx
  have he : ad (∑ j ∈ s, h j) x = ad (h i) x := by
    unfold ad
    rw [← add_sum_erase s h hi,add_mul,mul_add,hsum.eq]
    abel
  refine ⟨he,?_⟩
  rw [he]
  exact (A i).sub_mem ((A i).mul_mem (sites.own i hi) hx)
    ((A i).mul_mem hx (sites.own i hi))

theorem site_cubic (sites : Sites s A h r) {i : ι} (hi : i ∈ s) {x : R} (hx : x ∈ A i) :
    let L := ad (∑ j ∈ s, h j)
    L (L (L x)) = (4*r i) • L x := by
  obtain ⟨h1,hm1⟩ := site_ad sites hi hx
  obtain ⟨h2,hm2⟩ := site_ad sites hi hm1
  have h3 := (site_ad sites hi hm2).1
  dsimp only
  rw [h3,h2,h1]
  exact cubic (sites.square i hi) x

/-- Spectral commutation follows from local scalar squares and the two
extraction identities. This includes arbitrary coincident site strengths. -/
theorem spectral_commutation (sites : Sites s A h r)
    {P : ℝ → R →ₗ[ℝ] R} (spec : Extraction (∑ i ∈ s, h i) P)
    {X : ι → R} (own : ∀ i ∈ s, X i ∈ A i) :
    Separated (fun w => P w (∑ i ∈ s, X i)) := by
  have loc : ∀ i ∈ s, ∀ w : ℝ, w ≠ 0 → P w (X i) ∈ A i := by
    intro i hi w hw
    have hm1 := (site_ad sites hi (own i hi)).2
    have hm2 := (site_ad sites hi hm1).2
    exact local_band spec (site_cubic sites hi (own i hi)) hw hm1 hm2
  simp only [map_sum]
  refine sum_separated s (fun i w => P w (X i)) (fun i => 4*r i) ?_ ?_
  · intro i hi w hw hp
    exact active_band spec (site_cubic sites hi (own i hi)) hw hp
  · intro i hi j hj hij a b ha hb
    exact sites.separate i hi j hj hij _ (loc i hi a ha) _ (loc j hj b hb)

theorem sites_obstruction {M : Type*} [Zero M]
    (sites : Sites s A h r) {P : ℝ → R →ₗ[ℝ] R} (spec : Extraction (∑ i ∈ s, h i) P)
    {X : ι → R} (own : ∀ i ∈ s, X i ∈ A i)
    {f δ : ℝ} {m : R → M} (pos : 0 < f*δ)
    (support : Supported f δ (fun w => P w (∑ i ∈ s, X i)) m)
    (first : m (P (2*f+δ) (∑ i ∈ s, X i) * P (-2*f) (∑ i ∈ s, X i)) ≠ 0) :
    False :=
  first (cancellation pos (spectral_commutation sites spec own) support)

end Sites

section Paths

variable {ι R : Type*} [Fintype ι] [Semiring R]

/-- In an energy eigenbasis a band keeps the entries with frequency w. -/
noncomputable def band (E : ι → ℝ) (X : Matrix ι ι R) (w : ℝ) : Matrix ι ι R :=
  Matrix.of fun i j => if E i - E j = w then X i j else 0

/-- The source and destination have the same positive sign of the f
term. Every contributing intermediate state flips this sign and retains
one of the two base energies. Degeneracies are allowed. -/
theorem mixed_support [DecidableEq ι] {E : ι → ℝ} {X : Matrix ι ι R} {i o : ι} {z f δ : ℝ}
    (src : E i = z+f) (dst : E o = z+δ+f)
    (paths : ∀ j, X o j * X j i ≠ 0 → E j = z-f ∨ E j = z+δ-f) :
    Supported f δ (band E X) (fun M => M o i) := by
  intro a b hn
  by_contra bad
  apply hn
  change (band E X b * band E X a) o i = 0
  rw [Matrix.mul_apply]
  apply sum_eq_zero
  intro j _
  simp only [band,Matrix.of_apply]
  split
  · rename_i hb
    split
    · rename_i ha
      by_contra hp
      apply bad
      rcases paths j hp with he | he
      · left; constructor <;> linarith
      · right; constructor <;> linarith
    · rw [mul_zero]
  · rw [zero_mul]

/-- The first ordered amplitude is the sum over the entire first
intermediate energy sector. Individual paths may still cancel. -/
theorem first_amplitude {E : ι → ℝ} (X : Matrix ι ι R) {i o : ι} {z f δ : ℝ}
    (src : E i = z+f) (dst : E o = z+δ+f) :
    (band E X (2*f+δ) * band E X (-2*f)) o i =
      ∑ j ∈ univ.filter (fun j => E j = z-f), X o j * X j i := by
  rw [Matrix.mul_apply,sum_filter]
  apply sum_congr rfl
  intro j _
  simp only [band,Matrix.of_apply]
  by_cases hj : E j = z-f
  · rw [ite_eq_left (show E o - E j = 2*f+δ by linarith),
        ite_eq_left (show E j - E i = -2*f by linarith),ite_eq_left hj]
  · rw [ite_eq_right (show E j - E i ≠ -2*f by intro he; apply hj; linarith),
        ite_eq_right hj,mul_zero]

/-- A rival need only match the two opposite orderings at one pair
to inherit the contradiction. No equality of the full record is needed. -/
theorem two_order_obstruction {B : Type*} [Semiring B]
    {E : ι → ℝ} {X : Matrix ι ι R} {i o : ι} {z f δ : ℝ}
    (src : E i = z+f) (dst : E o = z+δ+f)
    (paths : ∀ j, X o j * X j i ≠ 0 → E j = z-f ∨ E j = z+δ-f)
    (nonzero : (∑ j ∈ univ.filter (fun j => E j = z-f), X o j * X j i) ≠ 0)
    (pos : 0 < f*δ) {Y : ℝ → B} {m : B → R} (comm : Separated Y)
    (first : m (Y (2*f+δ) * Y (-2*f)) = (band E X (2*f+δ) * band E X (-2*f)) o i)
    (rev : m (Y (-2*f) * Y (2*f+δ)) = (band E X (-2*f) * band E X (2*f+δ)) o i) :
    False := by
  classical
  have hs := mixed_support src dst paths
  obtain ⟨ha,hb,hne⟩ := gap pos
  have hr : (band E X (-2*f) * band E X (2*f+δ)) o i = 0 := by
    by_contra hn
    rcases hs (2*f+δ) (-2*f) hn with ⟨he,_⟩ | ⟨_,he⟩
    · exact hne (congrArg (fun t : ℝ => t^2) he.symm)
    · exact ha (by linarith)
  rw [← (comm _ _ ha hb hne).eq,rev,hr,first_amplitude X src dst] at first
  exact nonzero first.symm

end Paths

#print axioms mixed_support
#print axioms first_amplitude
#print axioms two_order_obstruction
#print axioms gap
#print axioms cancellation
#print axioms obstruction
#print axioms sum_separated
#print axioms cubic
#print axioms active_band
#print axioms local_band
#print axioms site_ad
#print axioms site_cubic
#print axioms spectral_commutation
#print axioms sites_obstruction

end Sidebands370
