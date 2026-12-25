import Mathlib.Algebra.BigOperators.Module
import Mathlib.Algebra.Module.End
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

namespace Port

variable {E F G S I : Type*}
variable [AddCommGroup E] [Module ℝ E] [AddCommGroup F] [Module ℝ F]
variable [AddCommGroup G] [Module ℝ G] [AddCommGroup S] [Module ℝ S]

/-- Source, arm and alarm parts of consecutive powers of a block operator. -/
structure Device (E F G : Type*) [AddCommGroup E] [Module ℝ E]
    [AddCommGroup F] [Module ℝ F] [AddCommGroup G] [Module ℝ G] where
  source : E →ₗ[ℝ] E
  outArm : E →ₗ[ℝ] F
  inArm : F →ₗ[ℝ] E
  read : F →ₗ[ℝ] G
  feed : G →ₗ[ℝ] F

def advance (h : Device E F G) (v : E × F × G) : E × F × G :=
  (h.source v.1 + h.inArm v.2.1, h.outArm v.1 + h.feed v.2.2, h.read v.2.1)

def powers (h : Device E F G) (x : E) : ℕ → E × F × G
  | 0 => (x,0,0)
  | n+1 => advance h (powers h x n)

def test (h : Device E F G) := h.read.comp h.outArm
def bounce (h : Device E F G) := h.inArm.comp h.outArm

theorem armElimination (h : Device E F G) (x : E) (n : ℕ)
    (quiet : (powers h x n).2.2=0) :
    (powers h x (n+2)).1 =
      h.source (powers h x (n+1)).1 + bounce h (powers h x n).1 ∧
    (powers h x (n+2)).2.2 = test h (powers h x n).1 := by
  simp only [powers,advance,quiet,map_zero,add_zero,bounce,test,
    LinearMap.comp_apply,and_self]

theorem compare (A B : E →ₗ[ℝ] E) (g : ℝ) (x : E) :
    (B (A x) + A (B x) + (-g) • x = 0) ↔ B (A x) + A (B x) = g • x := by
  rw [neg_smul,← sub_eq_add_neg,sub_eq_zero]

theorem commuteSquare (A D : E →ₗ[ℝ] E) (b : ℝ) (x : E)
    (h : D (A x) + A (D x) = b • x)
    (k : D (A (D x)) + A (D (D x)) = b • D x) :
    D (D (A x)) = A (D (D x)) := by
  have hh := congrArg D h
  rw [map_add,map_smul] at hh
  rw [add_comm] at k
  exact add_right_cancel (hh.trans k.symm)

/-- vanishing of linear measurements on all earlier columns -/
def clean (h : Device E F G) (w : ℕ → I → E) (n : ℕ) : Prop :=
  ∀ k, k < n → ∀ i, test h (w k i) = 0

def below (w : ℕ → I → E) (n : ℕ) : Submodule ℝ E :=
  Submodule.span ℝ {x | ∃ k, k<n ∧ ∃ i, w k i=x}

theorem noLower (h : Device E F G) (w : ℕ → I → E) (n : ℕ)
    (c : clean h w n) (x : E) (hx : x ∈ below w n) : test h x = 0 := by
  have hh : below w n ≤ LinearMap.ker (test h) := by
    apply Submodule.span_le.mpr
    rintro _ ⟨k,lt,i,rfl⟩
    exact c k lt i
  exact hh hx

/-- An ideal sequence expressed in the source space. Step identities
    are needed only while lower degree relations hold. -/
structure Guide (h : Device E F G) (w : ℕ → I → E) where
  state : ℕ → E
  project : I → E →ₗ[ℝ] E
  separate : ∀ x, (test h x = 0 ↔ ∀ i, test h (project i x) = 0)
  start : state 1 = h.source (state 0)
  step : ∀ n, clean h w (n+2) →
    state (n+2) = h.source (state (n+1)) + bounce h (state n)
  leading : ∀ n i, ∃ a : ℝ, 0 < a ∧ project i (state n) - a • w n i ∈ below w n

variable {h : Device E F G} {w : ℕ → I → E}

theorem earlier {n m : ℕ} (c : clean h w n) (le : m ≤ n) : clean h w m :=
  fun k lt => c k (lt_of_lt_of_le lt le)

theorem leadingResponse (d : Guide h w) {n : ℕ} (c : clean h w n) (i : I) :
    ∃ a : ℝ, 0 < a ∧ test h (d.project i (d.state n)) = a • test h (w n i) := by
  obtain ⟨a,ha,hb⟩ := d.leading n i
  have z := noLower h w n c _ hb
  rw [map_sub,map_smul,sub_eq_zero] at z
  exact ⟨a,ha,z⟩

theorem reveal (d : Guide h w) {n : ℕ} (c : clean h w n) :
    test h (d.state n) = 0 ↔ ∀ i, test h (w n i) = 0 := by
  rw [d.separate]
  apply forall_congr'
  intro i
  obtain ⟨a,ha,e⟩ := leadingResponse d c i
  rw [e,smul_eq_zero, or_iff_right ha.ne']

theorem follow (d : Guide h w) (n : ℕ) (c : clean h w n) :
    (powers h (d.state 0) n).1=d.state n ∧
    (powers h (d.state 0) n).2.2=0 := by
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    match n with
    | 0 => exact ⟨rfl,rfl⟩
    | 1 => simp only [powers,advance,map_zero,add_zero,d.start,and_self]
    | k+2 =>
      obtain ⟨a,b⟩ := ih k (by omega) (earlier c (by omega))
      have p := (ih (k+1) (by omega) (earlier c (by omega))).1
      obtain ⟨s,t⟩ := armElimination h _ k b
      constructor
      · rw [s,p,a,d.step k c]
      · rw [t,a]
        exact (reveal d (earlier c (by omega))).mpr (c k (by omega))

theorem sensor (d : Guide h w) {n : ℕ} (c : clean h w n) :
    (powers h (d.state 0) (n+2)).2.2 = test h (d.state n) := by
  obtain ⟨a,b⟩ := follow d n c
  rw [(armElimination h _ n b).2,a]

/-- Exact equivalence up to any finite cutoff. -/
theorem prefixTest (d : Guide h w) (N : ℕ) :
    (∀ n, n < N → (powers h (d.state 0) (n+2)).2.2 = 0) ↔ clean h w N := by
  constructor
  · intro a
    induction N with
    | zero => intro n hn; omega
    | succ k ih =>
      have p := ih (fun n hn => a n (by omega))
      intro n hn
      by_cases e : n = k
      · subst n
        exact (reveal d p).mp ((sensor d p).symm.trans (a k hn))
      · exact p n (by omega)
  · intro c n hn
    have p : clean h w n := earlier c hn.le
    rw [sensor d p,reveal d p]
    exact c n hn

theorem dark (d : Guide h w) :
    (∀ n, (powers h (d.state 0) n).2.2 = 0) ↔
      ∀ n i, test h (w n i) = 0 := by
  constructor
  · intro a n
    exact (prefixTest d (n+1)).mp (fun j _ => a (j+2)) n (by omega)
  · intro c n
    exact (follow d n (fun j _ => c j)).2

/-- A local mixed relation can be pushed along a whole spatial word. -/
def walk (a : I → E →ₗ[ℝ] E) (x : E) : List I → E
  | [] => x
  | i :: w => a i (walk a x w)

theorem moveSquare (a : I → E →ₗ[ℝ] E) (D : E →ₗ[ℝ] E) (b : I → ℝ)
    (w : List I) (x : E)
    (rel : ∀ (p s : List I) i, w=p++i::s →
       D (a i (walk a x s)) + a i (D (walk a x s)) = b i • walk a x s ∧
       D (a i (D (walk a x s))) + a i (D (D (walk a x s))) = b i • D (walk a x s)) :
    D (D (walk a x w)) = walk a (D (D x)) w := by
  induction w with
  | nil => rfl
  | cons i w ih =>
    obtain ⟨u,v⟩ := rel [] w i rfl
    have z := commuteSquare _ _ _ _ u v
    have a1 := ih (fun p s j he => rel (i::p) s j (by simp [he]))
    rw [walk, z, a1,walk]

/-- The centered square after removing the shift. -/
theorem productSquare (C M : E →ₗ[ℝ] E) (x : E) (q : ℝ)
    (sq : C (C x) = q • x) (mix : C (M x) + M (C x) = 0) :
    (C+M) ((C+M) x) = q • x + M (M x) := by
  simp only [LinearMap.add_apply,map_add,sq]
  rw [add_assoc, ← add_assoc (M (C x)),add_comm (M (C x)),mix,zero_add]

theorem survives {exact piece loss : ℝ}
    (triangle : piece ≤ exact+loss) (bound : 2*loss ≤ piece) (hpiece : 0 ≤ piece) :
    piece^2/4 ≤ exact^2 := by
  have lower : 0 ≤ exact-piece/2 := by linarith
  have upper : 0 ≤ exact+piece/2 := by linarith
  nlinarith [mul_nonneg lower upper]

theorem budget {a e u t j k error rest : ℝ}
    (ht : 0 < t) (hk : 0 ≤ k)
    (clock : e ≤ u+error)
    (sample : t*j ≤ k*e)
    (trunc : a ≤ j + rest) :
    a ≤ k*(u+error)/t+rest := by
  have h1 : j ≤ k*(u+error)/t := by
    rw [le_div_iff₀ ht,mul_comm]
    exact le_trans sample (mul_le_mul_of_nonneg_left clock hk)
  linarith

-- Last-layer linear steps reused from R156.
section Lift
variable (W U : Submodule ℝ E) (X Y : E →ₗ[ℝ] E)

/-- Every vector in U has a decomposition into W plus X applied to W. -/
def covers : Prop := ∀ v ∈ U, ∃ a ∈ W, ∃ b ∈ W, v = a + X b

theorem liftInv (inc : W ≤ U) (step : ∀ v ∈ W, X v ∈ U)
    (full : covers W U X) (g : ℝ) (sq : ∀ v ∈ W, X (X v) = g • v) :
    ∀ v ∈ U, X v ∈ U := by
  intro v hv
  obtain ⟨a,ha,b,hb,rfl⟩ := full v hv
  rw [map_add, sq b hb]
  exact U.add_mem (step a ha) (U.smul_mem _ (inc hb))

theorem liftSq (full : covers W U X) (g : ℝ)
    (sq : ∀ v ∈ W, X (X v) = g • v) :
    ∀ v ∈ U, X (X v) = g • v := by
  intro v hv
  obtain ⟨a,ha,b,hb,rfl⟩ := full v hv
  rw [map_add,map_add,sq a ha,sq b hb,map_smul,smul_add]

theorem liftMixed (full : covers W U X) (g c : ℝ)
    (sq : ∀ v ∈ W, X (X v) = g • v)
    (mix : ∀ v ∈ W, X (Y v) + Y (X v) = c • v)
    (ystep : ∀ v ∈ W, Y v ∈ U) :
    ∀ v ∈ U, X (Y v) + Y (X v) = c • v := by
  intro v hv
  obtain ⟨a,ha,b,hb,rfl⟩ := full v hv
  have hb' := congrArg X (mix b hb)
  rw [map_add, liftSq W U X full g sq _ (ystep b hb),map_smul] at hb'
  rw [map_add,map_add,map_add,map_add,add_add_add_comm,mix a ha,sq b hb,map_smul,
      add_comm (X (Y (X b))),hb',smul_add]

theorem liftConstant (inc : W ≤ U) (step : ∀ v ∈ W, X v ∈ U)
    (full : covers W U X) (c : ℝ)
    (mix : ∀ v ∈ W, X (Y v) + Y (X v) = c • v)
    (base : ∀ v ∈ W, Y v ∈ W) :
    ∀ v ∈ U, Y v ∈ U := by
  intro v hv
  obtain ⟨a,ha,b,hb,rfl⟩ := full v hv
  have h := mix b hb
  rw [add_comm] at h
  rw [map_add,eq_sub_of_add_eq h]
  exact U.add_mem (inc (base a ha))
    (U.sub_mem (U.smul_mem _ (inc hb)) (step _ (base b hb)))

end Lift

section Reach
variable {V J : Type*} [AddCommGroup V] [Module ℝ V]

def rule (X : J → V →ₗ[ℝ] V) (D : V →ₗ[ℝ] V)
    (g : J → J → ℝ) (b : J → ℝ) (v : V) : Prop :=
  ∀ i, X i (X i v) = g i i • v ∧
    X i (D v) + D (X i v) = b i • v ∧
    ∀ j, X i (X j v) + X j (X i v) = (2*g i j) • v

/-- The subspace on which all the tested relations hold as vector identities. -/
def kernel (X : J → V →ₗ[ℝ] V) (D : V →ₗ[ℝ] V)
    (g : J → J → ℝ) (b : J → ℝ) : Submodule ℝ V where
  carrier := {v | rule X D g b v}
  zero_mem' := by simp [rule]
  add_mem' := by
    intro x y hx hy i
    obtain ⟨a,c,d⟩ := hx i
    obtain ⟨a',c',d'⟩ := hy i
    refine ⟨by rw [map_add,map_add,a,a',smul_add], ?_, ?_⟩
    · rw [map_add,map_add,map_add,map_add,add_add_add_comm,c,c',smul_add]
    · intro j
      rw [map_add,map_add,map_add,map_add,add_add_add_comm,d j,d' j,smul_add]
  smul_mem' := by
    intro r v hv i
    obtain ⟨a,c,d⟩ := hv i
    refine ⟨by rw [map_smul,map_smul,a,smul_comm], ?_, ?_⟩
    · rw [map_smul,map_smul,map_smul,map_smul,← smul_add,c,smul_comm]
    · intro j
      rw [map_smul,map_smul,map_smul,map_smul,← smul_add,d j,smul_comm]

/-- A complete transfer theorem under the triangular and spatial
    coverage lemmas. U is the reachable space, L the last word layer. -/
theorem portLaw [Nonempty J] (d : Guide h w) (u : ℕ → I → V)
    (X : J → V →ₗ[ℝ] V) (D : V →ₗ[ℝ] V)
    (g : J → J → ℝ) (b : J → ℝ) (W L U : Submodule ℝ V)
    (wires : ∀ n i, test h (w n i) = 0 ↔ rule X D g b (u n i))
    (span : W = Submodule.span ℝ {x | ∃ n i, u n i = x})
    (inc : W ≤ L) (incl : L ≤ U)
    (spatial : ∀ i, ∀ v ∈ W, X i v ∈ L)
    (reach : ∀ T : Submodule ℝ V, W ≤ T →
      (∀ v ∈ T, D v ∈ T) → (∀ i, ∀ v ∈ T, X i v ∈ T) → U ≤ T)
    (sort : W ≤ kernel X D g b →
      (∀ i, covers W L (X i)) ∧ (∀ v ∈ W, D v ∈ W)) :
    (∀ n, (powers h (d.state 0) n).2.2 = 0) ↔
      ∀ v ∈ U, rule X D g b v := by
  rw [dark d]
  constructor
  · intro zero
    have small : W ≤ kernel X D g b := by
      rw [span]
      apply Submodule.span_le.mpr
      rintro _ ⟨n,i,rfl⟩
      exact (wires n i).mp (zero n i)
    obtain ⟨cv,dc⟩ := sort small
    have law (i : J) (v : V) (hv : v ∈ W) := (show rule X D g b v from small hv) i
    have sq (i : J) (v : V) (hv : v ∈ W) := (law i v hv).1
    have tc (i : J) (v : V) (hv : v ∈ W) := (law i v hv).2.1
    have inv (i : J) := liftInv W L (X i) inc (spatial i) (cv i) _ (sq i)
    obtain ⟨j⟩ := ‹Nonempty J›
    have di := liftConstant W L (X j) D inc (spatial j) (cv j) _ (tc j) dc
    have same := reach L inc di inv
    intro v hv i
    have mem := same hv
    refine ⟨liftSq W L (X i) (cv i) _ (sq i) v mem, ?_, ?_⟩
    · exact liftMixed W L (X i) D (cv i) _ _ (sq i) (tc i)
        (fun x hx => inc (dc x hx)) v mem
    · intro k
      exact liftMixed W L (X i) (X k) (cv i) _ _ (sq i)
        (fun x hx => (law i x hx).2.2 k) (spatial k) v mem
  · intro all n i
    apply (wires n i).mpr
    apply all _ (incl (inc ?_))
    rw [span]
    exact Submodule.subset_span ⟨n,i,rfl⟩

end Reach

section Ratios
/-- Lower positive levels gain more under an equal squared increment. -/
theorem lowerGain {a b A B : ℝ} (ha : 0 < a) (hab : a < b) (hA : 0 < A)
    (hB : b < B) (inc : A^2 - a^2 = B^2 - b^2) : B-b < A-a := by
  by_contra! h
  have h₁ : A+a < B+b := by linarith
  have h₂ := mul_lt_mul_of_pos_left h₁ (sub_pos.mpr hB)
  have h₃ := mul_le_mul_of_nonneg_right h (show 0 ≤ A+a by linarith)
  nlinarith

/-- The ratio of two anchored gaps strictly increases along a ray. -/
theorem ratioGrowth {a b c A B C : ℝ} (ha : 0 < a) (ab : a < b) (bc : b < c)
    (hA : a < A) (hB : b < B) (hC : c < C) (AB : A < B) (AC : A < C)
    (inc : A^2 - a^2 = B^2 - b^2) (inc' : B^2 - b^2 = C^2 - c^2) :
    (c-a)/(b-a) < (C-A)/(B-A) := by
  have hb := ha.trans ab
  have hc := hb.trans bc
  have h := lowerGain hb bc (hb.trans hB) hC inc'
  have grow : (b+a)*(C+A) < (B+A)*(c+a) := by
    have h₁ := mul_lt_mul_of_pos_right h (show 0 < c+a by linarith)
    have h₂ := mul_lt_mul_of_pos_left (show b+a < c+a by linarith) (sub_pos.mpr hC)
    have h₃ := mul_pos (sub_pos.mpr hA) (sub_pos.mpr bc)
    nlinarith
  have bb : (b-a)*(b+a)=(B-A)*(B+A) := by nlinarith
  have cc : (c-a)*(c+a)=(C-A)*(C+A) := by nlinarith
  apply (div_lt_div_iff₀ (sub_pos.mpr ab) (sub_pos.mpr AB)).mpr
  have za := ha.trans hA
  have zb := hb.trans hB
  apply lt_of_mul_lt_mul_right _ (show 0 ≤ (c+a)*(B+A) by positivity)
  calc
    (c-a)*(B-A)*((c+a)*(B+A)) = ((c-a)*(c+a))*((B-A)*(B+A)) := by ring
    _ = ((C-A)*(C+A))*((b-a)*(b+a)) := by rw [cc,bb]
    _ = (C-A)*(b-a)*((b+a)*(C+A)) := by ring
    _ < (C-A)*(b-a)*((B+A)*(c+a)) :=
      mul_lt_mul_of_pos_left grow (mul_pos (sub_pos.mpr AC) (sub_pos.mpr ab))
    _ = _ := by ring

theorem squaredOffset (b k : ℝ) :
    b*(1-k)^2 - k*(1-b)^2 = (b-k)*(1-b*k) := by ring

end Ratios

end Port
#print axioms Port.armElimination
#print axioms Port.compare
#print axioms Port.commuteSquare
#print axioms Port.noLower
#print axioms Port.earlier
#print axioms Port.leadingResponse
#print axioms Port.reveal
#print axioms Port.follow
#print axioms Port.sensor
#print axioms Port.prefixTest
#print axioms Port.dark
#print axioms Port.moveSquare
#print axioms Port.productSquare
#print axioms Port.survives
#print axioms Port.budget
#print axioms Port.liftInv
#print axioms Port.liftSq
#print axioms Port.liftMixed
#print axioms Port.liftConstant
#print axioms Port.portLaw
#print axioms Port.lowerGain
#print axioms Port.ratioGrowth
#print axioms Port.squaredOffset
