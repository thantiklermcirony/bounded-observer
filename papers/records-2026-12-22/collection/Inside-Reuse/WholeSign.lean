import TwoLabs
noncomputable section
open Matrix QuietLift Passage WeightedRun TwoLabs Finset Function
namespace WholeSign
variable {V F : Type*} [Fintype V] [DecidableEq V] [Fintype F] [DecidableEq F]
  {G : SimpleGraph V} {t : Rule G} {μ : Pay V}
  {J : Matrix F (State V) ℂ} {U : Sq F} {E : State V → Sq F}

def parity (x : State V) := ∏ i, bit i x

omit [DecidableEq V] in
theorem unit (x : State V) : parity x ≠ 0 := by
  unfold parity
  apply Finset.prod_ne_zero_iff.mpr
  intro i _
  unfold bit
  split <;> norm_num

theorem opposite (i : V) (x : State V) :
    parity (update x i false) = -parity (update x i true) := by
  unfold parity
  rw [← Finset.mul_prod_erase _ _ (mem_univ i),← Finset.mul_prod_erase _
    (fun j => bit j (update x i true)) (mem_univ i)]
  have h : ∏ j ∈ univ.erase i, bit j (update x i false) =
      ∏ j ∈ univ.erase i, bit j (update x i true) := by
    apply Finset.prod_congr rfl
    intro j a
    simp [bit,Function.update_of_ne (Finset.mem_erase.mp a).1]
  rw [h]
  simp [bit]

theorem kills (t : Rule G) (f : Pay V) (i : V) :
    ∑ x, (t.w i * draw t.p i f x)*parity x = 0 := by
  apply HeatSpace.cancel i
  intro x
  rw [Delay.ignores,Delay.ignores,opposite]
  ring

theorem eigen (t : Rule G) (y : State V) :
    ∑ x, kernel t y x * parity x = t.a * parity y := by
  simp only [kernel,move,add_mul,Finset.sum_mul,Finset.sum_add_distrib]
  rw [Finset.sum_comm (f:=fun x i => t.w i * draw t.p i (point y) x * parity x)]
  simp_rw [kills]
  simp [point]

def scale (μ : Pay V) (x : State V) := parity x / Real.sqrt (μ x)
def length (μ : Pay V) := Real.sqrt (∑ x, scale μ x ^ 2)
def basisPair (μ : Pay V) : Matrix (State V) Bool ℂ := fun x j =>
  if j then ((scale μ x / length μ : ℝ):ℂ) else (Real.sqrt (μ x) : ℂ)

theorem positive (h : ∀ x, 0 < μ x) : 0 < length μ := by
  apply Real.sqrt_pos.mpr
  refine Finset.sum_pos (fun x _ => sq_pos_of_ne_zero ?_) univ_nonempty
  exact div_ne_zero (unit x) (Real.sqrt_pos.mpr (h x)).ne'

theorem orthogonal [Nonempty V] (h : ∀ x, 0 < μ x) :
    ∑ x, Real.sqrt (μ x) * (scale μ x / length μ) = 0 := by
  have q : ∀ x, Real.sqrt (μ x)*(scale μ x / length μ) = parity x / length μ := by
    intro x
    have p := (Real.sqrt_pos.mpr (h x)).ne'
    rw [scale,← mul_div_assoc,mul_div_cancel₀ _ p]
  simp_rw [q]
  rw [← Finset.sum_div]
  obtain ⟨i⟩ := ‹Nonempty V›
  have u : ∑ x : State V, parity x = 0 := by
    apply HeatSpace.cancel i
    intro x
    rw [opposite,neg_add_cancel]
  rw [u,zero_div]

theorem normalized (h : ∀ x, 0 < μ x) :
    ∑ x, (scale μ x / length μ) * (scale μ x / length μ) = 1 := by
  simp_rw [← sq,div_pow]
  rw [← Finset.sum_div,show (length μ)^2 = ∑ x, scale μ x ^ 2 by
    exact Real.sq_sqrt (Finset.sum_nonneg (fun x _ => sq_nonneg _))]
  exact div_self (Real.sqrt_pos.mp (positive h)).ne'

theorem iso [Nonempty V] (h : ∀ x, 0 < μ x) (m : ∑ x, μ x = 1) :
    (basisPair μ)ᴴ * basisPair μ = 1 := by
  have a := orthogonal h
  have b : ∑ x, (scale μ x / length μ)*Real.sqrt (μ x) = 0 := by
    simpa only [mul_comm] using a
  ext i j
  cases i <;> cases j <;>
    simp [-Complex.ofReal_div,Matrix.mul_apply,basisPair,← Complex.ofReal_mul,← Complex.ofReal_sum,
      Real.mul_self_sqrt (h _).le,a,b,normalized h,m]

theorem action (stat : Delay.Law t μ)
    (s : Calibrated J U E (TwinGate.root μ) (complexK t)) :
    block J U * basisPair μ = basisPair μ * modes t.a := by
  have a : block J U * (TwinGate.root μ)ᴴ = (TwinGate.root μ)ᴴ := by
    rw [block,Matrix.mul_assoc,s.quiet,← Matrix.mul_assoc Jᴴ J,
      s.iso,Matrix.one_mul]
  have z (x : State V) : (Real.sqrt (μ x):ℂ) * ((scale μ x / length μ:ℝ):ℂ) =
      ((parity x / length μ:ℝ):ℂ) := by
    rw [← Complex.ofReal_mul,scale,← mul_div_assoc,mul_div_cancel₀ _ (Real.sqrt_pos.mpr (stat.pos x)).ne']
  have f : amplitudes (TwinGate.root μ) * (block J U * basisPair μ) =
      complexK t * (amplitudes (TwinGate.root μ) * basisPair μ) := by
    rw [← Matrix.mul_assoc,intertwine s,Matrix.mul_assoc]
  ext x j
  rw [modes,Matrix.mul_diagonal]
  cases j
  · have g := congrArg (fun B => B x ()) a
    simpa [TwinGate.root,basisPair,level,Matrix.mul_apply] using g
  · have g := congrArg (fun B => B x true) f
    simp only [amplitudes,Matrix.diagonal_mul,TwinGate.root] at g
    have e : (Real.sqrt (μ x) : ℂ) ≠ 0 := by
      exact_mod_cast (Real.sqrt_pos.mpr (stat.pos x)).ne'
    apply mul_left_cancel₀ e
    rw [g,Matrix.mul_apply]
    simp only [Matrix.diagonal_mul,TwinGate.root,basisPair,ite_true,
      level,← mul_assoc (Real.sqrt (μ x):ℂ),z,complexK]
    simp only [← Complex.ofReal_mul,← Complex.ofReal_sum,← mul_div_assoc,← Finset.sum_div,
      eigen,div_mul_eq_mul_div,mul_comm (parity x) t.a]
end WholeSign
#print axioms WholeSign.unit
#print axioms WholeSign.opposite
#print axioms WholeSign.kills
#print axioms WholeSign.eigen
#print axioms WholeSign.positive
#print axioms WholeSign.orthogonal
#print axioms WholeSign.normalized
#print axioms WholeSign.iso
#print axioms WholeSign.action
