import InsideKernel.Law
import Mathlib.Analysis.Normed.Algebra.MatrixExponential
import Mathlib.Analysis.Matrix.Normed
import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Calculus.Deriv.Slope
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
open Matrix NormedSpace Filter Topology
open scoped Matrix.Norms.Operator ComplexConjugate

/-! R356. Endpoint phases between two equal ticks.

The basic experiment prepares i and reads j after U, a phase plate,
and U again. Independent settings at i and j take the values 1,-1,i,-i.
A Fourier coefficient of sixteen real probabilities isolates one pair
of paths despite arbitrary intermediate paths through other sites.
No phases of matrix elements are assumed observable.

For distinct sites, settings and unit_plate describe the actual
controls. isolate gives the finite identity. edge_limit and
energy_limit use an extra one-tick probability. real_quadratic and
scan_limit remove that requirement. reconstruction compares two
models on a connected network. The statements about the return Law
require an available apparatus as specified by Setup. stable_triangle
is an independent finite-time necessary test, without short-time
limits or divisions by measured probabilities. -/

namespace Interfere356
noncomputable section
abbrev Mat (V : Type*) := Matrix V V ℂ

def mean4 (g : ℂ → ℂ) : ℂ :=
  (g 1 + g (-1) + g Complex.I + g (-Complex.I)) / 4

def extract (p : ℂ → ℂ → ℝ) : ℂ :=
  mean4 fun w => w * mean4 (fun z => conj z * (p z w : ℂ))

theorem power (x : ℂ) : (‖x‖^2 : ℝ) = x * conj x := by
  rw [Complex.mul_conj,Complex.normSq_eq_norm_sq]

theorem first (a r : ℂ) :
    mean4 (fun z => conj z * ((‖z*a + r‖^2 : ℝ) : ℂ)) = a * conj r := by
  simp only [mean4,power,map_add,map_mul,map_neg,map_one,Complex.conj_I]
  linear_combination ((r * conj a - a * conj r)/2) * Complex.I_sq

theorem second (a b r : ℂ) :
    mean4 (fun w => w * (a * conj (w*b+r))) = a * conj b := by
  simp only [mean4,map_add,map_mul,map_neg,map_one,Complex.conj_I]
  linear_combination ((-(a * conj b))/2) * Complex.I_sq

theorem select_paths (a b r : ℂ) :
    extract (fun z w => ‖z*a + (w*b + r)‖^2) = a * conj b := by
  simp only [extract,first,second]

variable {V : Type*} [Fintype V] [DecidableEq V]

def setting (i j : V) (z w : ℂ) (k : V) :=
  (if k=i then z else 0) + (if k=j then w else 0) +
    (if k=i ∨ k=j then (0:ℂ) else 1)

def plate (i j : V) (z w : ℂ) := diagonal (setting i j z w)
def sample (U : Mat V) (i j : V) (z w : ℂ) := ‖(U * plate i j z w * U) j i‖^2
def C (U : Mat V) (i j : V) := extract (sample U i j)
def direct (U : Mat V) (i j : V) := ‖U j i‖^2

omit [Fintype V] in
theorem settings {i j : V} (ne : i ≠ j) (z w : ℂ) (k : V) :
    setting i j z w k = if k=i then z else if k=j then w else 1 := by
  by_cases h : k=i
  · subst k
    simp [setting,ne]
  · by_cases e : k=j <;> simp [setting,h,e,Ne.symm ne]

theorem unit_plate {i j : V} (ne : i ≠ j) {z w : ℂ}
    (a : conj z * z = 1) (b : conj w * w = 1) :
    (plate i j z w)ᴴ * plate i j z w = 1 := by
  ext x y
  rw [plate,mul_diagonal,conjTranspose_apply]
  by_cases h : x=y
  · subst y
    rw [diagonal_apply_eq,one_apply_eq,settings ne,← starRingEnd_apply]
    split
    · exact a
    · split
      · exact b
      · simp
  · simp [h,Ne.symm h]

def rest (U : Mat V) (i j : V) :=
  ∑ k, U j k * (if k=i ∨ k=j then 0 else 1) * U k i

theorem split_amp (U : Mat V) (i j : V) (z w : ℂ) :
    (U * plate i j z w * U) j i =
      z*(U j i * U i i) + (w*(U j j * U j i) + rest U i j) := by
  rw [Matrix.mul_apply]
  simp only [plate,mul_diagonal,setting,mul_add,add_mul]
  rw [Finset.sum_add_distrib,Finset.sum_add_distrib,rest]
  simp only [mul_ite,ite_mul,mul_zero,zero_mul]
  simp
  ring

theorem isolate (U : Mat V) (i j : V) :
    C U i j = (direct U i j : ℂ) * (U i i * conj (U j j)) := by
  unfold C sample
  simp only [split_amp,select_paths,direct,power,map_mul]
  ring


def U (H : Mat V) (t : ℝ) := NormedSpace.exp (t • ((-Complex.I) • H))
def product (H : Mat V) (i j : V) (t : ℝ) := U H t i i * conj (U H t j j)

theorem unit_tick {H : Mat V} (adj : Hᴴ = H) (t : ℝ) : (U H t)ᴴ * U H t = 1 := by
  have h : (t • ((-Complex.I) • H))ᴴ = -(t • ((-Complex.I) • H)) := by
    rw [conjTranspose_smul,conjTranspose_smul,adj,star_trivial,←starRingEnd_apply,
      map_neg,Complex.conj_I,neg_neg,neg_smul,smul_neg,neg_neg]
  rw [U,←Matrix.exp_conjTranspose,h,← Matrix.exp_add_of_commute _ _
    (Commute.refl (t • ((-Complex.I) • H))).neg_left,neg_add_cancel,NormedSpace.exp_zero]

theorem start (H : Mat V) : U H 0 = 1 := by rw [U,zero_smul,NormedSpace.exp_zero]

theorem generator (H : Mat V) : HasDerivAt (U H) ((-Complex.I) • H) 0 := by
  simpa only [zero_smul,NormedSpace.exp_zero,one_mul] using!
    hasDerivAt_exp_smul_const ((-Complex.I) • H) (0:ℝ)

def entry (i j : V) : Mat V →L[ℝ] ℂ :=
  LinearMap.toContinuousLinearMap {
    toFun := fun X => X i j
    map_add' := by intros; rfl
    map_smul' := by intros; rfl }

theorem amp_deriv (H : Mat V) (i j : V) :
    HasDerivAt (fun t => U H t i j) (-Complex.I * H i j) 0 := by
  exact (entry i j).hasFDerivAt.comp_hasDerivAt 0 (generator H)

theorem product_deriv (H : Mat V) (i j : V) :
    HasDerivAt (product H i j)
      (-Complex.I * H i i + conj (-Complex.I * H j j)) 0 := by
  have e : HasDerivAt (fun t => conj (U H t j j)) (conj (-Complex.I * H j j)) 0 :=
    Complex.conjCLE.hasFDerivAt.comp_hasDerivAt 0 (amp_deriv H j j)
  apply ((amp_deriv H i i).mul e).congr_deriv
  rw [start,one_apply_eq,one_apply_eq,map_one,one_mul,mul_one]

theorem slope (H : Mat V) (i j : V) :
    HasDerivAt (fun t => (product H i j t).im) ((H j j).re - (H i i).re) 0 := by
  have e : HasDerivAt (fun t => (product H i j t).im)
      ((-Complex.I * H i i + conj (-Complex.I * H j j)).im) 0 :=
    Complex.imCLM.hasFDerivAt.comp_hasDerivAt 0 (product_deriv H i j)
  apply e.congr_deriv
  simp [Complex.mul_im]
  ring

theorem slope_limit (H : Mat V) (i j : V) :
    Tendsto (fun t => (product H i j t).im / t) (𝓝[≠] (0:ℝ))
      (𝓝 ((H j j).re - (H i i).re)) := by
  have e := hasDerivAt_iff_tendsto_slope_zero.mp (slope H i j)
  simpa only [zero_add,product,start,one_apply_eq,map_one,one_mul,Complex.one_im,
    sub_zero,smul_eq_mul,div_eq_mul_inv,mul_comm] using e

theorem amplitude_limit (H : Mat V) {i j : V} (ne : i ≠ j) :
    Tendsto (fun t : ℝ => (t⁻¹ • U H t j i)) (𝓝[≠] (0:ℝ))
      (𝓝 (-Complex.I * H j i)) := by
  have e := hasDerivAt_iff_tendsto_slope_zero.mp (amp_deriv H j i)
  simpa only [zero_add,start,one_apply_ne (Ne.symm ne),sub_zero] using e

theorem edge_limit (H : Mat V) {i j : V} (ne : i ≠ j) :
    Tendsto (fun t : ℝ => direct (U H t) i j / t^2) (𝓝[≠] (0:ℝ)) (𝓝 (‖H j i‖^2)) := by
  have e := (amplitude_limit H ne).norm.pow 2
  simpa only [norm_smul,norm_inv,mul_pow,inv_pow,Real.norm_eq_abs,sq_abs,norm_mul,norm_neg,
    Complex.norm_I,one_mul,mul_one,direct,div_eq_mul_inv,mul_comm] using e

theorem nonzero_transfer (H : Mat V) {i j : V} (ne : i ≠ j) (edge : H j i ≠ 0) :
    ∀ᶠ t in 𝓝[≠] (0:ℝ), direct (U H t) i j ≠ 0 := by
  have e := (edge_limit H ne).eventually_ne (pow_ne_zero 2 (norm_ne_zero_iff.mpr edge))
  filter_upwards [e] with t ht
  exact (div_ne_zero_iff.mp ht).1

theorem energy_limit (H : Mat V) {i j : V} (ne : i ≠ j) (edge : H j i ≠ 0) :
    Tendsto (fun t : ℝ => (C (U H t) i j).im / (t * direct (U H t) i j))
      (𝓝[≠] (0:ℝ)) (𝓝 ((H j j).re - (H i i).re)) := by
  apply (slope_limit H i j).congr'
  filter_upwards [nonzero_transfer H ne edge] with t ht
  rw [isolate,Complex.im_ofReal_mul,product,mul_comm t,←mul_div_mul_left _ _ ht]


/-- The cubic coefficient exists even if a missing hop makes division
    by the one-tick probability unavailable. -/
theorem cubic (H : Mat V) {i j : V} (ne : i ≠ j) :
    Tendsto (fun t : ℝ => (C (U H t) i j).im / t^3) (𝓝[≠] (0:ℝ))
      (𝓝 (‖H j i‖^2 * ((H j j).re - (H i i).re))) := by
  apply ((edge_limit H ne).mul (slope_limit H i j)).congr'
  filter_upwards with t
  rw [isolate,Complex.im_ofReal_mul,product,div_mul_div_comm,pow_succ t 2]

omit [Fintype V] [DecidableEq V] in
/-- A Hermitian generator has real diagonal, so the real limits
    recover the full diagonal difference in complex notation. -/
theorem diagonal_real (H : Mat V) (adj : Hᴴ = H) (i : V) : ((H i i).re : ℂ) = H i i := by
  have a := congrArg (fun K : Mat V => (K i i).im) adj
  simp only [conjTranspose_apply,←starRingEnd_apply,Complex.conj_im] at a
  apply Complex.ext
  · rfl
  · rw [Complex.ofReal_im]; linarith

theorem full_difference (H : Mat V) (adj : Hᴴ = H) {i j : V}
    (ne : i ≠ j) (edge : H j i ≠ 0) :
    Tendsto (fun t : ℝ => (((C (U H t) i j).im / (t * direct (U H t) i j) : ℝ) : ℂ))
      (𝓝[≠] (0:ℝ)) (𝓝 (H j j - H i i)) := by
  have e := Complex.continuous_ofReal.continuousAt.tendsto.comp (energy_limit H ne edge)
  rw [Complex.ofReal_sub,diagonal_real H adj,diagonal_real H adj] at e
  exact e

def point (i : V) : Mat V := Matrix.single i i 1

theorem point_mass (X : Mat V) (i j : V) :
    let A := point j * X * point i
    (Aᴴ * A).trace.re = direct X i j := by
  dsimp only [point]
  rw [single_mul_mul_single,one_mul,mul_one]
  simp only [Matrix.conjTranspose_single,single_mul_single_same,trace_single_eq_same]
  rw [←starRingEnd_apply,mul_comm,←power,Complex.ofReal_re]
  rfl

theorem point_return (X : Mat V) (i : V) : (point i * X).trace = X i i := by
  rw [point,trace_single_mul,one_smul]

def fourth (z : ℂ) := z=1 ∨ z= -1 ∨ z=Complex.I ∨ z= -Complex.I

theorem mean_congr {g h : ℂ → ℂ} (e : ∀ z, fourth z → g z = h z) :
    mean4 g = mean4 h := by
  unfold mean4
  rw [e 1 (by simp [fourth]),e (-1) (by simp [fourth]),
    e Complex.I (by simp [fourth]),e (-Complex.I) (by simp [fourth])]

theorem extract_congr {p q : ℂ → ℂ → ℝ}
    (e : ∀ z w, fourth z → fourth w → p z w = q z w) : extract p = extract q := by
  apply mean_congr
  intro w hw
  congr 1
  apply mean_congr
  intro z hz
  rw [e z w hz hw]

theorem fourth_unit {z : ℂ} (h : fourth z) : conj z * z = 1 := by
  rcases h with rfl|rfl|rfl|rfl <;> simp


/- Transfer to the finite return law. Our experimental data are real
   return weights of words. The law supplies a representation. The
   ability to prepare and read points, to phase them independently and
   to use a common one-parameter generator is extra experimental input. -/
open InsideKernel.Reconstruction

variable {M : Type*} [Monoid M] [StarMul M] {d : ℕ} {F : M → ℂ}

def weight (F : M → ℂ) (x : M) := (F (star x * x)).re
def read (F : M → ℂ) (p q v : M) := weight F (q * v * p)
def scans (F : M → ℂ) (p q v : M) (D : ℂ → ℂ → M) :=
  extract fun z w => read F p q (v * D z w * v)

structure Setup (R : QuantumWeb M d) (p q : M) (D : ℂ → ℂ → M) (i j : Fin d) : Prop where
  separate : i ≠ j
  launch : R.act p = point i
  detect : R.act q = point j
  knobs : ∀ z w, fourth z → fourth w → R.act (D z w) = plate i j z w

variable {R : QuantumWeb M d} {p q : M} {D : ℂ → ℂ → M} {i j : Fin d}

theorem translate (trace : ∀ x, (R.act x).trace = F x)
    (s : Setup R p q D i j) (v : M) :
    read F p q v = direct (R.act v) i j := by
  rw [read,weight,←trace,map_mul,R.echo,map_mul,map_mul,s.detect,s.launch]
  exact point_mass _ _ _

theorem coefficient (trace : ∀ x, (R.act x).trace = F x)
    (s : Setup R p q D i j) (v : M) : scans F p q v D = C (R.act v) i j := by
  apply extract_congr
  intro z w hz hw
  rw [translate trace s,map_mul,map_mul,s.knobs z w hz hw]
  rfl

theorem return_identity (trace : ∀ x, (R.act x).trace = F x)
    (s : Setup R p q D i j) (v : M) :
    scans F p q v D =
      (read F p q v : ℂ) * (F (p*v) * conj (F (q*v))) := by
  rw [coefficient trace s,translate trace s,isolate,←trace,← trace (q*v),map_mul,
    map_mul,s.launch,s.detect,point_return,point_return]

theorem law_readings (law : Law F) :
    ∃ n : ℕ, ∃ B : QuantumWeb M n, (∀ x, (B.act x).trace = F x) ∧
      ∀ (a b : M) (K : ℂ → ℂ → M) (x y : Fin n), Setup B a b K x y →
        ∀ v, scans F a b v K = (read F a b v : ℂ) * (F (a*v) * conj (F (b*v))) := by
  obtain ⟨n,B,h⟩ := (one_law_iff_quantum F).mp law
  exact ⟨n,B,h,fun _ _ _ _ _ s v => return_identity h s v⟩

theorem from_returns (trace : ∀ x, (R.act x).trace = F x)
    (s : Setup R p q D i j) (v : ℝ → M) (H : Mat (Fin d))
    (clock : ∀ t, R.act (v t) = U H t) (adj : Hᴴ = H) (edge : H j i ≠ 0) :
    Tendsto (fun t : ℝ => read F p q (v t) / t^2) (𝓝[≠] (0:ℝ)) (𝓝 (‖H j i‖^2)) ∧
    Tendsto (fun t : ℝ => (((scans F p q (v t) D).im /
      (t * read F p q (v t)) : ℝ) : ℂ)) (𝓝[≠] (0:ℝ)) (𝓝 (H j j - H i i)) := by
  simp only [translate trace s,coefficient trace s,clock]
  exact ⟨edge_limit H s.separate,full_difference H adj s.separate edge⟩


/- The same sixteen settings suffice for both limits. A separate
   measurement of the one-tick transition probability is optional. -/
theorem real_quadratic (H : Mat V) {x y : V} (ne : x ≠ y) :
    Tendsto (fun t : ℝ => (C (U H t) x y).re / t^2) (𝓝[≠] (0:ℝ)) (𝓝 (‖H y x‖^2)) := by
  have e : Tendsto (fun t => (product H x y t).re) (𝓝[≠] (0:ℝ)) (𝓝 1) := by
    have r : ContinuousAt (fun t => (product H x y t).re) (0:ℝ) :=
      Complex.continuous_re.continuousAt.comp (product_deriv H x y).continuousAt
    have a := r.tendsto.mono_left (nhdsWithin_le_nhds (s:=({0} : Set ℝ)ᶜ))
    simpa only [product,start,one_apply_eq,map_one,one_mul,Complex.one_re] using a
  have g := (edge_limit H ne).mul e
  rw [mul_one] at g
  apply g.congr'
  filter_upwards with t
  rw [isolate,Complex.re_ofReal_mul,product,div_mul_eq_mul_div]

theorem scan_limit (H : Mat V) {x y : V} (ne : x ≠ y) (edge : H y x ≠ 0) :
    Tendsto (fun t : ℝ => (C (U H t) x y).im / (t * (C (U H t) x y).re))
      (𝓝[≠] (0:ℝ)) (𝓝 ((H y y).re - (H x x).re)) := by
  have a := pow_ne_zero 2 (norm_ne_zero_iff.mpr edge)
  have b := (cubic H ne).div (real_quadratic H ne) a
  rw [mul_div_cancel_left₀ _ a] at b
  apply b.congr'
  filter_upwards [self_mem_nhdsWithin] with t ht
  have e : t ≠ 0 := ht
  rw [Pi.div_apply,div_div_div_comm,pow_succ t 2]
  field_simp

def link (H : Mat V) (x y : V) := x ≠ y ∧ H y x ≠ 0
def agrees (H G : Mat V) :=
  ∀ x y, x ≠ y → ∀ᶠ t in 𝓝[>] (0:ℝ),
    ∀ z w, fourth z → fourth w → sample (U H t) x y z w = sample (U G t) x y z w

variable {G H : Mat V} {x y : V}

theorem common (h : agrees H G) (ne : x ≠ y) :
    ∀ᶠ t in 𝓝[>] (0:ℝ), C (U H t) x y = C (U G t) x y := by
  filter_upwards [h x y ne] with t ht
  exact extract_congr ht

theorem equal_weights (h : agrees H G) (ne : x ≠ y) : ‖H y x‖^2 = ‖G y x‖^2 := by
  apply tendsto_nhds_unique_of_eventuallyEq ((real_quadratic H ne).mono_left (nhdsGT_le_nhdsNE 0))
    ((real_quadratic G ne).mono_left (nhdsGT_le_nhdsNE 0))
  filter_upwards [common h ne] with t ht
  rw [ht]

theorem equal_steps (h : agrees H G) (e : link H x y) :
    (H y y).re - (H x x).re = (G y y).re - (G x x).re := by
  have g : G y x ≠ 0 := by
    intro z
    have a := equal_weights h e.1
    rw [z,norm_zero,zero_pow (by decide : 2 ≠ 0)] at a
    exact pow_ne_zero 2 (norm_ne_zero_iff.mpr e.2) a
  apply tendsto_nhds_unique_of_eventuallyEq ((scan_limit H e.1 e.2).mono_left (nhdsGT_le_nhdsNE 0))
    ((scan_limit G e.1 g).mono_left (nhdsGT_le_nhdsNE 0))
  filter_upwards [common h e.1] with t ht
  rw [ht]

theorem along_path (h : agrees H G) (r : Relation.ReflTransGen (link H) x y) :
    (H y y).re - (G y y).re = (H x x).re - (G x x).re := by
  induction r with
  | refl => rfl
  | tail _ e ih => linarith [equal_steps h e]

/-- Connectivity turns relative readings into a single common
    energy offset. Only positive, arbitrarily short times are used. -/
theorem reconstruction (h : agrees H G) (a : Hᴴ = H) (b : Gᴴ = G) (root : V)
    (reach : ∀ i, Relation.ReflTransGen (link H) root i) :
    (∀ i j, i ≠ j → ‖H j i‖^2 = ‖G j i‖^2) ∧
    ∃ c : ℝ, ∀ i, H i i = G i i + c := by
  refine ⟨fun _ _ ne => equal_weights h ne, (H root root).re - (G root root).re, ?_⟩
  intro i
  rw [←along_path h (reach i),Complex.ofReal_sub,diagonal_real H a,diagonal_real G b]
  ring


/-- The law furnishes a finite realization. Whenever its available
    words implement the specified preparations, phases and clock,
    the real squared-return scans alone give both limits. -/
theorem law_scans (law : Law F) :
    ∃ n : ℕ, ∃ B : QuantumWeb M n, (∀ r, (B.act r).trace = F r) ∧
      ∀ (a b : M) (K : ℂ → ℂ → M) (x y : Fin n), Setup B a b K x y →
      ∀ (v : ℝ → M) (A : Mat (Fin n)), (∀ᶠ t in 𝓝[>] (0:ℝ), B.act (v t) = U A t) →
      Tendsto (fun t : ℝ => (scans F a b (v t) K).re / t^2)
        (𝓝[>] (0:ℝ)) (𝓝 (‖A y x‖^2)) ∧
      (A y x ≠ 0 → Tendsto (fun t : ℝ =>
        (scans F a b (v t) K).im / (t * (scans F a b (v t) K).re))
        (𝓝[>] (0:ℝ)) (𝓝 ((A y y).re - (A x x).re))) := by
  obtain ⟨n,B,h⟩ := (one_law_iff_quantum F).mp law
  refine ⟨n,B,h,?_⟩
  intro a b K x y s v A clock
  constructor
  · apply ((real_quadratic A s.separate).mono_left (nhdsGT_le_nhdsNE 0)).congr'
    filter_upwards [clock] with t ht
    rw [coefficient h s,ht]
  · intro e
    apply ((scan_limit A s.separate e).mono_left (nhdsGT_le_nhdsNE 0)).congr'
    filter_upwards [clock] with t ht
    rw [coefficient h s,ht]


/- Falsifiable finite-time consistency constraints for this protocol.
   They require neither differentiation nor a nonvanishing denominator.
   The same tick, basis and phase convention must be used throughout. -/
theorem modulus (X : Mat V) (a b : V) :
    ‖C X a b‖^2 = (direct X a b)^2 * direct X a a * direct X b b := by
  rw [isolate,norm_mul,norm_mul,Complex.norm_conj,Complex.norm_real,Real.norm_eq_abs,
    mul_pow,sq_abs,mul_pow,mul_assoc]
  rfl

theorem reverse (X : Mat V) (a b : V) :
    (direct X b a : ℂ) * C X a b = (direct X a b : ℂ) * conj (C X b a) := by
  rw [isolate,isolate,map_mul,map_mul,Complex.conj_ofReal,starRingEnd_self_apply]
  ring

theorem compose (X : Mat V) (a b c : V) :
    C X a b * C X b c =
      ((direct X a b * direct X b c * direct X b b : ℝ) : ℂ) *
      (X a a * conj (X c c)) := by
  rw [isolate,isolate,Complex.ofReal_mul,Complex.ofReal_mul]
  have e : (direct X b b : ℂ) = X b b * conj (X b b) := power _
  rw [e]
  ring

theorem closure (X : Mat V) (a b c : V) :
    C X a b * C X b c * C X c a =
      ((direct X a b * direct X b c * direct X c a *
        direct X a a * direct X b b * direct X c c : ℝ) : ℂ) := by
  rw [compose,isolate]
  simp only [Complex.ofReal_mul,direct,power]
  ring

theorem triangle (X : Mat V) (a b c : V) :
    (C X a b * C X b c * C X c a).im = 0 ∧
      0 ≤ (C X a b * C X b c * C X c a).re := by
  rw [closure,Complex.ofReal_re,Complex.ofReal_im]
  unfold direct
  exact ⟨rfl,by positivity⟩

theorem test_returns (trace : ∀ r, (R.act r).trace = F r)
    {r : M} {D₂ D₃ : ℂ → ℂ → M} {k : Fin d} (s₁ : Setup R p q D i j)
    (s₂ : Setup R q r D₂ j k) (s₃ : Setup R r p D₃ k i) (v : M) :
    let loop := scans F p q v D * scans F q r v D₂ * scans F r p v D₃
    loop.im = 0 ∧ 0 ≤ loop.re := by
  rw [coefficient trace s₁,coefficient trace s₂,coefficient trace s₃]
  exact triangle _ _ _ _


/- A deterministic error budget on the recorded probabilities. It
   does not supply a confidence interval from a number of trials. -/
theorem all_hits (X : Mat V) (unit : Xᴴ*X=1) (a : V) :
    ∑ k, direct X a k = 1 := by
  have e := congrArg (fun Y : Mat V => (Y a a).re) unit
  simp only [Matrix.mul_apply,conjTranspose_apply,one_apply_eq,Complex.one_re,
    Complex.re_sum,←starRingEnd_apply] at e
  refine Eq.trans ?_ e
  apply Finset.sum_congr rfl
  intro i _
  rw [mul_comm,←power,Complex.ofReal_re]
  rfl

theorem valid_hit (X : Mat V) (unit : Xᴴ*X=1) (a b : V) :
    0 ≤ direct X a b ∧ direct X a b ≤ 1 := by
  have pos (i : V) (_ : i ∈ Finset.univ) : 0 ≤ direct X a i := sq_nonneg _
  exact ⟨sq_nonneg _,(Finset.single_le_sum pos (Finset.mem_univ b)).trans_eq
    (all_hits X unit a)⟩

theorem valid_sample (X : Mat V) (unit : Xᴴ*X=1) (ne : x ≠ y)
    {z w : ℂ} (hz : fourth z) (hw : fourth w) :
    0 ≤ sample X x y z w ∧ sample X x y z w ≤ 1 := by
  apply valid_hit (X * plate x y z w * X)
  have h := unit_plate ne (fourth_unit hz) (fourth_unit hw)
  simp only [conjTranspose_mul,mul_assoc]
  rw [←mul_assoc Xᴴ X,unit,one_mul,←mul_assoc (plate x y z w)ᴴ (plate x y z w),
    h,one_mul,unit]

theorem mean_control {g : ℂ → ℂ} {e : ℝ} (a : ∀ z, fourth z → ‖g z‖ ≤ e) :
    ‖mean4 g‖ ≤ e := by
  rw [mean4,norm_div]
  have b : ‖(4:ℂ)‖ = 4 := by norm_num
  rw [b,div_le_iff₀ (by norm_num : (0:ℝ)<4)]
  have h₁ := a 1 (by simp [fourth])
  have h₂ := a (-1) (by simp [fourth])
  have h₃ := a Complex.I (by simp [fourth])
  have h₄ := a (-Complex.I) (by simp [fourth])
  linarith [norm_add_le (g 1) (g (-1)),norm_add_le (g 1+g (-1)) (g Complex.I),
    norm_add_le (g 1+g (-1)+g Complex.I) (g (-Complex.I))]

theorem fourth_norm {z : ℂ} (h : fourth z) : ‖z‖ = 1 := by
  rcases h with rfl|rfl|rfl|rfl <;> simp

theorem controlled {p : ℂ → ℂ → ℝ} {e : ℝ}
    (a : ∀ z w, fourth z → fourth w → |p z w| ≤ e) : ‖extract p‖ ≤ e := by
  apply mean_control
  intro w hw
  rw [norm_mul,fourth_norm hw,one_mul]
  apply mean_control
  intro z hz
  rw [norm_mul,Complex.norm_conj,fourth_norm hz,one_mul,Complex.norm_real,Real.norm_eq_abs]
  exact a z w hz hw

theorem mean_sub (g f : ℂ → ℂ) :
    mean4 g - mean4 f = mean4 (fun z => g z - f z) := by
  simp only [mean4]
  ring

theorem stable {p q : ℂ → ℂ → ℝ} {e : ℝ}
    (h : ∀ z w, fourth z → fourth w → |p z w - q z w| ≤ e) :
    ‖extract p - extract q‖ ≤ e := by
  have s : extract p - extract q = extract (fun z w => p z w - q z w) := by
    simp only [extract,mean_sub,←mul_sub,Complex.ofReal_sub]
  rw [s]
  exact controlled h

structure Observation (X : Mat V) (x y : V) (e : ℝ) (f : ℂ → ℂ → ℝ) : Prop where
  distinct : x ≠ y
  bounded : ∀ z w, fourth z → fourth w → |f z w| ≤ 1
  accurate : ∀ z w, fourth z → fourth w → |f z w - sample X x y z w| ≤ e

theorem ideal_control {X : Mat V} (unit : Xᴴ*X=1) (ne : x ≠ y) : ‖C X x y‖ ≤ 1 := by
  apply controlled
  intro z w hz hw
  have a := valid_sample X unit ne hz hw
  rw [abs_of_nonneg a.1]
  exact a.2


theorem mul_error {a b c d : ℂ} {e f : ℝ} (u : ‖b‖ ≤ 1) (v : ‖c‖ ≤ 1)
    (p : ‖a-c‖ ≤ e) (q : ‖b-d‖ ≤ f) : ‖a*b-c*d‖ ≤ e+f := by
  rw [show a*b-c*d=(a-c)*b+c*(b-d) by ring]
  apply (norm_add_le _ _).trans
  rw [norm_mul,norm_mul]
  exact add_le_add ((mul_le_of_le_one_right (norm_nonneg _) u).trans p)
    ((mul_le_of_le_one_left (norm_nonneg _) v).trans q)

/-- Three ordered pairs require 48 settings in total. If the true
    probabilities match this model to within e entry by entry, the
    product of extracted coefficients lies within 3e of the closed
    nonnegative real ray, expressed here as coordinate bounds. -/
theorem stable_triangle {X : Mat V} (unit : Xᴴ*X=1) {a b c : V} {e : ℝ}
    {f g h : ℂ → ℂ → ℝ} (p : Observation X a b e f) (q : Observation X b c e g)
    (r : Observation X c a e h) :
    let L := extract f * extract g * extract h
    |L.im| ≤ 3*e ∧ -(3*e) ≤ L.re := by
  have u := ideal_control unit p.distinct
  have v := ideal_control unit q.distinct
  have w : ‖C X a b * C X b c‖ ≤ 1 := by
    rw [norm_mul]
    exact (mul_le_of_le_one_right (norm_nonneg _) v).trans u
  have d : ‖extract f * extract g - C X a b * C X b c‖ ≤ e + e :=
    mul_error (controlled q.bounded) u (stable p.accurate) (stable q.accurate)
  have s : ‖extract f * extract g * extract h - C X a b * C X b c * C X c a‖ ≤ e+e+e :=
    mul_error (controlled r.bounded) w d (stable r.accurate)
  have y := (Complex.abs_im_le_norm _).trans s
  have z := (Complex.abs_re_le_norm _).trans s
  obtain ⟨k,m⟩ := triangle X a b c
  rw [Complex.sub_im,k,sub_zero] at y
  rw [Complex.sub_re,abs_le] at z
  dsimp only
  constructor <;> linarith

end
end Interfere356
#print axioms Interfere356.power
#print axioms Interfere356.first
#print axioms Interfere356.second
#print axioms Interfere356.select_paths
#print axioms Interfere356.settings
#print axioms Interfere356.unit_plate
#print axioms Interfere356.split_amp
#print axioms Interfere356.isolate
#print axioms Interfere356.unit_tick
#print axioms Interfere356.start
#print axioms Interfere356.generator
#print axioms Interfere356.amp_deriv
#print axioms Interfere356.product_deriv
#print axioms Interfere356.slope
#print axioms Interfere356.slope_limit
#print axioms Interfere356.amplitude_limit
#print axioms Interfere356.edge_limit
#print axioms Interfere356.nonzero_transfer
#print axioms Interfere356.energy_limit
#print axioms Interfere356.cubic
#print axioms Interfere356.diagonal_real
#print axioms Interfere356.full_difference
#print axioms Interfere356.point_mass
#print axioms Interfere356.point_return
#print axioms Interfere356.mean_congr
#print axioms Interfere356.extract_congr
#print axioms Interfere356.fourth_unit
#print axioms Interfere356.translate
#print axioms Interfere356.coefficient
#print axioms Interfere356.return_identity
#print axioms Interfere356.law_readings
#print axioms Interfere356.from_returns
#print axioms Interfere356.real_quadratic
#print axioms Interfere356.scan_limit
#print axioms Interfere356.common
#print axioms Interfere356.equal_weights
#print axioms Interfere356.equal_steps
#print axioms Interfere356.along_path
#print axioms Interfere356.reconstruction
#print axioms Interfere356.law_scans
#print axioms Interfere356.modulus
#print axioms Interfere356.reverse
#print axioms Interfere356.compose
#print axioms Interfere356.closure
#print axioms Interfere356.triangle
#print axioms Interfere356.test_returns
#print axioms Interfere356.all_hits
#print axioms Interfere356.valid_hit
#print axioms Interfere356.valid_sample
#print axioms Interfere356.mean_control
#print axioms Interfere356.fourth_norm
#print axioms Interfere356.controlled
#print axioms Interfere356.mean_sub
#print axioms Interfere356.stable
#print axioms Interfere356.ideal_control
#print axioms Interfere356.mul_error
#print axioms Interfere356.stable_triangle
