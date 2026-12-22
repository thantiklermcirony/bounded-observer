import InsideKernel.Law

/-!
# From the exchange law to a finite test for all sequential records
One step is one chosen action and one recorded result. Lists store the latest step
at the head. No matrix size, stationarity, real-space metric or invertibility of
an individual transition is postulated. The operational readout is specified below.
-/
noncomputable section
open Module Submodule Matrix ComplexOrder
open InsideKernel.Reconstruction

namespace ObserverClosure

section Bound
variable {A E : Type*} [AddCommGroup E] [Module ℂ E]

def reach (v : List A → E) (k : ℕ) : Submodule ℂ E :=
  Submodule.span ℂ {x | ∃ w : List A, w.length ≤ k ∧ x = v w}

theorem seen (v : List A → E) {k : ℕ} (w : List A) (h : w.length ≤ k) :
    v w ∈ reach v k :=
  Submodule.subset_span ⟨w, h, rfl⟩

theorem grows (v : List A → E) (k : ℕ) : reach v k ≤ reach v (k+1) := by
  apply Submodule.span_le.mpr
  rintro _ ⟨w, h, rfl⟩
  exact seen v w (by omega)

theorem invariant (v : List A → E) (T : A → E →ₗ[ℂ] E)
    (step : ∀ a w, v (a::w) = T a (v w)) {k : ℕ}
    (stop : reach v (k+1) ≤ reach v k) (w : List A) : v w ∈ reach v k := by
  induction w with
  | nil => exact seen v [] (by simp)
  | cons a w ih =>
    have inc : reach v k ≤ (reach v (k+1)).comap (T a) := by
      apply Submodule.span_le.mpr
      rintro _ ⟨u, h, rfl⟩
      change T a (v u) ∈ reach v (k+1)
      rw [← step]
      exact seen v _ (by simpa)
    rw [step]
    exact stop (inc ih)

variable [FiniteDimensional ℂ E]

theorem plateau (v : List A → E) (seed : v [] ≠ 0) :
    ∃ k < finrank ℂ E, reach v (k+1) ≤ reach v k := by
  let _ : Nontrivial (reach v 0) :=
    ⟨⟨⟨v [], seen v [] le_rfl⟩, 0, fun h => seed (congrArg Subtype.val h)⟩⟩
  by_contra! bad
  have jump : ∀ k ≤ finrank ℂ E, k < finrank ℂ (reach v k) := by
    intro k
    induction k with
    | zero => exact fun _ => Module.finrank_pos_iff.mpr inferInstance
    | succ k ih =>
      intro h
      exact lt_of_le_of_lt (ih (by omega))
        (Submodule.finrank_lt_finrank_of_lt (lt_of_le_not_ge (grows v k) (bad k h)))
  exact (not_lt_of_ge (reach v _).finrank_le) (jump _ le_rfl)

theorem cutoff (v : List A → E) (T : A → E →ₗ[ℂ] E) (score : E →ₗ[ℂ] ℂ)
    (seed : v [] ≠ 0) (step : ∀ a w, v (a::w) = T a (v w)) :
    (∀ w : List A, w.length < finrank ℂ E → score (v w) = 0) ↔
    ∀ w, score (v w) = 0 := by
  refine ⟨fun early w => ?_, fun h w _ => h w⟩
  obtain ⟨k,hk,h⟩ := plateau v seed
  have vanishes : reach v k ≤ LinearMap.ker score := by
    apply Submodule.span_le.mpr
    rintro _ ⟨u, hu, rfl⟩
    exact early u (lt_of_le_of_lt hu hk)
  exact vanishes (invariant v T step h w)
end Bound

abbrev Mat (n : ℕ) := Matrix (Fin n) (Fin n) ℂ

section Records
variable {M A : Type*} [Monoid M] [StarMul M] {n : ℕ}

def trip (a : A → M) (w : List A) := (w.map a).prod

def record (W : M → ℂ) (a : A → M) (w : List A) : ℂ :=
  W (trip a w * star (trip a w)) / W 1

def state (Q : QuantumWeb M n) (a : A → M) (w : List A) : Mat n :=
  Q.act (trip a w) * (Q.act (trip a w))ᴴ

def event (x : Mat n) : Mat n →ₗ[ℂ] Mat n where
  toFun y := x * y * xᴴ
  map_add' y z := by simp [Matrix.mul_add, Matrix.add_mul]
  map_smul' r y := by simp

def read (n : ℕ) : Mat n →ₗ[ℂ] ℂ :=
  (n : ℂ)⁻¹ • Matrix.traceLinearMap (Fin n) ℂ ℂ

theorem step_state (Q : QuantumWeb M n) (a : A → M) (x : A) (w : List A) :
    state Q a (x::w) = event (Q.act (a x)) (state Q a w) := by
  simp [state, trip, event, Matrix.mul_assoc]

theorem dim_read {W : M → ℂ} (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g) :
    W 1 = (n : ℂ) := by
  simp [← hQ, Matrix.trace_one]

theorem observed {W : M → ℂ} (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (a : A → M) (w : List A) : read n (state Q a w) = record W a w := by
  rw [record, dim_read Q hQ, ← hQ, map_mul, Q.echo]
  simp [read, state, div_eq_mul_inv, mul_comm]

theorem starts {W : M → ℂ} (hw : W 1 ≠ 0) (a : A → M) : record W a [] = 1 := by
  simp [trip, record, hw]

theorem seed_state {W : M → ℂ} (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (hw : W 1 ≠ 0) (a : A → M) : state Q a [] ≠ 0 := by
  intro h
  have hh := observed Q hQ a []
  rw [h, map_zero, starts hw] at hh
  exact zero_ne_one hh

theorem positive {W : M → ℂ} (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (a : A → M) (w : List A) : 0 ≤ record W a w := by
  rw [← observed Q hQ, read, LinearMap.smul_apply, smul_eq_mul, traceLinearMap_apply]
  exact mul_nonneg (by positivity) (Matrix.posSemidef_self_mul_conjTranspose _).trace_nonneg
end Records

section Operational
variable {M N A I O : Type*} [Monoid M] [StarMul M] [Monoid N] [StarMul N]
  {W : M → ℂ} {V : N → ℂ} {n m : ℕ}

theorem mat_dim (n : ℕ) : finrank ℂ (Mat n) = n^2 := by
  simp [Mat, Module.finrank_matrix, pow_two]

def agrees (p q : List A → ℂ) (d : ℕ) : Prop :=
  ∀ w : List A, w.length < d → p w = q w

theorem two_series {E F : Type*} [AddCommGroup E] [Module ℂ E] [FiniteDimensional ℂ E]
    [AddCommGroup F] [Module ℂ F] [FiniteDimensional ℂ F]
    (v : List A → E) (u : List A → F) (T : A → E →ₗ[ℂ] E) (S : A → F →ₗ[ℂ] F)
    (g : E →ₗ[ℂ] ℂ) (h : F →ₗ[ℂ] ℂ) (seed : v [] ≠ 0)
    (t : ∀ a w, v (a::w) = T a (v w)) (s : ∀ a w, u (a::w) = S a (u w)) :
    agrees (fun w => g (v w)) (fun w => h (u w)) (finrank ℂ E + finrank ℂ F) ↔
    (fun w => g (v w)) = (fun w => h (u w)) := by
  let L := g.comp (LinearMap.fst ℂ E F) - h.comp (LinearMap.snd ℂ E F)
  have e := cutoff (fun w => (v w, u w)) (fun a => (T a).prodMap (S a)) L
    (fun hh => seed (congrArg Prod.fst hh)) (fun a w => by simp [t,s])
  simpa [agrees, L, Module.finrank_prod, sub_eq_zero, funext_iff] using e

theorem records_equal (Q : QuantumWeb M n) (P : QuantumWeb N m)
    (hQ : ∀ g, (Q.act g).trace = W g) (hP : ∀ g, (P.act g).trace = V g)
    (hw : W 1 ≠ 0) (a : A → M) (b : A → N) :
    agrees (record W a) (record V b) (n^2 + m^2) ↔ record W a = record V b := by
  have e := two_series (state Q a) (state P b) (fun x => event (Q.act (a x)))
    (fun x => event (P.act (b x))) (read n) (read m) (seed_state Q hQ hw a)
    (step_state Q a) (step_state P b)
  simpa only [mat_dim, observed Q hQ, observed P hP] using e

variable [Fintype O]

def balanced (p : List (I × O) → ℂ) (d : ℕ) : Prop :=
  ∀ (i : I) (w : List (I × O)), w.length < d → ∑ y : O, p ((i,y)::w) = p w

structure Book (p : List (I × O) → ℂ) : Prop where
  start : p [] = 1
  pos : ∀ w, 0 ≤ p w
  split : ∀ (i : I) (w : List (I × O)), ∑ y : O, p ((i,y)::w) = p w

theorem finite_book (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (hw : W 1 ≠ 0) (a : I × O → M) :
    balanced (record W a) (n^2) ↔ Book (record W a) := by
  refine ⟨fun early => ⟨starts hw a, positive Q hQ a, ?_⟩, fun b i w _ => b.split i w⟩
  intro i w
  let L := (∑ y : O, (read n).comp (event (Q.act (a (i,y))))) - read n
  have key (u : List (I × O)) :
      L (state Q a u) = 0 ↔ ∑ y : O, record W a ((i,y)::u) = record W a u := by
    simp only [L, LinearMap.sub_apply, LinearMap.sum_apply, LinearMap.comp_apply,
      ← step_state, observed Q hQ, sub_eq_zero]
  apply (key w).mp
  apply (cutoff (state Q a) (fun x => event (Q.act (a x))) L
    (seed_state Q hQ hw a) (step_state Q a)).mp _ w
  intro u hu
  rw [mat_dim] at hu
  exact (key u).mpr (early i u hu)

/-- Two exchange laws and a specified alphabet, with no supplied dimension
or matrix realization. The two bounded checks are on the left. The right
quantifies over records of arbitrary finite length. -/
theorem one_record_theorem (hw : Law W) (hv : Law V) (w0 : W 1 ≠ 0) (v0 : V 1 ≠ 0)
    (a : I × O → M) (b : I × O → N) :
    ∃ n m : ℕ, W 1 = (n : ℂ) ∧ V 1 = (m : ℂ) ∧ 0 < n ∧ 0 < m ∧
      ((balanced (record W a) (n^2) ∧ agrees (record W a) (record V b) (n^2+m^2)) ↔
       (Book (record W a) ∧ Book (record V b) ∧ record W a = record V b)) := by
  obtain ⟨n,Q,hQ⟩ := (one_law_iff_quantum W).mp hw
  obtain ⟨m,P,hP⟩ := (one_law_iff_quantum V).mp hv
  have en := dim_read Q hQ
  have em := dim_read P hP
  refine ⟨n,m,en,em,Nat.pos_of_ne_zero ?_,Nat.pos_of_ne_zero ?_,?_⟩
  · intro h
    exact w0 (by simp [en,h])
  · intro h
    exact v0 (by simp [em,h])
  · rw [finite_book Q hQ w0 a, records_equal Q P hQ hP w0 a b]
    exact ⟨fun ⟨c,e⟩ => ⟨c,e ▸ c,e⟩, fun ⟨c,_,e⟩ => ⟨c,e⟩⟩

end Operational

section Reference
variable {M A : Type*} [Monoid M] [StarMul M] {W V : M → ℂ} {n m : ℕ}

def field (Q : QuantumWeb M n) (a : A → M) (w : List A) : Mat n :=
  Q.act (trip a w)

def advance (x : Mat n) : Mat n →ₗ[ℂ] Mat n where
  toFun y := x * y
  map_add' y z := by simp [Matrix.mul_add]
  map_smul' r y := by simp

theorem step_field (Q : QuantumWeb M n) (a : A → M) (x : A) (w : List A) :
    field Q a (x::w) = advance (Q.act (a x)) (field Q a w) := by
  simp [field, trip, advance]

/-- Intensity of a coherent reference plus a phase-weighted path, before any
instrument-specific common attenuation. Used only for unit-modulus z. -/
def power (W : M → ℂ) (g : M) (z : ℂ) : ℂ :=
  W (g * star g) + W 1 + z * W g + star z * W (star g)

def fringes (W V : M → ℂ) (a : A → M) (d : ℕ) : Prop :=
  ∀ w : List A, w.length < d →
  ∀ z : ℂ, z = 1 ∨ z = -1 ∨ z = Complex.I ∨ z = -Complex.I →
    power W (trip a w) z = power V (trip a w) z

theorem recover_phase (g : M)
    (h : ∀ z : ℂ, z = 1 ∨ z = -1 ∨ z = Complex.I ∨ z = -Complex.I →
       power W g z = power V g z) : W g = V g := by
  have r := h 1 (by simp)
  have s := h (-1) (by simp)
  have t := h Complex.I (by simp)
  have u := h (-Complex.I) (by simp)
  simp only [power, star_neg, star_one, Complex.star_def, Complex.conj_I,
    neg_neg] at r s t u
  have h1 : W g + W (star g) = V g + V (star g) := by
    linear_combination (r - s) / 2
  have h2 : Complex.I * (W g - W (star g)) = Complex.I * (V g - V (star g)) := by
    linear_combination (t - u) / 2
  have ii := mul_left_cancel₀ Complex.I_ne_zero h2
  linear_combination (h1 + ii) / 2

theorem from_short (Q : QuantumWeb M n) (P : QuantumWeb M m)
    (hQ : ∀ g, (Q.act g).trace = W g) (hP : ∀ g, (P.act g).trace = V g)
    (w0 : W 1 ≠ 0) (a : A → M) (gen : ∀ g, ∃ w, trip a w = g) :
    agrees (fun w => W (trip a w)) (fun w => V (trip a w)) (n^2 + m^2) → W = V := by
  intro f
  have seed : field Q a [] ≠ 0 := by
    intro eq
    have h := congrArg Matrix.trace eq
    simp only [field, trip, List.map_nil, List.prod_nil, hQ, Matrix.trace_zero] at h
    exact w0 h
  have e := two_series (field Q a) (field P a) (fun x => advance (Q.act (a x)))
    (fun x => advance (P.act (a x))) (Matrix.traceLinearMap (Fin n) ℂ ℂ)
    (Matrix.traceLinearMap (Fin m) ℂ ℂ) seed (step_field Q a) (step_field P a)
  simp only [mat_dim, field, Matrix.traceLinearMap_apply, hQ, hP] at e
  have eq := e.mp f
  funext g
  obtain ⟨w,rfl⟩ := gen g
  exact congrFun eq w

theorem finite_returns (Q : QuantumWeb M n) (P : QuantumWeb M m)
    (hQ : ∀ g, (Q.act g).trace = W g) (hP : ∀ g, (P.act g).trace = V g)
    (w0 : W 1 ≠ 0) (a : A → M) (gen : ∀ g, ∃ w, trip a w = g) :
    fringes W V a (n^2 + m^2) ↔ W = V := by
  refine ⟨fun f => ?_, fun h _ _ _ _ => by rw [h]⟩
  exact from_short Q P hQ hP w0 a gen fun w hu => recover_phase _ (f w hu)

def same_frame (Q P : QuantumWeb M n) : Prop :=
  ∃ U : Mat n, Uᴴ * U = 1 ∧ U * Uᴴ = 1 ∧ ∀ g, P.act g = Uᴴ * Q.act g * U

theorem shared_frame (Q P : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (hP : ∀ g, (P.act g).trace = V g) : W = V ↔ same_frame Q P := by
  constructor
  · intro eq
    subst V
    exact Q.unique P ((rules_iff_quantum W n).mpr ⟨Q,hQ⟩) hQ hP
  · rintro ⟨U,_,hu,h⟩
    funext g
    rw [← hQ, ← hP, h, Matrix.trace_mul_comm, ← Matrix.mul_assoc, hu, one_mul]

end Reference

section Synthesis
variable {M I O : Type*} [Monoid M] [StarMul M] {W V : M → ℂ} {n : ℕ}

theorem reference_is_intensity (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (g : M) (z : ℂ) (hz : z * star z = 1) :
    power W g z = ((1 + z • Q.act g) * (1 + z • Q.act g)ᴴ).trace := by
  simp only [power, ← hQ, map_mul, map_one, Q.echo, Matrix.conjTranspose_add,
    Matrix.conjTranspose_one, Matrix.conjTranspose_smul, Matrix.add_mul, Matrix.mul_add,
    one_mul, mul_one, Matrix.smul_mul, Matrix.mul_smul,
    Matrix.trace_add, Matrix.trace_smul, smul_eq_mul]
  linear_combination -((Q.act g * (Q.act g)ᴴ).trace) * hz

def common_realization (W V : M → ℂ) (n : ℕ) : Prop :=
  ∃ Q P : QuantumWeb M n, (∀ g, (Q.act g).trace = W g) ∧
    (∀ g, (P.act g).trace = V g) ∧ same_frame Q P

variable [Fintype O]

/-- The main finite theorem. The trace law supplies the dimensions internally.
One finite balance check and bounded reference comparisons characterize a common
normalized record and a common realization up to a unitary change of frame.
The reference comparisons and the physically available generator list are inputs. -/
theorem observer_closure (hw : Law W) (hv : Law V) (w0 : W 1 ≠ 0) (v0 : V 1 ≠ 0)
    (a : I × O → M) (gen : ∀ g, ∃ w, trip a w = g) :
    ∃ n m : ℕ, W 1 = (n : ℂ) ∧ V 1 = (m : ℂ) ∧ 0 < n ∧ 0 < m ∧
      ((balanced (record W a) (n^2) ∧ fringes W V a (n^2 + m^2)) ↔
       (Book (record W a) ∧ Book (record V a) ∧ record W a = record V a ∧
        n = m ∧ common_realization W V n)) := by
  obtain ⟨n,Q,hQ⟩ := (one_law_iff_quantum W).mp hw
  obtain ⟨m,P,hP⟩ := (one_law_iff_quantum V).mp hv
  have en := dim_read Q hQ
  have em := dim_read P hP
  refine ⟨n,m,en,em,Nat.pos_of_ne_zero ?_,Nat.pos_of_ne_zero ?_,?_⟩
  · intro h
    exact w0 (by simp [en,h])
  · intro h
    exact v0 (by simp [em,h])
  · rw [finite_book Q hQ w0 a, finite_returns Q P hQ hP w0 a gen]
    constructor
    · rintro ⟨book, eq⟩
      have same : n = m := by
        exact_mod_cast en.symm.trans ((congrFun eq 1).trans em)
      subst m
      exact ⟨book, eq ▸ book, by rw [eq], rfl, Q, P, hQ, hP, (shared_frame Q P hQ hP).mp eq⟩
    · rintro ⟨book,_,_,_,Q',P',hQ',hP',hs⟩
      exact ⟨book, (shared_frame Q' P' hQ' hP').mpr hs⟩

end Synthesis

section Relational
variable {M I O A : Type*} [Monoid M] [StarMul M] {W V : M → ℂ} {n m : ℕ}

def mirror (W : M → ℂ) : M → ℂ := fun g => star (W g)

def reverseWeb (Q : QuantumWeb M n) : QuantumWeb M n where
  act := {
    toFun := fun g => (Q.act (star g))ᵀ
    map_one' := by simp
    map_mul' := by intros; simp [star_mul] }
  echo := by
    intro g
    ext i j
    simp [Q.echo]

theorem mirrored (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (g : M) : ((reverseWeb Q).act g).trace = mirror W g := by
  change (Q.act (star g))ᵀ.trace = star (W g)
  rw [Matrix.trace_transpose, Q.echo, Matrix.trace_conjTranspose, hQ]

theorem mirror_record (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (a : A → M) : record (mirror W) a = record W a := by
  funext w
  have h := (Complex.nonneg_iff.mp (positive Q hQ a w)).2
  have he : record (mirror W) a w = star (record W a w) := by
    simp [mirror, record]
  rw [he]
  apply Complex.ext
  · simp
  · simp [← h]

def pairReading (W : M → ℂ) (x y : M) : ℝ :=
  (W x).re * (W y).re + (W x).im * (W y).im

def compares (W V : M → ℂ) (a : A → M) (d : ℕ) : Prop :=
  ∀ u v : List A, u.length < d → v.length < d →
    pairReading W (trip a u) (trip a v) = pairReading V (trip a u) (trip a v)

theorem pair_intensity (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (x y : M) : 4 * pairReading W x y =
      ∑ i, ∑ j, (Complex.normSq (Q.act x i i + Q.act y j j) -
        Complex.normSq (Q.act x i i - Q.act y j j)) := by
  simp only [pairReading, ← hQ, Matrix.trace, Matrix.diag_apply, Complex.re_sum, Complex.im_sum,
    Finset.sum_mul, Finset.mul_sum, ← Finset.sum_add_distrib]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  simp only [Complex.normSq_apply, Complex.add_re, Complex.add_im, Complex.sub_re, Complex.sub_im]
  ring

theorem real_orientation {X : Type*} (p q : X → ℝ)
    (h : ∀ i j, p i * p j = q i * q j) :
    (∀ i, p i = q i) ∨ (∀ i, -p i = q i) := by
  by_cases hz : ∀ i, p i = 0
  · left
    intro i
    have hh := h i i
    rw [hz,zero_mul] at hh
    rw [hz]
    exact (mul_self_eq_zero.mp hh.symm).symm
  push Not at hz
  obtain ⟨i, hi⟩ := hz
  have hi2 : (p i - q i)*(p i + q i) = 0 := by nlinarith [h i i]
  rcases mul_eq_zero.mp hi2 with he | he
  · left
    intro j
    exact mul_left_cancel₀ hi (by rw [h, sub_eq_zero.mp he])
  · right
    intro j
    apply mul_left_cancel₀ hi
    rw [mul_neg, h, eq_neg_of_add_eq_zero_left he]
    ring

omit [StarMul M] in
theorem phase_free {d : ℕ} (hd : 0 < d) (n0 : 0 < n)
    (en : W 1 = (n : ℂ)) (em : V 1 = (m : ℂ)) (a : A → M)
    (h : compares W V a d) :
    agrees (fun w => W (trip a w)) (fun w => V (trip a w)) d ∨
    agrees (fun w => mirror W (trip a w)) (fun w => V (trip a w)) d := by
  have size := h [] [] hd hd
  simp [pairReading, trip, en, em] at size
  have same : (n : ℝ) = (m : ℝ) := by nlinarith
  have real (u : List A) (hu : u.length < d) : (W (trip a u)).re = (V (trip a u)).re := by
    have L := h u [] hu hd
    have e : trip a [] = 1 := by simp [trip]
    simp [pairReading, e, en, em, ← same] at L
    exact L.resolve_right n0.ne'
  let S := {w : List A // w.length < d}
  have cross (u v : S) : (W (trip a u.val)).im * (W (trip a v.val)).im =
      (V (trip a u.val)).im * (V (trip a v.val)).im := by
    have hh := h u.val v.val u.property v.property
    rw [pairReading, pairReading, real _ u.property, real _ v.property] at hh
    exact add_left_cancel hh
  rcases real_orientation (fun t : S => (W (trip a t.val)).im)
    (fun t : S => (V (trip a t.val)).im) cross with e | e
  · exact Or.inl fun w hw => Complex.ext (real w hw) (e ⟨w,hw⟩)
  · right
    intro w hw
    apply Complex.ext
    · simpa [mirror] using real w hw
    · simpa [mirror] using e ⟨w,hw⟩

def same_up_to_orientation (W V : M → ℂ) (n : ℕ) : Prop :=
  ∃ Q P : QuantumWeb M n, (∀ g, (Q.act g).trace = W g) ∧
    (∀ g, (P.act g).trace = V g) ∧ (same_frame Q P ∨ same_frame (reverseWeb Q) P)

theorem same_data (a : A → M) (d : ℕ) (h : same_up_to_orientation W V n) :
    compares W V a d := by
  obtain ⟨Q,P,hQ,hP,hor⟩ := h
  intro u v _ _
  rcases hor with e | e
  · rw [(shared_frame Q P hQ hP).mpr e]
  · rw [← (shared_frame (reverseWeb Q) P (mirrored Q hQ) hP).mpr e]
    simp [pairReading,mirror]

/-- With no externally chosen complex orientation, real two-path comparisons
suffice modulo one common conjugation. Includes normalization of all histories
and equality of ordinary records of arbitrary finite length. -/
theorem relational_closure [Fintype O] (hw : Law W) (hv : Law V)
    (w0 : W 1 ≠ 0) (v0 : V 1 ≠ 0)
    (a : I × O → M) (gen : ∀ g, ∃ w, trip a w = g) :
    ∃ n m : ℕ, W 1 = (n : ℂ) ∧ V 1 = (m : ℂ) ∧ 0 < n ∧ 0 < m ∧
      ((balanced (record W a) (n^2) ∧ compares W V a (n^2 + m^2)) ↔
       (Book (record W a) ∧ Book (record V a) ∧ record W a = record V a ∧
        n = m ∧ same_up_to_orientation W V n)) := by
  obtain ⟨n,Q,hQ⟩ := (one_law_iff_quantum W).mp hw
  obtain ⟨m,P,hP⟩ := (one_law_iff_quantum V).mp hv
  have en := dim_read Q hQ
  have em := dim_read P hP
  have n0 : 0 < n := Nat.pos_of_ne_zero (fun h => w0 (by simp [en,h]))
  have m0 : 0 < m := Nat.pos_of_ne_zero (fun h => v0 (by simp [em,h]))
  refine ⟨n,m,en,em,n0,m0,?_⟩
  rw [finite_book Q hQ w0 a]
  constructor
  · rintro ⟨book,H⟩
    rcases phase_free (by positivity) n0 en em a H with h | h
    · have e := from_short Q P hQ hP w0 a gen h
      have same : n = m := by
        exact_mod_cast en.symm.trans ((congrFun e 1).trans em)
      subst m
      exact ⟨book,e ▸ book,by rw [e],rfl,Q,P,hQ,hP,Or.inl ((shared_frame Q P hQ hP).mp e)⟩
    · have hz : mirror W 1 ≠ 0 := by simpa [mirror] using w0
      have hR := mirrored Q hQ
      have e := from_short (reverseWeb Q) P hR hP hz a gen h
      have same : n = m := by
        exact_mod_cast (dim_read _ hR).symm.trans ((congrFun e 1).trans em)
      subst m
      have er : record W a = record V a := by rw [← e, mirror_record Q hQ]
      exact ⟨book,er ▸ book,er,rfl,Q,P,hQ,hP,Or.inr ((shared_frame _ _ hR hP).mp e)⟩
  · rintro ⟨book,_,_,_,eq⟩
    exact ⟨book,same_data a _ eq⟩

end Relational

section Internal
variable {M A I O : Type*} [Monoid M] [StarMul M] {W V : M → ℂ} {n m : ℕ}

def unitReturn (W : M → ℂ) : M → ℂ := fun g => W g / W 1

theorem short_unit (Q : QuantumWeb M n) (P : QuantumWeb M m)
    (hQ : ∀ g, (Q.act g).trace = W g) (hP : ∀ g, (P.act g).trace = V g)
    (w0 : W 1 ≠ 0) (a : A → M) (gen : ∀ g, ∃ w, trip a w = g)
    (f : agrees (fun w => unitReturn W (trip a w)) (fun w => unitReturn V (trip a w))
       (n^2 + m^2)) : unitReturn W = unitReturn V := by
  have seed : field Q a [] ≠ 0 := by
    intro eq
    have h := congrArg Matrix.trace eq
    simp only [field, trip, List.map_nil, List.prod_nil, hQ, Matrix.trace_zero] at h
    exact w0 h
  have e := two_series (field Q a) (field P a) (fun x => advance (Q.act (a x)))
    (fun x => advance (P.act (a x))) (read n) (read m) seed (step_field Q a) (step_field P a)
  have uq (w) : read n (field Q a w) = unitReturn W (trip a w) := by
    rw [unitReturn, dim_read Q hQ]
    simp [read, field, hQ, div_eq_mul_inv, mul_comm]
  have up (w) : read m (field P a w) = unitReturn V (trip a w) := by
    rw [unitReturn, dim_read P hP]
    simp [read, field, hP, div_eq_mul_inv, mul_comm]
  simp only [mat_dim, uq, up] at e
  funext g
  obtain ⟨w,rfl⟩ := gen g
  exact congrFun (e.mp f) w

open Kronecker in
theorem copies (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (k : ℕ) : ∃ R : QuantumWeb M (n*k), ∀ g, (R.act g).trace = (k : ℂ) * W g := by
  let e : Fin n × Fin k ≃ Fin (n*k) :=
    Fintype.equivFinOfCardEq (by simp)
  refine ⟨⟨⟨⟨fun a => (Q.act a ⊗ₖ (1 : Mat k)).submatrix e.symm e.symm, ?_⟩,
    fun a b => ?_⟩, fun a => ?_⟩, fun a => ?_⟩
  · rw [map_one, Matrix.one_kronecker_one, Matrix.submatrix_one_equiv]
  · change (Q.act (a*b) ⊗ₖ (1 : Mat k)).submatrix e.symm e.symm =
      (Q.act a ⊗ₖ (1 : Mat k)).submatrix e.symm e.symm *
      (Q.act b ⊗ₖ (1 : Mat k)).submatrix e.symm e.symm
    rw [map_mul, Matrix.submatrix_mul_equiv, ← Matrix.mul_kronecker_mul, one_mul]
  · change (Q.act (star a) ⊗ₖ (1 : Mat k)).submatrix e.symm e.symm =
      ((Q.act a ⊗ₖ (1 : Mat k)).submatrix e.symm e.symm)ᴴ
    rw [Q.echo, Matrix.conjTranspose_submatrix, Matrix.conjTranspose_kronecker, Matrix.conjTranspose_one]
  · change trace ((Q.act a ⊗ₖ (1 : Mat k)).submatrix e.symm e.symm) = _
    rw [show trace ((Q.act a ⊗ₖ (1 : Mat k)).submatrix e.symm e.symm) =
          trace (Q.act a ⊗ₖ (1 : Mat k)) from
          e.symm.sum_comp fun p => (Q.act a ⊗ₖ (1 : Mat k)) p p,
        Matrix.trace_kronecker, Matrix.trace_one, Fintype.card_fin, hQ, mul_comm]

def stable (W V : M → ℂ) (n m : ℕ) : Prop :=
  same_up_to_orientation (fun g => (m : ℂ)*W g) (fun g => (n : ℂ)*V g) (n*m)

theorem multiplicity (Q : QuantumWeb M n) (P : QuantumWeb M m)
    (hQ : ∀ g, (Q.act g).trace = W g) (hP : ∀ g, (P.act g).trace = V g)
    (w0 : W 1 ≠ 0) (v0 : V 1 ≠ 0) :
    stable W V n m ↔ unitReturn W = unitReturn V ∨ unitReturn (mirror W) = unitReturn V := by
  have cross (F : M → ℂ) (h : F 1 = (n : ℂ)) (f0 : F 1 ≠ 0) :
      (fun g => (m : ℂ)*F g) = (fun g => (n : ℂ)*V g) ↔ unitReturn F = unitReturn V := by
    simp only [funext_iff, unitReturn, div_eq_div_iff f0 v0]
    simp only [h, dim_read P hP]
    simp [mul_comm]
  have e : mirror (fun g => (m : ℂ)*W g) = fun g => (m : ℂ)*mirror W g := by
    funext g
    simp [mirror,mul_comm]
  have hm := cross (mirror W) (by simp [mirror,dim_read Q hQ]) (by simpa [mirror] using w0)
  rw [← cross W (dim_read Q hQ) w0, ← hm, ← e]
  constructor
  · rintro ⟨R,S,hR,hS,H⟩
    exact H.imp (shared_frame R S hR hS).mpr (shared_frame _ S (mirrored R hR) hS).mpr
  · intro H
    obtain ⟨R,hR⟩ := copies Q hQ m
    have h := copies P hP n
    rw [Nat.mul_comm m n] at h
    obtain ⟨S,hS⟩ := h
    exact ⟨R,S,hR,hS,H.imp (shared_frame R S hR hS).mp
      (shared_frame _ S (mirrored R hR) hS).mp⟩

theorem unit_record (a : A → M) (e : unitReturn W = unitReturn V) :
    record W a = record V a := by
  funext w
  exact congrFun e (trip a w * star (trip a w))

theorem internal_data (Q : QuantumWeb M n) (P : QuantumWeb M m)
    (hQ : ∀ g, (Q.act g).trace = W g) (hP : ∀ g, (P.act g).trace = V g)
    (w0 : W 1 ≠ 0) (v0 : V 1 ≠ 0) (a : A → M) (gen : ∀ g, ∃ w, trip a w = g) :
    compares (unitReturn W) (unitReturn V) a (n^2+m^2) ↔
    record W a = record V a ∧ stable W V n m := by
  rw [multiplicity Q P hQ hP w0 v0]
  have hmir : mirror (unitReturn W) = unitReturn (mirror W) := by
    funext g
    simp [mirror,unitReturn]
  constructor
  · intro comp
    have n0 : 0 < n := Nat.pos_of_ne_zero (fun eq => w0 (by simp [dim_read Q hQ, eq]))
    have t := phase_free (n := 1) (m := 1) (W := unitReturn W) (V := unitReturn V)
      (by positivity) (by decide) (by simp [unitReturn,w0]) (by simp [unitReturn,v0]) a comp
    rw [hmir] at t
    rcases t with t | t
    · have e := short_unit Q P hQ hP w0 a gen t
      exact ⟨unit_record a e,Or.inl e⟩
    · have e := short_unit (reverseWeb Q) P (mirrored Q hQ) hP
        (by simpa [mirror] using w0) a gen t
      exact ⟨(mirror_record Q hQ a).symm.trans (unit_record a e), Or.inr e⟩
  · rintro ⟨_,h|h⟩ u v _ _
    · rw [h]
    · rw [← h, ← hmir]
      simp [pairReading,mirror]

/-- The scale-free, orientation-free result. Only normalized real pair readings
and one bounded probability-splitting check are compared. The cutoff uses
the candidate dimensions. The observations need not identify either size. -/
theorem internal_closure [Fintype O] (hw : Law W) (hv : Law V)
    (w0 : W 1 ≠ 0) (v0 : V 1 ≠ 0)
    (a : I × O → M) (gen : ∀ g, ∃ w, trip a w = g) :
    ∃ n m : ℕ, W 1 = (n : ℂ) ∧ V 1 = (m : ℂ) ∧ 0 < n ∧ 0 < m ∧
      ((balanced (record W a) (n^2) ∧
        compares (unitReturn W) (unitReturn V) a (n^2 + m^2)) ↔
       (Book (record W a) ∧ Book (record V a) ∧ record W a = record V a ∧
        stable W V n m)) := by
  obtain ⟨n,Q,hQ⟩ := (one_law_iff_quantum W).mp hw
  obtain ⟨m,P,hP⟩ := (one_law_iff_quantum V).mp hv
  have en := dim_read Q hQ
  have em := dim_read P hP
  refine ⟨n,m,en,em,Nat.pos_of_ne_zero ?_,Nat.pos_of_ne_zero ?_,?_⟩
  · intro h
    exact w0 (by simp [en,h])
  · intro h
    exact v0 (by simp [em,h])
  · rw [finite_book Q hQ w0 a, internal_data Q P hQ hP w0 v0 a gen]
    exact ⟨fun ⟨book,e,s⟩ => ⟨book,e ▸ book,e,s⟩, fun ⟨book,_,e,s⟩ => ⟨book,e,s⟩⟩

end Internal

section AllStates
variable {M I O : Type*} [Monoid M] [StarMul M] {W V : M → ℂ} {n : ℕ} [Fintype O]

def complete (Q : QuantumWeb M n) (a : I × O → M) : Prop :=
  ∀ i : I, ∑ y : O, (Q.act (a (i,y)))ᴴ * Q.act (a (i,y)) = 1

theorem all_states (Q : QuantumWeb M n) (hQ : ∀ g, (Q.act g).trace = W g)
    (w0 : W 1 ≠ 0) (a : I × O → M) (gen : ∀ g, ∃ w, trip a w = g)
    (book : Book (record W a)) : complete Q a := by
  intro i
  let K := fun y => Q.act (a (i,y))
  let D : Mat n := (∑ y, (K y)ᴴ * K y) - 1
  have test (w) : trace (D * state Q a w) = 0 := by
    have s := book.split i w
    simp only [← observed Q hQ, read, LinearMap.smul_apply, smul_eq_mul,
      Matrix.traceLinearMap_apply, ← Finset.mul_sum] at s
    have hn : (n : ℂ) ≠ 0 := (dim_read Q hQ) ▸ w0
    have t := mul_left_cancel₀ (inv_ne_zero hn) s
    unfold D
    rw [sub_mul, one_mul, Matrix.sum_mul, Matrix.trace_sub,
      Matrix.trace_sum, sub_eq_zero, ← t]
    refine Finset.sum_congr rfl fun y _ => ?_
    rw [step_state]
    change trace ((K y)ᴴ * K y * state Q a w) = trace (K y * state Q a w * (K y)ᴴ)
    rw [Matrix.trace_mul_comm (K y * state Q a w), Matrix.mul_assoc]
  have onOne : trace D = 0 := by
    simpa [state,trip] using test []
  have onEffect (y : O) : trace (D * ((K y)ᴴ * K y)) = 0 := by
    obtain ⟨w,hw⟩ := gen (star (a (i,y)))
    simpa [state,hw,Q.echo,K] using test w
  have hd : Dᴴ = D := by
    simp [D, Matrix.conjTranspose_sum]
  have zero : D = 0 := by
    apply Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp
    rw [hd]
    change trace (D * ((∑ y, (K y)ᴴ * K y) - 1)) = 0
    rw [mul_sub, mul_one, Matrix.mul_sum, Matrix.trace_sub, Matrix.trace_sum, onOne]
    simp [onEffect]
  exact sub_eq_zero.mp zero

def every_preparation (W : M → ℂ) (n : ℕ) (a : I × O → M) : Prop :=
  ∃ Q : QuantumWeb M n, (∀ g, (Q.act g).trace = W g) ∧ complete Q a

/-- End-to-end equivalence. Internal finite data also force complete instruments
for arbitrary preparations in both reconstructions. -/
theorem bounded_observer (hw : Law W) (hv : Law V) (w0 : W 1 ≠ 0) (v0 : V 1 ≠ 0)
    (a : I × O → M) (gen : ∀ g, ∃ w, trip a w = g) :
    ∃ n m : ℕ, W 1 = (n : ℂ) ∧ V 1 = (m : ℂ) ∧ 0 < n ∧ 0 < m ∧
      ((balanced (record W a) (n^2) ∧
        compares (unitReturn W) (unitReturn V) a (n^2 + m^2)) ↔
       (Book (record W a) ∧ Book (record V a) ∧ record W a = record V a ∧
        stable W V n m ∧ every_preparation W n a ∧ every_preparation V m a)) := by
  obtain ⟨n,m,en,em,hn,hm,ih⟩ := internal_closure hw hv w0 v0 a gen
  refine ⟨n,m,en,em,hn,hm, ?_⟩
  rw [ih]
  constructor
  · rintro ⟨bw,bv,eq,s⟩
    obtain ⟨r,Q,hQ⟩ := (one_law_iff_quantum W).mp hw
    obtain ⟨t,P,hP⟩ := (one_law_iff_quantum V).mp hv
    have er : r = n := by exact_mod_cast (dim_read Q hQ).symm.trans en
    have et : t = m := by exact_mod_cast (dim_read P hP).symm.trans em
    subst r
    subst t
    exact ⟨bw,bv,eq,s,⟨Q,hQ,all_states Q hQ w0 a gen bw⟩,⟨P,hP,all_states P hP v0 a gen bv⟩⟩
  · exact fun ⟨bw,bv,eq,s,_,_⟩ => ⟨bw,bv,eq,s⟩

end AllStates
end ObserverClosure

#print axioms ObserverClosure.seen
#print axioms ObserverClosure.grows
#print axioms ObserverClosure.invariant
#print axioms ObserverClosure.plateau
#print axioms ObserverClosure.cutoff
#print axioms ObserverClosure.step_state
#print axioms ObserverClosure.dim_read
#print axioms ObserverClosure.observed
#print axioms ObserverClosure.starts
#print axioms ObserverClosure.seed_state
#print axioms ObserverClosure.positive
#print axioms ObserverClosure.mat_dim
#print axioms ObserverClosure.two_series
#print axioms ObserverClosure.records_equal
#print axioms ObserverClosure.finite_book
#print axioms ObserverClosure.one_record_theorem
#print axioms ObserverClosure.step_field
#print axioms ObserverClosure.recover_phase
#print axioms ObserverClosure.from_short
#print axioms ObserverClosure.finite_returns
#print axioms ObserverClosure.shared_frame
#print axioms ObserverClosure.reference_is_intensity
#print axioms ObserverClosure.observer_closure
#print axioms ObserverClosure.mirrored
#print axioms ObserverClosure.mirror_record
#print axioms ObserverClosure.pair_intensity
#print axioms ObserverClosure.real_orientation
#print axioms ObserverClosure.phase_free
#print axioms ObserverClosure.same_data
#print axioms ObserverClosure.relational_closure
#print axioms ObserverClosure.short_unit
#print axioms ObserverClosure.copies
#print axioms ObserverClosure.multiplicity
#print axioms ObserverClosure.unit_record
#print axioms ObserverClosure.internal_data
#print axioms ObserverClosure.internal_closure
#print axioms ObserverClosure.all_states
#print axioms ObserverClosure.bounded_observer
