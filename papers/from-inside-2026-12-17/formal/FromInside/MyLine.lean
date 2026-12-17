import FromInside.Moment

/-!
# What can be asked on my own line

`Moment.lean` left one link open: that what can be asked of me while one note lasts is as good as what can be asked in the ball of that note. Here is the exact rule.

* Whatever leaves all my questions alone is *hidden* from me. What I can ask is all that is the same under what is hidden (`what_I_can_ask`). So my line asks the whole ball exactly if nothing hidden touches the ball (`the_last_link`).
* If something is left out, there are two different worlds that answer alike to all that I can ask, and only then (`nothing_left_out_iff_no_twins`).
* Whoever is alike on both sides, in a web that is alike on both sides, never learns left from right, however long the note (`alike_on_both_sides`).
* In a finite room waiting helps only so long: after so many ticks as the room has kinds of question, nothing more comes (`waiting_helps_only_so_long`).

The first is the double commutant theorem of von Neumann (1930) in a finite room. That lack of symmetry is what it takes to reach everything is well known for quantum systems (Zeier and Schulte-Herbrueggen, 2011, 1012.5256), and so is steering a long chain from one small end (Burgarth and others, 2009, 0905.3373). The reading, a looker with a note and a ball, is ours.
-/

open Matrix
open scoped ComplexOrder

namespace InsideKernel.MyLine

variable {n : Type*} [Fintype n] [DecidableEq n]

/-- All that can be made out of these questions: one after another, added, and turned back. -/
def Asked (Q : Set (Matrix n n ℂ)) : StarSubalgebra ℂ (Matrix n n ℂ) := StarAlgebra.adjoin ℂ Q

/-- What is hidden from these questions: whatever leaves each of them alone. -/
def Hidden (Q : Set (Matrix n n ℂ)) : StarSubalgebra ℂ (Matrix n n ℂ) := StarSubalgebra.centralizer ℂ Q

/-- The questions that I can ask at my own place in the ticks `0, …, k` of a note. -/
def Line (tick : Matrix n n ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (Q : Set (Matrix n n ℂ)) (k : ℕ) : Set (Matrix n n ℂ) := {x | ∃ t ≤ k, ∃ q ∈ Q, x = tick^[t] q}

/-- Everything is a part that can be asked, and a rest that no such question sees. -/
theorem a_part_and_a_rest (A : StarSubalgebra ℂ (Matrix n n ℂ)) (y : Matrix n n ℂ) : ∃ v ∈ A, ∀ a ∈ A, trace (star a * (y - v)) = 0 := by
  let e : Matrix n n ℂ →ₗ[ℂ] EuclideanSpace ℂ (n × n) := { toFun := fun y => WithLp.toLp 2 fun p => y p.1 p.2, map_add' := fun _ _ => rfl, map_smul' := fun _ _ => rfl }
  obtain ⟨_, ⟨v, hv, rfl⟩, z, hz, e1⟩ := (A.toSubalgebra.toSubmodule.map e).exists_add_mem_mem_orthogonal (e y)
  refine ⟨v, hv, fun a ha => ?_⟩
  have h0 := (Submodule.mem_orthogonal _ z).mp hz (e a) ⟨a, ha, rfl⟩
  have hz' : z = e (y - v) := by rw [map_sub, e1, add_sub_cancel_left]
  rw [hz', PiLp.inner_apply, Fintype.sum_prod_type_right] at h0
  rw [← h0, trace]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [diag_apply, Matrix.mul_apply]
  refine Finset.sum_congr rfl fun j _ => ?_
  change star (a j i) * (y - v) j i = (y - v) j i * star (a j i)
  exact mul_comm _ _

/-- The part is the only one. -/
theorem only_one_part {A : StarSubalgebra ℂ (Matrix n n ℂ)} {y v w : Matrix n n ℂ} (hv : v ∈ A) (hw : w ∈ A) (v0 : ∀ a ∈ A, trace (star a * (y - v)) = 0) (w0 : ∀ a ∈ A, trace (star a * (y - w)) = 0) : v = w := by
  have h := v0 (v - w) (A.sub_mem hv hw)
  have k := w0 (v - w) (A.sub_mem hv hw)
  have : trace (star (v - w) * (v - w)) = 0 := by
    have e : star (v - w) * (v - w) = star (v - w) * (y - w) - star (v - w) * (y - v) := by rw [← mul_sub]; congr 1; abel
    rw [e, trace_sub, h, k, sub_zero]
  exact sub_eq_zero.mp (trace_conjTranspose_mul_self_eq_zero_iff.mp this)

/-- **What is the same under all that is hidden can be asked.** (Von Neumann's double commutant, in a finite room.) -/
theorem can_be_asked (A : StarSubalgebra ℂ (Matrix n n ℂ)) (x : Matrix n n ℂ) (hx : ∀ h : Matrix n n ℂ, (∀ a ∈ A, a * h = h * a) → x * h = h * x) : x ∈ A := by
  choose p pA p0 using a_part_and_a_rest A
  have only : ∀ {y v}, v ∈ A → (∀ a ∈ A, trace (star a * (y - v)) = 0) → p y = v := fun hv h => only_one_part (pA _) hv (p0 _) h
  let P : Matrix n n ℂ →ₗ[ℂ] Matrix n n ℂ :=
    { toFun := p
      map_add' := fun y z => only (A.add_mem (pA y) (pA z)) fun a ha => by
        rw [show y + z - (p y + p z) = (y - p y) + (z - p z) by abel, mul_add, trace_add, p0 y a ha, p0 z a ha, add_zero]
      map_smul' := fun c y => only (A.smul_mem (pA y) c) fun a ha => by
        rw [RingHom.id_apply, ← smul_sub, mul_smul_comm, trace_smul, p0 y a ha, smul_zero] }
  have Pa : ∀ a ∈ A, ∀ y, P (a * y) = a * P y := fun a ha y => only (A.mul_mem ha (pA y)) fun b hb => by
    have := p0 y (star a * b) (mul_mem (star_mem ha) hb : star a * b ∈ A)
    rwa [star_mul, star_star, mul_assoc, mul_sub] at this
  let T : n → n → Matrix n n ℂ := fun k l => of fun i j => P (single j k 1) i l
  have left : ∀ (y : Matrix n n ℂ) k l i j, (y * T k l) i j = (y * P (single j k 1)) i l := fun y k l i j => by simp [T, Matrix.mul_apply]
  have right : ∀ (y : Matrix n n ℂ) k l i j, (T k l * y) i j = P (y * single j k 1) i l := fun y k l i j => by
    have e : y * single j k 1 = ∑ m, y m j • single m k (1 : ℂ) := by
      ext a b
      rw [Matrix.sum_apply, Matrix.mul_apply, Finset.sum_eq_single j (fun c _ hc => by rw [single_apply_of_row_ne hc.symm, mul_zero]) (by simp),
        Finset.sum_eq_single a (fun c _ hc => by rw [Matrix.smul_apply, single_apply_of_row_ne hc, smul_zero]) (by simp), Matrix.smul_apply, smul_eq_mul]
      congr 1; simp [single_apply]
    rw [e, map_sum, Matrix.sum_apply, Matrix.mul_apply]
    refine Finset.sum_congr rfl fun m _ => ?_
    rw [map_smul, Matrix.smul_apply, smul_eq_mul, mul_comm]; rfl
  have xP : ∀ j k, P (x * single j k 1) = x * P (single j k 1) := fun j k => by
    ext i l
    have := congrFun (congrFun (hx (T k l) fun a ha => by ext i j; rw [left, right, Pa a ha]) i) j
    rw [left, right] at this; exact this.symm
  have one : (1 : Matrix n n ℂ) = ∑ j, single j j 1 := by
    ext a b
    rw [Matrix.sum_apply, Finset.sum_eq_single a (fun c _ hc => by rw [single_apply_of_row_ne hc]) (by simp)]
    simp [single_apply, Matrix.one_apply]
  have : P x = x := by
    calc P x = P (x * ∑ j, single j j 1) := by rw [← one, mul_one]
      _ = x * P (∑ j, single j j 1) := by rw [Finset.mul_sum, map_sum, map_sum, Finset.mul_sum]; exact Finset.sum_congr rfl fun j _ => xP j j
      _ = x := by rw [← one, show P 1 = 1 from only A.one_mem fun a _ => by rw [sub_self, mul_zero, trace_zero], mul_one]
  rw [← this]; exact pA x

/-- What is hidden from the questions is hidden from all that can be made out of them. -/
theorem hidden_from_all {Q : Set (Matrix n n ℂ)} {h : Matrix n n ℂ} (hh : h ∈ Hidden Q) {a : Matrix n n ℂ} (ha : a ∈ Asked Q) : a * h = h * a := by
  have := StarAlgebra.adjoin_le_centralizer_centralizer ℂ Q ha
  exact ((StarSubalgebra.mem_centralizer_iff ℂ).mp this h hh).1.symm

/-- **What I can ask is all that is the same under what is hidden from me.** -/
theorem what_I_can_ask (Q : Set (Matrix n n ℂ)) (x : Matrix n n ℂ) : x ∈ Asked Q ↔ ∀ h ∈ Hidden Q, x * h = h * x := by
  refine ⟨fun hx h hh => hidden_from_all hh hx, fun hx => can_be_asked _ x fun h c => hx h ?_⟩
  refine (StarSubalgebra.mem_centralizer_iff ℂ).mpr fun q hq => ?_
  have hq' : q ∈ Asked Q := StarAlgebra.subset_adjoin ℂ Q hq
  exact ⟨c q hq', c _ (star_mem hq')⟩

/-- **The last link, exactly.** Let all my questions lie in the ball `B`. Then they make up the whole ball if and only if nothing that is hidden from me touches the ball. -/
theorem the_last_link {Q : Set (Matrix n n ℂ)} {B : StarSubalgebra ℂ (Matrix n n ℂ)} (inside : Q ⊆ B) : Asked Q = B ↔ ∀ h ∈ Hidden Q, ∀ b ∈ B, b * h = h * b :=
  ⟨fun e _ hh _ hb => hidden_from_all hh (e ▸ hb), fun c => le_antisymm (StarAlgebra.adjoin_le inside) fun b hb => (what_I_can_ask Q b).mpr fun h hh => c h hh b hb⟩

/-- If the ball is all there is: everything can be asked if and only if only the trivial is hidden. -/
theorem nothing_hidden_iff (Q : Set (Matrix n n ℂ)) : Asked Q = ⊤ ↔ ∀ h ∈ Hidden Q, ∃ c : ℂ, h = c • (1 : Matrix n n ℂ) := by
  rw [the_last_link (B := ⊤) fun _ _ => trivial]
  refine forall₂_congr fun h _ => ⟨fun c => ?_, fun ⟨c, hc⟩ b _ => by rw [hc, mul_smul_comm, smul_mul_assoc, mul_one, one_mul]⟩
  have := (Algebra.IsCentral.mem_center_iff ℂ).mp (Subalgebra.mem_center_iff.mpr fun b => c b trivial)
  obtain ⟨z, hz⟩ := this
  exact ⟨z, by rw [hz, Algebra.algebraMap_eq_smul_one]⟩

/-- **Twins.** Everything can be asked if and only if no two different worlds answer alike to all that I can ask. -/
theorem nothing_left_out_iff_no_twins (A : StarSubalgebra ℂ (Matrix n n ℂ)) : A = ⊤ ↔ ∀ ρ σ : Matrix n n ℂ, ρ.PosSemidef → σ.PosSemidef → trace ρ = 1 → trace σ = 1 → (∀ a ∈ A, trace (a * ρ) = trace (a * σ)) → ρ = σ := by
  constructor
  · rintro rfl ρ σ - - - - h
    have := h (star (ρ - σ)) trivial
    rw [← sub_eq_zero, ← trace_sub, ← mul_sub] at this
    exact sub_eq_zero.mp (trace_conjTranspose_mul_self_eq_zero_iff.mp this)
  · intro twins
    by_contra ne
    obtain ⟨y, hy⟩ : ∃ y, y ∉ A := by by_contra h; push Not at h; exact ne (top_le_iff.mp fun y _ => h y)
    obtain ⟨v, hv, h0⟩ := a_part_and_a_rest A y
    set w := y - v with hw
    have w0 : w ≠ 0 := fun h => hy (by rw [sub_eq_zero.mp (hw.symm.trans h)]; exact hv)
    have wA : ∀ a ∈ A, trace (a * w) = 0 := fun a ha => by simpa using h0 _ (star_mem ha)
    have sA : ∀ a ∈ A, trace (a * star w) = 0 := fun a ha => by
      have e : a * star w = (w * star a)ᴴ := by rw [conjTranspose_mul, star_eq_conjTranspose, star_eq_conjTranspose, conjTranspose_conjTranspose]
      rw [e, trace_conjTranspose, trace_mul_comm, wA _ (star_mem ha), star_zero]
    obtain ⟨z, zs, z0, zA⟩ : ∃ z : Matrix n n ℂ, star z = z ∧ z ≠ 0 ∧ ∀ a ∈ A, trace (a * z) = 0 := by
      by_cases h : w + star w = 0
      · refine ⟨Complex.I • w, ?_, smul_ne_zero Complex.I_ne_zero w0, fun a ha => by rw [mul_smul_comm, trace_smul, wA a ha, smul_zero]⟩
        rw [star_smul, show star w = -w from (neg_eq_of_add_eq_zero_right h).symm]; simp
      · exact ⟨w + star w, by rw [star_add, star_star, add_comm], h, fun a ha => by rw [mul_add, trace_add, wA a ha, sA a ha, add_zero]⟩
    have tz : trace z = 0 := by simpa using zA 1 A.one_mem
    have pos : ∀ u : Matrix n n ℂ, star u = u → (u * u).PosSemidef := fun u hu => by
      have := posSemidef_conjTranspose_mul_self u; rwa [← star_eq_conjTranspose, hu] at this
    have s1 : star (1 + z) = 1 + z := by rw [star_add, star_one, zs]
    have s2 : star (1 - z) = 1 - z := by rw [star_sub, star_one, zs]
    have d : (1 + z) * (1 + z) - (1 - z) * (1 - z) = (4 : ℂ) • z := by
      rw [show (4 : ℂ) • z = z + z + z + z by module]; noncomm_ring
    have t : trace ((1 + z) * (1 + z)) = trace ((1 - z) * (1 - z)) := by rw [← sub_eq_zero, ← trace_sub, d, trace_smul, tz, smul_zero]
    set r := trace ((1 + z) * (1 + z)) with hr
    have r0 : r ≠ 0 := fun h => by
      have h1 : 1 + z = 0 := trace_conjTranspose_mul_self_eq_zero_iff.mp (by rw [← star_eq_conjTranspose, s1]; exact h)
      have h2 : z = -1 := by rw [← sub_eq_zero, sub_neg_eq_add, add_comm]; exact h1
      rw [h2, trace_neg, trace_one, neg_eq_zero, Nat.cast_eq_zero, Fintype.card_eq_zero_iff] at tz
      exact z0 (by ext i; exact (tz.false i).elim)
    have rp : 0 ≤ r⁻¹ := inv_nonneg.mpr (pos _ s1).trace_nonneg
    have := twins (r⁻¹ • ((1 + z) * (1 + z))) (r⁻¹ • ((1 - z) * (1 - z))) ((pos _ s1).smul rp) ((pos _ s2).smul rp)
      (by rw [trace_smul, ← hr, smul_eq_mul, inv_mul_cancel₀ r0]) (by rw [trace_smul, ← t, smul_eq_mul, inv_mul_cancel₀ r0])
      fun a ha => by rw [← sub_eq_zero, ← trace_sub, ← mul_sub, ← smul_sub, d, mul_smul_comm, mul_smul_comm, trace_smul, trace_smul, zA a ha, smul_zero, smul_zero]
    have := smul_right_injective _ (inv_ne_zero r0) this
    rw [← sub_eq_zero, d] at this
    exact z0 ((smul_eq_zero.mp this).resolve_left (by norm_num))

/-- **Alike on both sides.** Let a mirror leave each of my questions alone, and let the web be the same before the mirror and behind it. Then, however long the note, whatever I can ask is the same in the mirror. -/
theorem alike_on_both_sides {tick mirror : Matrix n n ℂ →⋆ₐ[ℂ] Matrix n n ℂ} {Q : Set (Matrix n n ℂ)} (web : ∀ x, mirror (tick x) = tick (mirror x)) (me : ∀ q ∈ Q, mirror q = q) (k : ℕ) {x : Matrix n n ℂ} (hx : x ∈ Asked (Line tick Q k)) : mirror x = x := by
  have it : ∀ t y, mirror (tick^[t] y) = tick^[t] (mirror y) := fun t => by
    induction t with
    | zero => intro y; rfl
    | succ t ih => intro y; rw [Function.iterate_succ_apply, Function.iterate_succ_apply, ih, web]
  have : Asked (Line tick Q k) ≤ StarAlgHom.equalizer mirror (StarAlgHom.id ℂ _) := StarAlgebra.adjoin_le fun y ⟨t, _, q, hq, e⟩ => by
    change mirror y = y
    rw [e, it, me q hq]
  exact this hx

/-- So a world and its mirror image answer alike, and if the mirror does anything at all, something is left out for ever. -/
theorem left_is_never_told_from_right {tick mirror : Matrix n n ℂ →⋆ₐ[ℂ] Matrix n n ℂ} {Q : Set (Matrix n n ℂ)} (web : ∀ x, mirror (tick x) = tick (mirror x)) (me : ∀ q ∈ Q, mirror q = q) (k : ℕ) :
    (∀ world : Matrix n n ℂ →ₗ[ℂ] ℂ, ∀ x ∈ Asked (Line tick Q k), world (mirror x) = world x) ∧ ((∃ y, mirror y ≠ y) → Asked (Line tick Q k) ≠ ⊤) :=
  ⟨fun world x hx => by rw [alike_on_both_sides web me k hx], fun ⟨y, hy⟩ all => hy (alike_on_both_sides web me k (all ▸ trivial))⟩

/-- A longer note asks no less. -/
theorem longer_asks_no_less (tick : Matrix n n ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (Q : Set (Matrix n n ℂ)) : Monotone fun k => Asked (Line tick Q k) :=
  fun _ _ h => StarAlgebra.adjoin_mono fun _ ⟨t, ht, r⟩ => ⟨t, ht.trans h, r⟩

/-- **Waiting helps only so long.** In a room with `card n` places there is a number of ticks, at most `card n ^ 2`, after which no tick brings a question that could not be made before. -/
theorem waiting_helps_only_so_long (tick : Matrix n n ℂ →⋆ₐ[ℂ] Matrix n n ℂ) (Q : Set (Matrix n n ℂ)) : ∃ k ≤ Fintype.card n ^ 2, ∀ j, Asked (Line tick Q j) ≤ Asked (Line tick Q k) := by
  set A := fun k => Asked (Line tick Q k) with hA
  have mono : Monotone A := longer_asks_no_less tick Q
  have step : ∀ k, ∀ x ∈ A k, tick x ∈ A (k + 1) := fun k => by
    have : A k ≤ (A (k + 1)).comap tick := StarAlgebra.adjoin_le fun y ⟨t, ht, q, hq, e⟩ => by
      have : tick y ∈ A (k + 1) := StarAlgebra.subset_adjoin ℂ _ ⟨t + 1, Nat.succ_le_succ ht, q, hq, by rw [e, Function.iterate_succ_apply']⟩
      exact this
    exact fun x hx => this hx
  have still : ∀ k, A (k + 1) ≤ A k → A (k + 2) ≤ A (k + 1) := fun k h => StarAlgebra.adjoin_le fun y ⟨t, ht, q, hq, e⟩ => by
    cases t with
    | zero => exact StarAlgebra.subset_adjoin ℂ _ ⟨0, Nat.zero_le _, q, hq, e⟩
    | succ t =>
      rw [e, Function.iterate_succ_apply']
      exact step k _ (h (StarAlgebra.subset_adjoin ℂ _ ⟨t, Nat.succ_le_succ_iff.mp ht, q, hq, rfl⟩))
  obtain ⟨k, hk, stop⟩ : ∃ k ≤ Fintype.card n ^ 2, A (k + 1) ≤ A k := by
    by_contra h
    push Not at h
    have grow : ∀ k ≤ Fintype.card n ^ 2 + 1, k ≤ Module.finrank ℂ (A k).toSubalgebra.toSubmodule := fun k => by
      induction k with
      | zero => intro _; exact Nat.zero_le _
      | succ k ih =>
        intro hk
        have lt : (A k).toSubalgebra.toSubmodule < (A (k + 1)).toSubalgebra.toSubmodule :=
          lt_of_le_of_ne (mono (Nat.le_succ k)) fun e => h k (Nat.succ_le_succ_iff.mp hk) fun x hx => by
            have : x ∈ (A (k + 1)).toSubalgebra.toSubmodule := hx
            rw [← e] at this; exact this
        exact Nat.succ_le_of_lt ((ih (Nat.le_of_succ_le hk)).trans_lt (Submodule.finrank_lt_finrank_of_lt lt))
    have := (grow _ le_rfl).trans (Submodule.finrank_le _)
    rw [Module.finrank_matrix, Module.finrank_self, mul_one, ← sq] at this
    omega
  have stays : ∀ j, A (k + j + 1) ≤ A (k + j) := fun j => by
    induction j with
    | zero => exact stop
    | succ j ih => exact still _ ih
  have up : ∀ j, A (k + j) ≤ A k := fun j => by
    induction j with
    | zero => exact le_rfl
    | succ j ih => exact (stays j).trans ih
  exact ⟨k, hk, fun j => (mono (Nat.le_add_left j k)).trans (up j)⟩

end InsideKernel.MyLine