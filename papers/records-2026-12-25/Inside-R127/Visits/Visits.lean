import Mathlib.Analysis.InnerProductSpace.Orthonormal
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

namespace Visits
open Finset Module
open scoped InnerProductSpace
noncomputable section

/- The register includes all storage that persists between visits.
   Perfect reading makes different labels orthogonal. Only constant
   input histories are needed to prove the dimension lower bound. -/
section Exact
variable {E α β : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
variable {N : ℕ} {b : β → E} {U : α → E →ₗᵢ[ℂ] E}

def track (b : β → E) (U : α → E →ₗᵢ[ℂ] E) (a : α) : ℕ → β → E
  | 0 => b
  | n+1 => fun i => U a (track b U a n i)

def readBlank (b : β → E) (U : α → E →ₗᵢ[ℂ] E) (N : ℕ) :=
  ∀ a n, 0 < n → n ≤ N → ∀ i j, ⟪b i, track b U a n j⟫_ℂ = 0

def readLabel (b : β → E) (U : α → E →ₗᵢ[ℂ] E) (N : ℕ) :=
  ∀ a c, a ≠ c → ∀ n m, 0 < n → n ≤ N → 0 < m → m ≤ N →
  ∀ i j, ⟪track b U a n i,track b U c m j⟫_ℂ = 0

theorem shift (a : α) (n l : ℕ) (i j : β) :
    ⟪track b U a n i, track b U a (n+l) j⟫_ℂ = ⟪b i,track b U a l j⟫_ℂ := by
  induction n with
  | zero => simp [track]
  | succ n ih =>
    rw [Nat.succ_add, track, track, LinearIsometry.inner_map_map, ih]

theorem same_label (h : readBlank b U N)
    (a : α) (n m : ℕ) (le : n < m) (ok : m ≤ N) (i j : β) :
    ⟪track b U a n i,track b U a m j⟫_ℂ = 0 := by
  obtain ⟨l,hl⟩ := Nat.exists_eq_add_of_le le.le
  rw [hl, shift]
  exact h a l (by omega) (by omega) i j

def atSlot (b : β → E) (U : α → E →ₗᵢ[ℂ] E) :
    Option (α × Fin N) → β → E
  | none => b
  | some (a,k) => track b U a (k.val+1)

theorem diagonal (s : Option (α × Fin N)) (i j : β) :
    ⟪atSlot b U s i,atSlot b U s j⟫_ℂ = ⟪b i,b j⟫_ℂ := by
  rcases s with _ | ⟨a,k⟩
  · rfl
  · exact shift a (k.val+1) 0 i j

theorem separate (h : readBlank b U N) (g : readLabel b U N)
    (s t : Option (α × Fin N)) (ne : s ≠ t) (i j : β) :
    ⟪atSlot b U s i,atSlot b U t j⟫_ℂ = 0 := by
  rcases s with _ | ⟨a,k⟩ <;> rcases t with _ | ⟨c,l⟩
  · exact False.elim (ne rfl)
  · exact h c _ (by omega) l.isLt i j
  · rw [← inner_conj_symm]
    simp only [atSlot,h a (k.val+1) (by omega) k.isLt j i,map_zero]
  · by_cases ha : a = c
    · subst c
      by_cases hl : k.val < l.val
      · exact same_label h a _ _ (Nat.succ_lt_succ hl) l.isLt i j
      · have ll : l.val < k.val := by
          by_contra hp
          have eq : k = l := Fin.ext (by omega)
          exact ne (by rw [eq])
        rw [← inner_conj_symm]
        simp only [atSlot,same_label h a _ _ (Nat.succ_lt_succ ll) k.isLt j i,map_zero]
    · exact g a c ha _ _ (Nat.succ_pos _) k.isLt (Nat.succ_pos _) l.isLt i j

theorem family (hb : Orthonormal ℂ b) (h : readBlank b U N)
    (g : readLabel b U N) :
    Orthonormal ℂ (fun p : Option (α × Fin N) × β => atSlot b U p.1 p.2) := by
  classical
  apply orthonormal_iff_ite.mpr
  rintro ⟨s,i⟩ ⟨t,j⟩
  by_cases eq : s = t
  · subst t
    simp only [diagonal,orthonormal_iff_ite.mp hb,Prod.mk.injEq,true_and]
  · simp only [separate h g s t eq i j,Prod.mk.injEq,eq,false_and,ite_false]

theorem register_bound [FiniteDimensional ℂ E] [Fintype α] [Fintype β]
    (hb : Orthonormal ℂ b) (h : readBlank b U N) (g : readLabel b U N) :
    (Fintype.card α * N + 1) * Fintype.card β ≤ finrank ℂ E := by
  simpa only [Fintype.card_prod,Fintype.card_option,Fintype.card_fin] using
    (family hb h g).linearIndependent.fintype_card_le_finrank

end Exact

/- A total permutation for each label. Rotate all age chains and then
   swap the blank with the first slot of the visiting label. -/
section Construction
variable {α : Type*} [DecidableEq α] {n : ℕ}
abbrev Memory (α : Type*) (n : ℕ) := Option (α × Fin (n+1))

def write (n : ℕ) (a : α) : Equiv.Perm (Memory α n) :=
  (Equiv.optionCongr (Equiv.prodCongr (Equiv.refl α) (finRotate (n+1)))).trans
    (Equiv.swap none (some (a,0)))

theorem fresh (a : α) : write n a none = some (a,0) := by
  simp [write]

theorem advance (a c : α) (k : ℕ) (hk : k < n) :
    write n c (some (a,⟨k,by omega⟩)) = some (a,⟨k+1,by omega⟩) := by
  change Equiv.swap none (some (c,(0 : Fin (n+1))))
    (some (a,(finRotate (n+1)) ⟨k,by omega⟩)) = _
  rw [finRotate_of_lt hk]
  apply Equiv.swap_apply_of_ne_of_ne
  · simp
  · intro bad
    have eq := congrArg Fin.val (Prod.mk.inj (Option.some.inj bad)).2
    simp at eq

theorem wrap (a : α) :
    write n a (some (a,Fin.last n)) = none := by
  change Equiv.swap none (some (a,(0 : Fin (n+1))))
    (some (a,(finRotate (n+1)) (Fin.last n))) = _
  rw [finRotate_last, Equiv.swap_apply_right]

def run (n : ℕ) (s : Memory α n) (w : List α) :=
  w.foldl (fun r x => write n x r) s

theorem arbitrary_suffix (a : α) (w : List α) (k : ℕ)
    (ok : k + w.length ≤ n) :
    run n (some (a,⟨k,by omega⟩)) w = some (a,⟨k+w.length,by omega⟩) := by
  induction w generalizing k with
  | nil => rfl
  | cons c w ih =>
    rw [List.length_cons] at ok
    change run n (write n c (some (a,⟨k,by omega⟩))) w = _
    rw [advance a c k (by omega), ih (k+1) (by omega)]
    simp only [List.length_cons]
    simp only [Option.some.injEq, Prod.mk.injEq, true_and]
    apply Fin.ext
    simp only
    omega

theorem records_first (a : α) (w : List α) (ok : w.length ≤ n) :
    run n none (a::w) = some (a,⟨w.length,by omega⟩) := by
  change run n (write n a none) w = _
  rw [fresh]
  have q := arbitrary_suffix (n:=n) a w 0 (by omega)
  simp only [Nat.zero_add] at q
  exact q

omit [DecidableEq α] in
theorem memory_size [Fintype α] (n : ℕ) :
    Fintype.card (Memory α n) = Fintype.card α * (n+1) + 1 := by
  simp [Memory]

end Construction

/- Arbitrarily changing inputs. In the application H is the real
   Hilbert space of tuples of Hermitian matrices, Frobenius norm. -/
section Average
variable {H α : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]
variable [Fintype α]
def size (α : Type*) [Fintype α] := (Fintype.card α : ℝ)

def signal (V : α → H →ₗᵢ[ℝ] H) (B : α → H) (F : H) :=
  ∑ a, ⟪B a,V a F⟫_ℝ

theorem dissipation (V : α → H →ₗᵢ[ℝ] H) (F G : H)
    (h : ∑ a, V a F = size α • G) :
    ∑ a, ‖V a F - G‖^2 = size α * (‖F‖^2 - ‖G‖^2) := by
  simp_rw [norm_sub_sq_real, LinearIsometry.norm_map]
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← sum_inner, h,real_inner_smul_left,
      real_inner_self_eq_norm_sq, sum_const, sum_const, card_univ, nsmul_eq_mul, nsmul_eq_mul]
  unfold size
  ring

theorem centered (V : α → H →ₗᵢ[ℝ] H) (B : α → H) (F G : H)
    (zero : ∑ a, B a = 0) :
    ∑ a, ⟪B a,V a F - G⟫_ℝ = signal V B F := by
  simp_rw [inner_sub_right]
  rw [sum_sub_distrib, ← sum_inner, zero, inner_zero_left, sub_zero]
  rfl

theorem tangent (u v : H) (k : ℝ) :
    2 * k * ⟪u,v⟫_ℝ - k^2 * ‖u‖^2 ≤ ‖v‖^2 := by
  have h := sq_nonneg ‖v - k • u‖
  rw [norm_sub_sq_real, real_inner_smul_right,real_inner_comm u v,
    norm_smul,mul_pow,Real.norm_eq_abs,sq_abs] at h
  linarith

theorem loss (V : α → H →ₗᵢ[ℝ] H) (B : α → H) (F G : H) (k : ℝ)
    (h : ∑ a, V a F = size α • G) (zero : ∑ a, B a = 0) :
    2*k*signal V B F - k^2 * ∑ a, ‖B a‖^2 ≤ size α * (‖F‖^2 - ‖G‖^2) := by
  have a := sum_le_sum (s:=univ) (fun i _ => tangent (B i) (V i F-G) k)
  rw [sum_sub_distrib, ← mul_sum, ← mul_sum, centered V B F G zero, dissipation V F G h] at a
  exact a

/- Allow irreversible maps by keeping the actual excess of the sum
   of squared norms. This is applied to adjoints of quantum channels. -/
theorem spread (x : α → H) (G : H) (h : ∑ a, x a = size α • G) :
    ∑ a, ‖x a-G‖^2 = (∑ a, ‖x a‖^2) - size α * ‖G‖^2 := by
  simp_rw [norm_sub_sq_real]
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← sum_inner, h,
      real_inner_smul_left,real_inner_self_eq_norm_sq,sum_const,card_univ,nsmul_eq_mul]
  unfold size
  ring

theorem allowance (x B : α → H) (F G : H) (r c δ : ℝ)
    (h : ∑ a, x a = size α • G) (zero : ∑ a, B a = 0)
    (normB : ∑ a, ‖B a‖^2 = (size α - 1) * r)
    (score : ∑ a, ⟪B a,x a⟫_ℝ = (size α - 1)*r*c)
    (budget : ∑ a, ‖x a‖^2 ≤ size α * ‖F‖^2 + (size α - 1)*δ) :
    (size α - 1)*r*c^2 ≤ size α * (‖F‖^2-‖G‖^2) + (size α - 1)*δ := by
  have a := sum_le_sum (s:=univ) (fun i _ => tangent (B i) (x i-G) c)
  rw [sum_sub_distrib, ← mul_sum, ← mul_sum, normB,spread x G h] at a
  simp_rw [inner_sub_right] at a
  rw [sum_sub_distrib, ← sum_inner,zero,inner_zero_left,sub_zero,score] at a
  linarith

theorem series_bound (x : ℕ → α → H) (B : α → H) (F : ℕ → H)
    (r d δ : ℝ) (c : ℕ → ℝ) (N : ℕ) (many : 1 < size α)
    (zero : ∑ a, B a = 0) (normB : ∑ a, ‖B a‖^2 = (size α-1)*r)
    (step : ∀ t, ∑ a, x t a = size α • F (t+1))
    (score : ∀ t, ∑ a, ⟪B a,x t a⟫_ℝ = (size α-1)*r*c t)
    (initial : size α * ‖F 0‖^2 ≤ (size α-1)*(d-r))
    (budget : ∀ t, ∑ a, ‖x t a‖^2 ≤ size α * ‖F t‖^2 + (size α-1)*δ) :
    r * ∑ t ∈ range N, (c t)^2 ≤ d-r+N*δ := by
  have a := sum_le_sum (s:=range N) (fun t _ => allowance (x t) B (F t) (F (t+1))
    r (c t) δ (step t) zero normB (score t) (budget t))
  rw [← mul_sum, sum_add_distrib, ← mul_sum, sum_range_sub' (fun t => ‖F t‖^2),
      sum_const,card_range,nsmul_eq_mul] at a
  apply le_of_mul_le_mul_left _ (sub_pos.mpr many)
  linarith only [a,initial,mul_nonneg (show 0 ≤ size α by linarith) (sq_nonneg ‖F N‖)]

theorem reversible (V : α → H →ₗᵢ[ℝ] H) (B : α → H) (F : ℕ → H)
    (r d : ℝ) (c : ℕ → ℝ) (N : ℕ) (many : 1 < size α)
    (zero : ∑ a, B a = 0) (normB : ∑ a, ‖B a‖^2 = (size α-1)*r)
    (step : ∀ t, ∑ a, V a (F t) = size α • F (t+1))
    (score : ∀ t, signal V B (F t) = (size α-1)*r*c t)
    (initial : size α * ‖F 0‖^2 ≤ (size α-1)*(d-r)) :
    r * ∑ t ∈ range N, (c t)^2 ≤ d-r := by
  have g (t : ℕ) : ∑ a, ‖V a (F t)‖^2 ≤ size α * ‖F t‖^2 + (size α-1)*0 := by
    simp [size]
  simpa using series_bound (fun t a => V a (F t)) B F r d 0 c N many
    zero normB step score initial g

theorem average (c : ℕ → ℝ) (N : ℕ) (r d δ mean : ℝ)
    (hr : 0 ≤ r) (eq : ∑ t ∈ range N, c t = N*mean)
    (bound : r * ∑ t ∈ range N, (c t)^2 ≤ d-r+N*δ) :
    r * N * mean^2 ≤ d-r+N*δ := by
  have h := sum_nonneg (s:=range N) (fun t _ => sq_nonneg (c t-mean))
  simp_rw [sub_sq] at h
  rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, ← mul_sum, eq,
      sum_const,card_range,nsmul_eq_mul] at h
  linarith only [mul_nonneg hr h,bound]

theorem threshold (r d δ mean : ℝ) (N : ℕ)
    (h : r * N * mean^2 ≤ d-r+N*δ) : N*(r*mean^2-δ) ≤ d-r := by
  linarith

theorem thousand_binary :
    ∀ d : ℕ, (1000:ℝ)*((2*(9/10)-1)^2-0) ≤ (d:ℝ)-1 → 641 ≤ d := by
  intro d h
  have : (641:ℝ) ≤ d := by linarith
  exact_mod_cast this
end Average

/- Further reductions. An error-free-on-declaration device whose only
   erasure is the one-dimensional blank cannot economize by sometimes
   declining to answer. A common final operation preserves the overlap
   with that blank. -/
section Additional

theorem blank_contraction {x y p q : ℝ}
    (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hp : p < 1) (hq : q < 1)
    (a : x ≤ y*p) (b : y ≤ x*q) : x = 0 ∧ y = 0 := by
  have c : x ≤ y := a.trans (by nlinarith)
  have d : y ≤ x := b.trans (by nlinarith)
  have m := le_antisymm c d
  constructor
  · nlinarith
  · nlinarith

theorem blank_erasure {x y p : ℝ}
    (h : x = y * p) (zero : y = 0) : x = 0 := by
  rw [h,zero,zero_mul]

theorem blank_complement {x y : ℝ}
    (h : x^2 + y^2 = 1) (small : x^2 < 1) : y ≠ 0 := by
  intro k
  rw [k] at h
  nlinarith

/- For a nonunital channel Γ use the positive part of Γ(I)-I.
   Values g are diagonal entries of the sum of centered squared effects
   in that eigenbasis. -/

theorem positive_part {ι : Type*} (s : Finset ι) (v g : ι → ℝ) (c : ℝ)
    (hg : ∀ i ∈ s, 0 ≤ g i) (cap : ∀ i ∈ s, g i ≤ c) :
    ∑ i ∈ s, v i * g i ≤ (∑ i ∈ s, max (v i) 0) * c := by
  rw [sum_mul]
  exact sum_le_sum (fun i hi => mul_le_mul (le_max_left _ _) (cap i hi) (hg i hi)
    (le_max_right _ _))

theorem square_center {ι : Type*} (s : Finset ι) (Y : ι → ℝ) (m : ℝ)
    (mean : ∑ i ∈ s, Y i = s.card * m) :
    ∑ i ∈ s, (Y i-m)^2 = (∑ i ∈ s, (Y i)^2) - s.card * m^2 := by
  simp_rw [sub_sq]
  rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, ← mul_sum, mean,
      sum_const,nsmul_eq_mul]
  ring

theorem indefinite {r d δ c : ℝ}
    (h : ∀ N : ℕ, N*(r*c^2-δ) ≤ d-r) :
    r*c^2 ≤ δ := by
  by_contra! bad
  have hp : 0 < r*c^2-δ := sub_pos.mpr bad
  obtain ⟨n,hn⟩ := exists_nat_gt ((d-r)/(r*c^2-δ))
  exact (not_lt_of_ge (h n)) ((div_lt_iff₀ hp).mp hn)

/- For one undifferentiated mark the Cesaro return probability is the
   collision probability of the occupied eigenphases. -/
theorem collision (s : Finset ℕ) (w : ℕ → ℝ) (h : ∑ i ∈ s, w i = 1) :
    1 ≤ s.card * ∑ i ∈ s, w i ^ 2 := by
  have q := Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul s
    (f := fun _ => (1:ℝ)) (g := fun i => w i ^ 2) (r := w)
    (fun _ _ => zero_le_one) (fun i _ => sq_nonneg _)
    (fun _ _ => by rw [one_mul])
  simpa [h] using q
end Additional

/- Exact open memory. t(k) is the dimension of the cumulative
   marked support through k visits of one repeated letter.
   The rank loss bound for the image of a support projection is the
   trace hypothesis below. -/
section Channels
theorem dimension_step {r a b m : ℕ} {δ : ℝ}
    (image : (r:ℝ) + a ≤ b + δ) (floor : δ < m + (1:ℝ)) :
    a + (r - m) ≤ max a b := by
  have h : r + a ≤ b + m := by
    have k : (r:ℝ) + a < b + (m:ℝ) + 1 := by linarith
    have l : r + a < b + m + 1 := by exact_mod_cast k
    omega
  omega

theorem growth (t : ℕ → ℕ) (r m : ℕ) (δ : ℝ)
    (floor : δ < m + (1:ℝ)) (N : ℕ)
    (inc : ∀ k, k < N → t k ≤ t (k+1))
    (image : ∀ k, k < N → (r:ℝ) + t k ≤ t (k+1) + δ) :
    N * (r - m) ≤ t N := by
  induction N with
  | zero => simp
  | succ N ih =>
    have before := ih (fun k h => inc k (by omega)) (fun k h => image k (by omega))
    have step := dimension_step (image N (by omega)) floor
    rw [max_eq_right (inc N (by omega))] at step
    rw [Nat.succ_mul]
    omega

theorem total_memory {α : Type*} [Fintype α] (d r N : ℕ)
    (m : α → ℕ) (δ : α → ℝ) (t : α → ℕ → ℕ)
    (floor : ∀ a, δ a < m a + (1:ℝ))
    (inc : ∀ a k, k < N → t a k ≤ t a (k+1))
    (image : ∀ a k, k < N → (r:ℝ) + t a k ≤ t a (k+1) + δ a)
    (nonempty : ∀ a, 1 ≤ t a N)
    (disjoint : r + ∑ a, t a N ≤ d) :
    r + ∑ a, max 1 (N * (r - m a)) ≤ d := by
  apply le_trans _ disjoint
  exact Nat.add_le_add_left (sum_le_sum fun a _ => max_le (nonempty a)
    (growth (t a) r (m a) (δ a) (floor a) N (inc a) (image a))) _
end Channels

end
end Visits

#print axioms Visits.shift
#print axioms Visits.same_label
#print axioms Visits.diagonal
#print axioms Visits.separate
#print axioms Visits.family
#print axioms Visits.register_bound
#print axioms Visits.fresh
#print axioms Visits.advance
#print axioms Visits.wrap
#print axioms Visits.arbitrary_suffix
#print axioms Visits.records_first
#print axioms Visits.memory_size
#print axioms Visits.dissipation
#print axioms Visits.centered
#print axioms Visits.tangent
#print axioms Visits.loss
#print axioms Visits.spread
#print axioms Visits.allowance
#print axioms Visits.series_bound
#print axioms Visits.reversible
#print axioms Visits.average
#print axioms Visits.threshold
#print axioms Visits.thousand_binary
#print axioms Visits.blank_contraction
#print axioms Visits.blank_erasure
#print axioms Visits.blank_complement
#print axioms Visits.positive_part
#print axioms Visits.square_center
#print axioms Visits.indefinite
#print axioms Visits.collision
#print axioms Visits.dimension_step
#print axioms Visits.growth
#print axioms Visits.total_memory
