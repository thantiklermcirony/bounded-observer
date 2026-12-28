import Mathlib.Algebra.Group.Subgroup.Lattice
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith

/-!
R340. Relative words and contact responses.

The command group need not commute. Its two representations have mutually
commuting ranges. A response is an additive commutator in a unital ring.
The signal maps take values in the units, while the contact V can be
arbitrary. The scalar cost and its invariance properties are explicit.
-/

namespace Contact340
noncomputable section

variable {G R : Type*} [Group G] [Ring R]

def response (u : Rˣ) (V : R) : R := (u : R) * V - V * (u : R)

theorem product (u v : Rˣ) (V : R) :
    response (u*v) V = (u : R) * response v V + response u V * (v : R) := by
  simp only [response, Units.val_mul, mul_sub, sub_mul, mul_assoc]
  abel

variable {V : R}

theorem zero_inv {u : Rˣ} (h : response u V = 0) : response (u⁻¹) V = 0 := by
  have he := product (u⁻¹) u V
  rw [inv_mul_cancel, h, mul_zero, zero_add] at he
  have hz : response (1 : Rˣ) V = 0 := by simp [response]
  calc
    _ = response u⁻¹ V * (u : R) * (↑u⁻¹ : R) := by simp [mul_assoc]
    _ = 0 := by rw [← he, hz, zero_mul]

theorem words {P : G →* Rˣ} {S : Set G} (hs : ∀ g ∈ S, response (P g) V = 0)
    {g : G} (hg : g ∈ Subgroup.closure S) : response (P g) V = 0 := by
  refine Subgroup.closure_induction (p := fun k _ => response (P k) V = 0)
    hs ?_ ?_ ?_ hg
  · simp [response]
  · intro i j _ _ hi hj
    rw [map_mul, product, hi, hj, mul_zero, zero_mul, zero_add]
  · intro i _ hi
    rw [map_inv]
    exact zero_inv hi

variable {U W : G →* Rˣ}

def joint (hc : ∀ i j, U i * W j = W j * U i) : G →* Rˣ where
  toFun i := U i * W i
  map_one' := by simp
  map_mul' i j := by
    rw [map_mul, map_mul, mul_assoc, ← mul_assoc (U j), hc j i]
    simp only [mul_assoc]

theorem relative_left (g h : G) :
    U g * W h = U (g*h⁻¹) * (U h * W h) := by
  rw [← mul_assoc, ← map_mul, inv_mul_cancel_right]

theorem relative_right (hc : ∀ i j, U i * W j = W j * U i) (g h : G) :
    U g * W h = W (h*g⁻¹) * (U g * W g) := by
  rw [← mul_assoc, ← hc, mul_assoc, ← map_mul, inv_mul_cancel_right]

theorem matched (hc : ∀ i j, U i * W j = W j * U i) {S : Set G}
    (hs : ∀ g ∈ S, response (U g * W g) V = 0)
    {g h : G} (hg : g ∈ Subgroup.closure S) (hh : h ∈ Subgroup.closure S) :
    response (U g * W h) V =
      response (U (g*h⁻¹)) V * (↑(U h * W h) : R) ∧
    response (U g * W h) V =
      response (W (h*g⁻¹)) V * (↑(U g * W g) : R) := by
  have hz (k : G) (hk : k ∈ Subgroup.closure S) : response (U k * W k) V = 0 :=
    words (P := joint hc) hs hk
  constructor
  · rw [relative_left, product, hz h hh, mul_zero, zero_add]
  · rw [relative_right hc, product, hz g hg, mul_zero, zero_add]

/-- For exact conservation, right invariance under joint words suffices. -/
theorem costs (hc : ∀ i j, U i * W j = W j * U i) {S : Set G}
    (hs : ∀ g ∈ S, response (U g * W g) V = 0)
    (c : R → ℝ) (hr : ∀ x k, c (x * (↑(U k * W k) : R)) = c x)
    {g h : G} (hg : g ∈ Subgroup.closure S) (hh : h ∈ Subgroup.closure S) :
    c (response (U g * W h) V) = c (response (U (g*h⁻¹)) V) ∧
    c (response (U g * W h) V) = c (response (W (h*g⁻¹)) V) := by
  obtain ⟨hu, hw⟩ := matched hc hs hg hh
  exact ⟨by rw [hu, hr], by rw [hw, hr]⟩

theorem compare (hc : ∀ i j, U i * W j = W j * U i) {S : Set G}
    (hs : ∀ g ∈ S, response (U g * W g) V = 0)
    (c : R → ℝ) (hr : ∀ x k, c (x * (↑(U k * W k) : R)) = c x)
    {g : G} (hg : g ∈ Subgroup.closure S) :
    c (response (U g) V) = c (response (W (g⁻¹)) V) := by
  simpa using (costs hc hs c hr hg (Subgroup.one_mem _)).2

section Stability

variable {c : R → ℝ}

theorem reverse_triangle (ht : ∀ x y, c (x+y) ≤ c x + c y)
    (hn : ∀ x, c (-x) = c x) (x y : R) : |c (x+y) - c y| ≤ c x := by
  have h := ht (-x) (x+y)
  rw [neg_add_cancel_left, hn] at h
  exact abs_le.mpr ⟨by linarith, by linarith [ht x y]⟩

/-- A defective right factor changes the first response cost by at most
its own response cost. The two isometry conditions are local to u and v. -/
theorem perturb (ht : ∀ x y, c (x+y) ≤ c x + c y)
    (hn : ∀ x, c (-x) = c x) (u v : Rˣ)
    (hl : ∀ x, c ((u : R)*x) = c x) (hr : ∀ x, c (x*(v : R)) = c x) (V : R) :
    |c (response (u*v) V) - c (response u V)| ≤ c (response v V) := by
  have h := reverse_triangle ht hn ((u : R) * response v V) (response u V * (v : R))
  rw [← product, hl, hr] at h
  exact h

theorem relative_error (hc : ∀ i j, U i * W j = W j * U i)
    (ht : ∀ x y, c (x+y) ≤ c x + c y) (hn : ∀ x, c (-x) = c x)
    (hu : ∀ k x, c ((U k : R)*x) = c x)
    (hw : ∀ k x, c ((W k : R)*x) = c x)
    (hr : ∀ k x, c (x * (↑(U k * W k) : R)) = c x) (g h : G) (V : R) :
    |c (response (U (g*h⁻¹)) V) - c (response (W (h*g⁻¹)) V)| ≤
      c (response (U h * W h) V) + c (response (U g * W g) V) := by
  have he := perturb ht hn (U (g*h⁻¹)) (U h * W h) (hu _) (hr _) V
  have hf := perturb ht hn (W (h*g⁻¹)) (U g * W g) (hw _) (hr _) V
  rw [← relative_left, abs_sub_comm] at he
  rw [← relative_right hc] at hf
  exact (abs_sub_le _ _ _).trans (add_le_add he hf)

theorem inverse_cost (hn : ∀ x, c (-x) = c x) (u : Rˣ)
    (hl : ∀ x, c ((u : R)*x) = c x) (hr : ∀ x, c (x*(u : R)) = c x) (V : R) :
    c (response (u⁻¹) V) = c (response u V) := by
  have he : (u : R) * response u⁻¹ V * (u : R) = -response u V := by
    rw [response, mul_sub, ← mul_assoc, Units.mul_inv, one_mul, sub_mul,
      mul_assoc, mul_assoc, Units.inv_mul, mul_one, response, neg_sub]
  rw [← hl (response u⁻¹ V), ← hr, he, hn]

theorem same_command (hc : ∀ i j, U i * W j = W j * U i) {S : Set G}
    (hs : ∀ g ∈ S, response (U g * W g) V = 0)
    (hn : ∀ x, c (-x) = c x)
    (hr : ∀ x k, c (x * (↑(U k * W k) : R)) = c x)
    {g : G} (hg : g ∈ Subgroup.closure S)
    (hlw : ∀ x, c ((W g : R)*x) = c x) (hrw : ∀ x, c (x*(W g : R)) = c x) :
    c (response (U g) V) = c (response (W g) V) := by
  rw [compare hc hs c hr hg, map_inv]
  exact inverse_cost hn _ hlw hrw V

/-- A finite word of imperfect commands has a total defect bounded by
the sum of their individual defects. Inverses may occur in the list. -/
theorem word_error (P : G →* Rˣ) (h0 : c 0 = 0)
    (ht : ∀ x y, c (x+y) ≤ c x + c y)
    (hl : ∀ g x, c ((P g : R)*x) = c x)
    (hr : ∀ g x, c (x*(P g : R)) = c x) (gs : List G) (V : R) :
    c (response (P gs.prod) V) ≤ (gs.map (fun g => c (response (P g) V))).sum := by
  induction gs with
  | nil => simp [response, h0]
  | cons g gs ih =>
    rw [List.prod_cons, map_mul, product, List.map_cons, List.sum_cons]
    refine (ht _ _).trans ?_
    rw [hl, hr, add_comm]
    exact add_le_add le_rfl ih

end Stability
end

#print axioms product
#print axioms zero_inv
#print axioms words
#print axioms relative_left
#print axioms relative_right
#print axioms matched
#print axioms costs
#print axioms compare
#print axioms reverse_triangle
#print axioms perturb
#print axioms relative_error
#print axioms inverse_cost
#print axioms same_command
#print axioms word_error

end Contact340
