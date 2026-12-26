import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Module
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/- R193. The admissible readings are a transfer, its signed changes of frame
   and short compositions. The depth bounds concern the number of composed
   operations, not the number of independent mode preparations or repetitions.
   The paper supplies a finite list of directions. The arguments below also
   hold for a redundant or infinite spanning family. -/
namespace Transfer
noncomputable section
open scoped InnerProductSpace
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
variable {ι : Type*}

def boost (n : V) (c h : ℝ) (q : ℝ × V) : ℝ × V :=
  (c*q.1 + h*⟪n,q.2⟫_ℝ, q.2 + ((c-1)*⟪n,q.2⟫_ℝ + h*q.1) • n)

def Covers (n : ι → V) : Prop :=
  ∀ x : V, x ∈ Submodule.span ℝ (Set.range n)

def Pair (n : ι → V) : Prop :=
  ∃ i j, n i ≠ n j ∧ n i ≠ -n j

theorem first (W : Submodule ℝ (ℝ × V)) (u v : V) (c h t : ℝ)
    (hn : h ≠ 0)
    (p : boost u c h (t,v) ∈ W) (m : boost u c (-h) (t,v) ∈ W) :
    (⟪u,v⟫_ℝ, t • u) ∈ W := by
  have a : boost u c h (t,v) - boost u c (-h) (t,v) =
      (2*h) • (⟪u,v⟫_ℝ, t • u) := by
    apply Prod.ext
    · simp [boost]; ring
    · simp [boost]; module
  exact (W.smul_mem_iff (mul_ne_zero two_ne_zero hn)).mp (a ▸ W.sub_mem p m)

theorem second (W : Submodule ℝ (ℝ × V)) (u v : V) (c h t : ℝ)
    (cn : c ≠ 1) (q : (t,v) ∈ W)
    (p : boost u c h (t,v) ∈ W) (m : boost u c (-h) (t,v) ∈ W) :
    (t, ⟪u,v⟫_ℝ • u) ∈ W := by
  have a : boost u c h (t,v) + boost u c (-h) (t,v) - (2:ℝ) • (t,v) =
      (2*(c-1)) • (t, ⟪u,v⟫_ℝ • u) := by
    apply Prod.ext
    · simp [boost]; ring
    · simp [boost]; module
  exact (W.smul_mem_iff (mul_ne_zero two_ne_zero (sub_ne_zero.mpr cn))).mp
    (a ▸ W.sub_mem (W.add_mem p m) (W.smul_mem (2:ℝ) q))

/- No orthogonal axes are required. The directions can also be redundant. -/
theorem graph (W : Submodule ℝ (ℝ × V)) (n : ι → V) (v : V) (t : ℝ)
    (cov : Covers n) (known : ∀ i, (⟪n i,v⟫_ℝ, t • n i) ∈ W) :
    ∀ x : V, (⟪x,v⟫_ℝ, t • x) ∈ W := by
  intro x
  have hx := cov x
  induction hx using Submodule.span_induction with
  | mem x h =>
    obtain ⟨i,rfl⟩ := h
    exact known i
  | zero => rw [inner_zero_left,smul_zero]; exact W.zero_mem
  | add x y _ _ a b =>
    simpa only [inner_add_left,smul_add,Prod.mk_add_mk] using W.add_mem a b
  | smul r x _ a =>
    rw [real_inner_smul_left, smul_comm t r]
    exact W.smul_mem r a

theorem timeOutside (n : ι → V) (unit : ∀ i, ⟪n i,n i⟫_ℝ = 1)
    (two : Pair n) (v : V) (t : ℝ) (tn : t ≠ 0)
    (norm : ⟪v,v⟫_ℝ = t^2) (proj : ∀ i, ⟪n i,v⟫_ℝ^2 = t^2) : False := by
  have parallel (i : ι) : v = ⟪n i,v⟫_ℝ • n i := by
    apply sub_eq_zero.mp
    apply (inner_self_eq_zero (𝕜 := ℝ)).mp
    rw [inner_sub_left, inner_sub_right, inner_sub_right,
        real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
        real_inner_smul_left, real_inner_comm (n i) v, unit, norm]
    linarith [proj i]
  obtain ⟨i,j,ne,opp⟩ := two
  have nn : ⟪n i,v⟫_ℝ ≠ 0 := by
    intro bad
    exact (pow_ne_zero 2 tn) (by rw [← proj i,bad]; ring)
  have eq := (parallel i).symm.trans (parallel j)
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp ((proj j).trans (proj i).symm) with pos|neg
  · rw [pos] at eq
    exact ne (smul_right_injective V nn eq)
  · rw [neg, neg_smul, ← smul_neg] at eq
    exact opp (smul_right_injective V nn eq)

theorem depthOne (W : Submodule ℝ (ℝ × V)) (n : ι → V) (c h : ι → ℝ)
    (unit : ∀ i, ⟪n i,n i⟫_ℝ = 1) (two : Pair n) (cov : Covers n)
    (cn : ∀ i, c i ≠ 1) (hn : ∀ i, h i ≠ 0) (v : V) (t : ℝ)
    (tn : t ≠ 0) (q : (t,v) ∈ W)
    (p : ∀ i, boost (n i) (c i) (h i) (t,v) ∈ W)
    (m : ∀ i, boost (n i) (c i) (-h i) (t,v) ∈ W) :
    W = ⊤ := by
  have g := graph W n v t cov
    (fun i => first W (n i) v (c i) (h i) t (hn i) (p i) (m i))
  have e : ((1:ℝ), (0:V)) ∈ W := by
    by_contra bad
    have force (a : ℝ) (x : V) (hx : (a,x) ∈ W) : ⟪x,v⟫_ℝ = t*a := by
      have eq : t • (a,x) - (⟪x,v⟫_ℝ, t • x) =
          (t*a-⟪x,v⟫_ℝ) • ((1:ℝ), (0:V)) := by
        apply Prod.ext <;> simp
      by_contra no
      exact bad ((W.smul_mem_iff (sub_ne_zero.mpr (Ne.symm no))).mp
        (eq ▸ W.sub_mem (W.smul_mem t hx) (g x)))
    apply timeOutside n unit two v t tn (by rw [force t v q, sq])
    intro i
    have a := second W (n i) v (c i) (h i) t (cn i) q (p i) (m i)
    have b := force _ _ a
    rw [real_inner_smul_left] at b
    simpa only [sq] using b
  apply Submodule.eq_top_iff'.mpr
  rintro ⟨a,x⟩
  have f : (⟪x,v⟫_ℝ,t • x) + (t*a-⟪x,v⟫_ℝ) • ((1:ℝ),(0:V)) = t • (a,x) := by
    apply Prod.ext <;> simp
  exact (W.smul_mem_iff tn).mp (f ▸ W.add_mem (g x) (W.smul_mem _ e))

/- Explicit linearity of the first record. The coefficient hypotheses used
   below are weaker than hyperbolic normalization. -/
def change (u : V) (c h : ℝ) : (ℝ × V) →ₗ[ℝ] (ℝ × V) where
  toFun := boost u c h
  map_add' x y := by
    apply Prod.ext
    · simp [boost, inner_add_right]; ring
    · simp [boost, inner_add_right]; module
  map_smul' r x := by
    apply Prod.ext
    · simp [boost, real_inner_smul_right]; ring
    · simp [boost, real_inner_smul_right]; module

abbrev Step (ι : Type*) := Option (ι × Bool)
abbrev Record (V : Type*) [NormedAddCommGroup V] [InnerProductSpace ℝ V] :=
  (ℝ × V) →ₗ[ℝ] (ℝ × V)

def action (n : ι → V) (c h : ι → ℝ) : Step ι → Record V
  | none => LinearMap.id
  | some (i,true) => change (n i) (c i) (h i)
  | some (i,false) => change (n i) (c i) (-h i)

theorem depthTwo (W : Submodule ℝ (ℝ × V)) (n : ι → V) (c h : ι → ℝ)
    (unit : ∀ i, ⟪n i,n i⟫_ℝ = 1) (two : Pair n) (cov : Covers n)
    (cn : ∀ i, c i ≠ 1) (hn : ∀ i, h i ≠ 0) (q : ℝ × V) (nonzero : q ≠ 0)
    (read : ∀ a b, action n c h b (action n c h a q) ∈ W) :
    W = ⊤ := by
  obtain ⟨t,v⟩ := q
  have next (a : Step ι) (ha : (action n c h a (t,v)).1 ≠ 0) : W = ⊤ :=
    depthOne W n c h unit two cov cn hn _ _ ha
      (read a none) (fun i => read a (some (i,true))) (fun i => read a (some (i,false)))
  by_cases tn : t = 0
  · subst t
    have exists_i : ∃ i, ⟪n i,v⟫_ℝ ≠ 0 := by
      by_contra! all
      have orth (x : V) : ⟪x,v⟫_ℝ = 0 := by
        have hx := cov x
        induction hx using Submodule.span_induction with
        | mem y hy =>
          obtain ⟨i,rfl⟩ := hy
          exact all i
        | zero => exact inner_zero_left _
        | add a b _ _ f g => rw [inner_add_left,f,g,add_zero]
        | smul r x _ f => rw [real_inner_smul_left,f,mul_zero]
      exact nonzero (Prod.ext rfl (inner_self_eq_zero.mp (orth v)))
    obtain ⟨i,hi⟩ := exists_i
    apply next (some (i,true))
    change c i * 0 + h i * ⟪n i,v⟫_ℝ ≠ 0
    rw [mul_zero, zero_add]
    exact mul_ne_zero (hn i) hi
  · exact next none tn

theorem spans (n : ι → V) (c h : ι → ℝ)
    (unit : ∀ i, ⟪n i,n i⟫_ℝ = 1) (two : Pair n) (cov : Covers n)
    (cn : ∀ i, c i ≠ 1) (hn : ∀ i, h i ≠ 0) (q : ℝ × V) (nonzero : q ≠ 0) :
    Submodule.span ℝ (Set.range (fun ab : Step ι × Step ι =>
      action n c h ab.2 (action n c h ab.1 q))) = ⊤ := by
  apply depthTwo _ n c h unit two cov cn hn q nonzero
  exact fun a b => Submodule.subset_span ⟨(a,b),rfl⟩

/- A compressed certificate can use any spanning subset of the words.
   The two tables need agree only there and after the extension under test. -/
theorem compressed {κ : Type*} (x y : κ → ℝ × V)
    (T R : Record V) (cov : Submodule.span ℝ (Set.range x) = ⊤)
    (base : ∀ a, x a = y a) (extended : ∀ a, T (x a) = R (y a)) : T = R := by
  apply sub_eq_zero.mp
  apply LinearMap.ker_eq_top.mp
  apply top_unique
  rw [← cov]
  apply Submodule.span_le.mpr
  rintro _ ⟨a,rfl⟩
  rw [SetLike.mem_coe, LinearMap.mem_ker, LinearMap.sub_apply, extended, base, sub_self]

/- The second record has arbitrary linear maps. Its rule on the base words
   and the rule on their extensions must refer to those very same maps. -/
theorem shared (n : ι → V) (c h : ι → ℝ)
    (unit : ∀ i, ⟪n i,n i⟫_ℝ = 1) (two : Pair n) (cov : Covers n)
    (cn : ∀ i, c i ≠ 1) (hn : ∀ i, h i ≠ 0) (q : ℝ × V) (nonzero : q ≠ 0)
    (R : Step ι → Record V)
    (base : ∀ a b, action n c h b (action n c h a q) = R b (R a q))
    (extended : ∀ a b i,
        action n c h (some (i,true)) (action n c h b (action n c h a q)) =
        R (some (i,true)) (R b (R a q))) :
    ∀ i, action n c h (some (i,true)) = R (some (i,true)) := by
  intro i
  exact compressed _ (fun ab : Step ι × Step ι => R ab.2 (R ab.1 q)) _ _
    (spans n c h unit two cov cn hn q nonzero)
    (fun ab => base ab.1 ab.2) (fun ab => extended ab.1 ab.2 i)

/- An invariant symmetric form must be proportional to the form recovered
   by the first sector. We need no assumption on the signature of Q. -/
abbrev Form (V : Type*) [NormedAddCommGroup V] [InnerProductSpace ℝ V] :=
  (ℝ × V) →ₗ[ℝ] (ℝ × V) →ₗ[ℝ] ℝ

def mix (u : V) (q : ℝ × V) := (⟪u,q.2⟫_ℝ,q.1 • u)

theorem inverse (u : V) (c h : ℝ)
    (unit : ⟪u,u⟫_ℝ = 1) (hyp : c^2-h^2=1) (x : ℝ × V) :
    boost u c h (boost u c (-h) x) = x := by
  have coord : ⟪u,(boost u c (-h) x).2⟫_ℝ = c*⟪u,x.2⟫_ℝ - h*x.1 := by
    simp only [boost, inner_add_right, real_inner_smul_right, unit]
    ring
  apply Prod.ext
  · change c*(c*x.1 + (-h)*⟪u,x.2⟫_ℝ) + h*⟪u,(boost u c (-h) x).2⟫_ℝ = x.1
    rw [coord]
    linarith only [congrArg (fun a => a*x.1) hyp]
  · change (x.2 + ((c-1)*⟪u,x.2⟫_ℝ + (-h)*x.1) • u) +
      ((c-1)*⟪u,(boost u c (-h) x).2⟫_ℝ + h*(c*x.1 + (-h)*⟪u,x.2⟫_ℝ)) • u = x.2
    rw [coord, add_assoc, ← add_smul]
    have z : (c-1)*⟪u,x.2⟫_ℝ + (-h)*x.1 +
        ((c-1)*(c*⟪u,x.2⟫_ℝ-h*x.1) + h*(c*x.1 + (-h)*⟪u,x.2⟫_ℝ)) = 0 := by
      linarith only [congrArg (fun a => a*⟪u,x.2⟫_ℝ) hyp]
    rw [z,zero_smul,add_zero]

theorem skew (u : V) (c h : ℝ)
    (unit : ⟪u,u⟫_ℝ = 1) (hyp : c^2-h^2=1) (hn : h ≠ 0)
    (Q : Form V) (keep : ∀ x y, Q (boost u c h x) (boost u c h y) = Q x y)
    (x y : ℝ × V) :
    Q (mix u x) y + Q x (mix u y) = 0 := by
  have dx (z : ℝ × V) : boost u c h z - boost u c (-h) z = (2*h) • mix u z := by
    apply Prod.ext
    · simp [boost,mix]; ring
    · simp [boost,mix]; module
  have g := keep x (boost u c (-h) y)
  have f := keep (boost u c (-h) x) y
  rw [inverse u c h unit hyp] at g f
  apply mul_left_cancel₀ (mul_ne_zero two_ne_zero hn)
  rw [mul_zero, mul_add]
  have a := congrArg (fun z => Q z y) (dx x)
  have b := congrArg (fun z => Q x z) (dx y)
  simp only [map_sub,map_smul,LinearMap.sub_apply,LinearMap.smul_apply,smul_eq_mul] at a b
  linarith only [a,b,g,f]

theorem allMix (n : ι → V) (cov : Covers n) (Q : Form V)
    (axis : ∀ i x y, Q (mix (n i) x) y + Q x (mix (n i) y) = 0) :
    ∀ u x y, Q (mix u x) y + Q x (mix u y) = 0 := by
  intro u x y
  have hu := cov u
  induction hu using Submodule.span_induction with
  | mem z hz =>
    obtain ⟨i,rfl⟩ := hz
    exact axis i x y
  | zero =>
    have f (p : ℝ × V) : mix 0 p = 0 := by
      apply Prod.ext <;> simp [mix]
    rw [f,f,map_zero,map_zero,LinearMap.zero_apply,add_zero]
  | add v w _ _ hv hw =>
    have f (p : ℝ × V) : mix (v+w) p = mix v p + mix w p := by
      apply Prod.ext <;> simp [mix,inner_add_left,smul_add]
    rw [f,f,map_add,map_add,LinearMap.add_apply]
    linarith only [hv,hw]
  | smul r v _ hv =>
    have f (p : ℝ × V) : mix (r • v) p = r • mix v p := by
      apply Prod.ext
      · simp [mix,real_inner_smul_left]
      · simp [mix,smul_comm r p.1]
    rw [f,f,map_smul,map_smul,LinearMap.smul_apply,smul_eq_mul,smul_eq_mul,
        ← mul_add,hv,mul_zero]

theorem metric (n : ι → V) (c h : ι → ℝ) (unit : ∀ i, ⟪n i,n i⟫_ℝ = 1)
    (cov : Covers n) (hyp : ∀ i, (c i)^2 - (h i)^2 = 1)
    (hn : ∀ i, h i ≠ 0) (Q : Form V) (sym : ∀ x y, Q x y = Q y x)
    (keep : ∀ i x y, Q (boost (n i) (c i) (h i) x) (boost (n i) (c i) (h i) y) = Q x y) :
    ∀ (a b : ℝ) (x y : V),
      Q (a,x) (b,y) = Q (1,0) (1,0) * (a*b-⟪x,y⟫_ℝ) := by
  have g := allMix n cov Q (fun i =>
    skew (n i) (c i) (h i) (unit i) (hyp i) (hn i) Q (keep i))
  have f (x : V) : mix x (1,0) = (0,x) := by simp [mix]
  have van (x : V) : Q (1,0) (0,x) = 0 := by
    have p := g x (1,0) (1,0)
    rw [f,sym (0,x) (1,0)] at p
    linarith only [p]
  have row (b : ℝ) (y : V) : Q (1,0) (b,y) = b * Q (1,0) (1,0) := by
    have eq : (b,y) = b • ((1:ℝ),(0:V)) + (0,y) := by apply Prod.ext <;> simp
    rw [eq,map_add,map_smul,smul_eq_mul,van,add_zero]
  intro a b x y
  have m := g x (1,0) (b,y)
  rw [f] at m
  change Q (0,x) (b,y) + Q (1,0) (⟪x,y⟫_ℝ,b • x) = 0 at m
  rw [row] at m
  have eq : (a,x) = a • ((1:ℝ),(0:V)) + (0,x) := by apply Prod.ext <;> simp
  rw [eq,map_add,map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul,row]
  linarith only [m]

/- A nonzero invariant form of the second record is enough. No common
   metric, preselected signature or frame action in that sector is assumed. -/
theorem transferCone (n : ι → V) (c h : ι → ℝ)
    (unit : ∀ i, ⟪n i,n i⟫_ℝ = 1) (two : Pair n) (cov : Covers n)
    (hyp : ∀ i, (c i)^2 - (h i)^2 = 1) (hn : ∀ i, h i ≠ 0)
    (q : ℝ × V) (nonzero : q ≠ 0) (R : Step ι → Record V)
    (base : ∀ a b, action n c h b (action n c h a q) = R b (R a q))
    (extended : ∀ a b i,
        action n c h (some (i,true)) (action n c h b (action n c h a q)) =
        R (some (i,true)) (R b (R a q)))
    (Q : Form V) (nontrivial : Q ≠ 0) (sym : ∀ x y, Q x y = Q y x)
    (keep : ∀ i x y, Q (R (some (i,true)) x) (R (some (i,true)) y) = Q x y) :
    (∀ i, action n c h (some (i,true)) = R (some (i,true))) ∧
    ∃ k : ℝ, k ≠ 0 ∧ ∀ (a b : ℝ) (x y : V),
      Q (a,x) (b,y) = k * (a*b-⟪x,y⟫_ℝ) := by
  have cn (i : ι) : c i ≠ 1 := by
    intro e
    have g := hyp i
    rw [e] at g
    exact (pow_ne_zero 2 (hn i)) (by linarith only [g])
  have same := shared n c h unit two cov cn hn q nonzero R base extended
  have g := metric n c h unit cov hyp hn Q sym (by
    intro i x y
    have hxy := keep i x y
    rw [← same i] at hxy
    exact hxy)
  refine ⟨same,Q (1,0) (1,0),?_,g⟩
  intro z
  apply nontrivial
  apply LinearMap.ext
  rintro ⟨a,x⟩
  apply LinearMap.ext
  rintro ⟨b,y⟩
  rw [g,z,zero_mul,LinearMap.zero_apply,LinearMap.zero_apply]

/- Sharpness for pure spatial transfer in three dimensions. The two
   candidate spatial forms differ in an off-diagonal entry. Both families
   use genuine normalized boosts with c = 5/4 and |h| = 3/4. -/
abbrev Event := ℝ × ℝ × ℝ × ℝ
inductive Axis where
  | x | y | z

def shear (b : ℝ) (i : Axis) (h : ℝ) (p : Event) : Event :=
  let (t,x,y,z) := p
  match i with
  | .x => (5/4*t+h*x, h*t+5/4*x, y, z)
  | .y => (5/4*t+h*(y+b*z), x, y+(y+b*z)/4+h*t, z)
  | .z => (5/4*t+h*(z+b*y), x, y, z+(z+b*y)/4+h*t)

def square (b : ℝ) (p : Event) :=
  let (t,x,y,z) := p
  t^2-x^2-y^2-z^2-2*b*y*z

theorem shearPreserves (b : ℝ) (i : Axis) (h : ℝ) (p : Event)
    (sign : h = 3/4 ∨ h = -(3/4)) :
    square b (shear b i h p) = square b p := by
  rcases sign with rfl|rfl <;> cases i <;> simp [square,shear] <;> ring

theorem shearInverse (b : ℝ) (i : Axis) (h : ℝ) (p : Event)
    (sign : h = 3/4 ∨ h = -(3/4)) :
    shear b i (-h) (shear b i h p) = p := by
  obtain ⟨t,x,y,z⟩ := p
  rcases sign with rfl|rfl <;> cases i <;> simp [shear] <;> constructor <;> ring

def shearMap (b : ℝ) (i : Axis) (h : ℝ) : Event →ₗ[ℝ] Event where
  toFun := shear b i h
  map_add' p q := by
    cases i <;> repeat' apply Prod.ext
    all_goals simp [shear]
    all_goals ring
  map_smul' r p := by
    cases i <;> repeat' apply Prod.ext
    all_goals simp [shear]
    all_goals ring

theorem differentCones :
    square 0 (5,0,3,4) = 0 ∧ square (1/2) (5,0,3,4) = -12 := by
  norm_num [square]

theorem spatialPositive (x y z : ℝ) (ne : x ≠ 0 ∨ y ≠ 0 ∨ z ≠ 0) :
    square 0 (0,x,y,z) < 0 ∧ square (1/2) (0,x,y,z) < 0 := by
  have pos : 0 < x^2+y^2+z^2 := by
    rcases ne with hx | hy | hz
    · nlinarith [sq_pos_of_ne_zero hx, sq_nonneg y, sq_nonneg z]
    · nlinarith [sq_pos_of_ne_zero hy, sq_nonneg x, sq_nonneg z]
    · nlinarith [sq_pos_of_ne_zero hz, sq_nonneg x, sq_nonneg y]
  constructor <;> simp only [square] <;>
    linarith only [pos, sq_nonneg x, sq_nonneg (y+z)]

theorem oneStepAgrees (i : Axis) (h b : ℝ) :
    shear b i h (0,1,0,0) = shear 0 i h (0,1,0,0) := by
  cases i <;> simp [shear]

theorem twoStepsAgree (i j : Axis) (h k b : ℝ) :
    shear b j k (shear b i h (0,1,0,0)) =
    shear 0 j k (shear 0 i h (0,1,0,0)) := by
  cases i <;> cases j <;> simp [shear]

def three (b : ℝ) := shear b .z (3/4)
  (shear b .y (3/4) (shear b .x (3/4) (0,1,0,0)))

theorem thirdSeparates : (three (1/2)).1 - (three 0).1 = (27/128:ℝ) := by
  norm_num [three,shear]

end
end Transfer

#print axioms Transfer.first
#print axioms Transfer.second
#print axioms Transfer.graph
#print axioms Transfer.timeOutside
#print axioms Transfer.depthOne
#print axioms Transfer.depthTwo
#print axioms Transfer.spans
#print axioms Transfer.compressed
#print axioms Transfer.shared
#print axioms Transfer.inverse
#print axioms Transfer.skew
#print axioms Transfer.allMix
#print axioms Transfer.metric
#print axioms Transfer.transferCone
#print axioms Transfer.shearPreserves
#print axioms Transfer.shearInverse
#print axioms Transfer.differentCones
#print axioms Transfer.spatialPositive
#print axioms Transfer.oneStepAgrees
#print axioms Transfer.twoStepsAgree
#print axioms Transfer.thirdSeparates
