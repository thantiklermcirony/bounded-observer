import ClockRead
noncomputable section
open Real ClockRead
namespace GapRead

variable {ι : Type*}

/-- Within an isolated pair, d is population transferred, j is the change
    in mean interaction energy, and b is the initial total energy. -/
theorem cancel {b v k d j : ℝ}
    (energy : (1-d)*b + d*(b+v-k) + j = b) :
    (v-k)*d + j = 0 := by linarith

theorem mix [Fintype ι] {v k : ℝ} (w d j : ι → ℝ)
    (balance : ∀ i, (v-k)*d i + j i = 0) :
    (v-k)*avg w d + avg w j = 0 := by
  unfold avg
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_eq_zero
  intro i _
  linarith [congrArg (fun z : ℝ => w i * z) (balance i)]

theorem identify {v k d j : ℝ} (h : (v-k)*d+j=0) (hd : d ≠ 0) :
    v = k-j/d := by
  have l : j/d=k-v := (div_eq_iff hd).mpr (by linarith)
  linarith

theorem invisible (v k : ℝ) : (v-k)*0+(0:ℝ)=0 := by ring

/-- Residual tolerance r includes any omitted energy change. -/
theorem uncertainty {v k d j r : ℝ} (hd : 0 < d) (h : |(v-k)*d+j| ≤ r) :
    |v-(k-j/d)| ≤ r/d := by
  apply (le_div_iff₀ hd).mpr
  rw [← abs_of_pos hd,← abs_mul,abs_of_pos hd]
  have eq : (v-(k-j/d))*d=(v-k)*d+j := by field_simp; ring
  rwa [eq]

/-- Every active star measurement fixes a gap to the same anchor.
    The remaining offset cannot be read from these data. -/
theorem sameGaps {p E k d j : ι → ℝ} {a : ι} {c : ℝ}
    (h : ∀ i, i ≠ a → (E i-E a-k i)*d i + j i=0)
    (active : ∀ i, i ≠ a → d i ≠ 0) :
    (∀ i, i ≠ a → k i-j i/d i = c*(log (p a) - log (p i))) ↔
    ∃ b : ℝ, ∀ i, E i = b-c*log (p i) := by
  constructor
  · intro g
    refine ⟨E a+c*log (p a),?_⟩
    intro i
    by_cases l : i=a
    · rw [l]; ring
    linarith [identify (h i l) (active i l),g i l]
  · rintro ⟨b,eq⟩ i l
    linarith [identify (h i l) (active i l),eq i,eq a]

theorem compare {p E k d j : ι → ℝ} {a u : ι} {r : ℝ}
    (pos : ∀ i, 0 < p i) (nonuniform : p u < p a) (relative : r ≠ 1)
    (h : ∀ i, i ≠ a → (E i-E a-k i)*d i + j i=0)
    (active : ∀ i, i ≠ a → d i ≠ 0) :
    (∃ c : ℝ, ∀ i, i ≠ a → k i-j i/d i = c*(log (p a)-log (p i))) ↔
    StoreGate.test p E r := by
  rw [StoreGate.select pos nonuniform relative]
  exact exists_congr fun _ => sameGaps h active

/-- Zero memory splitting. A nonzero relative gain is enough to test
    a balanced pair. The transferred fraction is an observed control. -/
theorem blank {v d g y : ℝ} (h : v*d+g*y=0) (hd : d ≠ 0) (hg : g ≠ 0) :
    y = 0 ↔ v = 0 := by
  constructor
  · intro l
    rw [l,mul_zero,add_zero] at h
    exact (mul_eq_zero.mp h).resolve_right hd
  · intro l
    rw [l,zero_mul,zero_add] at h
    exact (mul_eq_zero.mp h).resolve_left hg

/-- A three-level geometric mark has precisely one residual energy gap. -/
theorem three {p E : Fin 3 → ℝ} (pos : ∀ i, 0 < p i)
    (order : p 1 < p 0) (geom : p 0*p 2=p 1*p 1) :
    E 0+E 2-2*E 1 = 0 ↔ ∃ c b : ℝ, ∀ i, E i=b-c*log (p i) := by
  have lp := congrArg Real.log geom
  rw [log_mul (pos 0).ne' (pos 2).ne',log_mul (pos 1).ne' (pos 1).ne'] at lp
  have nz : log (p 0)-log (p 1) ≠ 0 :=
    (sub_pos.mpr (log_lt_log (pos 1) order)).ne'
  constructor
  · intro h
    let c := (E 1-E 0)/(log (p 0)-log (p 1))
    have eq : c*(log (p 0)-log (p 1)) = E 1-E 0 := div_mul_cancel₀ _ nz
    refine ⟨c,E 0+c*log (p 0),?_⟩
    intro i
    fin_cases i
    · change E 0 = E 0+c*log (p 0)-c*log (p 0)
      ring
    · change E 1 = E 0+c*log (p 0)-c*log (p 1)
      linarith
    · change E 2 = E 0+c*log (p 0)-c*log (p 2)
      linarith [congrArg (fun x : ℝ => c*x) lp]
  · rintro ⟨c,b,q⟩
    rw [q 0,q 1,q 2]
    linarith [congrArg (fun x : ℝ => c*x) lp]

/-- A finite readout tests the ideal unbounded-copy premise, in the
    three-level model only, conditional on a closed energy account. -/
theorem nullTest {p E : Fin 3 → ℝ} {g y d r : ℝ}
    (pos : ∀ i, 0 < p i) (order : p 1 < p 0) (geom : p 0*p 2=p 1*p 1)
    (h : (E 0+E 2-2*E 1)*d+g*y=0) (hd : d ≠ 0) (hg : g ≠ 0) (rel : r ≠ 1) :
    y=0 ↔ StoreGate.test p E r := by
  rw [blank h hd hg, three pos order geom, StoreGate.select pos order rel]

/-- Reverse the bit labels in a second run. A stable splitting cancels,
    even when neither its value nor the common gain is known. -/
theorem reversed {v k g a b y z : ℝ} (f : (v-k)*a+g*y=0)
    (r : (v+k)*b+g*z=0) (ha : a ≠ 0) (hb : b ≠ 0) (hg : g ≠ 0) :
    y*b+z*a=0 ↔ v=0 := by
  have bal : 2*v*(a*b)+g*(y*b+z*a)=0 := by
    linarith [congrArg (fun w : ℝ => b*w) f,congrArg (fun w : ℝ => a*w) r]
  constructor
  · intro l
    rw [l,mul_zero,add_zero] at bal
    exact (mul_eq_zero.mp ((mul_eq_zero.mp bal).resolve_right (mul_ne_zero ha hb))).resolve_left
      (by norm_num)
  · intro l
    rw [l,mul_zero,zero_mul,zero_add] at bal
    exact (mul_eq_zero.mp bal).resolve_left hg

theorem reversedTest {p E : Fin 3 → ℝ} {k g a b y z r : ℝ}
    (pos : ∀ i, 0 < p i) (order : p 1 < p 0) (geom : p 0*p 2=p 1*p 1)
    (forward : (E 0+E 2-2*E 1-k)*a+g*y=0)
    (backward : (E 0+E 2-2*E 1+k)*b+g*z=0)
    (ha : a ≠ 0) (hb : b ≠ 0) (hg : g ≠ 0) (rel : r ≠ 1) :
    y*b+z*a=0 ↔ StoreGate.test p E r := by
  rw [reversed forward backward ha hb hg, three pos order geom, StoreGate.select pos order rel]

/-- The oriented detector readings cancel an unknown edge-specific bit gap.
    A single gain is shared by all the probes. -/
def score (a b y z : ι → ℝ) (i : ι) := -(y i / a i + z i / b i)/2

def measures (E k a b y z : ι → ℝ) (o : ι) (g : ℝ) :=
  ∀ i, i ≠ o → a i ≠ 0 ∧ b i ≠ 0 ∧
    (E i-E o-k i)*a i+g*y i = 0 ∧ (E i-E o+k i)*b i+g*z i = 0

theorem recover {E k a b y z : ι → ℝ} {o i : ι} {g : ℝ}
    (data : measures E k a b y z o g) (l : i ≠ o) :
    E i - E o = g * score a b y z i := by
  obtain ⟨ha,hb,f,r⟩ := data i l
  have u := identify f ha
  rw [← sub_neg_eq_add (E i-E o) (k i)] at r
  have v := identify r hb
  unfold score
  rw [mul_div_assoc] at u v
  linarith

theorem allLevels {p E k a b y z : ι → ℝ} {o : ι} {g : ℝ}
    (data : measures E k a b y z o g) (hg : g ≠ 0) :
    (∃ s : ℝ, ∀ i, i ≠ o → score a b y z i = s*(log (p o)-log (p i))) ↔
    ∃ c d : ℝ, ∀ i, E i=d-c*log (p i) := by
  constructor
  · rintro ⟨s,h⟩
    refine ⟨g*s,E o+g*s*log (p o),?_⟩
    intro i
    by_cases l : i=o
    · rw [l]; ring
    have u := recover data l
    rw [h i l] at u
    linarith
  · rintro ⟨c,d,h⟩
    refine ⟨c/g,?_⟩
    intro i l
    apply (mul_right_inj' hg).mp
    rw [← recover data l,← mul_assoc,mul_div_cancel₀ _ hg,h i,h o]
    ring

/-- Alternatively a common nonzero bit splitting k can serve as the unit.
    Each edge may have a different gain g, stable across reversal. -/
theorem bitUnits {v k g a b y z : ℝ} (f : (v-k)*a+g*y=0)
    (r : (v+k)*b+g*z=0) (ha : a ≠ 0) (hb : b ≠ 0) (hk : k ≠ 0) :
    y/a-z/b ≠ 0 ∧ v/k = -(y/a+z/b)/(y/a-z/b) := by
  have u := identify f ha
  rw [← sub_neg_eq_add v k] at r
  have w := identify r hb
  rw [mul_div_assoc] at u w
  have e : g*(y/a-z/b) = 2*k := by linarith
  have m : g*(y/a+z/b) = -2*v := by linarith
  have nz : g*(y/a-z/b) ≠ 0 := e.symm ▸ mul_ne_zero (by norm_num : (2:ℝ) ≠ 0) hk
  have hn := (mul_ne_zero_iff.mp nz).2
  refine ⟨hn, (div_eq_div_iff hk hn).mpr ?_⟩
  apply (mul_right_inj' (mul_ne_zero_iff.mp nz).1).mp
  linarith [congrArg (fun x : ℝ => v*x) e,congrArg (fun x : ℝ => k*x) m]

open InsideKernel.Reconstruction (QuantumWeb)
open WordClock
variable {M : Type*} [Monoid M] [StarMul M] {f : M → ℂ}

/-- One implication chain from the reconstruction through conditional
    gap recovery and the spectral condition to the ordering criterion. -/
theorem one (hf : InsideKernel.Reconstruction.Law f) :
    ∃ n, ∃ Q : QuantumWeb M n, PaceLaw.report f Q ∧
    ∀ (x : M) (p E : Fin n → ℝ), marked f Q x p →
      (∃ i j, p j < p i ∧ E i < E j) →
      ∀ (o : Fin n) (k a b y z : Fin n → ℝ) (g : ℝ), g ≠ 0 →
      measures E k a b y z o g →
      ((∃ s : ℝ, ∀ i, i ≠ o → score a b y z i = s*(log (p o)-log (p i))) ↔
        QuietOdds.quiet p E) := by
  obtain ⟨n,Q,w⟩ := StoreGate.one hf
  refine ⟨n,Q,w.1,?_⟩
  intro x p E mark sign o k a b y z g hg data
  obtain ⟨i,j,hij,ord⟩ := sign
  have h := (w.2 x p E mark ⟨i,j,hij,ord⟩).2 0 (by norm_num)
  rw [allLevels data hg,← h,StoreGate.select mark.2.1 hij (by norm_num : (0:ℝ) ≠ 1)]

end GapRead

#print axioms GapRead.cancel
#print axioms GapRead.mix
#print axioms GapRead.identify
#print axioms GapRead.invisible
#print axioms GapRead.uncertainty
#print axioms GapRead.sameGaps
#print axioms GapRead.compare
#print axioms GapRead.blank
#print axioms GapRead.three
#print axioms GapRead.nullTest
#print axioms GapRead.reversed
#print axioms GapRead.reversedTest
#print axioms GapRead.recover
#print axioms GapRead.allLevels
#print axioms GapRead.bitUnits
#print axioms GapRead.one
