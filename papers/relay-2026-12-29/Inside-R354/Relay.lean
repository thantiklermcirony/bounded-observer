import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.ODE.ExistUnique
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
open Complex
open NormedSpace

/-! R354. The full amplitude on a layered finite relay with unit links.
At level j the number of lower neighbours is j. The number of upper
neighbours is k times the number of free tags. We count the neighbours
in the concrete subset/word graph and use a general differential
equation result. All powers use natural exponents, so no endpoint
division by a sine or cosine occurs.

Main results: pulse_eq identifies the actual operator exponential on
the empty input, transfer gives the amplitude and phase on every final
word, shell gives the binomial level probability, and layer_response
gives the exact marker probability for every time. The generator is
minus i times the unit adjacency operator, realized as a continuous
real-linear map on complex coordinates. The graph and rule of motion
are inputs. No identification of these coordinates with physical
spacetime or of their readout with a measurement is made here. -/

namespace Relay354
noncomputable section
variable {k n : ℕ}

def root (k : ℕ) : ℝ := Real.sqrt k
def c (k : ℕ) (t : ℝ) : ℂ := Real.cos (root k * t)
def s (k : ℕ) (t : ℝ) : ℂ := -I * (Real.sin (root k * t) : ℂ) / root k
def top (k : ℕ) : ℝ := (Real.pi / 2) / root k
def amp (k m j : ℕ) (t : ℝ) : ℂ := c k t ^ m * s k t ^ j

theorem root_pos (hk : 0 < k) : 0 < root k := Real.sqrt_pos_of_pos (by exact_mod_cast hk)

theorem root_ne (hk : 0 < k) : (root k : ℂ) ≠ 0 :=
  ofReal_ne_zero.mpr (root_pos hk).ne'

theorem root_sq (k : ℕ) : (root k : ℂ)^2 = k := by
  rw [←ofReal_pow,root,Real.sq_sqrt (Nat.cast_nonneg k),ofReal_natCast]

theorem angle_deriv (k : ℕ) (t : ℝ) :
    HasDerivAt (fun x : ℝ => root k * x) (root k) t := by
  simpa using (hasDerivAt_id' t).const_mul (root k)

theorem c_deriv (hk : 0 < k) (t : ℝ) :
    HasDerivAt (c k) (-I * k * s k t) t := by
  apply ((Real.hasDerivAt_cos (root k*t)).comp t (angle_deriv k t)).ofReal_comp.congr_deriv
  rw [s,ofReal_mul,ofReal_neg]
  have ne := root_ne hk
  field_simp
  rw [←root_sq k]
  rw [I_sq]
  ring

theorem s_deriv (hk : 0 < k) (t : ℝ) :
    HasDerivAt (s k) (-I * c k t) t := by
  have h := ((Real.hasDerivAt_sin (root k*t)).comp t (angle_deriv k t)).ofReal_comp
  apply ((h.const_mul (-I)).div_const (root k : ℂ)).congr_deriv
  rw [ofReal_mul,c,←mul_assoc,mul_div_cancel_right₀ _ (root_ne hk)]

/-- m free tags and j occupied tags. The zero multiplier handles each
    missing set of neighbours at an endpoint. -/
theorem amp_deriv (hk : 0 < k) (m j : ℕ) (t : ℝ) :
    HasDerivAt (amp k m j)
      (-I * (j * amp k (m+1) (j-1) t + (k:ℂ)*m * amp k (m-1) (j+1) t)) t := by
  apply (((c_deriv hk t).pow m).mul ((s_deriv hk t).pow j)).congr_deriv
  simp only [Pi.pow_apply,amp,pow_succ]
  ring

theorem amp_start (k m j : ℕ) : amp k m j 0 = if j=0 then 1 else 0 := by
  by_cases z : j=0 <;> simp [amp,c,s,z]

theorem top_angle (hk : 0 < k) : root k * top k = Real.pi / 2 :=
  mul_div_cancel₀ _ (root_pos hk).ne'

theorem amp_top (hk : 0 < k) (m j : ℕ) :
    amp k m j (top k) = if m = 0 then (-I / (root k : ℂ)) ^ j else 0 := by
  by_cases z : m=0 <;> simp [amp,c,s,top_angle hk,Real.cos_pi_div_two,Real.sin_pi_div_two,z]

theorem end_weight (hk : 0 < k) (j : ℕ) :
    ‖amp k 0 j (top k)‖ ^ 2 = (1/(k:ℝ)) ^ j := by
  rw [amp_top hk]
  simp only [↓reduceIte]
  rw [norm_pow,norm_div,norm_neg,norm_I,norm_real,Real.norm_of_nonneg
    (root_pos hk).le,←pow_mul,mul_comm j, pow_mul,div_pow,one_pow]
  rw [root,Real.sq_sqrt (Nat.cast_nonneg k)]

variable {V : Type*}

/-- The two neighbour lists are used separately, including the empty
    lists of the first and last levels. -/
structure Net (V : Type*) (n k : ℕ) where
  level : V → ℕ
  below : V → Finset V
  above : V → Finset V
  bound : ∀ i, level i ≤ n
  pred : ∀ i j, j ∈ below i → level j + 1 = level i
  succ : ∀ i j, j ∈ above i → level j = level i + 1
  lower : ∀ i, (below i).card = level i
  upper : ∀ i, (above i).card = k * (n - level i)

def wave (G : Net V n k) (t : ℝ) (i : V) := amp k (n - G.level i) (G.level i) t
def flow (G : Net V n k) (x : V → ℂ) (i : V) :=
  -I * ((∑ j ∈ G.below i, x j) + ∑ j ∈ G.above i, x j)

theorem separate (G : Net V n k) (i : V) : Disjoint (G.below i) (G.above i) := by
  apply Finset.disjoint_left.mpr
  intro j h b
  have a := G.pred i j h
  have e := G.succ i j b
  omega

theorem lower_sum (G : Net V n k) (i : V) (t : ℝ) :
    ∑ j ∈ G.below i, wave G t j =
      G.level i * amp k (n-G.level i+1) (G.level i-1) t := by
  have a (j : V) (h : j ∈ G.below i) :
      wave G t j = amp k (n-G.level i+1) (G.level i-1) t := by
    have e := G.pred i j h
    have b := G.bound i
    rw [wave,show n-G.level j=n-G.level i+1 by omega,
      show G.level j=G.level i-1 by omega]
  rw [Finset.sum_eq_card_nsmul a,G.lower,nsmul_eq_mul]

theorem upper_sum (G : Net V n k) (i : V) (t : ℝ) :
    ∑ j ∈ G.above i, wave G t j =
      (k : ℂ) * ((n-G.level i : ℕ) : ℂ) * amp k (n-G.level i-1) (G.level i+1) t := by
  have a (j : V) (h : j ∈ G.above i) :
      wave G t j = amp k (n-G.level i-1) (G.level i+1) t := by
    have e := G.succ i j h
    rw [wave,e,show n-(G.level i+1)=n-G.level i-1 by omega]
  rw [Finset.sum_eq_card_nsmul a,G.upper,nsmul_eq_mul,Nat.cast_mul]

theorem schrodinger (G : Net V n k) (hk : 0 < k) (i : V) (t : ℝ) :
    HasDerivAt (fun x => wave G x i) (flow G (wave G t) i) t := by
  rw [flow,lower_sum,upper_sum]
  exact amp_deriv hk _ _ _

theorem wave_start (G : Net V n k) (i : V) :
    wave G 0 i = if G.level i = 0 then 1 else 0 := amp_start _ _ _

theorem wave_top (G : Net V n k) (hk : 0 < k) (i : V) :
    wave G (top k) i =
      if G.level i = n then (-I / (root k : ℂ)) ^ n else 0 := by
  rw [wave,amp_top hk]
  have b := G.bound i
  by_cases h : G.level i=n
  · simp [h]
  · simp [h,show n-G.level i ≠ 0 by omega]

variable [Fintype V]

def generator (G : Net V n k) : (V → ℂ) →L[ℝ] (V → ℂ) :=
  LinearMap.toContinuousLinearMap {
    toFun := flow G
    map_add' := by
      intro x y
      ext i
      simp only [flow,Pi.add_apply,Finset.sum_add_distrib]
      ring
    map_smul' := by
      intro t x
      ext i
      simp only [flow,Pi.smul_apply,Complex.real_smul,RingHom.id_apply,←Finset.mul_sum]
      ring }

theorem solution (G : Net V n k) (hk : 0 < k) (t : ℝ) :
    HasDerivAt (wave G) (generator G (wave G t)) t := by
  exact hasDerivAt_pi.mpr fun i => schrodinger G hk i t

theorem unique (G : Net V n k) (hk : 0 < k) {x : ℝ → V → ℂ}
    (ode : ∀ t, HasDerivAt x (generator G (x t)) t) (start : x 0 = wave G 0) :
    x = wave G :=
  ODE_solution_unique_univ (v := fun _ => generator G) (s := fun _ => Set.univ)
    (fun _ => (generator G).lipschitzWith.lipschitzOnWith)
    (fun t => ⟨ode t,Set.mem_univ _⟩)
    (fun t => ⟨solution G hk t,Set.mem_univ _⟩) start

theorem exponential (G : Net V n k) (hk : 0 < k) :
    (fun t : ℝ => NormedSpace.exp (t • generator G) (wave G 0)) = wave G := by
  apply unique G hk
  · intro t
    have e := (hasDerivAt_exp_smul_const' (generator G) t).clm_apply
      (hasDerivAt_const t (wave G 0))
    simp only [map_zero,add_zero] at e
    exact e
  · have a : (0:ℝ) • generator G = 0 := by
      ext x y
      exact zero_smul ℝ (generator G x y)
    have b : NormedSpace.exp ((0:ℝ) • generator G) = 1 :=
      (congrArg NormedSpace.exp a).trans NormedSpace.exp_zero
    exact congrArg (fun f : (V → ℂ) →L[ℝ] (V → ℂ) => f (wave G 0)) b

/- Concrete finite graph. The newest letter is at the head of the
   stored list. This reverses the printed word order in relay.py. -/
structure Node (T A : Type*) where
  used : Finset T
  word : List A
  valid : word.length = used.card
  deriving DecidableEq

variable {T A : Type*}

def empty (T A : Type*) : Node T A := ⟨∅,[],by simp⟩

theorem node_eq {v w : Node T A} (tags : v.used=w.used) (letters : v.word=w.word) :
    v=w := by
  cases v
  cases w
  congr

theorem empty_iff (v : Node T A) : v.used.card = 0 ↔ v = empty T A := by
  constructor
  · intro h
    exact node_eq (Finset.card_eq_zero.mp h) (List.length_eq_zero_iff.mp (v.valid.trans h))
  · rintro rfl
    rfl

section
variable [Fintype T] [Fintype A] [DecidableEq T] [DecidableEq A]

instance : Fintype (Node T A) :=
  Fintype.ofSurjective
    (fun p : Σ s : Finset T, List.Vector A s.card =>
      (⟨p.1,p.2.toList,p.2.toList_length⟩ : Node T A))
    (fun v => ⟨⟨v.used,⟨v.word,v.valid⟩⟩,rfl⟩)

def takeOff (v : Node T A) (x : ↥v.used) : Node T A :=
  ⟨v.used.erase x.val,v.word.tail,by
    rw [List.length_tail,v.valid,Finset.card_erase_of_mem x.property]⟩

def putOn (v : Node T A) (a : A × ↥(v.usedᶜ)) : Node T A :=
  ⟨insert a.2.val v.used, a.1 :: v.word,by
    rw [List.length_cons,v.valid,Finset.card_insert_of_notMem (Finset.mem_compl.mp a.2.property)]⟩

def previous (v : Node T A) : Finset (Node T A) := v.used.attach.image (takeOff v)
def following (v : Node T A) : Finset (Node T A) :=
  (Finset.univ ×ˢ (v.usedᶜ).attach).image (putOn v)

omit [Fintype T] [Fintype A] [DecidableEq A] in
theorem takeOff_inj (v : Node T A) : Function.Injective (takeOff v) := by
  intro i j h
  apply Subtype.ext
  exact (v.used.erase_inj i.property).mp (congrArg Node.used h)

omit [Fintype A] [DecidableEq A] in
theorem putOn_inj (v : Node T A) : Function.Injective (putOn v) := by
  intro i j h
  apply Prod.ext
  · exact (List.cons.inj (congrArg Node.word h)).1
  · apply Subtype.ext
    exact (Finset.insert_inj (Finset.mem_compl.mp i.2.property)).mp (congrArg Node.used h)

omit [Fintype T] [Fintype A] in
theorem previous_count (v : Node T A) : (previous v).card = v.used.card := by
  rw [previous,Finset.card_image_of_injective _ (takeOff_inj v),Finset.card_attach]

theorem following_count (v : Node T A) :
    (following v).card = Fintype.card A * (Fintype.card T - v.used.card) := by
  rw [following,Finset.card_image_of_injective _ (putOn_inj v),Finset.card_product,
    Finset.card_univ,Finset.card_attach,Finset.card_compl]

omit [Fintype T] [Fintype A] in
theorem previous_rank (v w : Node T A) (h : w ∈ previous v) :
    w.used.card + 1 = v.used.card := by
  obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp h
  have p := Finset.card_pos.mpr (show v.used.Nonempty from ⟨i.val,i.property⟩)
  change (v.used.erase i.val).card+1=v.used.card
  rw [Finset.card_erase_of_mem i.property]
  omega

theorem following_rank (v w : Node T A) (h : w ∈ following v) :
    w.used.card = v.used.card + 1 := by
  obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp h
  exact Finset.card_insert_of_notMem (Finset.mem_compl.mp i.2.property)

theorem unit_links (v w : Node T A) : w ∈ following v ↔ v ∈ previous w := by
  constructor
  · intro h
    obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp h
    let a : ↥(putOn v i).used := ⟨i.2.val,Finset.mem_insert_self _ _⟩
    apply Finset.mem_image.mpr
    exact ⟨a,Finset.mem_attach _ _,node_eq
      (Finset.erase_insert (Finset.mem_compl.mp i.2.property)) rfl⟩
  · intro h
    obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp h
    have p : w.word ≠ [] :=
      List.length_pos_iff.mp (by rw [w.valid]; exact Finset.card_pos.mpr ⟨_,i.property⟩)
    let b : ↥((takeOff w i).usedᶜ) :=
      ⟨i.val,Finset.mem_compl.mpr (Finset.notMem_erase _ _)⟩
    apply Finset.mem_image.mpr
    exact ⟨(w.word.head p,b),Finset.mem_product.mpr ⟨Finset.mem_univ _,Finset.mem_attach _ _⟩,
      node_eq (Finset.insert_erase i.property) (List.cons_head_tail p)⟩

def device (T A : Type*) [Fintype T] [Fintype A] [DecidableEq T] [DecidableEq A] :
    Net (Node T A) (Fintype.card T) (Fintype.card A) where
  level v := v.used.card
  below := previous
  above := following
  bound v := Finset.card_le_univ v.used
  pred := previous_rank
  succ := following_rank
  lower := previous_count
  upper := following_count


def launch (T A : Type*) [DecidableEq T] [DecidableEq A] (v : Node T A) : ℂ :=
  if v = empty T A then 1 else 0

def pulse (T A : Type*) [Fintype T] [Fintype A] [DecidableEq T] [DecidableEq A] (t : ℝ) :=
  NormedSpace.exp (t • generator (device T A)) (launch T A)

theorem launch_eq (T A : Type*) [Fintype T] [Fintype A] [DecidableEq T] [DecidableEq A] :
    launch T A = wave (device T A) 0 := by
  funext x
  rw [wave_start]
  change _ = if x.used.card = 0 then _ else _
  simp only [empty_iff,launch]

theorem pulse_eq (hk : 0 < Fintype.card A) (t : ℝ) (v : Node T A) :
    pulse T A t v =
      amp (Fintype.card A) (Fintype.card T - v.used.card) v.used.card t := by
  rw [pulse,launch_eq]
  exact congrFun (congrFun (exponential (device T A) hk) t) v

theorem transfer (hk : 0 < Fintype.card A) (v : Node T A) :
    pulse T A (top (Fintype.card A)) v =
      if v.used = Finset.univ then (-I / (root (Fintype.card A) : ℂ)) ^ Fintype.card T
      else 0 := by
  rw [pulse_eq hk]
  have h := wave_top (device T A) hk v
  change _ = if v.used.card = Fintype.card T then _ else _ at h
  simp only [Finset.card_eq_iff_eq_univ] at h
  exact h

theorem weight (hk : 0 < Fintype.card A) (v : Node T A) :
    ‖pulse T A (top (Fintype.card A)) v‖ ^ 2 =
      if v.used = Finset.univ then (1/(Fintype.card A : ℝ)) ^ Fintype.card T else 0 := by
  by_cases h : v.used = Finset.univ
  · rw [pulse_eq hk,h,Finset.card_univ,Nat.sub_self,end_weight hk,ite_eq_left rfl]
  · simp [transfer hk,h]

def fullEquiv (T A : Type*) [Fintype T] :
    {v : Node T A // v.used = Finset.univ} ≃ List.Vector A (Fintype.card T) where
  toFun v := ⟨v.val.word, v.val.valid.trans ((Finset.card_eq_iff_eq_univ _).mpr v.property)⟩
  invFun w := ⟨⟨Finset.univ,w.toList, w.toList_length.trans Finset.card_univ.symm⟩,rfl⟩
  left_inv v := Subtype.ext (node_eq v.property.symm rfl)
  right_inv _ := rfl

theorem full_count (T A : Type*) [Fintype T] [Fintype A] [DecidableEq T] [DecidableEq A] :
    (Finset.univ.filter (fun v : Node T A => v.used = Finset.univ)).card =
      Fintype.card A ^ Fintype.card T := by
  rw [← Fintype.card_subtype,Fintype.card_congr (fullEquiv T A),card_vector]

theorem arrival (T : Type*) [Fintype T] [DecidableEq T] (hk : 0 < Fintype.card A) :
    ∑ v, ‖pulse T A (top (Fintype.card A)) v‖ ^ 2 = 1 := by
  simp only [weight hk,←Finset.sum_filter,Finset.sum_const,full_count,nsmul_eq_mul,
    Nat.cast_pow,←mul_pow]
  have ne : (Fintype.card A : ℝ) ≠ 0 := by exact_mod_cast hk.ne'
  rw [mul_one_div_cancel ne,one_pow]

/-- Reversing the same generator works for every input state. -/
theorem inverse (G : Net V n k) (t : ℝ) (x : V → ℂ) :
    NormedSpace.exp (-(t • generator G)) (NormedSpace.exp (t • generator G) x) = x := by
  let B := t • generator G
  have a : NormedSpace.exp (-B) * NormedSpace.exp B = 1 := by
    have room (x : (V → ℂ) →L[ℝ] (V → ℂ)) :
        x ∈ Metric.eball 0 (expSeries ℝ ((V → ℂ) →L[ℝ] (V → ℂ))).radius := by
      rw [expSeries_radius_eq_top,Metric.mem_eball]
      exact edist_lt_top _ _
    rw [← NormedSpace.exp_add_of_commute_of_mem_ball (Commute.refl B).neg_left
      (room (-B)) (room B),neg_add_cancel,NormedSpace.exp_zero]
  exact congrArg (fun f : (V → ℂ) →L[ℝ] (V → ℂ) => f x) a

/-- Split the jth level into a subset of tags and a length-j word. -/
def levelEquiv (T A : Type*) (j : ℕ) :
    {v : Node T A // v.used.card = j} ≃
      {s : Finset T // s.card = j} × List.Vector A j where
  toFun v := (⟨v.val.used,v.property⟩,⟨v.val.word,v.val.valid.trans v.property⟩)
  invFun p := ⟨⟨p.1.val,p.2.toList, p.2.toList_length.trans p.1.property.symm⟩,p.1.property⟩
  left_inv _ := rfl
  right_inv _ := rfl

theorem level_count (T A : Type*) [Fintype T] [Fintype A] [DecidableEq T] [DecidableEq A]
    (j : ℕ) :
    (Finset.univ.filter (fun v : Node T A => v.used.card = j)).card =
      (Fintype.card T).choose j * (Fintype.card A) ^ j := by
  have h : Finset.univ.filter (fun s : Finset T => s.card = j) =
      Finset.powersetCard j Finset.univ := by
    ext s
    simp [Finset.mem_powersetCard]
  rw [← Fintype.card_subtype,Fintype.card_congr (levelEquiv T A j),Fintype.card_prod,
    card_vector,Fintype.card_subtype,h,Finset.card_powersetCard,Finset.card_univ]

theorem total_count (T A : Type*) [Fintype T] [Fintype A] [DecidableEq T] [DecidableEq A] :
    Fintype.card (Node T A) = (Fintype.card A + 1) ^ Fintype.card T := by
  have h : Set.MapsTo (fun v : Node T A => v.used.card) ↑(Finset.univ : Finset (Node T A))
      ↑(Finset.range (Fintype.card T+1)) :=
    fun v _ => Finset.mem_range.mpr (Nat.lt_succ_of_le (Finset.card_le_univ v.used))
  rw [← Finset.card_univ,Finset.card_eq_sum_card_fiberwise h,add_pow]
  apply Finset.sum_congr rfl
  intro j _
  simp [level_count,mul_comm]

def mass (k n j : ℕ) (t : ℝ) : ℝ :=
  (Real.sin (root k*t)^2)^j * (Real.cos (root k*t)^2)^(n-j) * n.choose j

theorem mass_eq (hk : 0 < k) (n j : ℕ) (t : ℝ) :
    ((n.choose j * k ^ j : ℕ) : ℝ) * ‖amp k (n-j) j t‖ ^ 2 = mass k n j t := by
  have cc : ‖c k t‖^2 = Real.cos (root k*t)^2 := by
    rw [c,norm_real,Real.norm_eq_abs,sq_abs]
  have ss : (k:ℝ) * ‖s k t‖^2 = Real.sin (root k*t)^2 := by
    rw [s,norm_div,norm_mul,norm_neg,norm_I,one_mul,norm_real,norm_real,
      Real.norm_eq_abs,Real.norm_eq_abs,div_pow,sq_abs,sq_abs,root,
      Real.sq_sqrt (Nat.cast_nonneg k)]
    exact mul_div_cancel₀ _ (by exact_mod_cast hk.ne')
  rw [amp,norm_mul,mul_pow,norm_pow,norm_pow,← pow_mul,mul_comm (n-j) 2,pow_mul,
    ← pow_mul _ j,mul_comm j 2,pow_mul,cc,Nat.cast_mul,Nat.cast_pow,mass,←ss,mul_pow]
  ring

theorem shell (T : Type*) [Fintype T] [DecidableEq T]
    (hk : 0 < Fintype.card A) (j : ℕ) (t : ℝ) :
    ∑ v : Node T A with v.used.card = j, ‖pulse T A t v‖^2 =
      mass (Fintype.card A) (Fintype.card T) j t := by
  have h (v : Node T A) (hv : v ∈ Finset.univ.filter (fun x : Node T A => x.used.card = j)) :
      ‖pulse T A t v‖^2 = ‖amp (Fintype.card A) (Fintype.card T-j) j t‖^2 := by
    rw [pulse_eq hk,(Finset.mem_filter.mp hv).2]
  rw [Finset.sum_eq_card_nsmul h,level_count,nsmul_eq_mul,mass_eq hk]

theorem normalized (T : Type*) [Fintype T] [DecidableEq T]
    (hk : 0 < Fintype.card A) (t : ℝ) :
    ∑ v : Node T A, ‖pulse T A t v‖^2 = 1 := by
  have h (v : Node T A) (_ : v ∈ Finset.univ) :
      v.used.card ∈ Finset.range (Fintype.card T+1) :=
    Finset.mem_range.mpr (Nat.lt_succ_of_le (Finset.card_le_univ v.used))
  rw [← Finset.sum_fiberwise_of_maps_to (g:=fun v => v.used.card) h]
  simp only [shell T hk,mass,← add_pow,Real.sin_sq_add_cos_sq,one_pow]

/- The rth moved marker has the (zero-based) rth letter in the
   reversed stored word. A missing marker contributes no weight. -/
def permute (T : Type*) (e : Equiv.Perm A) : Node T A ≃ Node T A where
  toFun v := ⟨v.used, v.word.map e, (List.length_map _).trans v.valid⟩
  invFun v := ⟨v.used, v.word.map e.symm, (List.length_map _).trans v.valid⟩
  left_inv v := by
    refine node_eq rfl ?_
    change (v.word.map e).map e.symm = v.word
    simp
  right_inv v := by
    refine node_eq rfl ?_
    change (v.word.map e.symm).map e = v.word
    simp

def marker (T : Type*) [Fintype T] [DecidableEq T] (t : ℝ) (r : ℕ) (a : A) : ℝ :=
  ∑ v : Node T A, if v.word.reverse[r]? = some a then ‖pulse T A t v‖^2 else 0

theorem all_equal (T : Type*) [Fintype T] [DecidableEq T]
    (hk : 0 < Fintype.card A) (t : ℝ) (r : ℕ) (a b : A) :
    marker T t r a = marker T t r b := by
  unfold marker
  apply Finset.sum_equiv (permute T (Equiv.swap a b)) (by simp)
  intro v _
  rw [pulse_eq hk,pulse_eq hk]
  change _ = if (v.word.map (Equiv.swap a b)).reverse[r]? = some b then
    ‖amp (Fintype.card A) (Fintype.card T - v.used.card) v.used.card t‖ ^ 2 else 0
  rw [← List.map_reverse,List.getElem?_map]
  cases v.word.reverse[r]? with
  | none => simp
  | some x =>
    have e : (Equiv.swap a b) x = b ↔ x = a :=
      ⟨fun h => (Equiv.swap a b).injective (h.trans (Equiv.swap_apply_left a b).symm),
        fun h => h ▸ Equiv.swap_apply_left a b⟩
    simp only [Option.map_some,Option.some.injEq,e]

theorem layer_total (T : Type*) [Fintype T] [DecidableEq T]
    (hk : 0 < Fintype.card A) (t : ℝ) (r : ℕ) (a : A) :
    Fintype.card A * marker T t r a =
      ∑ v : Node T A, if r < v.used.card then ‖pulse T A t v‖^2 else 0 := by
  have e (b : A) (_ : b ∈ Finset.univ) : marker T t r b = marker T t r a :=
    all_equal T hk t r b a
  rw [← nsmul_eq_mul,← Finset.card_univ (α:=A),←Finset.sum_eq_card_nsmul e]
  unfold marker
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro v _
  have k := (List.length_reverse (as:=v.word)).trans v.valid
  by_cases h : r < v.used.card
  · rw [List.getElem?_eq_getElem (show r < v.word.reverse.length by omega)]
    simp [h]
  · rw [List.getElem?_eq_none (show v.word.reverse.length ≤ r by omega)]
    simp [h]

theorem layer_response (T : Type*) [Fintype T] [DecidableEq T]
    (hk : 0 < Fintype.card A) (t : ℝ) (r : ℕ) (a : A) :
    Fintype.card A * marker T t r a =
      ∑ j ∈ Finset.range (Fintype.card T+1),
        if r < j then mass (Fintype.card A) (Fintype.card T) j t else 0 := by
  have h (v : Node T A) (_ : v ∈ Finset.univ) :
      v.used.card ∈ Finset.range (Fintype.card T+1) :=
    Finset.mem_range.mpr (Nat.lt_succ_of_le (Finset.card_le_univ v.used))
  rw [layer_total T hk,← Finset.sum_fiberwise_of_maps_to (g:=fun v => v.used.card) h]
  apply Finset.sum_congr rfl
  intro j _
  rw [← shell T hk]
  trans ∑ v : Node T A with v.used.card = j, if r < j then ‖pulse T A t v‖^2 else 0
  · apply Finset.sum_congr rfl
    intro v hv
    rw [(Finset.mem_filter.mp hv).2]
  · rw [Finset.sum_ite_irrel,Finset.sum_const_zero]

/-- At the first transfer time every occupied marker has uniform
    marginal across layers. The condition excludes nonexistent tags. -/
theorem layer_arrival (T : Type*) [Fintype T] [DecidableEq T]
    (hk : 0 < Fintype.card A) (r : ℕ) (hr : r < Fintype.card T) (a : A) :
    Fintype.card A * marker T (top (Fintype.card A)) r a = 1 := by
  rw [layer_total T hk,← arrival T hk]
  apply Finset.sum_congr rfl
  intro v _
  by_cases h : v.used = Finset.univ
  · rw [h,Finset.card_univ,ite_eq_left hr]
  · simp [weight hk,h]

end
end
end Relay354
#print axioms Relay354.root_pos
#print axioms Relay354.root_ne
#print axioms Relay354.root_sq
#print axioms Relay354.angle_deriv
#print axioms Relay354.c_deriv
#print axioms Relay354.s_deriv
#print axioms Relay354.amp_deriv
#print axioms Relay354.amp_start
#print axioms Relay354.top_angle
#print axioms Relay354.amp_top
#print axioms Relay354.end_weight
#print axioms Relay354.separate
#print axioms Relay354.lower_sum
#print axioms Relay354.upper_sum
#print axioms Relay354.schrodinger
#print axioms Relay354.wave_start
#print axioms Relay354.wave_top
#print axioms Relay354.solution
#print axioms Relay354.unique
#print axioms Relay354.exponential
#print axioms Relay354.node_eq
#print axioms Relay354.empty_iff
#print axioms Relay354.takeOff_inj
#print axioms Relay354.putOn_inj
#print axioms Relay354.previous_count
#print axioms Relay354.following_count
#print axioms Relay354.previous_rank
#print axioms Relay354.following_rank
#print axioms Relay354.unit_links
#print axioms Relay354.launch_eq
#print axioms Relay354.pulse_eq
#print axioms Relay354.transfer
#print axioms Relay354.weight
#print axioms Relay354.full_count
#print axioms Relay354.arrival
#print axioms Relay354.inverse
#print axioms Relay354.level_count
#print axioms Relay354.total_count
#print axioms Relay354.mass_eq
#print axioms Relay354.shell
#print axioms Relay354.normalized
#print axioms Relay354.all_equal
#print axioms Relay354.layer_total
#print axioms Relay354.layer_response
#print axioms Relay354.layer_arrival
