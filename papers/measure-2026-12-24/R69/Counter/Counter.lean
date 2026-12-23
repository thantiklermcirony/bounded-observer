import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace ClockCounter

-- false is the clock state plus. true is minus.
def meet (last : ℕ) (s : Bool × ℕ) : Bool × ℕ :=
  if s.1 then
    if s.2 < last then (false,s.2+1) else s
  else
    if 0 < s.2 then (true,s.2-1) else s

def lap (last : ℕ) (s : Bool × ℕ) : Bool × ℕ :=
  meet last (!s.1,s.2)

def run (last : ℕ) : ℕ → Bool × ℕ
  | 0 => (false,0)
  | n+1 => lap last (run last n)

theorem reversible (m : ℕ) (s : Bool × ℕ) (hs : s.2 ≤ m) :
    meet m (meet m s)=s := by
  rcases s with ⟨b,n⟩
  cases b <;> simp only [meet] at *
  all_goals split_ifs <;> simp_all <;> omega

theorem counts (m n : ℕ) (h : n≤m) : run m n=(false,n) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [run,ih (by omega)]
    simp [lap,meet,show n<m by omega]

theorem turns (m : ℕ) : run m (m+1)=(true,m) := by
  rw [run,counts m m le_rfl]
  simp [lap,meet]

theorem rewinds (m n : ℕ) (h : n≤m) :
    run m (m+1+n)=(true,m-n) := by
  induction n with
  | zero => exact turns m
  | succ n ih =>
    rw [←Nat.add_assoc,run,ih (by omega)]
    simp [lap,meet,show 0<m-n by omega]
    omega

theorem cycles (m : ℕ) : run m (2*(m+1))=(false,0) := by
  rw [show 2*(m+1)=m+1+m+1 by omega, run, rewinds m m le_rfl]
  simp [lap,meet]

theorem kineticBudget (U D A C p z : ℝ)
    (h : z≤(U+2*D*A+(C+D^2)+25)/p)
    (hp : 0<p) (h0 : 0≤z) :
    z*p ≤ U+2*D*A+C+D^2+25 ∧ 0≤z := by
  exact ⟨by linarith [(le_div_iff₀ hp).mp h], h0⟩

theorem returnMargin (error loss r : ℝ) (he : 0≤error)
    (h : error≤r) (hl : loss≤error^2) : 1-r^2≤1-loss := by
  nlinarith

theorem ambiguity (p q e : ℝ) (hp : 1-e≤p) (hq : 1-e≤q) :
    (1-p)+(1-q)≤2*e := by linarith

theorem resource (R p e w : ℝ) (hr : 1≤R)
    (hw : w=e/(32*R)) (hp : 2^20*R^5 ≤ p*e^3) :
    1024*R^3 ≤ p*w^2*e := by
  have h : 0<R := by linarith
  rw [hw]
  field_simp
  linarith

theorem packetError (R p e w loss err : ℝ)
    (hr : 1≤R) (hp : 0<p) (hw : 0<w)
    (hwidth : w=e/(32*R)) (hscale : 2^20*R^5 ≤ p*e^3) (he : 0<e)
    (ha : err ≤ 200*R^3/(p*w^2) + 10*R*w)
    (hz : 0≤err) (hl : loss≤err^2) : loss≤e^2 := by
  have h : 0<R := by linarith
  have hb := resource R p e w hr hwidth hscale
  have hc : 200*R^3/(p*w^2) ≤ e/4 := by
    apply (div_le_iff₀ (mul_pos hp (pow_pos hw 2))).mpr
    linarith [pow_pos h 3]
  have hd : 10*R*w=5*e/16 := by
    rw [hwidth]
    field_simp
    ring
  have hh : err≤e := by linarith
  nlinarith

theorem dimensionLimit {ι : Type*} [Fintype ι]
    (s t : ι → ℝ) (capacity error : ℝ)
    (effect : ∀ i, s i ≤ t i)
    (read : ∀ i, 1-error ≤ s i)
    (total : ∑ i, t i=capacity) :
    (Fintype.card ι : ℝ)*(1-error)≤capacity := by
  rw [←total]
  have h := Finset.sum_le_sum (s:=Finset.univ) (fun i _ => (read i).trans (effect i))
  simp at h
  linarith

theorem finiteCounter (m n : ℕ) (hn : n≤m) (R p e w loss err : ℝ)
    (hr : R=(m:ℝ)+1) (hp : 0<p) (hw : 0<w)
    (hwidth : w=e/(32*R)) (hscale : 2^20*R^5 ≤ p*e^3) (he : 0<e)
    (ha : err ≤ 200*R^3/(p*w^2) + 10*R*w)
    (hz : 0≤err) (hl : loss≤err^2) :
    (run m n).2=n ∧ loss≤e^2 ∧ run m (2*(m+1))=(false,0) := by
  have h : 1≤R := by rw [hr]; linarith [(Nat.cast_nonneg (α:=ℝ) m)]
  exact ⟨by rw [counts m n hn],
    packetError R p e w loss err h hp hw hwidth hscale he ha hz hl,cycles m⟩

end ClockCounter

#print axioms ClockCounter.reversible
#print axioms ClockCounter.counts
#print axioms ClockCounter.turns
#print axioms ClockCounter.rewinds
#print axioms ClockCounter.cycles
#print axioms ClockCounter.kineticBudget
#print axioms ClockCounter.returnMargin
#print axioms ClockCounter.ambiguity
#print axioms ClockCounter.resource
#print axioms ClockCounter.packetError
#print axioms ClockCounter.dimensionLimit
#print axioms ClockCounter.finiteCounter
