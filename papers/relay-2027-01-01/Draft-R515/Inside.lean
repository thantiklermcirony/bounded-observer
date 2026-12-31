import Mathlib

namespace Inside515
noncomputable section
variable {V : Type*} [AddCommGroup V] [Module ℝ V]

/-- Formal mixtures. No finite dimension, order topology or metric on the labels. -/
structure Raw (V : Type*) [AddCommGroup V] [Module ℝ V] where
  C : Set V
  t : V →ₗ[ℝ] ℝ
  j : V →ₗ[ℝ] V →ₗ[ℝ] V
  n : V →ₗ[ℝ] V →ₗ[ℝ] V
  add : ∀ {x y}, x ∈ C → y ∈ C → x + y ∈ C
  gen : ∀ z, ∃ x ∈ C, ∃ y ∈ C, z = x - y
  symm : ∀ x y, j x y = j y x
  flip : ∀ x y, n x y = n y x
  total : ∀ x y, t (n x y) = t x * t y
  triples : ∀ x ∈ C, ∀ y ∈ C, ∀ z ∈ C, t (j (j x y) z) = t (j x (j y z))
  repeatTest : ∀ x ∈ C, ∀ y ∈ C,
    2 * t (j (n x y) x) = t y * t (j x x) + t x * t (j y x)

namespace Raw
variable (D : Raw V)

theorem across (x y z : V) : D.t (D.j (D.j x y) z) = D.t (D.j x (D.j y z)) := by
  obtain ⟨a,ha,b,hb,rfl⟩ := D.gen x
  obtain ⟨c,hc,d,hd,rfl⟩ := D.gen y
  obtain ⟨e,he,f,hf,rfl⟩ := D.gen z
  simp only [map_sub,LinearMap.sub_apply,D.triples _ ha _ hc _ he,D.triples _ ha _ hc _ hf,
    D.triples _ ha _ hd _ he,D.triples _ ha _ hd _ hf,D.triples _ hb _ hc _ he,
    D.triples _ hb _ hc _ hf,D.triples _ hb _ hd _ he,D.triples _ hb _ hd _ hf]

def cost (x y z : V) :=
  2 * D.t (D.j (D.n x y) z) - D.t y * D.t (D.j x z) - D.t x * D.t (D.j y z)

theorem costFlip (x y z : V) : D.cost x y z = D.cost y x z := by
  unfold cost
  rw [D.flip x y]
  ring

theorem costZero {x y : V} (hx : x ∈ D.C) (hy : y ∈ D.C) : D.cost x y x = 0 := by
  unfold cost
  linarith only [D.repeatTest x hx y hy]

theorem polarized {x y z : V} (hx : x ∈ D.C) (hy : y ∈ D.C) (hz : z ∈ D.C) :
    D.cost x y z + D.cost z y x = 0 := by
  have a : D.cost (x+z) y (x+z) =
      D.cost x y x + D.cost z y z + (D.cost x y z + D.cost z y x) := by
    simp only [cost,map_add,LinearMap.add_apply]
    ring
  rw [D.costZero (D.add hx hz) hy,D.costZero hx hy,D.costZero hz hy] at a
  linarith only [a]

theorem testAll {x y z : V} (hx : x ∈ D.C) (hy : y ∈ D.C) (hz : z ∈ D.C) :
    D.cost x y z = 0 := by
  have a := D.polarized hx hy hz
  have b := D.polarized hy hx hz
  have c := D.polarized hx hz hy
  rw [D.costFlip y x z,D.costFlip z x y] at b
  rw [D.costFlip y z x] at c
  linarith only [a,b,c]

theorem returnTable (x y z : V) : D.cost x y z = 0 := by
  have a (u v : V) (hu : u ∈ D.C) (hv : v ∈ D.C) (w : V) : D.cost u v w = 0 := by
    obtain ⟨p,hp,q,hq,rfl⟩ := D.gen w
    rw [show D.cost u v (p-q) = D.cost u v p - D.cost u v q by
      simp only [cost,map_sub];ring,D.testAll hu hv hp,D.testAll hu hv hq,sub_zero]
  have b (u : V) (hu : u ∈ D.C) (v : V) : D.cost u v z = 0 := by
    obtain ⟨p,hp,q,hq,rfl⟩ := D.gen v
    rw [show D.cost u (p-q) z = D.cost u p z - D.cost u q z by
      simp only [cost,map_sub,LinearMap.sub_apply];ring,a u p hu hp z,a u q hu hq z,sub_zero]
  obtain ⟨p,hp,q,hq,rfl⟩ := D.gen x
  rw [show D.cost (p-q) y z = D.cost p y z - D.cost q y z by
    simp only [cost,map_sub,LinearMap.sub_apply];ring,b p hp y,b q hq y,sub_zero]



/-- Difference of unnormalized histories invisible to first comparisons. -/
def Hidden (x : V) : Prop := D.t x = 0 ∧ ∀ y, D.t (D.j x y) = 0

def step (x y : V) (s : ℝ) : V := (2 : ℝ)⁻¹ • (D.n x y + s • D.j x y)

def run (x : V) : List (V × ℝ) → V
  | [] => x
  | (y,s) :: path => run (D.step x y s) path

theorem stepHidden {x : V} (h : D.Hidden x) (y : V) (s : ℝ) :
    D.Hidden (D.step x y s) := by
  constructor
  · simp [step, D.total, h.1, h.2]
  intro z
  have a := D.returnTable x y z
  simp only [cost,h.1,h.2,mul_zero,zero_mul,sub_zero] at a
  have e : D.t (D.j (D.n x y) z) = 0 := by linarith only [a]
  simp [step, D.across x y z, e, h.2]

theorem pathHidden {x : V} (h : D.Hidden x) (path : List (V × ℝ)) :
    D.Hidden (D.run x path) := by
  induction path generalizing x with
  | nil => exact h
  | cons p ps ih => exact ih (D.stepHidden h p.1 p.2)

/-- Seeing one sign against every reachable probe is sufficient at every
finite continuation depth. Conversely, the empty path and one plus sign suffice. -/
theorem sameFutures (x : V) :
    (∀ p : List (V × ℝ), D.t (D.run x p) = 0) ↔ D.Hidden x := by
  constructor
  · intro h
    have ht : D.t x = 0 := h []
    refine ⟨ht,fun y => ?_⟩
    have k := h [(y,1)]
    simpa [run,step,D.total,ht] using k
  · exact fun h p => (D.pathHidden h p).1

theorem splitHidden (x y : V) :
    D.Hidden ((2 : ℝ) • D.n x y - (D.t y • x + D.t x • y)) := by
  constructor
  · simp only [map_sub,map_add,map_smul,smul_eq_mul,D.total]
    ring
  intro z
  have h := D.returnTable x y z
  unfold cost at h
  simp only [map_sub,map_add,map_smul,LinearMap.sub_apply,LinearMap.add_apply,
    LinearMap.smul_apply,smul_eq_mul]
  linarith only [h]

end Raw
end
end Inside515

namespace Inside515.Cut
open Module
variable {n : ℕ} {E : Type*} [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E]

/-- A rank cap forces the corner value on the next comb.
Only agreement on the preceding rows and columns is needed. -/
theorem corner [NeZero n] (v : Fin n → E) (r : Fin n → E →ₗ[ℝ] ℝ) (w : E) (g : E →ₗ[ℝ] ℝ)
    (cap : finrank ℝ E ≤ n)
    (test : ∀ c : Fin n → ℝ, (∀ i, ∑ j, c j * r i (v j) = 0) → ∀ j, c j = 0)
    (a : Fin n → ℝ) (hit : ∀ i, r i w = ∑ j, a j * r i (v j)) :
    g w = ∑ j, a j * g (v j) := by
  have li : LinearIndependent ℝ v := by
    apply Fintype.linearIndependent_iff.mpr
    intro b hb
    apply test
    intro i
    simpa [map_sum,smul_eq_mul] using congrArg (r i) hb
  have full : Submodule.span ℝ (Set.range v) = ⊤ := by
    apply li.span_eq_top_of_card_eq_finrank
    have h := li.fintype_card_le_finrank
    rw [Fintype.card_fin] at h ⊢
    exact Nat.le_antisymm h cap
  have hw : w ∈ Submodule.span ℝ (Set.range v) := by simp [full]
  obtain ⟨b,hb⟩ := (Submodule.mem_span_range_iff_exists_fun ℝ).mp hw
  have eq : b = a := by
    have h : ∀ i, ∑ j, (b - a) j * r i (v j) = 0 := by
      intro i
      have hb' : ∑ j, b j * r i (v j) = r i w := by
        simpa [map_sum,smul_eq_mul] using congrArg (r i) hb
      simp only [Pi.sub_apply,sub_mul,Finset.sum_sub_distrib,hb',hit,sub_self]
    exact funext fun i => sub_eq_zero.mp (test _ h i)
  subst b
  simpa [map_sum,smul_eq_mul] using (congrArg g hb).symm

/-- The first unmatched moment gives the same parity advantage at each split. -/
theorem paritySplit (p q gap sign : ℝ) (h : p - q = gap * sign)
    (z : ℝ) :
    (z+p)/2 - (z+q)/2 = (gap/2)*sign ∧
    (z-p)/2 - (z-q)/2 = (gap/2)*(-sign) := by
  constructor <;> linarith only [h]

end Inside515.Cut


namespace Inside515.Pair

variable {V : Type*} [AddCommGroup V] [Module ℝ V]
  (J : V →ₗ[ℝ] V →ₗ[ℝ] V) (t : V →ₗ[ℝ] ℝ)
  (symm : ∀ x y, J x y = J y x)
  (across : ∀ x y z, t (J (J x y) z) = t (J x (J y z)))
  (faithful : ∀ x, (∀ y, t (J x y) = 0) → x = 0)

noncomputable def pair (a b c d : V) := t (J (J a b) (J c d))

include symm across faithful in
/-- The four-record identity is equivalent to associativity on observable records. -/
theorem four :
    (∀ a b c d, pair J t a b c d = pair J t b c a d) ↔
    (∀ a b c, J (J a b) c = J a (J b c)) := by
  constructor
  · intro h a b c
    apply sub_eq_zero.mp
    apply faithful
    intro d
    rw [map_sub,LinearMap.sub_apply,map_sub,sub_eq_zero,
      across (J a b) c d,symm a (J b c),across (J b c) a d]
    exact h a b c d
  · intro h a b c d
    unfold pair
    rw [← across (J a b) c d,← across (J b c) a d,h a b c,symm a (J b c)]

variable (C : Set V) (add : ∀ x ∈ C, ∀ y ∈ C, x + y ∈ C)
  (diag : ∀ x ∈ C, ∀ y ∈ C, pair J t x x y y = pair J t x y x y)

include symm add diag in
theorem firstPolar {a b c : V} (ha : a ∈ C) (hb : b ∈ C) (hc : c ∈ C) :
    pair J t a b c c = pair J t a c b c := by
  have h := diag _ (add _ ha _ hb) _ hc
  have u := diag _ ha _ hc
  have v := diag _ hb _ hc
  simp only [pair,map_add,LinearMap.add_apply,symm b a,symm (J b c) (J a c)] at h u v ⊢
  linarith only [h,u,v]

include symm add diag in
theorem secondPolar {a b c d : V} (ha : a ∈ C) (hb : b ∈ C) (hc : c ∈ C) (hd : d ∈ C) :
    2 * pair J t a b c d = pair J t a c b d + pair J t a d b c := by
  have h := firstPolar J t symm C add diag ha hb (add _ hc _ hd)
  have u := firstPolar J t symm C add diag ha hb hc
  have v := firstPolar J t symm C add diag ha hb hd
  simp only [pair,map_add,LinearMap.add_apply,symm d c] at h u v ⊢
  linarith only [h,u,v]

include symm add diag in
theorem twoSources {a b c d : V} (ha : a ∈ C) (hb : b ∈ C) (hc : c ∈ C) (hd : d ∈ C) :
    pair J t a b c d = pair J t b c a d := by
  have h := secondPolar J t symm C add diag ha hb hc hd
  have k := secondPolar J t symm C add diag hb hc ha hd
  unfold pair at *
  rw [symm b a,symm c a,symm (J b d) (J a c)] at k
  rw [symm (J a d) (J b c)] at h
  linarith only [h,k]

end Inside515.Pair



namespace Inside515.Rank

variable {ι : Type*} (V : Submodule ℝ (ι → ℝ))
    (t : V →ₗ[ℝ] ℝ) (J : V →ₗ[ℝ] V →ₗ[ℝ] V) (y : ι → V)
    (readout : ∀ (x : V) (i : ι), t (J x (y i)) = x.val i)

include readout

/-- Coordinate agreement separates profiles without a positivity hypothesis. -/
theorem separate (x z : V) (h : ∀ i, t (J x (y i)) = t (J z (y i))) : x = z := by
  apply Subtype.ext
  funext i
  exact (readout x i).symm.trans ((h i).trans (readout z i))

/-- A profile orthogonal to every listed record is zero. -/
theorem orthogonalZero (x : V) (h : ∀ i, t (J x (y i)) = 0) : x = 0 := by
  apply Subtype.ext
  funext i
  exact (readout x i).symm.trans (h i)

/-- Stability under comparisons with just the listed records already suffices. -/
theorem stableKernel (W : Submodule ℝ V) (zero : W ≤ LinearMap.ker t)
    (stable : ∀ x ∈ W, ∀ i, J x (y i) ∈ W) : W = ⊥ := by
  apply W.eq_bot_iff.mpr
  intro x hx
  exact orthogonalZero V t J y readout x (fun i => zero (stable x hx i))

theorem invariantKernel (W : Submodule ℝ V) (zero : W ≤ LinearMap.ker t)
    (invariant : ∀ x ∈ W, ∀ z : V, J x z ∈ W) : W = ⊥ :=
  stableKernel V t J y readout W zero (fun x hx i => invariant x hx (y i))

variable [FiniteDimensional ℝ V]

/-- The first-sign functionals exhaust the dual even for an infinite list of probes. -/
theorem readoutsSpan :
    Submodule.span ℝ (Set.range (fun i => t.comp (J.flip (y i)))) =
      (⊤ : Submodule ℝ (Module.Dual ℝ V)) := by
  let f : ι → Module.Dual ℝ V := fun i => t.comp (J.flip (y i))
  let W := Submodule.span ℝ (Set.range f)
  have hz : W.dualCoannihilator = ⊥ := by
    apply W.dualCoannihilator.eq_bot_iff.mpr
    intro x hx
    apply orthogonalZero V t J y readout x
    intro i
    exact (Submodule.mem_dualCoannihilator x).mp hx (f i)
      (Submodule.subset_span (Set.mem_range_self i))
  change W = ⊤
  rw [← Subspace.dualCoannihilator_dualAnnihilator_eq (W := W), hz,
    Submodule.dualAnnihilator_bot]

/-- Left pairing with a record represents every linear functional uniquely. -/
theorem pairingBijective :
    Function.Bijective (fun x : V => (t.comp (J x) : Module.Dual ℝ V)) := by
  let g : V →ₗ[ℝ] Module.Dual ℝ V := ((LinearMap.llcomp ℝ V V ℝ) t).comp J
  have inj : Function.Injective g := by
    intro x z h
    exact separate V t J y readout x z (fun i => DFunLike.congr_fun h (y i))
  have dim : Module.finrank ℝ V = Module.finrank ℝ (Module.Dual ℝ V) :=
    Subspace.dual_finrank_eq.symm
  exact ⟨inj, (LinearMap.injective_iff_surjective_of_finrank_eq_finrank dim).mp inj⟩

/-- Any linear weight, including the distinguished t, lies in the probe span. -/
theorem weightInSpan :
    t ∈ Submodule.span ℝ (Set.range (fun i => t.comp (J.flip (y i)))) := by
  rw [readoutsSpan V t J y readout]
  exact Submodule.mem_top

/-- The probes themselves span, without assuming symmetry of the pairing. -/
theorem recordsSpan : Submodule.span ℝ (Set.range y) = ⊤ := by
  let W := Submodule.span ℝ (Set.range y)
  have hz : W.dualAnnihilator = ⊥ := by
    apply W.dualAnnihilator.eq_bot_iff.mpr
    intro f hf
    obtain ⟨x, rfl⟩ := (pairingBijective V t J y readout).2 f
    have hx : x = 0 := by
      apply orthogonalZero V t J y readout x
      intro i
      exact (Submodule.mem_dualAnnihilator _).mp hf (y i)
        (Submodule.subset_span (Set.mem_range_self i))
    simp [hx]
  exact Submodule.dualAnnihilator_eq_bot_iff.mp hz

/-- The representative is a signed profile. Physical realizability is a separate claim. -/
theorem representsWeight : ∃! e : V, ∀ x : V, t (J e x) = t x := by
  obtain ⟨e, he⟩ := (pairingBijective V t J y readout).2 t
  refine ⟨e, fun x => DFunLike.congr_fun he x, ?_⟩
  intro z hz
  exact separate V t J y readout z e (fun i =>
    (hz (y i)).trans (DFunLike.congr_fun he (y i)).symm)

/-- Invariance on the final probe slot is enough to turn the representative into a unit. -/
theorem unitOfTriples
    (triple : ∀ (a x : V) (i : ι), t (J (J a x) (y i)) = t (J a (J x (y i))))
    (symm : ∀ x z : V, J x z = J z x) :
    ∃! e : V, ∀ x : V, J e x = x ∧ J x e = x := by
  obtain ⟨e, he, _⟩ := representsWeight V t J y readout
  have left (x : V) : J e x = x := by
    apply separate V t J y readout
    intro i
    rw [triple, he]
  refine ⟨e, fun x => ⟨left x, (symm x e).trans (left x)⟩, ?_⟩
  intro z hz
  exact (left z).symm.trans (hz e).2

end Inside515.Rank


namespace Inside515.Letters

/-- An upper bound for a cross-minus rate when the heavy supports are nested.
Here h i is the minus probability for letter i against the second source. -/
theorem heavy {k : ℕ} (p q h : Fin k → ℝ) (τ : ℝ) (ht : 0 < τ)
    (p0 : ∀ i, 0 ≤ p i) (p1 : ∀ i, p i ≤ 1) (q0 : ∀ i, 0 ≤ q i)
    (h0 : ∀ i, 0 ≤ h i) (h1 : ∀ i, h i ≤ 1)
    (nested : ∀ i, τ ≤ p i → τ ≤ q i) :
    (∑ i, p i * h i) ≤ k * τ + (∑ i, q i * h i) / τ := by
  have localBound (i : Fin k) : p i * h i ≤ τ + q i * h i / τ := by
    by_cases hp : τ ≤ p i
    · have step : p i * τ ≤ q i := calc
        _ ≤ 1 * τ := mul_le_mul_of_nonneg_right (p1 i) ht.le
        _ ≤ q i := by simpa using nested i hp
      have e : p i * h i ≤ q i * h i / τ := by
        apply (le_div_iff₀ ht).mpr
        rw [mul_right_comm]
        exact mul_le_mul_of_nonneg_right step (h0 i)
      exact e.trans (le_add_of_nonneg_left ht.le)
    · have e : p i * h i ≤ τ := by
        exact (mul_le_of_le_one_right (p0 i) (h1 i)).trans (le_of_not_ge hp)
      exact e.trans (le_add_of_nonneg_right (div_nonneg (mul_nonneg (q0 i) (h0 i)) ht.le))
  have s := Finset.sum_le_sum (s := Finset.univ) (fun i _ => localBound i)
  simpa [Finset.sum_add_distrib,Finset.sum_div] using s

/-- A concrete five-letter exclusion using both directly observed rates. -/
theorem five {cross self : ℝ} (low : self < 1 / 2000)
    (high : 1 / 10 < cross) (bound : cross ≤ 5 * (1 / 100) + self / (1 / 100)) :
    False := by
  linarith only [low,high,bound]

end Inside515.Letters









namespace Inside515.Unit

section Algebra

variable {V : Type*} [AddCommGroup V] [Module ℝ V]
    (J : V →ₗ[ℝ] V →ₗ[ℝ] V) (symm : ∀ x y, J x y = J y x)

include symm

/-- Adjoining a unit preserves associativity on triples, even without an
assumption that W is closed under multiplication. -/
theorem spanUnitAssoc (e : V) (unit : ∀ x, J e x = x) (W : Submodule ℝ V)
    (assoc : ∀ x ∈ W, ∀ y ∈ W, ∀ z ∈ W, J (J x y) z = J x (J y z)) :
    ∀ x ∈ Submodule.span ℝ {e} ⊔ W, ∀ y ∈ Submodule.span ℝ {e} ⊔ W,
      ∀ z ∈ Submodule.span ℝ {e} ⊔ W, J (J x y) z = J x (J y z) := by
  have right (x : V) : J x e = x := (symm x e).trans (unit x)
  intro x hx y hy z hz
  obtain ⟨a, ha, u, hu, rfl⟩ := Submodule.mem_sup.mp hx
  obtain ⟨b, hb, v, hv, rfl⟩ := Submodule.mem_sup.mp hy
  obtain ⟨c, hc, w, hw, rfl⟩ := Submodule.mem_sup.mp hz
  obtain ⟨r, rfl⟩ := Submodule.mem_span_singleton.mp ha
  obtain ⟨s, rfl⟩ := Submodule.mem_span_singleton.mp hb
  obtain ⟨t, rfl⟩ := Submodule.mem_span_singleton.mp hc
  simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, unit, right,
    assoc u hu v hv w hw]

/-- In an associative commutative product the difference of idempotents
is fixed by cubing. A global unit is unnecessary. -/
theorem cubeDifference (assoc : ∀ x y z, J (J x y) z = J x (J y z))
    (x y : V) (hx : J x x = x) (hy : J y y = y) :
    J (x - y) (J (x - y) (x - y)) = x - y := by
  have vanish : J (J x y) (x - y) = 0 := by
    rw [map_sub, assoc x y x, symm y x, ← assoc x x y, hx, assoc x y y, hy, sub_self]
  rw [← assoc, map_sub J x y, LinearMap.sub_apply, map_sub (J x), map_sub (J y),
    hx, hy, symm y x]
  simp only [map_sub J, LinearMap.sub_apply, vanish]
  rw [map_sub (J x), map_sub (J y), hx, hy, symm y x]
  module

end Algebra

/-- A uniform product bound isolates each idempotent from all others. -/
theorem idempotentGap {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    (J : V →ₗ[ℝ] V →ₗ[ℝ] V) (symm : ∀ x y, J x y = J y x)
    (assoc : ∀ x y z, J (J x y) z = J x (J y z))
    (K : ℝ) (bound : ∀ x y, ‖J x y‖ ≤ K * ‖x‖ * ‖y‖)
    (x y : V) (hx : J x x = x) (hy : J y y = y) :
    x = y ∨ 1 ≤ K ^ 2 * ‖x - y‖ ^ 2 := by
  by_cases eq : x = y
  · exact Or.inl eq
  right
  let d := x - y
  have hd : 0 < ‖d‖ := norm_pos_iff.mpr (sub_ne_zero.mpr eq)
  have sq := bound d d
  have hk : 0 ≤ K * ‖d‖ :=
    nonneg_of_mul_nonneg_left ((norm_nonneg _).trans sq) hd
  have cube := bound d (J d d)
  rw [show J d (J d d) = d from cubeDifference J symm assoc x y hx hy] at cube
  apply le_of_mul_le_mul_left _ hd
  rw [mul_one]
  change ‖d‖ ≤ ‖d‖ * (K ^ 2 * ‖d‖ ^ 2)
  exact cube.trans ((mul_le_mul_of_nonneg_left sq hk).trans_eq (by ring))

section Finite

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] [FiniteDimensional ℝ V]
    (J : V →ₗ[ℝ] V →ₗ[ℝ] V)

/-- Finite dimension makes both the product bound and continuity automatic. -/
theorem productBound :
    (∃ K : ℝ, ∀ x y, ‖J x y‖ ≤ K * ‖x‖ * ‖y‖) ∧ Continuous (fun x => J x x) := by
  let A : V →L[ℝ] V →L[ℝ] V :=
    LinearMap.toContinuousLinearMap (LinearMap.toContinuousLinearMap.toLinearMap.comp J)
  exact ⟨⟨‖A‖, fun x y => A.le_opNorm₂ x y⟩, A.continuous.clm_apply continuous_id⟩

/-- In every compact region there are only finitely many idempotents. -/
theorem compactIdempotents (symm : ∀ x y, J x y = J y x)
    (assoc : ∀ x y z, J (J x y) z = J x (J y z)) (S : Set V) (hs : IsCompact S) :
    {x ∈ S | J x x = x}.Finite := by
  obtain ⟨⟨K, bound⟩, cont⟩ := productBound J
  let T := {x ∈ S | J x x = x}
  have compact : IsCompact T := hs.inter_right (isClosed_eq cont continuous_id)
  have discrete : IsDiscrete T := by
    apply isDiscrete_iff_forall_mem_exists_isOpen.mpr
    intro x hx
    refine ⟨{y : V | K ^ 2 * ‖x - y‖ ^ 2 < 1}, ?_, ?_⟩
    · exact isOpen_lt (continuous_const.mul
        ((continuous_const.sub continuous_id).norm.pow 2)) continuous_const
    · ext y
      constructor
      · rintro ⟨lt, hy⟩
        exact ((idempotentGap J symm assoc K bound x y hx.2 hy.2).resolve_right
          (not_le.mpr lt)).symm
      · rintro rfl
        exact ⟨by simp, hx⟩
  have : CompactSpace T := isCompact_iff_compactSpace.mp compact
  have : DiscreteTopology T := isDiscrete_iff_discreteTopology.mp discrete
  exact Set.finite_coe_iff.mp (finite_of_compact_of_discrete (X := T))

end Finite

end Inside515.Unit

#print axioms Inside515.Raw.across
#print axioms Inside515.Raw.costFlip
#print axioms Inside515.Raw.costZero
#print axioms Inside515.Raw.polarized
#print axioms Inside515.Raw.testAll
#print axioms Inside515.Raw.returnTable
#print axioms Inside515.Raw.stepHidden
#print axioms Inside515.Raw.pathHidden
#print axioms Inside515.Raw.sameFutures
#print axioms Inside515.Raw.splitHidden
#print axioms Inside515.Cut.corner
#print axioms Inside515.Cut.paritySplit
#print axioms Inside515.Pair.four
#print axioms Inside515.Pair.firstPolar
#print axioms Inside515.Pair.secondPolar
#print axioms Inside515.Pair.twoSources
#print axioms Inside515.Rank.separate
#print axioms Inside515.Rank.orthogonalZero
#print axioms Inside515.Rank.stableKernel
#print axioms Inside515.Rank.invariantKernel
#print axioms Inside515.Rank.readoutsSpan
#print axioms Inside515.Rank.pairingBijective
#print axioms Inside515.Rank.weightInSpan
#print axioms Inside515.Rank.recordsSpan
#print axioms Inside515.Rank.representsWeight
#print axioms Inside515.Rank.unitOfTriples
#print axioms Inside515.Letters.heavy
#print axioms Inside515.Letters.five
#print axioms Inside515.Unit.spanUnitAssoc
#print axioms Inside515.Unit.cubeDifference
#print axioms Inside515.Unit.idempotentGap
#print axioms Inside515.Unit.productBound
#print axioms Inside515.Unit.compactIdempotents
