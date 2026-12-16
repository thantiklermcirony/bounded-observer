import InsideKernel.Skeleton
import InsideKernel.Shadow

/-!
# What a view from outside would take

Much is usually put in before anyone looks: one map for everything, one clock for everyone, one ruler, flat space, an
endlessly fine grain, regions with edges. Nobody inside can check that any of this was there first. So here each of them is
turned round. What would loops have to be like for such a view to exist? Each time the answer is a special case: something has
to be exactly nothing.

* One map for everything: no loop leaves anything. That is `outside_view_iff` in `Leftover.lean`.
* One clock for everyone: `one_clock_iff_strangers`. The clock of a pair leaves this side to itself exactly if the two share
  nothing.
* One ruler for everyone: small loops close. That is `one_number_iff_loops_close` in `Currency.lean`.
* Flat, so that what you read is what adds: `flat_is_never_shown`. No finite list of checks, however sharp, can ever show it. One
  check is enough to refute it.
* An endlessly fine grain: `law_by_counting`. It is not needed to state the law. Counting with four marks will do.
* Regions with edges: `sharing_adds_iff_edge`. Doubt sits on the edge exactly if what one part shares with two others is the
  sum of what it shares with each.
* And where a thing at rest meets a wall, the loop does not: `edge_is_no_wall`.
* What is added from outside is also where paradoxes come from: `paradox_names_an_extra`.
* Endless room: `endless_room_is_never_shown`. Whatever one traveller can leave there on trips of some length, a finite record leaves
  as well.
* The clock on the wall: `wall_clock_iff_balance`. The inner clock of a part keeps step with it exactly if the part is in heat balance.
* What the law does not say: `nothing_is_lawful`, `worlds_side_by_side`.
-/

open Matrix Filter Topology
open scoped ComplexOrder Kronecker

namespace InsideKernel.Reconstruction

/-! ## No fine grain goes in -/

section Counting

/-- The law, asked by counting alone. Every journey on the list gets one of four marks, `1`, `i`, `-1` and `-i`, the powers of
`i`. A journey may stand on the list as often as you like. No other number goes in. -/
def MarkedLaw {M : Type*} [Monoid M] [StarMul M] (W : M → ℂ) : Prop :=
  ∀ (k m : ℕ) (σ : Fin m → Equiv.Perm (Fin k)) (a : Fin m → Fin k → M) (mark : Fin m → ℕ),
    0 ≤ ∑ i, ∑ j, star (Complex.I ^ mark i) * Complex.I ^ mark j *
      side W (σ j * (σ i)⁻¹) fun t => star (a i ((σ i)⁻¹ t)) * a j ((σ i)⁻¹ t)

/-- Put things on a list often enough, each with one of the four marks, and every whole number comes out, of either sign and
with or without an `i`. -/
theorem marks_make_numbers {m : ℕ} (p q : Fin m → ℤ) :
    ∃ (ι : Type) (_ : Fintype ι) (f : ι → Fin m) (mark : ι → ℕ),
      ∀ F : Fin m → ℂ, ∑ x, Complex.I ^ mark x * F (f x) = ∑ i, ((p i : ℂ) + q i * Complex.I) * F i := by
  refine ⟨Σ i : Fin m, Fin (p i).natAbs ⊕ Fin (q i).natAbs, inferInstance, Sigma.fst,
    fun x => Sum.elim (fun _ => if 0 ≤ p x.1 then 0 else 2) (fun _ => if 0 ≤ q x.1 then 1 else 3) x.2, fun F => ?_⟩
  rw [Fintype.sum_sigma]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Fintype.sum_sum_type]
  simp only [Sum.elim_inl, Sum.elim_inr]
  have size : ∀ z : ℤ, (0 ≤ z → ((z.natAbs : ℕ) : ℂ) = z) ∧ (¬ 0 ≤ z → ((z.natAbs : ℕ) : ℂ) = -z) := fun z => by
    constructor
    · intro h
      have : ((z.natAbs : ℕ) : ℤ) = z := Int.natAbs_of_nonneg h
      rw [← Int.cast_natCast (R := ℂ), this]
    · intro h
      have : ((z.natAbs : ℕ) : ℤ) = -z := by omega
      rw [← Int.cast_natCast (R := ℂ), this, Int.cast_neg]
  have three : Complex.I ^ 3 = -Complex.I := by rw [pow_succ, Complex.I_sq]; ring
  by_cases hp : 0 ≤ p i <;> by_cases hq : 0 ≤ q i <;>
    simp only [hp, hq, ite_true, ite_false, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  · rw [(size _).1 hp, (size _).1 hq]; ring
  · rw [(size _).1 hp, (size _).2 hq, three]; ring
  · rw [(size _).2 hp, (size _).1 hq, Complex.I_sq]; ring
  · rw [(size _).2 hp, (size _).2 hq, three, Complex.I_sq]; ring

/-- Round down to a fraction with `N` below the line. With growing `N` one comes as near as one likes. -/
theorem counted_near (x : ℝ) : Tendsto (fun N : ℕ => (⌊(N : ℝ) * x⌋ : ℝ) / N) atTop (𝓝 x) := by
  have low : Tendsto (fun N : ℕ => x - 1 / (N : ℝ)) atTop (𝓝 x) := by
    simpa using (tendsto_const_nhds (x := x)).sub tendsto_one_div_atTop_nhds_zero_nat
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' low tendsto_const_nhds ?_ ?_
  · filter_upwards [eventually_gt_atTop 0] with N hN
    have h : (0 : ℝ) < N := by exact_mod_cast hN
    rw [le_div_iff₀ h, sub_mul, one_div, inv_mul_cancel₀ h.ne']
    nlinarith [Int.lt_floor_add_one ((N : ℝ) * x)]
  · filter_upwards [eventually_gt_atTop 0] with N hN
    have h : (0 : ℝ) < N := by exact_mod_cast hN
    rw [div_le_iff₀ h]
    nlinarith [Int.floor_le ((N : ℝ) * x)]

/-- **Counting is enough.** The law mixes journeys with any numbers. It need not. List the journeys, as often as you like, give
each of them one of four marks, and ask that the total is never below zero. That is the same law. So nothing endlessly fine goes
into it. -/
theorem law_by_counting {M : Type*} [Monoid M] [StarMul M] (W : M → ℂ) : Law W ↔ MarkedLaw W := by
  refine ⟨fun H k m σ a mark => H k m σ a fun i => Complex.I ^ mark i, fun H k m σ a c => ?_⟩
  let G : Fin m → Fin m → ℂ := fun i j =>
    side W (σ j * (σ i)⁻¹) fun t => star (a i ((σ i)⁻¹ t)) * a j ((σ i)⁻¹ t)
  have listed : ∀ (ι : Type) [Fintype ι] (f : ι → Fin m) (mark : ι → ℕ),
      0 ≤ ∑ x, ∑ y, star (Complex.I ^ mark x) * Complex.I ^ mark y * G (f x) (f y) := by
    intro ι _ f mark
    let e := Fintype.equivFin ι
    have h := H k (Fintype.card ι) (fun i => σ (f (e.symm i))) (fun i => a (f (e.symm i))) fun i => mark (e.symm i)
    convert h using 1
    rw [← e.symm.sum_comp]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← e.symm.sum_comp]
  have whole : ∀ p q : Fin m → ℤ, 0 ≤ ∑ i, ∑ j,
      star ((p i : ℂ) + q i * Complex.I) * ((p j : ℂ) + q j * Complex.I) * G i j := by
    intro p q
    obtain ⟨ι, hι, f, mark, hf⟩ := marks_make_numbers p q
    have h := listed ι f mark
    let K : Fin m → ℂ := fun i => ∑ j, ((p j : ℂ) + q j * Complex.I) * G i j
    have inner : ∀ x, ∑ y, star (Complex.I ^ mark x) * Complex.I ^ mark y * G (f x) (f y)
        = star (Complex.I ^ mark x) * K (f x) := fun x => by
      simp only [K]
      rw [← hf fun j => G (f x) j, Finset.mul_sum]
      exact Finset.sum_congr rfl fun y _ => by ring
    have outer : ∑ x, star (Complex.I ^ mark x) * K (f x) = ∑ i, star ((p i : ℂ) + q i * Complex.I) * K i := by
      have := congrArg star (hf fun i => star (K i))
      simpa only [star_sum, star_mul', star_star] using this
    rw [Finset.sum_congr rfl fun x _ => inner x, outer] at h
    convert h using 1
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [K, Finset.mul_sum, mul_assoc]
  let total : (Fin m → ℂ) → ℂ := fun c => ∑ i, ∑ j, star (c i) * c j * G i j
  have smooth : Continuous total :=
    continuous_finsetSum _ fun i _ => continuous_finsetSum _ fun j _ =>
      ((continuous_star.comp (continuous_apply i)).mul (continuous_apply j)).mul continuous_const
  let near : ℕ → Fin m → ℂ := fun N i =>
    ((⌊(N : ℝ) * (c i).re⌋ : ℂ) + (⌊(N : ℝ) * (c i).im⌋ : ℂ) * Complex.I) * (N : ℂ)⁻¹
  have lim : Tendsto near atTop (𝓝 c) := by
    refine tendsto_pi_nhds.mpr fun i => ?_
    have re := (Complex.continuous_ofReal.tendsto _).comp (counted_near (c i).re)
    have im := (Complex.continuous_ofReal.tendsto _).comp (counted_near (c i).im)
    have both := re.add (im.mul_const Complex.I)
    rw [Complex.re_add_im] at both
    refine both.congr fun N => ?_
    simp only [Function.comp_apply, near, Complex.ofReal_div, Complex.ofReal_intCast, Complex.ofReal_natCast]
    ring
  refine ge_of_tendsto' ((smooth.tendsto c).comp lim) fun N => ?_
  have scale : total (near N) = (((N : ℝ)⁻¹ * (N : ℝ)⁻¹ : ℝ) : ℂ) * ∑ i, ∑ j,
      star ((⌊(N : ℝ) * (c i).re⌋ : ℂ) + (⌊(N : ℝ) * (c i).im⌋ : ℂ) * Complex.I)
        * ((⌊(N : ℝ) * (c j).re⌋ : ℂ) + (⌊(N : ℝ) * (c j).im⌋ : ℂ) * Complex.I) * G i j := by
    simp only [total, near, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    have self : star ((N : ℂ)⁻¹) = (N : ℂ)⁻¹ := by simp
    rw [star_mul', self]
    push_cast
    ring
  simp only [Function.comp_apply]
  rw [scale]
  exact mul_nonneg (Complex.zero_le_real.mpr (by positivity)) (whole _ _)

end Counting

/-! ## One clock for everyone -/

section Clocks

variable {n m : ℕ}

/-- What this side of a pair can tell on its own. -/
def oneSide (ρ : Matrix (Fin n × Fin m) (Fin n × Fin m) ℂ) : Matrix (Fin n) (Fin n) ℂ :=
  Matrix.of fun i j => ∑ k, ρ (i, k) (j, k)

/-- What the other side of a pair can tell on its own. -/
def otherSide (ρ : Matrix (Fin n × Fin m) (Fin n × Fin m) ℂ) : Matrix (Fin m) (Fin m) ℂ :=
  Matrix.of fun k l => ∑ i, ρ (i, k) (i, l)

/-- Whatever is done on this side alone, the pair and this side say the same about it. -/
theorem oneSide_tells (ρ : Matrix (Fin n × Fin m) (Fin n × Fin m) ℂ) (a : Matrix (Fin n) (Fin n) ℂ) :
    trace (ρ * (a ⊗ₖ (1 : Matrix (Fin m) (Fin m) ℂ))) = trace (oneSide ρ * a) := by
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, oneSide, Matrix.of_apply, Matrix.kroneckerMap_apply,
    Fintype.sum_prod_type, Matrix.one_apply, mul_ite, mul_one, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ite_true,
    Finset.sum_mul]
  exact Finset.sum_congr rfl fun i _ => Finset.sum_comm

/-- **One clock for everyone means that nobody has anything to do with anybody.** Two sides are weighed together by `ρ`. The pair
has one twist. Suppose that it leaves this side to itself: carried round by the clock of the pair, the things on this side stay on
this side. Then it is this side's own twist, and the two sides share nothing at all. The other way round, two strangers side by side
keep each their own time. So a shared clock, the same for all and ticking for itself, is what is left when nothing is shared. -/
theorem one_clock_iff_strangers (ρ : Matrix (Fin n × Fin m) (Fin n × Fin m) ℂ) (h : ρ.det ≠ 0)
    (h1 : (oneSide ρ).det ≠ 0) (one : trace ρ = 1) :
    [∀ a, ∃ a' : Matrix (Fin n) (Fin n) ℂ, ρ * (a ⊗ₖ (1 : Matrix (Fin m) (Fin m) ℂ)) * ρ⁻¹ = a' ⊗ₖ 1,
      ∀ a, ρ * (a ⊗ₖ (1 : Matrix (Fin m) (Fin m) ℂ)) * ρ⁻¹ = (oneSide ρ * a * (oneSide ρ)⁻¹) ⊗ₖ 1,
      ρ = oneSide ρ ⊗ₖ otherSide ρ].TFAE := by
  have u : IsUnit ρ.det := isUnit_iff_ne_zero.mpr h
  have u1 : IsUnit (oneSide ρ).det := isUnit_iff_ne_zero.mpr h1
  tfae_have 2 → 1 := fun h2 a => ⟨_, h2 a⟩
  tfae_have 3 → 2 := by
    intro e a
    have step : ρ * (a ⊗ₖ (1 : Matrix (Fin m) (Fin m) ℂ)) = ((oneSide ρ * a * (oneSide ρ)⁻¹) ⊗ₖ 1) * ρ := by
      have l : (oneSide ρ ⊗ₖ otherSide ρ) * (a ⊗ₖ (1 : Matrix (Fin m) (Fin m) ℂ)) = (oneSide ρ * a) ⊗ₖ otherSide ρ := by
        rw [← Matrix.mul_kronecker_mul, Matrix.mul_one]
      have r : ((oneSide ρ * a * (oneSide ρ)⁻¹) ⊗ₖ (1 : Matrix (Fin m) (Fin m) ℂ)) * (oneSide ρ ⊗ₖ otherSide ρ)
          = (oneSide ρ * a) ⊗ₖ otherSide ρ := by
        rw [← Matrix.mul_kronecker_mul, Matrix.one_mul, Matrix.nonsing_inv_mul_cancel_right _ _ u1]
      rw [← e] at l r
      rw [l, r]
    rw [step, Matrix.mul_nonsing_inv_cancel_right _ _ u]
  tfae_have 1 → 3 := by
    intro keeps
    let R : Fin m → Fin m → Matrix (Fin n) (Fin n) ℂ := fun k l => Matrix.of fun i j => ρ (i, k) (j, l)
    have blocks : ∀ a, ∃ a' : Matrix (Fin n) (Fin n) ℂ, ∀ k l, R k l * a = a' * R k l := by
      intro a
      obtain ⟨a', h'⟩ := keeps a
      refine ⟨a', fun k l => ?_⟩
      have e : ρ * (a ⊗ₖ (1 : Matrix (Fin m) (Fin m) ℂ)) = (a' ⊗ₖ 1) * ρ := by
        rw [← h', Matrix.nonsing_inv_mul_cancel_right _ _ u]
      ext i j
      have := congrFun (congrFun e (i, k)) (j, l)
      simpa [R, Matrix.mul_apply, Matrix.kroneckerMap_apply, Fintype.sum_prod_type, Matrix.one_apply] using this
    have side_sum : oneSide ρ = ∑ k, R k k := by
      ext i j
      simp [oneSide, R, Matrix.sum_apply]
    have one' : trace (oneSide ρ) = 1 := by
      rw [← one]
      simp [oneSide, Matrix.trace, Fintype.sum_prod_type]
    have scalar : ∀ k l, ∃ c : ℂ, R k l = c • oneSide ρ := by
      intro k l
      have com : ∀ a, Commute a ((oneSide ρ)⁻¹ * R k l) := by
        intro a
        obtain ⟨a', h'⟩ := blocks a
        have hα : oneSide ρ * a = a' * oneSide ρ := by
          rw [side_sum, Finset.sum_mul, Finset.mul_sum]
          exact Finset.sum_congr rfl fun k _ => h' k k
        have turned : a * (oneSide ρ)⁻¹ = (oneSide ρ)⁻¹ * a' := by
          calc a * (oneSide ρ)⁻¹ = (oneSide ρ)⁻¹ * (oneSide ρ * a) * (oneSide ρ)⁻¹ := by
                rw [← Matrix.mul_assoc, Matrix.nonsing_inv_mul _ u1, Matrix.one_mul]
            _ = (oneSide ρ)⁻¹ * a' := by
                rw [hα, ← Matrix.mul_assoc, Matrix.mul_nonsing_inv_cancel_right _ _ u1]
        change a * ((oneSide ρ)⁻¹ * R k l) = (oneSide ρ)⁻¹ * R k l * a
        rw [← Matrix.mul_assoc, turned, Matrix.mul_assoc, ← h' k l, Matrix.mul_assoc]
      obtain ⟨c, hc⟩ := Matrix.mem_range_scalar_of_commute_single (M := (oneSide ρ)⁻¹ * R k l) fun i j _ => com _
      refine ⟨c, ?_⟩
      have : oneSide ρ * ((oneSide ρ)⁻¹ * R k l) = R k l := by
        rw [← Matrix.mul_assoc, Matrix.mul_nonsing_inv _ u1, Matrix.one_mul]
      rw [← this, ← hc, Matrix.scalar_apply, ← Matrix.smul_one_eq_diagonal, Matrix.mul_smul, Matrix.mul_one]
    ext ⟨i, k⟩ ⟨j, l⟩
    obtain ⟨c, hc⟩ := scalar k l
    have weight : otherSide ρ k l = c := by
      have : otherSide ρ k l = trace (R k l) := by simp [otherSide, R, Matrix.trace]
      rw [this, hc, Matrix.trace_smul, one', smul_eq_mul, mul_one]
    have entry : ρ (i, k) (j, l) = c * oneSide ρ i j := by
      have := congrFun (congrFun hc i) j
      simpa [R] using this
    rw [Matrix.kroneckerMap_apply, weight, entry, mul_comm]
  tfae_finish

end Clocks

/-! ## Regions with edges -/

section Sharing

variable {V : Type*} [Fintype V] [DecidableEq V]

/-- `S A` says how unsure the part `A` is of itself. What two parts share is how much less unsure they are together than
apart. -/
def shared (S : Finset V → ℝ) (A B : Finset V) : ℝ := S A + S B - S (A ∪ B)

omit [Fintype V] in
theorem shared_comm (S : Finset V → ℝ) (A B : Finset V) : shared S A B = shared S B A := by
  rw [shared, shared, Finset.union_comm]; ring

/-- **Near and far come from sharing.** A whole is made of some places. `S A` says how unsure the part `A` is. A cut leaves
both of its sides equally unsure, and nothing at all is not unsure. Then two things say the same. First, sharing adds: what one part
shares with two others is what it shares with the first and what it shares with the second. Second, doubt sits on the edge: how unsure a
part is can be counted link by link, over the links that the cut goes through, and over nothing else. Each link counts half of
what its two ends share.

So an edge, and an area to measure it by, need no space that is there beforehand. They are what sharing looks like where it adds. -/
theorem sharing_adds_iff_edge (S : Finset V → ℝ) (nothing : S ∅ = 0) (whole : ∀ A, S Aᶜ = S A) :
    (∀ A B C, Disjoint A B → Disjoint A C → Disjoint B C → shared S A (B ∪ C) = shared S A B + shared S A C) ↔
      ∀ A, S A = ∑ a ∈ A, ∑ b ∈ Aᶜ, shared S {a} {b} / 2 := by
  constructor
  · intro adds A
    have right : ∀ A B, Disjoint A B → shared S A B = ∑ b ∈ B, shared S A {b} := by
      intro A B
      induction B using Finset.induction_on with
      | empty => intro _; simp [shared, nothing]
      | insert b B hb ih =>
        intro h
        rw [Finset.disjoint_insert_right] at h
        rw [Finset.sum_insert hb, Finset.insert_eq, adds A {b} B (Finset.disjoint_singleton_right.mpr h.1) h.2
          (Finset.disjoint_singleton_left.mpr hb), ih h.2]
    have all : S Finset.univ = 0 := by rw [← Finset.compl_empty, whole, nothing]
    have two : shared S A Aᶜ = 2 * S A := by
      rw [shared, whole, Finset.union_compl, all]; ring
    have pairs : shared S A Aᶜ = ∑ a ∈ A, ∑ b ∈ Aᶜ, shared S {a} {b} := by
      rw [right A Aᶜ disjoint_compl_right, Finset.sum_comm]
      refine Finset.sum_congr rfl fun b hb => ?_
      have : Disjoint {b} A := Finset.disjoint_singleton_left.mpr (Finset.mem_compl.mp hb)
      rw [shared_comm, right {b} A this]
      exact Finset.sum_congr rfl fun a _ => shared_comm S _ _
    have : S A = (∑ a ∈ A, ∑ b ∈ Aᶜ, shared S {a} {b}) / 2 := by rw [← pairs, two]; ring
    rw [this, Finset.sum_div]
    exact Finset.sum_congr rfl fun a _ => by rw [Finset.sum_div]
  · intro edge
    let w : V → V → ℝ := fun a b => shared S {a} {b} / 2
    have sym : ∀ a b, w a b = w b a := fun a b => by simp only [w]; rw [shared_comm]
    have link : ∀ A B, Disjoint A B → shared S A B = 2 * ∑ a ∈ A, ∑ b ∈ B, w a b := by
      intro A B h
      have hA : Aᶜ = B ∪ (A ∪ B)ᶜ := by
        ext x; simp only [Finset.mem_compl, Finset.mem_union]
        constructor
        · intro hx; by_cases hB : x ∈ B
          · exact Or.inl hB
          · exact Or.inr fun h => h.elim hx hB
        · rintro (hx | hx) hA
          · exact Finset.disjoint_left.mp h hA hx
          · exact hx (Or.inl hA)
      have hB : Bᶜ = A ∪ (A ∪ B)ᶜ := by
        ext x; simp only [Finset.mem_compl, Finset.mem_union]
        constructor
        · intro hx; by_cases hA : x ∈ A
          · exact Or.inl hA
          · exact Or.inr fun h => h.elim hA hx
        · rintro (hx | hx) hB
          · exact Finset.disjoint_left.mp h hx hB
          · exact hx (Or.inr hB)
      have dA : Disjoint B (A ∪ B)ᶜ := Finset.disjoint_left.mpr fun x hx h => Finset.mem_compl.mp h (Finset.mem_union_right _ hx)
      have dB : Disjoint A (A ∪ B)ᶜ := Finset.disjoint_left.mpr fun x hx h => Finset.mem_compl.mp h (Finset.mem_union_left _ hx)
      have eA : S A = ∑ a ∈ A, ∑ b ∈ B, w a b + ∑ a ∈ A, ∑ b ∈ (A ∪ B)ᶜ, w a b := by
        rw [edge A, hA, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun a _ => Finset.sum_union dA
      have eB : S B = ∑ a ∈ A, ∑ b ∈ B, w a b + ∑ b ∈ B, ∑ c ∈ (A ∪ B)ᶜ, w b c := by
        rw [edge B, hB]
        have swap : ∑ a ∈ A, ∑ b ∈ B, w a b = ∑ b ∈ B, ∑ a ∈ A, w b a := by
          rw [Finset.sum_comm]
          exact Finset.sum_congr rfl fun b _ => Finset.sum_congr rfl fun a _ => sym a b
        rw [swap, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun a _ => Finset.sum_union dB
      have eAB : S (A ∪ B) = ∑ a ∈ A, ∑ b ∈ (A ∪ B)ᶜ, w a b + ∑ b ∈ B, ∑ c ∈ (A ∪ B)ᶜ, w b c := by
        rw [edge (A ∪ B)]
        exact Finset.sum_union h
      rw [shared, eA, eB, eAB]; ring
    intro A B C hAB hAC hBC
    rw [link A _ (Finset.disjoint_union_right.mpr ⟨hAB, hAC⟩), link A B hAB, link A C hAC, ← mul_add,
      ← Finset.sum_add_distrib]
    congr 1
    exact Finset.sum_congr rfl fun a _ => Finset.sum_union hBC

end Sharing

/-! ## Flat -/

section Flat

/-- **That the world is flat can never be shown, only refuted.** Steps add by one law with a sign, `put k`. With `k = 0` what you
read is what adds, and that is flat. Check any finite list of sums, as sharply as you like. There is always a curved law of either
sign that passes every check. But let the law be curved, and one sum of two steps that do not undo each other is enough to show it. -/
theorem flat_is_never_shown :
    (∀ (sums : Finset (ℝ × ℝ)) (ε : ℝ), 0 < ε → ∃ k > 0, ∀ s ∈ sums,
      |put k s.1 s.2 - (s.1 + s.2)| < ε ∧ |put (-k) s.1 s.2 - (s.1 + s.2)| < ε) ∧
    ∀ k a b : ℝ, k ≠ 0 → a ≠ 0 → b ≠ 0 → a + b ≠ 0 → 1 + k * a * b ≠ 0 → put k a b ≠ a + b := by
  constructor
  · intro sums ε hε
    have each : ∀ s ∈ sums, ∀ᶠ k in 𝓝 (0 : ℝ), |put k s.1 s.2 - (s.1 + s.2)| < ε := by
      intro s _
      have cont : ContinuousAt (fun k : ℝ => |put k s.1 s.2 - (s.1 + s.2)|) 0 := by
        have below : ContinuousAt (fun k : ℝ => 1 + k * s.1 * s.2) 0 := by fun_prop
        have one : 1 + (0 : ℝ) * s.1 * s.2 ≠ 0 := by simp
        exact ((continuousAt_const.div below one).sub continuousAt_const).abs
      refine cont.eventually_lt continuousAt_const ?_
      simpa [put] using hε
    have all := (Finset.eventually_all sums).mpr each
    obtain ⟨δ, hδ, h⟩ := Metric.eventually_nhds_iff.mp all
    refine ⟨δ / 2, by positivity, fun s hs => ⟨h ?_ s hs, h ?_ s hs⟩⟩
    · rw [Real.dist_eq, sub_zero, abs_of_pos (by positivity)]; linarith
    · rw [Real.dist_eq, sub_zero, abs_neg, abs_of_pos (by positivity)]; linarith
  · intro k a b hk ha hb hab hd e
    rw [put, div_eq_iff hd] at e
    have : k * a * b * (a + b) = 0 := by linear_combination -e
    exact mul_ne_zero (mul_ne_zero (mul_ne_zero hk ha) hb) hab this

/-- **The flat road is an edge between two others.** On a flat road the same step is added each time, and its number is 4. As near
to it as you like there are steps whose road settles, and steps whose road goes round. -/
theorem flat_road_is_an_edge (s : ℝ) {ε : ℝ} (hε : 0 < ε) :
    (!![1, s; 0, 1] : Matrix (Fin 2) (Fin 2) ℝ).trace ^ 2 / (!![1, s; 0, 1] : Matrix (Fin 2) (Fin 2) ℝ).det = 4 ∧
    (∃ δ, 0 < δ ∧ δ < ε ∧ 4 < (!![1 + δ, s; 0, 1] : Matrix (Fin 2) (Fin 2) ℝ).trace ^ 2 /
      (!![1 + δ, s; 0, 1] : Matrix (Fin 2) (Fin 2) ℝ).det) ∧
    ∃ δ η : ℝ, |δ| < ε ∧ |η| < ε ∧ 0 < (!![1, s + η; δ, 1] : Matrix (Fin 2) (Fin 2) ℝ).trace ^ 2 /
        (!![1, s + η; δ, 1] : Matrix (Fin 2) (Fin 2) ℝ).det ∧
      (!![1, s + η; δ, 1] : Matrix (Fin 2) (Fin 2) ℝ).trace ^ 2 / (!![1, s + η; δ, 1] : Matrix (Fin 2) (Fin 2) ℝ).det < 4 := by
  refine ⟨by simp [Matrix.trace_fin_two, Matrix.det_fin_two]; norm_num, ⟨ε / 2, by positivity, by linarith, ?_⟩, ?_⟩
  · simp only [Matrix.trace_fin_two, Matrix.det_fin_two, Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val', Matrix.cons_val_fin_one]
    rw [lt_div_iff₀ (by nlinarith)]
    nlinarith
  · obtain ⟨η, hη, hs⟩ : ∃ η : ℝ, |η| < ε ∧ s + η ≠ 0 := by
      by_cases h : s = 0
      · exact ⟨ε / 2, by rw [abs_of_pos (by positivity)]; linarith, by rw [h, zero_add]; positivity⟩
      · exact ⟨0, by simpa using hε, by simpa using h⟩
    have big : 0 < 1 + |s + η| := by positivity
    refine ⟨-(ε / 2) * (s + η) / (1 + |s + η|), η, ?_, hη, ?_⟩
    · rw [abs_div, abs_mul, abs_neg, abs_of_pos (by positivity : (0 : ℝ) < ε / 2), abs_of_pos big, div_lt_iff₀ big]
      nlinarith [abs_nonneg (s + η)]
    · have neg : (s + η) * (-(ε / 2) * (s + η) / (1 + |s + η|)) < 0 := by
        have : (s + η) * (-(ε / 2) * (s + η) / (1 + |s + η|)) = -((ε / 2) * (s + η) ^ 2 / (1 + |s + η|)) := by ring
        rw [this]
        have : 0 < (s + η) ^ 2 := by positivity
        exact neg_neg_of_pos (by positivity)
      simp only [Matrix.trace_fin_two, Matrix.det_fin_two, Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.cons_val', Matrix.cons_val_fin_one]
      have d : (0 : ℝ) < 1 * 1 - (s + η) * (-(ε / 2) * (s + η) / (1 + |s + η|)) := by linarith
      exact ⟨by positivity, by rw [div_lt_iff₀ d]; linarith⟩

end Flat

/-! ## Where a rest ends -/

section NoWall

/-- A rest that returns at the rate `√d` has the number `4 cosh² (√d / 2)`, for one step of one unit. Beyond the edge, with `d` below
zero, there is no rest, the road goes round, and its number is `4 cos² (√(-d) / 2)`. -/
noncomputable def edgeNumber (d : ℝ) : ℝ :=
  if 0 ≤ d then 4 * Real.cosh (√d / 2) ^ 2 else 4 * Real.cos (√(-d) / 2) ^ 2

theorem edgeNumber_at : edgeNumber 0 = 4 := by simp [edgeNumber]

theorem edgeNumber_before {d : ℝ} (h : 0 < d) : 4 < edgeNumber d := by
  rw [edgeNumber, ite_eq_left h.le]
  have s : 0 < √d / 2 := by positivity
  have : 1 < Real.cosh (√d / 2) := Real.one_lt_cosh.mpr s.ne'
  nlinarith

theorem edgeNumber_beyond {d : ℝ} (h : d < 0) (h' : -(Real.pi ^ 2) < d) : edgeNumber d < 4 := by
  rw [edgeNumber, ite_eq_right (not_le.mpr h)]
  have s : 0 < √(-d) := Real.sqrt_pos.mpr (by linarith)
  have t : √(-d) < Real.pi := (Real.sqrt_lt' Real.pi_pos).mpr (by linarith)
  have one := Real.sin_sq_add_cos_sq (√(-d) / 2)
  have pos : 0 < Real.sin (√(-d) / 2) := Real.sin_pos_of_pos_of_lt_pi (by positivity) (by linarith)
  nlinarith [pow_pos pos 2]

/-- **Where the rest meets a wall, the loop does not.** Let `d` be the distance to an edge at which a rest ends. In the textbook
equation of such an edge the rate of return is `√d`. It has no slope at the edge, and beyond it there is none, because there is nothing to return to. The number of the road knows no such
wall. It is 4 on the edge and goes straight through, with slope 1. So what happens beyond the edge goes on from what happened before. -/
theorem edge_is_no_wall : HasDerivAt edgeNumber 1 0 ∧ ¬ DifferentiableAt ℝ (fun d => √d) 0 := by
  constructor
  · rw [hasDerivAt_iff_tendsto_slope]
    have split : (𝓝[≠] (0 : ℝ)) = 𝓝[<] 0 ⊔ 𝓝[>] 0 := by rw [← nhdsWithin_union, Set.Iio_union_Ioi]
    rw [split, tendsto_sup]
    -- the sine, and the hyperbolic sine, start like the angle itself
    have sinh1 : Tendsto (fun x : ℝ => Real.sinh x / x) (𝓝[≠] 0) (𝓝 1) := by
      have := (Real.hasDerivAt_sinh 0).tendsto_slope_zero
      simpa [div_eq_inv_mul] using this
    have sin1 : Tendsto (fun x : ℝ => Real.sin x / x) (𝓝[≠] 0) (𝓝 1) := by
      have := (Real.hasDerivAt_sin 0).tendsto_slope_zero
      simpa [div_eq_inv_mul] using this
    constructor
    · have small : Tendsto (fun d : ℝ => √(-d) / 2) (𝓝[<] 0) (𝓝[≠] 0) := by
        refine tendsto_nhdsWithin_iff.mpr ⟨?_, ?_⟩
        · have c : Continuous fun d : ℝ => √(-d) / 2 := by fun_prop
          simpa using (c.tendsto 0).mono_left nhdsWithin_le_nhds
        · filter_upwards [self_mem_nhdsWithin] with d hd
          have : 0 < √(-d) := Real.sqrt_pos.mpr (by simpa using hd)
          exact (by positivity : (0 : ℝ) < √(-d) / 2).ne'
      have := (sin1.comp small).pow 2
      rw [one_pow] at this
      refine this.congr' ?_
      filter_upwards [self_mem_nhdsWithin] with d hd
      have hd' : d < 0 := hd
      have sq : √(-d) ^ 2 = -d := Real.sq_sqrt (by linarith)
      have ne : √(-d) ≠ 0 := (Real.sqrt_pos.mpr (by linarith)).ne'
      have one := Real.sin_sq_add_cos_sq (√(-d) / 2)
      simp only [Function.comp_apply, slope_def_field, edgeNumber_at, sub_zero]
      rw [edgeNumber, ite_eq_right (not_le.mpr hd'), div_pow, div_pow, sq, div_eq_div_iff (by nlinarith) hd'.ne]
      nlinarith
    · have small : Tendsto (fun d : ℝ => √d / 2) (𝓝[>] 0) (𝓝[≠] 0) := by
        refine tendsto_nhdsWithin_iff.mpr ⟨?_, ?_⟩
        · have c : Continuous fun d : ℝ => √d / 2 := by fun_prop
          simpa using (c.tendsto 0).mono_left nhdsWithin_le_nhds
        · filter_upwards [self_mem_nhdsWithin] with d hd
          have : 0 < √d := Real.sqrt_pos.mpr hd
          exact (by positivity : (0 : ℝ) < √d / 2).ne'
      have := (sinh1.comp small).pow 2
      rw [one_pow] at this
      refine this.congr' ?_
      filter_upwards [self_mem_nhdsWithin] with d hd
      have hd' : 0 < d := hd
      have sq : √d ^ 2 = d := Real.sq_sqrt hd'.le
      have one := Real.cosh_sq (√d / 2)
      simp only [Function.comp_apply, slope_def_field, edgeNumber_at, sub_zero]
      rw [edgeNumber, ite_eq_left hd'.le, div_pow, div_pow, sq, div_eq_div_iff (by positivity) hd'.ne']
      nlinarith
  · intro h
    -- a slope at zero would have to be at least one over every small number
    have h2 : HasDerivAt (fun d : ℝ => √d) (deriv (fun d => √d) 0) 0 := h.hasDerivAt
    have lim := h2.tendsto_slope_zero_right
    have up : Tendsto (fun t : ℝ => t⁻¹ • (√(0 + t) - √0)) (𝓝[>] 0) atTop := by
      have inv : Tendsto (fun t : ℝ => (√t)⁻¹) (𝓝[>] 0) atTop := by
        refine tendsto_inv_nhdsGT_zero.comp (tendsto_nhdsWithin_iff.mpr ⟨?_, ?_⟩)
        · simpa using (Real.continuous_sqrt.tendsto 0).mono_left nhdsWithin_le_nhds
        · filter_upwards [self_mem_nhdsWithin] with t ht
          exact Real.sqrt_pos.mpr ht
      refine inv.congr' ?_
      filter_upwards [self_mem_nhdsWithin] with t ht
      have ht' : 0 < t := ht
      have sq : √t * √t = t := Real.mul_self_sqrt ht'.le
      have ne : √t ≠ 0 := (Real.sqrt_pos.mpr ht').ne'
      rw [zero_add, Real.sqrt_zero, sub_zero, smul_eq_mul]
      field_simp
      nlinarith
    exact not_tendsto_nhds_of_tendsto_atTop up _ lim

end NoWall

/-! ## Where a paradox comes from -/

section Paradox

/-- **A paradox is something that was added.** The rules have worlds in them, so nothing that follows from them alone can
contradict itself. Suppose that they lead to a contradiction once other statements are put beside them. Then something was
added. And in every world that the rules allow, at least one of the statements that were added is false. -/
theorem paradox_names_an_extra {World : Type*} {Admits : Set World} (lawful : Admits.Nonempty) (added : Set (World → Prop))
    (clash : ∀ w ∈ Admits, (∀ p ∈ added, p w) → False) :
    added.Nonempty ∧ ∀ w ∈ Admits, ∃ p ∈ added, ¬ p w := by
  have each : ∀ w ∈ Admits, ∃ p ∈ added, ¬ p w := fun w hw => by
    by_contra h
    push Not at h
    exact clash w hw h
  obtain ⟨w, hw⟩ := lawful
  obtain ⟨p, hp, _⟩ := each w hw
  exact ⟨⟨p, hp⟩, each⟩

end Paradox

/-! ## What the law leaves open -/

section Open

variable {M : Type*} [Monoid M] [StarMul M]

/-- **Nothing at all is lawful too.** In an empty world staying put leaves nothing, and so does every trip. No crowd ever comes back
with less. So the law does not say why there is anything. That there is something has to be found by looking. -/
theorem nothing_is_lawful : Law (fun _ : M => (0 : ℂ)) :=
  (one_law_iff_quantum _).mpr ⟨0, ⟨1, fun _ => Subsingleton.elim _ _⟩, fun _ => by simp [Matrix.trace]⟩

/-- **Worlds can lie side by side.** Two lawful worlds, counted together, are lawful. So the law does not say how many there are. -/
theorem worlds_side_by_side {W V : M → ℂ} (here : Law W) (there : Law V) : Law fun g => W g + V g := by
  obtain ⟨n, Q, hQ⟩ := (one_law_iff_quantum W).mp here
  obtain ⟨m, R, hR⟩ := (one_law_iff_quantum V).mp there
  let e := finSumFinEquiv (m := n) (n := m)
  let f := Matrix.reindexAlgEquiv ℂ ℂ e
  refine (one_law_iff_quantum _).mpr ⟨n + m, ⟨⟨⟨fun g => f (Matrix.fromBlocks (Q.act g) 0 0 (R.act g)), ?_⟩, fun g h => ?_⟩, fun g => ?_⟩, fun g => ?_⟩
  · simp only [map_one, Matrix.fromBlocks_one]
  · rw [← map_mul, Matrix.fromBlocks_multiply]
    simp only [map_mul, Matrix.mul_zero, Matrix.zero_mul, add_zero, zero_add]
  · change (Matrix.fromBlocks (Q.act (star g)) 0 0 (R.act (star g))).submatrix e.symm e.symm =
      ((Matrix.fromBlocks (Q.act g) 0 0 (R.act g)).submatrix e.symm e.symm).conjTranspose
    rw [Q.echo, R.echo, Matrix.conjTranspose_submatrix, Matrix.fromBlocks_conjTranspose, Matrix.conjTranspose_zero, Matrix.conjTranspose_zero]
  · change trace ((Matrix.fromBlocks (Q.act g) 0 0 (R.act g)).submatrix e.symm e.symm) = _
    rw [← hQ, ← hR, ← Matrix.trace_fromBlocks (Q.act g) 0 0 (R.act g)]
    exact e.symm.sum_comp fun i => Matrix.fromBlocks (Q.act g) 0 0 (R.act g) i i

end Open

/-! ## Endless room -/

section Room

open scoped InnerProductSpace

/-- **Endless room can never be shown.** Take a record with room without end. Give one traveller finitely many steps, each with an echo
on the list, and a place to start. Look at all trips of at most `d` steps. Then some finite record leaves exactly the same on every one
of them. So *endless* is a word like *flat*: no list of checks that one observer makes can ever confirm it. -/
theorem endless_room_is_never_shown {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {S : Type*} [Finite S]
    (step : S → Module.End ℂ H) (echo : S → S) (undone : ∀ s x y, ⟪step s x, y⟫_ℂ = ⟪x, step (echo s) y⟫_ℂ) (start : H) (d : ℕ) :
    ∃ (n : ℕ) (A : S → Matrix (Fin n) (Fin n) ℂ) (v : Fin n → ℂ), (∀ s, A (echo s) = (A s)ᴴ) ∧
      ∀ w : List S, w.length ≤ d → ⟪start, (w.map step).prod start⟫_ℂ = star v ⬝ᵥ ((w.map A).prod *ᵥ v) := by
  let reached : Set H := (fun w : List S => (w.map step).prod start) '' {w | w.length ≤ d}
  have few : reached.Finite := (List.finite_length_le S d).image _
  let V := Submodule.span ℂ reached
  have : FiniteDimensional ℂ V := FiniteDimensional.span_of_finite ℂ few
  let b := stdOrthonormalBasis ℂ V
  have inV : ∀ w : List S, w.length ≤ d → (w.map step).prod start ∈ V := fun w h => Submodule.subset_span ⟨w, h, rfl⟩
  have whole : ∀ x : H, x ∈ V → ∑ i, ⟪(b i : H), x⟫_ℂ • (b i : H) = x := fun x hx => by
    have h := congrArg (fun y : V => (y : H)) (b.sum_repr ⟨x, hx⟩)
    simpa [OrthonormalBasis.repr_apply_apply] using h
  let A : S → Matrix (Fin (Module.finrank ℂ V)) (Fin (Module.finrank ℂ V)) ℂ := fun s => Matrix.of fun i j => ⟪(b i : H), step s (b j : H)⟫_ℂ
  let v : Fin (Module.finrank ℂ V) → ℂ := fun i => ⟪(b i : H), start⟫_ℂ
  have walk : ∀ w : List S, w.length ≤ d → (w.map A).prod *ᵥ v = fun i => ⟪(b i : H), (w.map step).prod start⟫_ℂ := by
    intro w
    induction w with
    | nil => intro _; simp [v]
    | cons s w ih =>
      intro h
      have h' : w.length ≤ d := by rw [List.length_cons] at h; omega
      rw [List.map_cons, List.prod_cons, ← Matrix.mulVec_mulVec, ih h', List.map_cons, List.prod_cons]
      funext i
      change ∑ j, ⟪(b i : H), step s (b j : H)⟫_ℂ * ⟪(b j : H), (w.map step).prod start⟫_ℂ = ⟪(b i : H), step s ((w.map step).prod start)⟫_ℂ
      conv_rhs => rw [← whole _ (inV w h'), map_sum, inner_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [map_smul, inner_smul_right, mul_comm]
  refine ⟨_, A, v, fun s => ?_, fun w h => ?_⟩
  · ext i j
    change ⟪(b i : H), step (echo s) (b j : H)⟫_ℂ = star ⟪(b j : H), step s (b i : H)⟫_ℂ
    rw [← undone]
    exact (inner_conj_symm _ _).symm
  · rw [walk w h]
    change _ = ∑ i, star ⟪(b i : H), start⟫_ℂ * ⟪(b i : H), (w.map step).prod start⟫_ℂ
    conv_lhs => rw [← whole _ (inV w h), inner_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [inner_smul_right, mul_comm]
    congr 1
    exact (inner_conj_symm _ _).symm

end Room

/-! ## The clock on the wall -/

section Wall

/-- What a clock on the wall does in a time `t`, if it turns each thing at a pace of its own, `pace i`. -/
noncomputable def wallClock {n : ℕ} (pace : Fin n → ℝ) (t : ℝ) (a : Matrix (Fin n) (Fin n) ℂ) : Matrix (Fin n) (Fin n) ℂ :=
  Matrix.of fun i j => Complex.exp (((pace j - pace i) * t : ℝ) * Complex.I) * a i j

/-- **When the inner clock keeps the time of the clock on the wall.** A part weighs its things by `p`. Its own clock turns them by the
evidence between them, the clock on the wall by the difference of their paces. The two keep step, at some fixed rate `β`, exactly if the
part is in heat balance: every weight is `exp (- β * pace)`, over the sum of them all. So a temperature is a rate of exchange between two
clocks. (Textbook, as the condition of Kubo, Martin and Schwinger.) -/
theorem wall_clock_iff_balance {n : ℕ} (p pace : Fin n → ℝ) (β : ℝ) (hp : ∀ i, 0 < p i) (one : ∑ i, p i = 1) :
    (∀ t a, tick p t a = wallClock pace (β * t) a) ↔ ∀ i, p i = Real.exp (-β * pace i) / ∑ j, Real.exp (-β * pace j) := by
  have l : ∀ i j, Real.log (p i / p j) = Real.log (p i) - Real.log (p j) := fun i j => Real.log_div (hp i).ne' (hp j).ne'
  constructor
  · intro h
    have same : ∀ i j, Real.log (p i / p j) = β * (pace j - pace i) := by
      intro i j
      by_contra hne
      have l0 : Real.log (p i / p j) - β * (pace j - pace i) ≠ 0 := sub_ne_zero.mpr hne
      let t := Real.pi / (Real.log (p i / p j) - β * (pace j - pace i))
      have e := congrFun (congrFun (h t (Matrix.single i j 1)) i) j
      simp only [tick, wallClock, Matrix.of_apply, Matrix.single_apply_same, mul_one] at e
      have q : Complex.exp ((Real.log (p i / p j) * t - (pace j - pace i) * (β * t) : ℝ) * Complex.I) = 1 := by
        rw [Complex.ofReal_sub, sub_mul, Complex.exp_sub, ← e, Complex.ofReal_mul, div_self (Complex.exp_ne_zero _)]
      have turn : Real.log (p i / p j) * t - (pace j - pace i) * (β * t) = Real.pi := by
        have : (Real.log (p i / p j) - β * (pace j - pace i)) * t = Real.pi := mul_div_cancel₀ _ l0
        linarith
      rw [turn, Complex.exp_pi_mul_I] at q
      norm_num at q
    intro i
    have each : ∀ j, p j * Real.exp (-β * pace i) = p i * Real.exp (-β * pace j) := fun j => by
      have e := same i j
      rw [l] at e
      rw [← Real.exp_log (hp j), ← Real.exp_log (hp i), ← Real.exp_add, ← Real.exp_add]
      congr 1
      linarith
    have pos : 0 < ∑ j, Real.exp (-β * pace j) := Finset.sum_pos (fun j _ => Real.exp_pos _) ⟨i, Finset.mem_univ i⟩
    rw [eq_div_iff pos.ne', Finset.mul_sum, ← Finset.sum_congr rfl fun j _ => each j, ← Finset.sum_mul, one, one_mul]
  · intro h t a
    ext i j
    have pos : 0 < ∑ j, Real.exp (-β * pace j) := Finset.sum_pos (fun j _ => Real.exp_pos _) ⟨i, Finset.mem_univ i⟩
    have e : Real.log (p i / p j) * t = (pace j - pace i) * (β * t) := by
      rw [l, h i, h j, Real.log_div (Real.exp_pos _).ne' pos.ne', Real.log_div (Real.exp_pos _).ne' pos.ne', Real.log_exp, Real.log_exp]
      ring
    simp only [tick, wallClock, Matrix.of_apply]
    rw [← Complex.ofReal_mul, e]

end Wall

end InsideKernel.Reconstruction
