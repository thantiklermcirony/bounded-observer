import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Set.Finite.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Any finite set of labels, with all labels available as centers.
   No metric, linear structure or attainment requirement on the labels. -/
namespace Shape
open Finset Real
noncomputable section

variable {X : Type*}

def risk (c : X → X → ℝ) (s : Finset X) (p : X → ℝ) (z : X) : ℝ :=
  ∑ i ∈ s, p i * c i z

def value (c : X → X → ℝ) (s : Finset X) (p : X → ℝ) : ℝ :=
  sInf (Set.range (risk c s p))

def mix (t : ℝ) (p q : X → ℝ) : X → ℝ :=
  fun i => t*p i+(1-t)*q i

def prob (s : Finset X) (p : X → ℝ) : Prop :=
  (∀ i ∈ s, 0 ≤ p i) ∧ (∑ i ∈ s, p i) = 1

def pair (c : X → X → ℝ) (x y : X) : ℝ :=
  4 * sInf (Set.range (fun z => (c x z + c y z)/2))

def bil (D : X → X → ℝ) (s : Finset X) (p q : X → ℝ) : ℝ :=
  ∑ i ∈ s, ∑ j ∈ s, p i * q j * D i j

def energy (D : X → X → ℝ) (s : Finset X) (p : X → ℝ) : ℝ :=
  bil D s p p / 2

def Q (D : X → X → ℝ) (s : Finset X) (p q : X → ℝ) : ℝ :=
  -bil D s (p-q) (p-q) / 2

def fits (c D : X → X → ℝ) (s : Finset X) (ε : ℝ) : Prop :=
  ∀ p : X → ℝ, prob s p → |energy D s p - value c s p| ≤ ε

theorem prob_mix (s : Finset X) (p q : X → ℝ) (hp : prob s p) (hq : prob s q)
    (t : ℝ) (ht : 0 ≤ t) (hu : t ≤ 1) : prob s (mix t p q) := by
  constructor
  · exact fun i hi => add_nonneg (mul_nonneg ht (hp.1 i hi))
      (mul_nonneg (sub_nonneg.mpr hu) (hq.1 i hi))
  · simp only [mix,sum_add_distrib,← mul_sum,hp.2,hq.2]
    ring

theorem risk_mix (c : X → X → ℝ) (s : Finset X) (p q : X → ℝ) (t : ℝ) (z : X) :
    risk c s (mix t p q) z = t*risk c s p z + (1-t)*risk c s q z := by
  unfold risk
  rw [mul_sum,mul_sum,← sum_add_distrib]
  exact sum_congr rfl (fun _ _ => by unfold mix; ring)

theorem risk_nonneg (c : X → X → ℝ) (s : Finset X) (p : X → ℝ)
    (hc : ∀ i z, 0 ≤ c i z) (hp : prob s p) (z : X) :
    0 ≤ risk c s p z :=
  sum_nonneg (fun i hi => mul_nonneg (hp.1 i hi) (hc i z))

theorem value_le (c : X → X → ℝ) (s : Finset X) (p : X → ℝ)
    (hc : ∀ i z, 0 ≤ c i z) (hp : prob s p) (z : X) :
    value c s p ≤ risk c s p z := by
  have low : BddBelow (Set.range (risk c s p)) := by
    refine ⟨0, ?_⟩
    rintro _ ⟨y,rfl⟩
    exact risk_nonneg c s p hc hp y
  exact csInf_le low (Set.mem_range_self z)

theorem value_concave [Nonempty X] (c : X → X → ℝ) (s : Finset X) (p q : X → ℝ)
    (hc : ∀ i z, 0 ≤ c i z) (hp : prob s p) (hq : prob s q)
    (t : ℝ) (ht : 0 ≤ t) (hu : t ≤ 1) :
    t*value c s p+(1-t)*value c s q ≤ value c s (mix t p q) := by
  apply le_csInf (Set.range_nonempty _)
  rintro _ ⟨z,rfl⟩
  rw [risk_mix]
  exact add_le_add (mul_le_mul_of_nonneg_left (value_le c s p hc hp z) ht)
    (mul_le_mul_of_nonneg_left (value_le c s q hc hq z) (sub_nonneg.mpr hu))

theorem pair_symm (c : X → X → ℝ) (x y : X) : pair c x y = pair c y x := by
  unfold pair
  simp_rw [add_comm (c x _) (c y _)]

theorem pair_nonneg (c : X → X → ℝ) (hc : ∀ i z, 0 ≤ c i z) (x y : X) :
    0 ≤ pair c x y := by
  refine mul_nonneg (by norm_num) (le_csInf ⟨_,Set.mem_range_self x⟩ ?_)
  rintro _ ⟨z,rfl⟩
  exact div_nonneg (add_nonneg (hc x z) (hc y z)) (by norm_num)

theorem pair_zero (c : X → X → ℝ) (hc : ∀ i z, 0 ≤ c i z)
    (h0 : ∀ i, c i i = 0) (x : X) : pair c x x = 0 := by
  apply le_antisymm _ (pair_nonneg c hc x x)
  have low : BddBelow (Set.range (fun z => (c x z + c x z)/2)) := by
    refine ⟨0,?_⟩
    rintro _ ⟨z,rfl⟩
    exact div_nonneg (add_nonneg (hc x z) (hc x z)) (by norm_num)
  have v := csInf_le low (Set.mem_range_self x)
  unfold pair
  rw [h0] at v
  linarith

theorem bil_mix (D : X → X → ℝ) (s : Finset X) (p q f g : X → ℝ) (t : ℝ) :
    bil D s (mix t p q) (mix t f g) =
      t^2*bil D s p f + t*(1-t)*bil D s p g +
      t*(1-t)*bil D s q f + (1-t)^2*bil D s q g := by
  unfold bil
  simp only [mul_sum,← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  unfold mix
  ring

theorem bil_difference (D : X → X → ℝ) (s : Finset X) (p q : X → ℝ) :
    bil D s (p-q) (p-q) =
      bil D s p p - bil D s p q - bil D s q p + bil D s q q := by
  unfold bil
  simp only [← sum_sub_distrib,← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  simp only [Pi.sub_apply]
  ring

theorem bil_symm (D : X → X → ℝ) (s : Finset X) (p q : X → ℝ)
    (sym : ∀ i j, D i j=D j i) : bil D s p q = bil D s q p := by
  unfold bil
  rw [sum_comm]
  apply sum_congr rfl
  intro j _
  apply sum_congr rfl
  intro i _
  rw [sym i j,mul_comm (p i)]

theorem cross (D : X → X → ℝ) (s : Finset X) (p q : X → ℝ)
    (sym : ∀ i j, D i j=D j i) :
    Q D s p q = bil D s p q - energy D s p - energy D s q := by
  unfold energy Q
  rw [bil_difference,bil_symm D s q p sym]
  ring

theorem gap (D : X → X → ℝ) (s : Finset X) (p q : X → ℝ) (t : ℝ) :
    energy D s (mix t p q) - (t*energy D s p + (1-t)*energy D s q) =
      t*(1-t)*Q D s p q := by
  unfold energy Q
  rw [bil_mix,bil_difference]
  ring

theorem midpoint (D : X → X → ℝ) (s : Finset X) (p q : X → ℝ) :
    energy D s (mix (1/2) p q) - (energy D s p+energy D s q)/2 =
      Q D s p q / 4 := by
  linarith only [gap D s p q (1/2)]

theorem negative_type [Nonempty X] (c D : X → X → ℝ) (s : Finset X)
    (hc : ∀ i z, 0 ≤ c i z) (ε : ℝ) (h : fits c D s ε)
    (p q : X → ℝ) (hp : prob s p) (hq : prob s q) :
    -8*ε ≤ Q D s p q := by
  have m := prob_mix s p q hp hq (1/2) (by norm_num) (by norm_num)
  have k := value_concave c s p q hc hp hq (1/2) (by norm_num) (by norm_num)
  linarith only [k,(abs_le.mp (h p hp)).2,(abs_le.mp (h q hq)).2,
    (abs_le.mp (h _ m)).1,midpoint D s p q]

theorem pair_witness (c : X → X → ℝ) (hc : ∀ i z, 0 ≤ c i z) (x y : X)
    (η : ℝ) (hη : 0 < η) :
    ∃ z : X, (c x z+c y z)/2 < pair c x y/4+η := by
  by_contra! h
  have l : pair c x y/4+η ≤ sInf (Set.range (fun z => (c x z+c y z)/2)) := by
    refine le_csInf ⟨_,Set.mem_range_self x⟩ ?_
    rintro _ ⟨z,rfl⟩
    exact h z
  have e := pair_nonneg c hc x y
  unfold pair at l e
  linarith

theorem directional (cost D ε t : ℝ) (ht : 0 < t)
    (h : t*(1-t)*D-ε ≤ t*cost) :
    (1-t)*D-ε/t ≤ cost := by
  apply le_of_mul_le_mul_left _ ht
  rw [mul_sub,mul_div_cancel₀ _ ht.ne',← mul_assoc]
  exact h

theorem exact_bound (cost D : ℝ) (hc : 0 ≤ cost)
    (h : ∀ t : ℝ, 0 < t → t ≤ 1 → (1-t)*D ≤ cost) :
    D ≤ cost := by
  by_contra! k
  have hD : 0 < D := by linarith
  have m := h ((D-cost)/(2*D)) (by exact div_pos (by linarith) (by positivity))
    ((div_le_iff₀ (by positivity)).mpr (by linarith))
  rw [sub_mul,div_mul_eq_mul_div] at m
  have r : (D-cost)*D/(2*D)=(D-cost)/2 := by
    field_simp
  rw [r] at m
  linarith

section Atom
variable [DecidableEq X]

def atom (x : X) : X → ℝ := fun i => if i=x then 1 else 0

theorem atom_prob (s : Finset X) (x : X) (hx : x ∈ s) : prob s (atom x) := by
  constructor
  · intro i _
    unfold atom
    split <;> norm_num
  · simp [atom,hx]

theorem atom_risk (c : X → X → ℝ) (s : Finset X) (x z : X) (hx : x ∈ s) :
    risk c s (atom x) z = c x z := by
  simp [risk,atom,ite_mul,hx]

theorem atom_bil (D : X → X → ℝ) (s : Finset X) (x y : X)
    (hx : x ∈ s) (hy : y ∈ s) :
    bil D s (atom x) (atom y) = D x y := by
  simp [bil,atom,ite_mul,mul_ite,hx,hy]

theorem pair_value (c : X → X → ℝ) (s : Finset X) (x y : X)
    (hx : x ∈ s) (hy : y ∈ s) :
    pair c x y = 4*value c s (mix (1/2) (atom x) (atom y)) := by
  have e : risk c s (mix (1/2) (atom x) (atom y)) =
      (fun z => (c x z+c y z)/2) := by
    funext z
    rw [risk_mix,atom_risk c s x z hx,atom_risk c s y z hy]
    ring
  rw [value,e]
  rfl

theorem two_point_energy (c : X → X → ℝ) (s : Finset X) (x y : X)
    (hc : ∀ i z, 0 ≤ c i z) (h0 : ∀ i, c i i=0)
    (hx : x ∈ s) (hy : y ∈ s) (t : ℝ) :
    energy (pair c) s (mix t (atom x) (atom y))=t*(1-t)*pair c x y := by
  unfold energy
  rw [bil_mix,atom_bil _ s x x hx hx,atom_bil _ s x y hx hy,
    atom_bil _ s y x hy hx,atom_bil _ s y y hy hy,
    pair_zero c hc h0 x,pair_zero c hc h0 y,pair_symm c y x]
  ring
end Atom

theorem fit_direction (c : X → X → ℝ) (s : Finset X) (x z : X)
    (hc : ∀ i y, 0 ≤ c i y) (h0 : ∀ i, c i i=0)
    (hx : x ∈ s) (hz : z ∈ s) (ε : ℝ) (h : fits c (pair c) s ε)
    (t : ℝ) (ht : 0 < t) (hu : t ≤ 1) :
    (1-t)*pair c x z - ε/t ≤ c x z := by
  classical
  have pr := prob_mix s (atom x) (atom z) (atom_prob s x hx) (atom_prob s z hz)
    t ht.le hu
  have a := (abs_le.mp (h _ pr)).2
  have b := value_le c s _ hc pr z
  rw [risk_mix,atom_risk c s x z hx,atom_risk c s z z hz,h0] at b
  rw [two_point_energy c s x z hc h0 hx hz] at a
  exact directional _ _ _ t ht (by linarith)

theorem cost_dominates (c : X → X → ℝ) (s : Finset X) (x z : X)
    (hc : ∀ i y, 0 ≤ c i y) (h0 : ∀ i, c i i=0)
    (hx : x ∈ s) (hz : z ∈ s) (h : fits c (pair c) s 0) :
    pair c x z ≤ c x z := by
  apply exact_bound _ _ (hc x z)
  intro t ht hu
  simpa using fit_direction c s x z hc h0 hx hz 0 h t ht hu

def small (c : X → X → ℝ) (ε : ℝ) : Prop :=
  ∀ s : Finset X, s.card ≤ 4 → fits c (pair c) s ε

theorem four_cost (c : X → X → ℝ) (hc : ∀ i z, 0 ≤ c i z)
    (h0 : ∀ i, c i i=0) (h : small c 0) (x z : X) :
    pair c x z ≤ c x z := by
  classical
  apply cost_dominates c {x,z} x z hc h0 (by simp) (by simp)
  apply h
  have a := card_insert_le x ({z} : Finset X)
  simp only [card_singleton] at a
  exact a.trans (by decide)

theorem four_witness (c : X → X → ℝ) (hc : ∀ i z, 0 ≤ c i z)
    (h0 : ∀ i, c i i=0) (h : small c 0) (x y : X) (η : ℝ) (hη : 0 < η) :
    ∃ m : X, (pair c x m + pair c y m)/2 - pair c x y/4 < η := by
  obtain ⟨m,l⟩ := pair_witness c hc x y η hη
  exact ⟨m,by linarith only [l,four_cost c hc h0 h x m,four_cost c hc h0 h y m]⟩

def row (D : X → X → ℝ) (s : Finset X) (u : X → ℝ) : ℝ :=
  -bil D s u u / 2

theorem normalized_row (D : X → X → ℝ) (s : Finset X) (u p q : X → ℝ)
    (L : ℝ) (e : ∀ i, u i=L/2*(p i-q i)) :
    row D s u = (L/2)^2*Q D s p q := by
  have b : bil D s u u = (L/2)^2*bil D s (p-q) (p-q) := by
    unfold bil
    simp only [mul_sum]
    apply sum_congr rfl
    intro i _
    apply sum_congr rfl
    intro j _
    rw [e i,e j,Pi.sub_apply,Pi.sub_apply]
    ring
  unfold row Q
  rw [b]
  ring

theorem signed_error [Nonempty X] (c D : X → X → ℝ) (s : Finset X)
    (hc : ∀ i z, 0 ≤ c i z) (ε : ℝ) (h : fits c D s ε)
    (u : X → ℝ) (zero : ∑ i ∈ s, u i=0) :
    -2*ε*(∑ i ∈ s, |u i|)^2 ≤ row D s u := by
  let L := ∑ i ∈ s, |u i|
  have hl : 0 ≤ L := sum_nonneg (fun _ _ => abs_nonneg _)
  change -2*ε*L^2 ≤ _
  rcases hl.eq_or_lt with zl|pl
  · have van : ∀ i ∈ s, u i=0 := by
      intro i hi
      have a : |u i| ≤ L := single_le_sum (f:=fun j => |u j|) (fun j _ => abs_nonneg _) hi
      exact abs_nonpos_iff.mp (a.trans zl.ge)
    have a : bil D s u u=0 := by
      apply sum_eq_zero
      intro i hi
      simp [van i hi]
    simp [row,a,← zl]
  · let p := fun i => (|u i| + u i)/L
    let q := fun i => (|u i| - u i)/L
    have hp : prob s p := by
      refine ⟨fun i _ => div_nonneg (by linarith [neg_le_abs (u i)]) pl.le,?_⟩
      dsimp [p]
      simp only [div_eq_mul_inv,← sum_mul,sum_add_distrib,zero,add_zero]
      rw [← div_eq_mul_inv]
      exact div_self pl.ne'
    have hq : prob s q := by
      refine ⟨fun i _ => div_nonneg (sub_nonneg.mpr (le_abs_self (u i))) pl.le,?_⟩
      dsimp [q]
      simp only [div_eq_mul_inv,← sum_mul,sum_sub_distrib,zero,sub_zero]
      rw [← div_eq_mul_inv]
      exact div_self pl.ne'
    have e : ∀ i, u i=L/2*(p i-q i) := by
      intro i
      dsimp [p,q]
      field_simp
      ring
    rw [normalized_row D s u p q L e]
    have a := mul_le_mul_of_nonneg_left (negative_type c D s hc ε h p q hp hq)
      (sq_nonneg (L/2))
    linarith only [a]

theorem cardinal_error [Nonempty X] (c D : X → X → ℝ) (s : Finset X)
    (hc : ∀ i z, 0 ≤ c i z) (ε : ℝ) (he : 0 ≤ ε) (h : fits c D s ε)
    (u : X → ℝ) (zero : ∑ i ∈ s, u i=0) :
    -2*ε*s.card*(∑ i ∈ s, (u i)^2) ≤ row D s u := by
  have q := sq_sum_le_card_mul_sum_sq (s:=s) (f:=fun i => |u i|)
  simp only [sq_abs] at q
  have a : -2*ε ≤ 0 := by linarith
  rw [mul_assoc (-2*ε)]
  exact (mul_le_mul_of_nonpos_left q a).trans (signed_error c D s hc ε h u zero)

section Correction
variable [DecidableEq X]
def liftOff (D : X → X → ℝ) (h : ℝ) (i j : X) : ℝ :=
  D i j + (h - if i=j then h else 0)

theorem off_diagonal (D : X → X → ℝ) (h : ℝ) (s : Finset X)
    (u : X → ℝ) (zero : ∑ i ∈ s, u i=0) :
    row (liftOff D h) s u = row D s u + h/2*(∑ i ∈ s,(u i)^2) := by
  have b : bil (liftOff D h) s u u = bil D s u u - h*(∑ i ∈ s,(u i)^2) := by
    unfold bil
    rw [mul_sum,← sum_sub_distrib]
    apply sum_congr rfl
    intro i hi
    have e : (∑ j ∈ s, u i*u j*h)=0 := by
      rw [← sum_mul,← mul_sum,zero]
      ring
    have f : (∑ j ∈ s, u i*u j*(if i=j then h else 0))=h*(u i)^2 := by
      simp [mul_ite,hi]
      ring
    unfold liftOff
    simp only [mul_add,mul_sub,sum_add_distrib,sum_sub_distrib,e,f]
    ring
  unfold row
  rw [b]
  ring

theorem four_positive [Nonempty X] (c : X → X → ℝ) (s : Finset X)
    (hc : ∀ i z, 0 ≤ c i z) (ε : ℝ) (he : 0 ≤ ε) (h : small c ε)
    (hs : s.card ≤ 4) (u : X → ℝ) (zero : ∑ i ∈ s, u i=0) :
    0 ≤ row (liftOff (pair c) (16*ε)) s u := by
  have v := cardinal_error c (pair c) s hc ε he (h s hs) u zero
  have q : (s.card : ℝ) ≤ 4 := by exact_mod_cast hs
  have a := mul_le_mul_of_nonneg_right q
    (show 0 ≤ ε * (∑ i ∈ s, (u i)^2) from
      mul_nonneg he (sum_nonneg fun _ _ => sq_nonneg _))
  rw [off_diagonal _ _ _ _ zero]
  linarith only [v,a]

end Correction

/- The minimum positive separation test needs just quarter weights.
   Repeating a label in a 1:1:2 test includes the 1:3 case. -/
def quarters [DecidableEq X] (c : X → X → ℝ) (ε : ℝ) : Prop :=
  ∀ s : Finset X, s.card ≤ 4 → ∀ x y m : X, x ∈ s → y ∈ s → m ∈ s →
    let p := mix (1/2) (mix (1/2) (atom x) (atom y)) (atom m)
    |energy (pair c) s p - value c s p| ≤ ε

theorem small_quarters [DecidableEq X] (c : X → X → ℝ) (ε : ℝ) (h : small c ε) :
    quarters c ε := by
  intro s hs x y m hx hy hm
  have p := prob_mix s _ _ (atom_prob s x hx) (atom_prob s y hy)
    (1/2) (by norm_num) (by norm_num)
  exact h s hs _ (prob_mix s _ _ p (atom_prob s m hm) (1/2) (by norm_num) (by norm_num))

theorem quarter_midpoint [DecidableEq X] (c : X → X → ℝ) (hc : ∀ i z, 0 ≤ c i z)
    (h0 : ∀ i, c i i=0) (ε : ℝ) (h : quarters c ε) (x y m : X) :
    pair c x y / 4 - 4*ε ≤ (pair c x m + pair c y m)/2 := by
  classical
  let _ : Nonempty X := ⟨x⟩
  let s : Finset X := {x,y,m}
  have hs : s.card ≤ 4 := by
    have ha := card_insert_le y ({m} : Finset X)
    rw [card_singleton] at ha
    exact (card_insert_le x {y,m}).trans ((Nat.add_le_add_right ha 1).trans (by decide))
  have hx : x ∈ s := by simp [s]
  have hy : y ∈ s := by simp [s]
  have hm : m ∈ s := by simp [s]
  have pr := prob_mix s (atom x) (atom y) (atom_prob s x hx) (atom_prob s y hy)
    (1/2) (by norm_num) (by norm_num)
  have a : -4*ε ≤ Q (pair c) s (mix (1/2) (atom x) (atom y)) (atom m) := by
    have pm := atom_prob s m hm
    have k := value_concave c s _ _ hc pr pm (1/2) (by norm_num) (by norm_num)
    have e := (abs_le.mp (h s hs x y m hx hy hm)).1
    have l : 0 ≤ value c s (atom m) := by
      apply le_csInf (Set.range_nonempty _)
      rintro _ ⟨z,rfl⟩
      exact risk_nonneg c s _ hc pm z
    have d := midpoint (pair c) s (mix (1/2) (atom x) (atom y)) (atom m)
    have v : energy (pair c) s (atom m)=0 := by
      rw [energy,atom_bil _ s m m hm hm,pair_zero c hc h0,zero_div]
    rw [two_point_energy c s x y hc h0 hx hy,v] at d
    linarith only [k,e,l,d,pair_value c s x y hx hy]
  have b : bil (pair c) s (mix (1/2) (atom x) (atom y)) (atom m) =
      (pair c x m + pair c y m)/2 := by
    have e : mix (1/2) (atom m) (atom m)=atom m := by
      funext i
      unfold mix
      ring
    have v := bil_mix (pair c) s (atom x) (atom y) (atom m) (atom m) (1/2)
    rw [e,atom_bil _ s x m hx hm,atom_bil _ s y m hy hm] at v
    linarith only [v]
  rw [cross _ _ _ _ (pair_symm c),b,two_point_energy c s x y hc h0 hx hy,
    energy,atom_bil _ s m m hm hm,pair_zero c hc h0] at a
  linarith

theorem local_midpoint_error (c : X → X → ℝ) (hc : ∀ i z, 0 ≤ c i z)
    (h0 : ∀ i, c i i=0) (ε : ℝ) (h : small c ε) (x y m : X) :
    pair c x y / 4 - 4*ε ≤ (pair c x m + pair c y m)/2 := by
  classical
  exact quarter_midpoint c hc h0 ε (small_quarters c ε h) x y m

theorem local_midpoint (c : X → X → ℝ) (hc : ∀ i z, 0 ≤ c i z)
    (h0 : ∀ i, c i i=0) (h : small c 0) (x y m : X) :
    pair c x y / 4 ≤ (pair c x m + pair c y m)/2 := by
  simpa using local_midpoint_error c hc h0 0 h x y m

theorem quarter_gap [DecidableEq X] (c : X → X → ℝ) (hc : ∀ i z, 0 ≤ c i z)
    (h0 : ∀ i, c i i=0) (ε : ℝ) (h : quarters c ε)
    (x y : X) (mn : ∀ a b, 0 < pair c a b → pair c x y ≤ pair c a b) :
    pair c x y ≤ 16*ε := by
  classical
  by_contra! p
  obtain ⟨m,w⟩ := pair_witness c hc x y ((pair c x y - 16*ε)/16) (by linarith)
  have near : ∀ a, 0 < pair c a m → 3/4*pair c x y - 4*ε ≤ c a m := by
    intro a ha
    have hs : ({a,m} : Finset X).card ≤ 4 := by
      have z := card_insert_le a ({m} : Finset X)
      rw [card_singleton] at z
      exact z.trans (by decide)
    let s : Finset X := {a,m}
    have ha' : a ∈ s := by simp [s]
    have hm : m ∈ s := by simp [s]
    have t := h s hs a m m ha' hm hm
    dsimp only at t
    have eq : mix (1/2) (mix (1/2) (atom a) (atom m)) (atom m)=
        mix (1/4) (atom a) (atom m) := by
      funext i
      unfold mix
      ring
    rw [eq,two_point_energy c s a m hc h0 ha' hm] at t
    have v := value_le c s _ hc (prob_mix s _ _ (atom_prob s a ha') (atom_prob s m hm)
      (1/4) (by norm_num) (by norm_num)) m
    rw [risk_mix,atom_risk c s a m ha',atom_risk c s m m hm,h0] at v
    linarith only [v,(abs_le.mp t).2,mn a m ha]
  have w' := quarter_midpoint c hc h0 ε h x y m
  by_cases k : 0 < pair c x m
  · linarith only [w,p,near x k,hc y m]
  · have l : 0 < pair c y m := by linarith only [k,w',p]
    linarith only [w,p,near y l,hc x m]

theorem minimum_gap (c : X → X → ℝ) (hc : ∀ i z, 0 ≤ c i z)
    (h0 : ∀ i, c i i=0) (ε : ℝ) (h : small c ε)
    (x y : X) (mn : ∀ a b, 0 < pair c a b → pair c x y ≤ pair c a b) :
    pair c x y ≤ 16*ε := by
  classical
  exact quarter_gap c hc h0 ε (small_quarters c ε h) x y mn

theorem no_minimum (c : X → X → ℝ) (hc : ∀ i z, 0 ≤ c i z)
    (h0 : ∀ i, c i i=0) (h : small c 0) (x y : X) (p : 0 < pair c x y) :
    ∃ a b : X, 0 < pair c a b ∧ pair c a b < pair c x y := by
  obtain ⟨m,u⟩ := four_witness c hc h0 h x y (pair c x y/8) (by linarith)
  have l := local_midpoint c hc h0 h x y m
  have v := pair_nonneg c hc x m
  have w := pair_nonneg c hc y m
  rcases v.eq_or_lt with e|k
  · exact ⟨y,m,by linarith,by linarith⟩
  · exact ⟨x,m,k,by linarith⟩

theorem finite_collapse [Finite X] (c : X → X → ℝ) (hc : ∀ i z, 0 ≤ c i z)
    (h0 : ∀ i, c i i=0) (h : small c 0) (x y : X) : pair c x y=0 := by
  apply le_antisymm _ (pair_nonneg c hc x y)
  by_contra! p
  let A : Set (X × X) := {u | 0 < pair c u.1 u.2}
  have e : A.Nonempty := ⟨(x,y),p⟩
  obtain ⟨⟨a,b⟩,v,m⟩ := Set.exists_min_image A (fun u => pair c u.1 u.2)
    (Set.toFinite A) e
  obtain ⟨r,t,hrt,l⟩ := no_minimum c hc h0 h a b v
  exact (not_lt.mpr (m (r,t) hrt)) l

theorem coordinates (x y z : ℝ) :
    ((x-z)^2+(y-z)^2)/2-(x-y)^2/4=((x+y)/2-z)^2 := by
  ring

theorem cauchy (a b c : ℝ) (hb : 0 ≤ b)
    (h : ∀ t : ℝ, 0 ≤ a + 2*t*c + t^2*b) : c^2 ≤ a*b := by
  rcases hb.eq_or_lt with e|p
  · rw [← e,mul_zero]
    by_contra! k
    have hc : c ≠ 0 := by
      intro t
      rw [t] at k
      norm_num at k
    have u := h (-(a+1)/(2*c))
    rw [← e,mul_zero,add_zero] at u
    field_simp at u
    nlinarith
  · have u := h (-c/b)
    field_simp at u
    nlinarith

#print axioms prob_mix
#print axioms risk_mix
#print axioms risk_nonneg
#print axioms value_le
#print axioms value_concave
#print axioms pair_symm
#print axioms pair_nonneg
#print axioms pair_zero
#print axioms bil_mix
#print axioms bil_difference
#print axioms bil_symm
#print axioms cross
#print axioms gap
#print axioms midpoint
#print axioms negative_type
#print axioms pair_witness
#print axioms directional
#print axioms exact_bound
#print axioms atom_prob
#print axioms atom_risk
#print axioms atom_bil
#print axioms pair_value
#print axioms two_point_energy
#print axioms fit_direction
#print axioms cost_dominates
#print axioms four_cost
#print axioms four_witness
#print axioms normalized_row
#print axioms signed_error
#print axioms cardinal_error
#print axioms off_diagonal
#print axioms four_positive
#print axioms small_quarters
#print axioms quarter_midpoint
#print axioms local_midpoint_error
#print axioms local_midpoint
#print axioms quarter_gap
#print axioms minimum_gap
#print axioms no_minimum
#print axioms finite_collapse
#print axioms coordinates
#print axioms cauchy
end
end Shape
