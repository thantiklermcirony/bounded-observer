import Mathlib

/-!
# Nonlinear splicing of local face histories

The type A can encode the entire input history at one face. A fixed
preparation is implicit in the response Y. All combinations of inputs are
allowed. The radius is encoded by finite windows W, not by a dynamics
assumed to produce them. No linearization of Y is required.
-/

namespace FaceSplice

variable {V A : Type*} [DecidableEq V]

/-- Sites on this side whose read windows reach outside. -/
def boundary (W : V → Finset V) (S : Finset V) : Finset V :=
  S.filter fun i => ¬ W i ⊆ S

/-- Use history x inside S and baseline z outside S. -/
def splice (S : Finset V) (x z : V → A) : V → A :=
  fun i => if i ∈ S then x i else z i

/-- Variation of a sum under changes confined to the other side.
The bound on variation of F only applies at fixed own-site input. -/
theorem strip {W : V → Finset V} {F : (V → A) → V → ℝ} {B : ℝ}
    (locality : ∀ i x y, x i = y i → (∀ j ∈ W i, x j = y j) → F x i = F y i)
    (jump : ∀ i x y, x i = y i → |F x i - F y i| ≤ B)
    (S : Finset V) {x y : V → A} (same : ∀ i ∈ S, x i = y i) :
    |(∑ i ∈ S, F x i) - ∑ i ∈ S, F y i| ≤ (boundary W S).card * B := by
  have restrict : (∑ i ∈ boundary W S, (F x i - F y i)) =
      ∑ i ∈ S, (F x i - F y i) := by
    refine Finset.sum_subset (Finset.filter_subset _ _) ?_
    intro i hi hout
    have inc : W i ⊆ S := by
      by_contra hn
      exact hout (Finset.mem_filter.mpr ⟨hi,hn⟩)
    exact sub_eq_zero.mpr (locality i x y (same i hi) fun j hj => same j (inc hj))
  rw [← Finset.sum_sub_distrib, ← restrict]
  calc
    _ ≤ ∑ i ∈ boundary W S, |F x i - F y i| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _i ∈ boundary W S, B := Finset.sum_le_sum fun i hi =>
      jump i x y (same i (Finset.mem_filter.mp hi).1)
    _ = _ := by simp

variable [Fintype V]

/-- Exact finite bound using isolation only on the spliced history. -/
theorem splice_bound {W : V → Finset V} {F : (V → A) → V → ℝ} {B δ : ℝ}
    (locality : ∀ i x y, x i = y i → (∀ j ∈ W i, x j = y j) → F x i = F y i)
    (jump : ∀ i x y, x i = y i → |F x i - F y i| ≤ B)
    (S : Finset V) (x z : V → A) (base : ∀ i, F z i = 0)
    (isolated : |∑ i, F (splice S x z) i| ≤ δ) :
    |∑ i ∈ S, F x i| ≤ δ + ((boundary W S).card + (boundary W Sᶜ).card : ℝ) * B := by
  let m := splice S x z
  have inside : ∀ i ∈ S, x i = m i := by
    intro i hi
    simp [m, splice, hi]
  have outside : ∀ i ∈ Sᶜ, m i = z i := by
    intro i hi
    simp [m, splice, Finset.mem_compl.mp hi]
  have hl := strip locality jump S inside
  have hr := strip locality jump Sᶜ outside
  simp only [base, Finset.sum_const_zero, sub_zero] at hr
  have ht : |(∑ i ∈ S, F m i) + ∑ i ∈ Sᶜ, F m i| ≤ δ := by
    rw [Finset.sum_add_sum_compl]
    exact isolated
  rw [abs_le] at hl hr ht ⊢
  constructor <;> linarith

/-- Residual for response rates Y, fixed face coefficients c,d and a local
command u extracted from the history of the face itself. -/
noncomputable def residual (c d : V → ℝ) (Y : (V → A) → V → ℝ) (u : V → A → ℝ)
    (x : V → A) (i : V) : ℝ := c i * Y x i - d i * u i (x i)

/-- A bounded rate change and a narrow communication window suffice.
The local command can be large because it cancels in the splice. -/
theorem face_bound [Nonempty V] {W : V → Finset V} {Y : (V → A) → V → ℝ}
    {c d : V → ℝ} {u : V → A → ℝ} {C h D δ : ℝ} {r : ℕ}
    (locality : ∀ i x y, (∀ j ∈ W i, x j = y j) → Y x i = Y y i)
    (rangeY : ∀ i x y, x i = y i → |Y x i - Y y i| ≤ D)
    (coeff : ∀ i, |c i| ≤ C*h)
    (isolated : ∀ y, |∑ i, residual c d Y u y i| ≤ δ)
    (z : V → A) (base : ∀ i, residual c d Y u z i = 0)
    (S : Finset V) (hin : (boundary W S).card ≤ r) (hout : (boundary W Sᶜ).card ≤ r)
    (x : V → A) :
    |∑ i ∈ S, residual c d Y u x i| ≤ δ + 2 * r * C * h * D := by
  obtain ⟨o⟩ := ‹Nonempty V›
  have hc : 0 ≤ C*h := (abs_nonneg _).trans (coeff o)
  have hd : 0 ≤ D := (abs_nonneg _).trans (rangeY o x x rfl)
  have loc : ∀ i a b, a i = b i → (∀ j ∈ W i, a j = b j) →
      residual c d Y u a i = residual c d Y u b i := by
    intro i a b same agree
    rw [residual, residual, same, locality i a b agree]
  have jump : ∀ i a b, a i = b i →
      |residual c d Y u a i - residual c d Y u b i| ≤ C*h*D := by
    intro i a b same
    rw [residual, residual, same, sub_sub_sub_cancel_right, ← mul_sub, abs_mul]
    exact mul_le_mul (coeff i) (rangeY i a b same) (abs_nonneg _) hc
  refine (splice_bound loc jump S x z base (isolated _)).trans ?_
  have hn : ((boundary W S).card + (boundary W Sᶜ).card : ℝ) ≤ 2 * r := by
    exact_mod_cast (show (boundary W S).card + (boundary W Sᶜ).card ≤ 2 * r by omega)
  have bound := mul_le_mul_of_nonneg_right hn (mul_nonneg hc hd)
  linarith

/-- An interior mass residual interpolates two adjacent prefix sums. -/
theorem mix_bound {P Q B t : ℝ} (hp : |P| ≤ B) (hq : |Q| ≤ B)
    (lo : 0 ≤ t) (hi : t ≤ 1) : |(1-t)*P + t*Q| ≤ B := by
  calc
    _ ≤ |(1-t)*P| + |t*Q| := abs_add_le _ _
    _ = (1-t)*|P| + t*|Q| := by
      rw [abs_mul, abs_mul, abs_of_nonneg (sub_nonneg.mpr hi), abs_of_nonneg lo]
    _ ≤ (1-t)*B + t*B := add_le_add
      (mul_le_mul_of_nonneg_left hp (sub_nonneg.mpr hi)) (mul_le_mul_of_nonneg_left hq lo)
    _ = B := by ring

omit [Fintype V] in
/-- The face itself contributes only the fraction a/c of its residual. -/
theorem shell_bound {a c B : ℝ} (ha : 0 ≤ a) (hc : 0 < c) (hac : a ≤ c)
    (F : V → ℝ) (S : Finset V) (i : V) (hi : i ∉ S)
    (hp : |∑ j ∈ S, F j| ≤ B) (hq : |∑ j ∈ insert i S, F j| ≤ B) :
    |(∑ j ∈ S, F j) + (a/c)*F i| ≤ B := by
  have ht := mix_bound hp hq (div_nonneg ha hc.le) (div_le_one_of_le₀ hac hc.le)
  rw [Finset.sum_insert hi] at ht
  convert ht using 2
  ring

/-- Windows of radius r on a line have at most r exposed sites on each side. -/
theorem prefix_width {m r : ℕ} (W : Fin m → Finset (Fin m))
    (radius : ∀ i j, j ∈ W i → i.val ≤ j.val + r ∧ j.val ≤ i.val + r)
    (k : ℕ) :
    let S := Finset.univ.filter (fun i : Fin m => i.val < k)
    (boundary W S).card ≤ r ∧ (boundary W Sᶜ).card ≤ r := by
  intro S
  have hs (i : Fin m) : i ∈ S ↔ i.val < k := by simp [S]
  have cross (T : Finset (Fin m)) (i : Fin m) (hi : i ∈ boundary W T) :
      ∃ j ∈ W i, j ∉ T := Finset.not_subset.mp (Finset.mem_filter.mp hi).2
  constructor
  · have sub : (boundary W S).image Fin.val ⊆ Finset.Ico (k-r) k := by
      intro j hj
      obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp hj
      obtain ⟨l,hl,ho⟩ := cross S i hi
      have p := (hs i).mp (Finset.mem_filter.mp hi).1
      have q := (hs l).not.mp ho
      have b := radius i l hl
      rw [Finset.mem_Ico]
      omega
    have bound := Finset.card_le_card sub
    rw [Finset.card_image_of_injective _ Fin.val_injective, Nat.card_Ico] at bound
    omega
  · have sub : (boundary W Sᶜ).image Fin.val ⊆ Finset.Ico k (k+r) := by
      intro j hj
      obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp hj
      obtain ⟨l,hl,ho⟩ := cross Sᶜ i hi
      have p := (hs i).not.mp (Finset.mem_compl.mp (Finset.mem_filter.mp hi).1)
      have q := (hs l).mp (by simpa using ho)
      have b := radius i l hl
      rw [Finset.mem_Ico]
      omega
    have bound := Finset.card_le_card sub
    rw [Finset.card_image_of_injective _ Fin.val_injective, Nat.card_Ico] at bound
    omega

/-- Nonlinear shell estimate. The residual at a material face is the prefix
strictly before it, plus a/c of the residual assigned to that face. -/
theorem material_face {m r : ℕ} {W : Fin m → Finset (Fin m)}
    {Y : (Fin m → A) → Fin m → ℝ} {c d : Fin m → ℝ} {u : Fin m → A → ℝ}
    {C h D δ a : ℝ}
    (radius : ∀ i j, j ∈ W i → i.val ≤ j.val + r ∧ j.val ≤ i.val + r)
    (locality : ∀ i x y, (∀ j ∈ W i, x j = y j) → Y x i = Y y i)
    (rangeY : ∀ i x y, x i = y i → |Y x i - Y y i| ≤ D)
    (coeff : ∀ i, |c i| ≤ C*h)
    (isolated : ∀ y, |∑ i, residual c d Y u y i| ≤ δ)
    (z : Fin m → A) (base : ∀ i, residual c d Y u z i = 0)
    (i : Fin m) (ha : 0 ≤ a) (hc : 0 < c i) (hac : a ≤ c i)
    (x : Fin m → A) :
    |(∑ j : Fin m with j.val < i.val, residual c d Y u x j) +
      (a / c i) * residual c d Y u x i| ≤ δ + 2 * r * C * h * D := by
  have : Nonempty (Fin m) := ⟨i⟩
  let S (k : ℕ) := Finset.univ.filter (fun j : Fin m => j.val < k)
  have bound (k : ℕ) :
      |∑ j ∈ S k, residual c d Y u x j| ≤ δ + 2 * r * C * h * D := by
    obtain ⟨hin,hout⟩ := prefix_width W radius k
    exact face_bound locality rangeY coeff isolated z base (S k) hin hout x
  have inc : insert i (S i.val) = S (i.val+1) := by
    ext j
    simp only [S, Finset.mem_insert, Finset.mem_filter, Finset.mem_univ, true_and]
    omega
  exact shell_bound ha hc hac (residual c d Y u x) (S i.val) i
    (by simp [S]) (bound i.val) (by rw [inc]; exact bound _)

#print axioms strip
#print axioms splice_bound
#print axioms face_bound
#print axioms mix_bound
#print axioms shell_bound
#print axioms prefix_width
#print axioms material_face
end FaceSplice
