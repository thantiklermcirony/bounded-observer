import Reading
noncomputable section
open Reading Slope Room Prepare
namespace Inside

variable {n q p e : ℝ} {N : ℕ}

def scaled (p n : ℝ) (i : ℕ) := level p i/n

theorem units (R : Run n q p e N) (f : ℝ → ℝ) (i : ℕ) :
    flow (1/n) (q/n) (scaled p n i) f =
    (1-1/n) * (act n q p (f ∘ scaled p n) i - f (scaled p n i)) := by
  have big := R.line.sites
  have pos : 0 < n := by linarith
  have po : 0 < n-1 := by linarith
  have h : scaled p n (i+1) = scaled p n i + 2*(1/n) := by
    simp only [scaled,level,Nat.cast_add,Nat.cast_one]
    ring
  have y : drop (level p i) * (f (scaled p n (i-1))-f (scaled p n i)) =
      drop (level p i) * (f (scaled p n i-2*(1/n))-f (scaled p n i)) := by
    cases i with
    | zero => simp [R.line.zero]
    | succ i =>
      have r : scaled p n (i+1)-2*(1/n) = scaled p n i := by
        simp only [scaled,level,Nat.cast_add,Nat.cast_one]
        ring
      rw [r,Nat.add_sub_cancel]
  unfold act step flow up down
  simp only [Function.comp_apply,h,y]
  unfold scaled rise drop slots
  field_simp
  ring

def var (R : Run n q p e N) :=
  ∑ i, R.eq i * (scaled p n i.val-eqMean R)^2
def pair (R : Run n q p e N) :=
  ∑ i, R.eq i * up (q/n) (scaled p n i.val)

theorem equilibrium (R : Run n q p e N) (hq : |q/n| ≤ 1) :
    Shell (1/n) (q/n) (eqMean R) (var R) (pair R) := by
  have big := R.line.sites
  have pos : 0 < n := by linarith
  let t := fun i : Fin (N+1) => scaled p n i.val
  have h (i : Fin (N+1)) : 0 ≤ t i ∧ t i ≤ 1 := by
    obtain ⟨a,b,_⟩ := R.line.valid i.val (by omega)
    exact ⟨div_nonneg a pos.le,(div_le_iff₀ pos).mpr (by linarith)⟩
  have av : ∑ i, R.eq i * t i = eqMean R := rfl
  apply stationarity R.eq t R.eqPos R.eqSum h _ _ (by positivity) hq
  · intro f
    simp only [t,units R f,mul_left_comm (R.eq _ : ℝ) (1-1/n),← Finset.mul_sum]
    have a := R.inv (f ∘ scaled p n)
    simp only [Function.comp_apply] at a
    simp_rw [mul_sub,Finset.sum_sub_distrib,a,sub_self,mul_zero]
  · simp_rw [mul_sub,Finset.sum_sub_distrib,← Finset.sum_mul,R.eqSum,av,one_mul,sub_self]
  · rw [← av]
    exact ⟨Finset.sum_nonneg fun i _ => mul_nonneg (R.eqPos i) (h i).1,
      le_trans (Finset.sum_le_sum fun i _ =>
        mul_le_of_le_one_right (R.eqPos i) (h i).2) R.eqSum.le⟩


/-- One bound for all conserved totals at one internal reading.
e is a defect per unit slope on adjacent count states. -/
theorem prediction {ι : Type*} [Fintype ι] (w q p : ι → ℝ) (N : ι → ℕ)
    (R : ∀ i, Run n (q i) (p i) e (N i))
    (hn : 8 ≤ n) (hp : ∀ i, 0 ≤ w i) (hw : ∑ i, w i = 1)
    (hq : ∀ i, |q i/n| ≤ 1) {m : ℝ} (hm : |m| ≤ 1)
    (center : ∑ i, w i*(q i/n-m) = 0) (k : ℕ) :
    let V := ∑ i, w i*(q i/n-m)^2
    let err := target m - ∑ i, w i*read (R i) k
    let loss := (1-1/n)^k + 2*e*(1-(1-1/n)^k)
    V/4-2/n-loss ≤ err ∧ err ≤ 2*V+2/n+loss := by
  have pos : 0 < n := by linarith
  have s := pooled w (fun i => q i/n) (fun i => eqMean (R i)) (fun i => var (R i))
    (fun i => pair (R i)) hp hw hm center (by positivity)
    (by rw [div_le_div_iff₀ pos (by norm_num : (0:ℝ)<8)]; linarith)
    (fun i => equilibrium (R i) (hq i))
  have b := average w (fun i => read (R i) k - eqMean (R i)) (a:=0) hp hw
    (b:=(1-1/n)^k+2*e*(1-(1-1/n)^k)) (fun i => by rw [sub_zero]; exact Reading.finite _ _)
  simp_rw [mul_sub,Finset.sum_sub_distrib, sub_zero] at b
  dsimp only at s ⊢
  rw [show 2*(1/n) = 2/n by ring] at s
  rcases abs_le.mp b with ⟨l,u⟩
  constructor <;> linarith [s.1,s.2]

end Inside

#print axioms Inside.units
#print axioms Inside.equilibrium
#print axioms Inside.prediction
