import RatioBand
import FirstPair
noncomputable section
open Real FirstPair
namespace Pace

variable {ι : Type*}
def gap (f : ι → ℝ) (i j a b : ι) (k l : ℤ) :=
  k*(f i-f j)-l*(f a-f b)

def left (p : ι → ℝ) (i j a b : ι) (k l : ℤ) :=
  p i ^ k.toNat * p j ^ (-k).toNat * p b ^ l.toNat * p a ^ (-l).toNat

/-- The truncation only matters for equal labels when p is a probability mass. -/
def mass (p : ι → ℝ) (i j a b : ι) (k l : ℤ) :=
  min 1 (left p i j a b k l + left p j i b a k l)

theorem range {p : ι → ℝ} (hp : ∀ i, 0 < p i) (i j a b : ι) (k l : ℤ) :
    0 < mass p i j a b k l ∧ mass p i j a b k l ≤ 1 := by
  have ui := hp i
  have uj := hp j
  have ua := hp a
  have ub := hp b
  unfold mass left
  exact ⟨by positivity,min_le_left _ _⟩

theorem odds {p : ι → ℝ} (hp : ∀ i, 0 < p i) (i j a b : ι) (k l : ℤ) :
    log (left p i j a b k l / left p j i b a k l) =
    gap (fun r => log (p r)) i j a b k l := by
  have ui := hp i
  have uj := hp j
  have ua := hp a
  have ub := hp b
  unfold left gap
  rw [log_div (by positivity) (by positivity)]
  repeat rw [log_mul (by positivity) (by positivity)]
  simp only [log_pow]
  have fk : (k.toNat:ℝ) = k + ((-k).toNat:ℝ) := by
    exact_mod_cast (show (k.toNat:ℤ) = k + ((-k).toNat:ℤ) by omega)
  have fl : (l.toNat:ℝ) = l + ((-l).toNat:ℝ) := by
    exact_mod_cast (show (l.toNat:ℤ) = l + ((-l).toNat:ℤ) by omega)
  rw [fk,fl]
  ring

def guarded (p E : ι → ℝ) : Prop :=
  ∃ δ τ : ℝ, 0 < δ ∧ 0 < τ ∧ ∀ (i j a b : ι) (k l : ℤ) (N : ℕ) (t : ℝ),
    0 < t → t ≤ τ →
    disturb (mass p i j a b k l) N (gap (fun r => log (p r)) i j a b k l) ≤ δ →
    alarm (mass p i j a b k l) N (gap E i j a b k l) t ≤ 1/2

theorem forceBand {p E : ι → ℝ} (hp : ∀ i, 0 < p i) (test : guarded p E) :
    RatioBand.band (fun i => log (p i)) E := by
  obtain ⟨δ,τ,hd,ht,g⟩ := test
  refine ⟨log (1+δ),π/τ,log_pos (by linarith),fun i j a b k l => ?_⟩
  have r := range hp i j a b k l
  exact constrain r.1 r.2 hd ht (g i j a b k l)

theorem allowLaw {p E : ι → ℝ} (hp : ∀ i, 0 < p i) {c d : ℝ}
    (law : ∀ i, E i = d - c*log (p i)) : guarded p E := by
  refine ⟨1/6,1/(1+|(-c)|),by norm_num,by positivity,fun i j a b k l N t u v h => ?_⟩
  have r := range hp i j a b k l
  apply allow r.1 r.2 _ N u v h
  unfold gap
  rw [law i,law j,law a,law b]
  ring

theorem select {p E : ι → ℝ} (hp : ∀ i, 0 < p i) {a b : ι} (h : p b < p a) :
    guarded p E ↔ ∃ c d : ℝ, ∀ i, E i = d - c*log (p i) := by
  have v := (log_lt_log_iff (hp b) (hp a)).mpr h
  exact ⟨fun t => (RatioBand.select (L:=fun r=>log (p r)) v).mp (forceBand hp t),
    fun ⟨_,_,e⟩ => allowLaw hp e⟩

theorem oriented {p E : ι → ℝ} (hp : ∀ i, 0 < p i) {a b : ι}
    (h : p b < p a) (v : E a < E b) : guarded p E ↔ QuietOdds.quiet p E := by
  rw [select hp h, QuietOdds.select hp h v]
  constructor
  · rintro ⟨c,d,law⟩
    refine ⟨c,d,?_,law⟩
    rw [law a,law b] at v
    have z := (log_lt_log_iff (hp b) (hp a)).mpr h
    by_contra! hc
    nlinarith
  · rintro ⟨c,d,_,law⟩
    exact ⟨c,d,law⟩

end Pace

#print axioms Pace.range
#print axioms Pace.odds
#print axioms Pace.forceBand
#print axioms Pace.allowLaw
#print axioms Pace.select
#print axioms Pace.oriented
