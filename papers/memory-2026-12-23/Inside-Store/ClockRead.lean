import StoreGate
noncomputable section
open Real
namespace ClockRead

variable {ι : Type*} [Fintype ι]

/-- One and the same exchange conserving each bare total cannot distinguish them. -/
theorem blind {H G K : ι → ℝ} {w : ι → ι → ℝ}
    (h : StoreTime.conserving H K w) (u : StoreTime.conserving G K w)
    (p : ι → ℝ) (r t : ℝ) :
    StoreTime.read p H K w r t = StoreTime.read p G K w r t := by
  rw [StoreTime.relative h,StoreTime.relative u]

theorem detune (x : ℝ) :
    sin (2*x)^2 / 4 = sin x^2 * (1 - sin x^2) := by
  rw [sin_two_mul,mul_pow,mul_pow,show cos x ^ 2 = 1-sin x^2 by
    linarith [Real.sin_sq_add_cos_sq x]]
  ring

def avg (w f : ι → ℝ) := ∑ i, w i * f i

theorem variance (w s : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (h : ∑ i, w i = 1) :
    avg w s ^ 2 ≤ avg w (fun i => s i ^ 2) := by
  let m := avg w s
  have g : 0 ≤ ∑ i, w i * (s i - m)^2 :=
    Finset.sum_nonneg fun i _ => mul_nonneg (hw i) (sq_nonneg _)
  have e : (∑ i, w i * (s i - m)^2) =
      avg w (fun i => s i^2) - 2*m*avg w s + m^2*(∑ i, w i) := by
    unfold avg
    rw [Finset.mul_sum,Finset.mul_sum,← Finset.sum_sub_distrib,← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [e,h] at g
  dsimp [m] at g
  linarith

def onRate (a : ℝ) (w s : ι → ℝ) := avg w (fun i => a*s i)
def offRate (a : ℝ) (w s : ι → ℝ) := avg w (fun i => a*s i*(1-s i))
def eitherRate (w s : ι → ℝ) := avg w (fun i => 1-(1-s i)^2)
def bothRate (w s : ι → ℝ) := avg w (fun i => s i^2)

theorem readings (a : ℝ) (w s : ι → ℝ) :
    onRate a w s = a*avg w s ∧
    offRate a w s = a*(avg w s - bothRate w s) ∧
    eitherRate w s = 2*avg w s - bothRate w s := by
  unfold onRate offRate eitherRate bothRate avg
  refine ⟨?_,?_,?_⟩
  · rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring
  · rw [← Finset.sum_sub_distrib,Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring
  · rw [Finset.mul_sum,← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring

theorem sign (a : ℝ) (w s : ι → ℝ) :
    onRate a w s - a/2 * eitherRate w s = a/2 * bothRate w s ∧
    offRate a w s - a/2 * eitherRate w s = -(a/2 * bothRate w s) := by
  obtain ⟨x,y,z⟩ := readings a w s
  rw [x,y,z]
  constructor <;> ring

theorem separation (a : ℝ) (w s : ι → ℝ) (ha : 0 ≤ a)
    (hw : ∀ i, 0 ≤ w i) (h : ∑ i, w i = 1) :
    a * avg w s ^ 2 ≤ onRate a w s - offRate a w s := by
  obtain ⟨x,y,_⟩ := readings a w s
  rw [x,y]
  unfold bothRate
  linarith [mul_le_mul_of_nonneg_left (variance w s hw h) ha]

/-- Even different timing mixtures cannot give equal positive clock activity,
    equal rates of joint ticks and equal detector records. -/
theorem incompatible {κ : Type*} [Fintype κ] {a : ℝ} {w s : ι → ℝ} {u v : κ → ℝ}
    (ha : 0 < a) (matchM : avg w s = avg u v)
    (matchQ : bothRate w s = bothRate u v) (active : 0 < bothRate w s) :
    offRate a w s < onRate a u v := by
  rw [(readings a w s).2.1,(readings a u v).1,← matchM]
  have b := matchQ ▸ active
  rw [matchQ]
  exact mul_lt_mul_of_pos_left (sub_lt_self _ b) ha

theorem oneClock {κ : Type*} [Fintype κ] {a : ℝ} {w s : ι → ℝ} {u v : κ → ℝ}
    (ha : 0 < a) (hw : ∀ i, 0 ≤ w i) (h : ∑ i, w i = 1)
    (matchM : avg w s = avg u v) (active : 0 < avg w s) :
    offRate a w s < onRate a u v := by
  have g := separation a w s ha.le hw h
  have l : 0 < a * avg w s ^ 2 := by positivity
  rw [(readings a u v).1,← matchM,← (readings a w s).1]
  linarith

end ClockRead

#print axioms ClockRead.blind
#print axioms ClockRead.detune
#print axioms ClockRead.variance
#print axioms ClockRead.readings
#print axioms ClockRead.sign
#print axioms ClockRead.separation
#print axioms ClockRead.incompatible
#print axioms ClockRead.oneClock
