import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R352. Common source capacity.
The two spectral bands have multiplicity m = n*k each. The input is
uniform on d orthogonal global directions, with a pure blank register.
The finite spectral inequalities below are stated in an eigenbasis. -/

namespace Fill352
noncomputable section

def high (m d : ℕ) := min m d
def low (m d : ℕ) := min m (d - min m d)

def value (c : ℝ) (d : ℕ) (x y : ℝ) := (x*(1+c)+y*(1-c))/(2*d)

def capacity (n k d : ℕ) (c : ℝ) :=
  value c d (high (n*k) d) (low (n*k) d)

/-- Only the product m matters in this dimension calculation. -/
theorem count (m d : ℕ) :
    high m d + low m d = min (2*m) d ∧ high m d ≤ m ∧ low m d ≤ m ∧
    high m d + low m d ≤ d := by
  unfold high low
  omega

theorem packed {m d : ℕ} (hd : 0 < d) (h : d < 2*m) :
    high m d + low m d = d ∧ low m d < high m d := by
  unfold high low
  omega

theorem threshold {m d : ℕ} (hd : 0 < d) {c : ℝ} (hc : 0 ≤ c) :
    1/2 < value c d (high m d) (low m d) ↔ 0 < c ∧ d < 2*m := by
  rw [value,lt_div_iff₀ (by positivity)]
  constructor
  · intro h
    constructor
    · by_contra! z
      have e := le_antisymm z hc
      have f : (high m d : ℝ) + low m d ≤ d := by exact_mod_cast (count m d).2.2.2
      rw [e] at h
      linarith
    · by_contra! many
      have a : high m d = m := by unfold high; omega
      have b : low m d = m := by unfold low; omega
      have f : 2*(m:ℝ) ≤ d := by exact_mod_cast many
      rw [a,b] at h
      linarith
  · rintro ⟨cpos,h⟩
    obtain ⟨a,b⟩ := packed hd h
    have eq : (high m d : ℝ) + low m d = d := by exact_mod_cast a
    have gt : (low m d : ℝ) < high m d := by exact_mod_cast b
    linarith [mul_pos (sub_pos.mpr gt) cpos]

/-- In the two-copy regime, a strict majority requires positive overlap
    and enough combined register capacity. -/
theorem majority {n k d : ℕ} (hn : 0 < n) (_hk : 0 < k) (hd : 2*n ≤ d)
    {c : ℝ} (hc : 0 ≤ c) (_cap : c ≤ 1) :
    1/2 < capacity n k d c ↔ 0 < c ∧ 2*n*k > d := by
  rw [capacity,threshold (by omega) hc,Nat.mul_assoc]

def feasible (m d : ℕ) (x y : ℝ) : Prop :=
  0 ≤ x ∧ 0 ≤ y ∧ x ≤ m ∧ y ≤ m ∧ x+y ≤ d

theorem attain (m d : ℕ) : feasible m d (high m d) (low m d) := by
  obtain ⟨_,a,b,q⟩ := count m d
  refine ⟨by positivity,by positivity,?_,?_,?_⟩
  · exact_mod_cast a
  · exact_mod_cast b
  · exact_mod_cast q

theorem optimal {m d : ℕ} {c x y : ℝ} (hc : 0 ≤ c) (cap : c ≤ 1)
    (h : feasible m d x y) :
    value c d x y ≤ value c d (high m d) (low m d) := by
  obtain ⟨_,ny,mx,my,joint⟩ := h
  have q : x ≤ high m d := by
    rw [high,Nat.cast_min]
    exact le_min mx (by linarith)
  have p : x+y ≤ (high m d : ℝ)+low m d := by
    rw [← Nat.cast_add,(count m d).1,Nat.cast_min,Nat.cast_mul,Nat.cast_ofNat]
    exact le_min (by linarith) joint
  apply div_le_div_of_nonneg_right _ (by positivity)
  linarith [mul_le_mul_of_nonneg_left q hc,
    mul_le_mul_of_nonneg_left p (sub_nonneg.mpr cap)]

theorem maximum (n k d : ℕ) {c : ℝ} (hc : 0 ≤ c) (cap : c ≤ 1) :
    IsGreatest {z : ℝ | ∃ x y : ℝ, feasible (n*k) d x y ∧ z = value c d x y}
      (capacity n k d c) := by
  refine ⟨⟨_,_,attain (n*k) d,rfl⟩,?_⟩
  rintro z ⟨x,y,h,rfl⟩
  exact optimal hc cap h

section Fill
variable {I : Type*} [Fintype I]

/-- A set of highest-valued modes need not be unique at a tie. The threshold
    t separates selected and unselected values. No sign condition on either. -/
theorem spectral (L x : I → ℝ) (A : Finset I) (t : ℝ)
    (hi : ∀ i ∈ A, t ≤ L i) (lo : ∀ i ∉ A, L i ≤ t)
    (mass : ∑ i, x i = A.card) (box : ∀ i, 0 ≤ x i ∧ x i ≤ 1) :
    ∑ i, L i*x i ≤ ∑ i ∈ A, L i := by
  classical
  have left : ∑ i ∈ A, (L i-t)*x i ≤ ∑ i ∈ A, (L i-t) := by
    refine Finset.sum_le_sum fun i a => ?_
    exact mul_le_of_le_one_right (sub_nonneg.mpr (hi i a)) (box i).2
  have right : ∑ i ∈ Aᶜ, (L i-t)*x i ≤ 0 := by
    exact Finset.sum_nonpos fun i a =>
      mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr (lo i (Finset.mem_compl.mp a))) (box i).1
  have both := add_le_add left right
  rw [Finset.sum_add_sum_compl,add_zero] at both
  simp only [sub_mul,Finset.sum_sub_distrib,← Finset.mul_sum,mass,
    Finset.sum_const,nsmul_eq_mul] at both
  linarith

theorem band_mass (x : I → ℝ) {d m : ℕ} (P N : Finset I)
    (apart : Disjoint P N) (p : P.card = m) (n : N.card = m)
    (mass : ∑ i, x i = d) (box : ∀ i, 0 ≤ x i ∧ x i ≤ 1) :
    feasible m d (∑ i ∈ P, x i) (∑ i ∈ N, x i) := by
  classical
  have b (A : Finset I) : (∑ i ∈ A, x i) ≤ A.card := by
    calc
      _ ≤ ∑ _ ∈ A, (1:ℝ) := Finset.sum_le_sum fun i _ => (box i).2
      _ = _ := by simp
  refine ⟨Finset.sum_nonneg (fun i _ => (box i).1),Finset.sum_nonneg (fun i _ => (box i).1),
    (b P).trans (by rw [p]),(b N).trans (by rw [n]),?_⟩
  rw [← Finset.sum_union apart,← mass]
  exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) (fun i _ _ => (box i).1)

end Fill

section Matrix
open Matrix
open scoped ComplexOrder
variable {I : Type*} [Fintype I] {d : ℕ}

def occupation (V : Matrix I (Fin d) ℂ) (i : I) := ((V * Vᴴ) i i).re

omit [Fintype I] in
theorem diagonal_nonnegative {J : Type*} [Fintype J] (V : Matrix I J ℂ) (i : I) :
    0 ≤ ((V * Vᴴ) i i).re := by
  simp only [Matrix.mul_apply,conjTranspose_apply,Complex.re_sum,Complex.star_def,
    Complex.mul_conj,Complex.ofReal_re]
  exact Finset.sum_nonneg fun _ _ => Complex.normSq_nonneg _

theorem occupied (V : Matrix I (Fin d) ℂ) (iso : Vᴴ * V = 1) :
    (∑ i, occupation V i) = d ∧ ∀ i, 0 ≤ occupation V i ∧ occupation V i ≤ 1 := by
  classical
  have q : (V*Vᴴ).trace = (d:ℂ) := by rw [trace_mul_comm,iso,trace_one,Fintype.card_fin]
  constructor
  · unfold occupation
    change (∑ i, (V*Vᴴ) i i) = (d:ℂ) at q
    rw [← Complex.re_sum,q]
    simp
  · intro i
    refine ⟨diagonal_nonnegative V i,?_⟩
    let P := V*Vᴴ
    have idem : P*P=P := by
      unfold P
      rw [Matrix.mul_assoc,← Matrix.mul_assoc Vᴴ,iso,Matrix.one_mul]
    have adj : Pᴴ=P := by rw [conjTranspose_mul,conjTranspose_conjTranspose]
    have rest : (1-P)*(1-P)ᴴ = 1-P := by
      rw [conjTranspose_sub,conjTranspose_one,adj,Matrix.mul_sub,Matrix.mul_one,
        Matrix.sub_mul,Matrix.one_mul,idem,sub_self,sub_zero]
    have z := diagonal_nonnegative (1-P) i
    rw [rest,Matrix.sub_apply,Matrix.one_apply_eq,Complex.sub_re,Complex.one_re] at z
    exact sub_nonneg.mp z




/-- The sum of the d expectations in a discrete eigenbasis. -/
def amount [DecidableEq I] (L : I → ℝ) (V : Matrix I (Fin d) ℂ) : ℝ :=
  (Vᴴ * diagonal (fun i => (L i:ℂ)) * V).trace.re

variable [DecidableEq I]

theorem amount_eq (L : I → ℝ) (V : Matrix I (Fin d) ℂ) :
    amount L V = ∑ i, L i * occupation V i := by
  rw [amount,Matrix.mul_assoc,trace_mul_comm,Matrix.mul_assoc]
  change (∑ i, (diagonal (fun j => (L j:ℂ)) * (V*Vᴴ)) i i).re = _
  simp only [Complex.re_sum,diagonal_mul,Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,zero_mul,sub_zero,occupation]

theorem spectral_bound (V : Matrix I (Fin d) ℂ) (iso : Vᴴ * V = 1)
    (L : I → ℝ) (A : Finset I) (size : A.card = d) (t : ℝ)
    (hi : ∀ i ∈ A, t ≤ L i) (lo : ∀ i ∉ A, L i ≤ t) :
    amount L V ≤ ∑ i ∈ A, L i := by
  obtain ⟨mass,box⟩ := occupied V iso
  rw [amount_eq]
  exact spectral L (occupation V) A t hi lo (by rw [size,mass]) box

omit [DecidableEq I] in
theorem two_bands (V : Matrix I (Fin d) ℂ) (iso : Vᴴ * V = 1)
    (n k : ℕ) {c : ℝ} (hc : 0 ≤ c) (cap : c ≤ 1) (P N : Finset I)
    (apart : Disjoint P N) (p : P.card = n*k) (q : N.card = n*k) :
    value c d (∑ i ∈ P, occupation V i) (∑ i ∈ N, occupation V i) ≤
      capacity n k d c := by
  obtain ⟨mass,box⟩ := occupied V iso
  exact optimal hc cap (band_mass _ P N apart p q mass box)




/-- Filling the chosen modes attains the upper bound, including ties. -/
theorem fill_modes (A : Finset I) (size : A.card = d) :
    ∃ V : Matrix I (Fin d) ℂ, Vᴴ * V = 1 ∧ ∀ L : I → ℝ, amount L V = ∑ i ∈ A, L i := by
  let e : Fin d ≃ A := (Fintype.equivFinOfCardEq (by simpa using size : Fintype.card A = d)).symm
  let V : Matrix I (Fin d) ℂ := Matrix.of fun i j => if i = (e j).val then 1 else 0
  have proj (i : I) (j : Fin d) : V i j = if i = (e j).val then 1 else 0 := rfl
  refine ⟨V,?_,fun L => ?_⟩
  · ext i j
    rw [Matrix.mul_apply,Matrix.one_apply,Finset.sum_eq_single (e i).val]
    · have t : (e i).val = (e j).val ↔ i = j :=
        Subtype.val_injective.eq_iff.trans e.injective.eq_iff
      simp [conjTranspose_apply,proj,t]
    · intro k _ ne
      simp [conjTranspose_apply,proj,ne]
    · simp
  · have entry (j : Fin d) :
        (Vᴴ * diagonal (fun i => (L i:ℂ)) * V) j j = L (e j).val := by
      rw [Matrix.mul_apply,Finset.sum_eq_single (e j).val]
      · simp [Matrix.mul_diagonal,conjTranspose_apply,proj]
      · intro k _ ne
        simp [proj,ne]
      · simp
    unfold amount
    change (∑ j, (Vᴴ * diagonal (fun i => (L i:ℂ)) * V) j j).re = _
    simp only [Complex.re_sum,entry,Complex.ofReal_re]
    exact (e.sum_comp (fun i : A => L i.val)).trans (Finset.sum_attach A L)

end Matrix

end
end Fill352
#print axioms Fill352.count
#print axioms Fill352.packed
#print axioms Fill352.threshold
#print axioms Fill352.majority
#print axioms Fill352.attain
#print axioms Fill352.optimal
#print axioms Fill352.maximum
#print axioms Fill352.spectral
#print axioms Fill352.band_mass
#print axioms Fill352.diagonal_nonnegative
#print axioms Fill352.occupied
#print axioms Fill352.amount_eq
#print axioms Fill352.spectral_bound
#print axioms Fill352.two_bands
#print axioms Fill352.fill_modes
