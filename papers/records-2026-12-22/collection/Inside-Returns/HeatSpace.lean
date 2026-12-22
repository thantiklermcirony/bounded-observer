import ConeTime
noncomputable section
open Function Finset Passage Real
open scoped Classical
namespace HeatSpace
variable {V : Type*} [Fintype V] [DecidableEq V]
def field (G : SimpleGraph V) (i : V) (x : State V) :=
  ∑ j, if G.Adj i j then bit j x else 0
def score (G : SimpleGraph V) (x : State V) :=
  ∑ i, ∑ j, if G.Adj i j then bit i x * bit j x else 0
def raw (G : SimpleGraph V) (b : ℝ) (x : State V) := exp ((b/2) * score G x)
def mass (G : SimpleGraph V) (b : ℝ) (x : State V) := raw G b x / ∑ y, raw G b y
def logistic (b x : ℝ) := 1 / (1 + exp (-2*b*x))
def condProb (G : SimpleGraph V) (b : ℝ) (i : V) (x : State V) := logistic b (field G i x)
variable (G : SimpleGraph V)

omit [Fintype V] [DecidableEq V] in
theorem strict {b : ℝ} (h : 0 < b) : StrictMono (logistic b) := by
  intro x y l
  unfold logistic
  apply one_div_lt_one_div_of_lt (by positivity)
  exact add_lt_add_right (exp_lt_exp.mpr (by nlinarith)) _

omit [DecidableEq V] in
theorem grows (i : V) : Monotone (field G i) := by
  intro x y e
  apply Finset.sum_le_sum
  intro j _
  have r := e j
  split
  · unfold bit
    cases a : x j <;> cases b : y j <;> norm_num
    rw [a,b] at r
    exact (by decide : ¬ true ≤ false) r
  · exact le_rfl

theorem change (i j : V) (x : State V) :
    field G j (update x i true) - field G j (update x i false) =
      if G.Adj i j then 2 else 0 := by
  unfold field
  rw [← Finset.sum_sub_distrib, Finset.sum_eq_single_of_mem i (mem_univ i)]
  · by_cases h : G.Adj i j
    · norm_num [bit,h,h.symm]
    · have s : ¬ G.Adj j i := fun z => h z.symm
      simp [h,s]
  · intro k _ neq
    simp [bit,Function.update_of_ne neq]

theorem exchange (i : V) (x : State V) :
    score G (update x i true) - score G (update x i false) = 4 * field G i x := by
  let a := update x i true
  let z := update x i false
  have pair (u j : V) :
      (if G.Adj u j then bit u a*bit j a else 0) -
      (if G.Adj u j then bit u z*bit j z else 0) =
      (if i=u then 2*(if G.Adj i j then bit j x else 0) else 0) +
      (if i=j then 2*(if G.Adj i u then bit u x else 0) else 0) := by
    by_cases h : G.Adj u j
    · by_cases p : i=u
      · subst u
        have e := h.ne
        simp [h,e,bit,a,z,update_of_ne e.symm]
        cases x j <;> norm_num
      by_cases q : i=j
      · subst j
        simp [h,h.symm,p,bit,a,z,update_of_ne (Ne.symm p)]
        cases x u <;> norm_num
      simp [p,q,h,bit,a,z,update_of_ne (Ne.symm p),update_of_ne (Ne.symm q)]
    · by_cases p : i=u
      · subst u
        simp [h]
      by_cases q : i=j
      · subst j
        have s : ¬ G.Adj i u := by exact fun e => h e.symm
        simp [h,p,s]
      simp [h,p,q]
  unfold score
  simp only [← Finset.sum_sub_distrib]
  change (∑ u, ∑ j, ((if G.Adj u j then bit u a*bit j a else 0) -
    (if G.Adj u j then bit u z*bit j z else 0))) = _
  simp_rw [pair,Finset.sum_add_distrib]
  rw [Finset.sum_comm]
  simp only [Finset.sum_ite_eq,mem_univ,ite_true,← Finset.mul_sum,field]
  ring

theorem ratio (b : ℝ) (i : V) (x : State V) :
    raw G b (update x i false) = raw G b (update x i true) * exp (-2*b*field G i x) := by
  unfold raw
  rw [← Real.exp_add]
  congr 1
  linear_combination -b/2 * exchange G i x

theorem partition (b : ℝ) : 0 < ∑ y, raw G b y :=
  Finset.sum_pos (fun _ _ => exp_pos _) Finset.univ_nonempty

theorem weights (b : ℝ) (i : V) (x : State V) :
    mass G b (update x i false) * condProb G b i x =
      mass G b (update x i true) * (1 - condProb G b i x) := by
  unfold mass condProb logistic
  rw [ratio]
  have z := partition G b
  field_simp
  ring

variable [Nonempty V] {b c : ℝ}
def rule (hb : 0 < b) (hc : 0 < c) (lc : c ≤ 1) : Rule G where
  p := condProb G b
  w := fun _ => c / Fintype.card V
  a := 1-c
  prob i x := by
    unfold condProb logistic
    exact ⟨by positivity, (div_lt_one (by positivity)).mpr (by linarith [exp_pos (-2*b*field G i x)])⟩
  mono i := (strict hb).monotone.comp (grows G i)
  near i j h x := by
    apply strict hb
    have e := change G i j x
    rw [ite_eq_left h] at e
    linarith
  far i j h x := by
    have e := change G i j x
    rw [ite_eq_right h] at e
    exact congrArg (logistic b) (sub_eq_zero.mp e).symm
  pos _ := by positivity
  idle := sub_nonneg.mpr lc
  total := by
    have n : 0 < (Fintype.card V:ℝ) := by positivity
    simp
    field_simp
    ring

omit [Fintype V] [Nonempty V] in
theorem twice (x : State V) (i : V) : update (update x i (!(x i))) i (!((update x i (!(x i))) i)) = x := by
  simp

omit [Nonempty V] in
theorem cancel (i : V) (f : Pay V)
    (h : ∀ x, f (update x i false) + f (update x i true) = 0) : ∑ x, f x = 0 := by
  let e : Equiv.Perm (State V) := ⟨fun x => update x i (!(x i)),fun x => update x i (!(x i)),
    fun x => twice x i,fun x => twice x i⟩
  have pair (x : State V) : f x + f (e x) = 0 := by
    change f x + f (update x i (!(x i))) = 0
    have g := h x
    cases u : x i
    · rw [show update x i false = x by rw [← u]; simp] at g
      exact g
    · rw [show update x i true = x by rw [← u]; simp] at g
      rw [add_comm]
      exact g
  have r : ∑ x, (f x+f (e x)) = 0 := by simp_rw [pair];simp
  rw [Finset.sum_add_distrib,Equiv.sum_comp] at r
  linarith

theorem legal (hb : 0 < b) (hc : 0 < c) (lc : c ≤ 1) :
    Delay.Law (rule G hb hc lc) (mass G b) := by
  constructor
  · intro x; exact div_pos (exp_pos _) (partition G b)
  intro i g
  rw [← sub_eq_zero,← Finset.sum_sub_distrib]
  apply cancel i
  intro x
  rw [Delay.ignores,Delay.ignores]
  simp only [draw,rule]
  linear_combination (g (update x i true) - g (update x i false)) * weights G b i x

omit [Nonempty V] in
theorem normalized (b : ℝ) : ∑ x, mass G b x = 1 := by
  simp only [mass,← Finset.sum_div,div_self (partition G b).ne']

def coupling (v : ℝ) := log ((1+v)/(1-v))/2

theorem parameters {v : ℝ} (h : 0 < v) (k : v < 1) :
    0 < coupling v ∧ 0 < Supply.accept v ∧ Supply.accept v ≤ 1 ∧
    exp (2*coupling v) = (1+v)/(1-v) := by
  have d : 0 < 1-v := by linarith
  have e : 1 < (1+v)/(1-v) := (one_lt_div d).mpr (by linarith)
  rw [coupling,Supply.accept,Contact.speed,(Supply.weights v).1]
  have u : 0 < log ((1+v)/(1-v)) := log_pos e
  refine ⟨by positivity,by positivity,?_,?_⟩
  · have u₁ : (1+v^2)/2 ≤ 1 := by nlinarith
    have u₂ : (1+3*v^2)/4 ≤ 1 := by nlinarith
    exact (mul_le_of_le_one_right (by positivity) u₂).trans u₁
  · rw [mul_div_cancel₀ _ (by norm_num : (2:ℝ) ≠ 0),exp_log (by positivity)]

end HeatSpace

#print axioms HeatSpace.strict
#print axioms HeatSpace.grows
#print axioms HeatSpace.change
#print axioms HeatSpace.exchange
#print axioms HeatSpace.ratio
#print axioms HeatSpace.partition
#print axioms HeatSpace.weights
#print axioms HeatSpace.twice
#print axioms HeatSpace.cancel
#print axioms HeatSpace.legal
#print axioms HeatSpace.normalized
#print axioms HeatSpace.parameters
