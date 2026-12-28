import Mathlib.Analysis.Normed.Algebra.MatrixExponential
import Mathlib.Analysis.Complex.Basic
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Algebra.Polynomial.AlgebraMap
import Mathlib.Tactic.Abel
open Matrix

/-! R354. A finite local response from matched transitions.

The basis can contain the source position and every marker address. A
generator respects a source-minus-deficit charge if each allowed matrix
entry changes the source and total deficit by the same amount. We derive
the operator conservation law, its persistence in continuous time, and
the share of a single layer on symmetric inputs. No graph embedding,
distribution over outcomes or postselection is used. The transition
condition and the physical symmetries are hypotheses. -/

namespace Balance354
noncomputable section
abbrev Mat (I : Type*) := Matrix I I ℂ
variable {I L : Type*} [Fintype I] [DecidableEq I] [Fintype L]
variable {c : I → ℂ} {m : L → I → ℂ} {H U B X Y : Mat I}

def allowed (c : I → ℂ) (m : L → I → ℂ) (H : Mat I) : Prop :=
  ∀ i j, H i j ≠ 0 → c i - c j = ∑ a, (m a i - m a j)

def charge (c : I → ℂ) (m : L → I → ℂ) : Mat I :=
  diagonal c - ∑ a, diagonal (m a)

def time (H : Mat I) (t : ℝ) := NormedSpace.exp ((-Complex.I * (t : ℂ)) • H)
def change (U A : Mat I) := Uᴴ * A * U - A

omit [Fintype I] in
theorem charge_diag (c : I → ℂ) (m : L → I → ℂ) :
    charge c m = diagonal (fun i => c i - ∑ a, m a i) := by
  unfold charge
  ext i j
  by_cases h : i = j <;> simp [Matrix.sum_apply, h]

omit [Fintype I] [DecidableEq I] in
theorem entry_iff (c : I → ℂ) (m : L → I → ℂ) (i j : I) :
    c i - c j = ∑ a, (m a i - m a j) ↔ c i - ∑ a, m a i = c j - ∑ a, m a j := by
  rw [Finset.sum_sub_distrib]
  constructor
  · intro h
    calc
      _ = (c i - c j - ((∑ a, m a i) - ∑ a, m a j)) + (c j - ∑ a, m a j) := by abel
      _ = _ := by rw [h,sub_self,zero_add]
  · intro h
    calc
      _ = (c i - (∑ a, m a i) - (c j - ∑ a, m a j)) +
          ((∑ a, m a i) - ∑ a, m a j) := by abel
      _ = _ := by rw [h,sub_self,zero_add]

theorem law : allowed c m H ↔ Commute (charge c m) H := by
  rw [charge_diag]
  constructor
  · intro h
    unfold Commute SemiconjBy
    ext i j
    rw [diagonal_mul,mul_diagonal,mul_comm (H i j)]
    by_cases v : H i j = 0
    · rw [v,mul_zero,mul_zero]
    · rw [(entry_iff c m i j).mp (h i j v)]
  · intro h i j v
    have e := congrArg (fun A : Mat I => A i j) h.eq
    simp only [diagonal_mul,mul_diagonal] at e
    rw [mul_comm (H i j)] at e
    exact (entry_iff c m i j).mpr (mul_right_cancel₀ v e)

theorem products (x : allowed c m X) (y : allowed c m Y) : allowed c m (X*Y) :=
  law.mpr ((law.mp x).mul_right (law.mp y))

theorem polynomial (h : allowed c m H) (p : Polynomial ℂ) :
    allowed c m (Polynomial.aeval H p) := by
  apply law.mpr
  induction p using Polynomial.induction_on' with
  | add p q hp hq => rw [map_add]; exact hp.add_right hq
  | monomial n z =>
    rw [←Polynomial.C_mul_X_pow_eq_monomial,map_mul,Polynomial.aeval_C,map_pow,
      Polynomial.aeval_X]
    exact Commute.mul_right (Algebra.commutes z (charge c m)).symm ((law.mp h).pow_right n)

theorem time_commutes (h : Commute X H) (t : ℝ) : Commute X (time H t) :=
  (h.smul_right (-Complex.I * (t : ℂ))).exp_right

theorem time_allowed (h : allowed c m H) (t : ℝ) : allowed c m (time H t) :=
  law.mpr (time_commutes (law.mp h) t)

theorem time_unit (adj : Hᴴ = H) (t : ℝ) : (time H t)ᴴ * time H t = 1 := by
  have k : ((-Complex.I * (t : ℂ)) • H)ᴴ = -((-Complex.I * (t : ℂ)) • H) := by
    rw [conjTranspose_smul,adj,←starRingEnd_apply,map_mul,map_neg,Complex.conj_I,
      Complex.conj_ofReal,neg_neg,neg_mul,neg_smul,neg_neg]
  rw [time,←Matrix.exp_conjTranspose,k,
    ←Matrix.exp_add_of_commute _ _ (Commute.refl ((-Complex.I * (t : ℂ)) • H)).neg_left,neg_add_cancel,NormedSpace.exp_zero]

theorem fixed (unit : Uᴴ * U = 1) (h : Commute X U) : change U X = 0 := by
  rw [change,mul_assoc,h.eq,←mul_assoc,unit,one_mul,sub_self]

omit [DecidableEq I] in
theorem change_sub (U X Y : Mat I) : change U (X-Y) = change U X - change U Y := by
  simp only [change,mul_sub,sub_mul]
  abel

omit [DecidableEq I] in
theorem change_sum (U : Mat I) (D : L → Mat I) :
    change U (∑ a, D a) = ∑ a, change U (D a) := by
  simp only [change,Matrix.mul_sum,Matrix.sum_mul,Finset.sum_sub_distrib]

/-- Conservation holds before taking an expectation or selecting a sector. -/
theorem total (h : allowed c m U) (unit : Uᴴ * U = 1) :
    change U (diagonal c) = ∑ a, change U (diagonal (m a)) := by
  have k := fixed unit (law.mp h)
  rw [charge,change_sub,change_sum,sub_eq_zero] at k
  exact k

theorem total_time (h : allowed c m H) (adj : Hᴴ = H) (t : ℝ) :
    change (time H t) (diagonal c) = ∑ a, change (time H t) (diagonal (m a)) :=
  total (time_allowed h t) (time_unit adj t)

/-- For each layer there is a unitary taking its observable to that
    of the reference layer. All such operations respect the motion.
    No choice of a permutation basis is required. -/
structure Layers (m : L → I → ℂ) (H : Mat I) (ref : L) (S : L → Mat I) : Prop where
  unit : ∀ a, (S a)ᴴ * S a = 1
  symmetry : ∀ a, Commute (S a) H
  swap : ∀ a, S a * diagonal (m a) = diagonal (m ref) * S a

variable {ref : L} {S : L → Mat I}

omit [Fintype L] in
theorem layers_time (sym : Layers m H ref S) (t : ℝ) : Layers m (time H t) ref S :=
  ⟨sym.unit,fun a => time_commutes (sym.symmetry a) t,sym.swap⟩

theorem reverse_symmetry {V : Mat I} (unit : Uᴴ * U = 1) (h : Commute V U) :
    Commute V Uᴴ := by
  have r := mul_eq_one_comm.mp unit
  change V * Uᴴ = Uᴴ * V
  calc
    _ = Uᴴ * (U * V) * Uᴴ := by rw [←mul_assoc,unit,one_mul]
    _ = _ := by rw [←h.eq,mul_assoc,mul_assoc,r,mul_one]

theorem intertwine {V : Mat I} (unit : Uᴴ * U = 1) (h : Commute V U)
    (swap : V * X = Y * V) : V * change U X = change U Y * V := by
  rw [change,change,mul_sub,sub_mul,←mul_assoc,←mul_assoc,
    (reverse_symmetry unit h).eq,mul_assoc Uᴴ V X,swap]
  simp only [mul_assoc,h.eq]

theorem sandwich {V : Mat I} (v : Vᴴ * V = 1) (swap : V * X = Y * V) (b : V * B = B) :
    Bᴴ * X * B = Bᴴ * Y * B := by
  have k : Vᴴ * Y * V = X := by
    rw [mul_assoc,←swap,←mul_assoc,v,one_mul]
  calc
    _ = Bᴴ * (Vᴴ * Y * V) * B := by rw [k]
    _ = (V * B)ᴴ * Y * (V * B) := by simp only [conjTranspose_mul,mul_assoc]
    _ = _ := by rw [b]

theorem trace_swap {ρ V : Mat I} (v : Vᴴ * V = 1) (swap : V * X = Y * V)
    (h : Commute V ρ) : (ρ * X).trace = (ρ * Y).trace := by
  have k : Vᴴ * Y * V = X := by
    rw [mul_assoc,←swap,←mul_assoc,v,one_mul]
  rw [←k,←mul_assoc,←mul_assoc,trace_mul_cycle (ρ * Vᴴ) Y V]
  rw [←mul_assoc V ρ,h.eq,mul_assoc ρ V,mul_eq_one_comm.mp v,mul_one]

theorem share_block (h : allowed c m U) (unit : Uᴴ * U = 1)
    (sym : Layers m U ref S) (fix : ∀ a, S a * B = B) :
    Bᴴ * change U (diagonal c) * B =
      Fintype.card L • (Bᴴ * change U (diagonal (m ref)) * B) := by
  have same (a : L) :
      Bᴴ * change U (diagonal (m a)) * B =
        Bᴴ * change U (diagonal (m ref)) * B :=
    sandwich (sym.unit a) (intertwine unit (sym.symmetry a) (sym.swap a)) (fix a)
  rw [total h unit,Matrix.mul_sum,Matrix.sum_mul]
  simp only [same,Finset.sum_const,Finset.card_univ]

theorem share {ρ : Mat I} (h : allowed c m U) (unit : Uᴴ * U = 1)
    (sym : Layers m U ref S) (fix : ∀ a, Commute (S a) ρ) :
    (ρ * change U (diagonal c)).trace =
      (Fintype.card L : ℂ) * (ρ * change U (diagonal (m ref))).trace := by
  have same (a : L) :
      (ρ * change U (diagonal (m a))).trace =
        (ρ * change U (diagonal (m ref))).trace :=
    trace_swap (sym.unit a) (intertwine unit (sym.symmetry a) (sym.swap a)) (fix a)
  rw [total h unit,Matrix.mul_sum,trace_sum]
  simp only [same,Finset.sum_const,Finset.card_univ,nsmul_eq_mul]

theorem share_time {ρ : Mat I} (h : allowed c m H) (adj : Hᴴ = H)
    (sym : Layers m H ref S) (fix : ∀ a, Commute (S a) ρ) (t : ℝ) :
    (ρ * change (time H t) (diagonal c)).trace =
      (Fintype.card L : ℂ) * (ρ * change (time H t) (diagonal (m ref))).trace :=
  share (time_allowed h t) (time_unit adj t) (layers_time sym t) fix

theorem block_time (h : allowed c m H) (adj : Hᴴ = H)
    (sym : Layers m H ref S) (fix : ∀ a, S a * B = B) (t : ℝ) :
    Bᴴ * change (time H t) (diagonal c) * B =
      Fintype.card L • (Bᴴ * change (time H t) (diagonal (m ref)) * B) :=
  share_block (time_allowed h t) (time_unit adj t) (layers_time sym t) fix

/- Sum over an arbitrary finite region, without any metric assumption. -/
variable {V : Type*}

omit [Fintype I] [DecidableEq I] in
theorem region {src : V → I → ℂ} {deficits : V → L → I → ℂ}
    (h : ∀ v, allowed (src v) (deficits v) H) (W : Finset V) :
    allowed (fun i => ∑ v ∈ W, src v i)
      (fun a i => ∑ v ∈ W, deficits v a i) H := by
  intro i j hij
  simp only [←Finset.sum_sub_distrib]
  rw [Finset.sum_comm (s := Finset.univ)]
  exact Finset.sum_congr rfl fun v _ => h v i j hij

/- A concrete marker model. A state records a source address and a
    collection of marker addresses on each layer. A nonzero off-diagonal
    transition must exchange the source with exactly one chosen marker.
    All other marker addresses stay fixed. The remaining entries of the
    state can encode any other data. Self transitions are free. -/
variable {J : Type*} {pos : I → V} {mark : L → J → I → V}

def hops (pos : I → V) (mark : L → J → I → V) (H : Mat I) : Prop :=
  ∀ i j, H i j ≠ 0 → i = j ∨ ∃ a r,
    mark a r i = pos j ∧ mark a r j = pos i ∧
    ∀ b s, (b ≠ a ∨ s ≠ r) → mark b s i = mark b s j

variable [Fintype J]

/-- A test function f can count one vertex, a region or a signed profile.
    base a is the fixed deficit of layer a before including the markers. -/
def tally (mark : L → J → I → V) (base : L → ℂ) (f : V → ℂ) (a : L) (i : I) :=
  base a - ∑ r, f (mark a r i)

omit [Fintype I] [DecidableEq I] in
theorem marker_balance (h : hops pos mark H) (base : L → ℂ) (f : V → ℂ) :
    allowed (fun i => f (pos i)) (tally mark base f) H := by
  intro i j hij
  rcases h i j hij with rfl | ⟨a,r,k,l,keep⟩
  · simp
  rw [Fintype.sum_eq_single a]
  · have diff : tally mark base f a i - tally mark base f a j =
        ∑ s, (f (mark a s j) - f (mark a s i)) := by
      rw [Finset.sum_sub_distrib,tally,tally]
      abel
    rw [diff,Fintype.sum_eq_single r]
    · rw [k,l]
    · intro s hr
      rw [keep a s (.inr hr),sub_self]
  · intro b hb
    have eq : tally mark base f b i = tally mark base f b j := by
      simp only [tally,keep b _ (.inl hb)]
    rw [eq,sub_self]

theorem marker_share {ρ : Mat I} (h : hops pos mark H) (adj : Hᴴ = H)
    (base : L → ℂ) (f : V → ℂ)
    (sym : Layers (tally mark base f) H ref S) (fix : ∀ a, Commute (S a) ρ) (t : ℝ) :
    (ρ * change (time H t) (diagonal (fun i => f (pos i)))).trace =
      (Fintype.card L : ℂ) *
        (ρ * change (time H t) (diagonal (tally mark base f ref))).trace :=
  share_time (marker_balance h base f) adj sym fix t

/- An entrywise version. The physical symmetry may simply relabel
   complete basis states. -/

def relabel (e : I ≃ I) : Mat I := fun i j => if i = e j then 1 else 0

theorem relabel_mul (e : I ≃ I) (X : Mat I) (i j : I) :
    (relabel e * X) (e i) j = X i j := by
  rw [Matrix.mul_apply,Fintype.sum_eq_single i]
  · simp [relabel]
  · intro a h
    simp [relabel,Ne.symm h]

theorem mul_relabel (e : I ≃ I) (X : Mat I) (i j : I) :
    (X * relabel e) i j = X i (e j) := by
  rw [Matrix.mul_apply,Fintype.sum_eq_single (e j)]
  · simp [relabel]
  · intro a h
    simp [relabel,h]

theorem relabel_unit (e : I ≃ I) : (relabel e)ᴴ * relabel e = 1 := by
  ext i j
  rw [mul_relabel,conjTranspose_apply]
  by_cases h : i = j
  · subst j
    simp [relabel]
  · simp [relabel,h,Ne.symm h]

theorem invariant {e : I ≃ I} (h : ∀ i j, X (e i) (e j) = X i j) :
    Commute (relabel e) X := by
  unfold Commute SemiconjBy
  ext i j
  obtain ⟨k,rfl⟩ := e.surjective i
  rw [relabel_mul,mul_relabel,h]

omit [Fintype L] in
theorem from_labels (e : L → I ≃ I)
    (gen : ∀ a i j, H (e a i) (e a j) = H i j)
    (read : ∀ a i, m ref (e a i) = m a i) :
    Layers m H ref (fun a => relabel (e a)) := by
  refine ⟨fun a => relabel_unit _,fun a => invariant (gen a),?_⟩
  intro a
  ext i j
  obtain ⟨k,rfl⟩ := (e a).surjective i
  rw [relabel_mul,mul_relabel,diagonal_apply,diagonal_apply,read]
  simp

theorem share_by_permutation {ρ : Mat I} (h : allowed c m H) (adj : Hᴴ = H)
    (e : L → I ≃ I) (gen : ∀ a i j, H (e a i) (e a j) = H i j)
    (read : ∀ a i, m ref (e a i) = m a i)
    (input : ∀ a i j, ρ (e a i) (e a j) = ρ i j) (t : ℝ) :
    (ρ * change (time H t) (diagonal c)).trace =
      (Fintype.card L : ℂ) * (ρ * change (time H t) (diagonal (m ref))).trace :=
  share_time h adj (from_labels e gen read) (fun a => invariant (input a)) t

variable [DecidableEq V]

def atSite (v w : V) : ℂ := if w=v then 1 else 0

/-- Include fixed contacts in the background degree, then count all
    mobile endpoints arriving at v in this layer. -/
def degree (mark : L → J → I → V) (bg : L → V → ℕ) (v : V) (a : L) (i : I) : ℂ :=
  (bg a v : ℂ) + ∑ r, atSite v (mark a r i)

def deficit (mark : L → J → I → V) (bg : L → V → ℕ) (v : V) (a : L) (i : I) : ℂ :=
  6 - degree mark bg v a i

omit [Fintype I] [DecidableEq I] in
theorem site (h : hops pos mark H) (bg : L → V → ℕ) (v : V) :
    allowed (fun i => atSite v (pos i)) (deficit mark bg v) H := by
  have eq : deficit mark bg v =
      tally mark (fun a => (6:ℂ) - bg a v) (atSite v) := by
    funext a i
    rw [deficit,degree,tally]
    abel
  rw [eq]
  exact marker_balance h _ _

def sourceIn (pos : I → V) (W : Finset V) (i : I) : ℂ :=
  ∑ v ∈ W, atSite v (pos i)

def missingIn (mark : L → J → I → V) (bg : L → V → ℕ) (W : Finset V)
    (a : L) (i : I) : ℂ :=
  ∑ v ∈ W, deficit mark bg v a i

omit [Fintype I] [DecidableEq I] in
theorem site_region (h : hops pos mark H) (bg : L → V → ℕ) (W : Finset V) :
    allowed (sourceIn pos W) (missingIn mark bg W) H :=
  region (site h bg) W

/-- A finite all-time formula. The layer symmetry, preparation and
    generator can all be checked using their entries at t = 0.
    The region W may be as small as a single vertex. -/
theorem region_time {ρ : Mat I} (h : hops pos mark H) (adj : Hᴴ = H)
    (bg : L → V → ℕ) (W : Finset V) (ref : L)
    (e : L → I ≃ I) (gen : ∀ a i j, H (e a i) (e a j) = H i j)
    (read : ∀ a i, missingIn mark bg W ref (e a i) = missingIn mark bg W a i)
    (input : ∀ a i j, ρ (e a i) (e a j) = ρ i j) (t : ℝ) :
    (ρ * change (time H t) (diagonal (sourceIn pos W))).trace =
      (Fintype.card L : ℂ) *
      (ρ * change (time H t) (diagonal (missingIn mark bg W ref))).trace :=
  share_by_permutation (site_region h bg W) adj e gen read input t

end
end Balance354
#print axioms Balance354.charge_diag
#print axioms Balance354.entry_iff
#print axioms Balance354.law
#print axioms Balance354.products
#print axioms Balance354.polynomial
#print axioms Balance354.time_commutes
#print axioms Balance354.time_allowed
#print axioms Balance354.time_unit
#print axioms Balance354.fixed
#print axioms Balance354.change_sub
#print axioms Balance354.change_sum
#print axioms Balance354.total
#print axioms Balance354.total_time
#print axioms Balance354.layers_time
#print axioms Balance354.reverse_symmetry
#print axioms Balance354.intertwine
#print axioms Balance354.sandwich
#print axioms Balance354.trace_swap
#print axioms Balance354.share_block
#print axioms Balance354.share
#print axioms Balance354.share_time
#print axioms Balance354.block_time
#print axioms Balance354.region
#print axioms Balance354.marker_balance
#print axioms Balance354.marker_share
#print axioms Balance354.relabel_mul
#print axioms Balance354.mul_relabel
#print axioms Balance354.relabel_unit
#print axioms Balance354.invariant
#print axioms Balance354.from_labels
#print axioms Balance354.share_by_permutation
#print axioms Balance354.site
#print axioms Balance354.site_region
#print axioms Balance354.region_time
