import ChargeTest
import Duration
noncomputable section
open Matrix InsideKernel.Reconstruction ObserverClosure Motion Fresh Neutral ContinuousPair NormedSpace

namespace InsideCycle

variable {n N : ℕ}

theorem readSize (hn : 0 < n) (i : Fin N) (f : Wave n N) (h : closed f)
    (L : Wave n N →ₗ[ℂ] ℂ) (nz : L (signal i f) ≠ 0) :
    L (swaps i f) / L (signal i f) = (n : ℂ) := by
  rw [← bridge hn i f h,map_smul,smul_eq_mul,mul_div_cancel_right₀ _ nz]

/-- The two like swaps agree on every neutral wave of two pairs. -/
theorem equalSwaps (hn : 0 < n) (f : Wave n 2) (h : closed f) :
    trade 0 1 f = Boundary.tradeR 0 1 f := by
  funext c
  have hz (a b : Fin n) (d : Config n 2) : Boundary.delta a b f d = 0 :=
    sub_eq_zero.mpr (h a b d)
  have r (i : Fin 2) : Boundary.rowR i f c = 0 := by
    rw [← Boundary.right hn]
    simp only [hz,Finset.sum_const_zero,neg_zero]
  have l (i : Fin 2) : Boundary.rowL i f c = 0 := by
    rw [← Boundary.left hn]
    simp only [hz,Finset.sum_const_zero]
  have p (i j : Fin 2) : Boundary.pairR i j f c = Neutral.pair j i f c := by
    have ne : Neutral.neg i ≠ pos j := by simp [Neutral.neg,pos]
    simp [Boundary.pairR,Neutral.pair,Function.update_comm ne,eq_comm]
  have q : trade 1 0 f c = trade 0 1 f c := by
    rw [trade,trade,Function.update_comm (show pos (1 : Fin 2) ≠ pos 0 by decide)]
  have s : Boundary.tradeR 1 0 f c = Boundary.tradeR 0 1 f c := by
    rw [Boundary.tradeR,Boundary.tradeR,Function.update_comm (show Neutral.neg (1 : Fin 2) ≠ Neutral.neg 0 by decide)]
  have t := l 0
  have u := l 1
  have v := r 0
  have w := r 1
  simp only [Boundary.rowL,Boundary.rowR,show (Finset.univ.erase (0 : Fin 2)) = {1} by decide,
    show (Finset.univ.erase (1 : Fin 2)) = {0} by decide,Finset.sum_singleton,
    Fin.sum_univ_two,p,q,s] at t u v w
  linear_combination (t+u-v-w)/2

/-- Two pairs and only three active modes. Neutrality alone on the four
modes makes the decoded comparison scalar on every input. -/
theorem four (hn : 0 < n) (f : Wave n 2) (h : closed f) :
    Boundary.tradeR 0 1 (signal 0 f) = (n : ℂ)⁻¹ • f := by
  have e := bridge hn 0 f h
  rw [swaps, show (Finset.univ.erase (0 : Fin 2)) = {1} by decide,
    Finset.sum_singleton,equalSwaps hn f h] at e
  funext c
  let d := Function.update (Function.update c (Neutral.neg 0) (c (Neutral.neg 1))) (Neutral.neg 1) (c (Neutral.neg 0))
  have t : Function.update (Function.update d (Neutral.neg 0) (d (Neutral.neg 1))) (Neutral.neg 1) (d (Neutral.neg 0)) = c := by
    funext j
    rcases j with j | j <;> fin_cases j <;> simp [d, Neutral.neg]
  have z := congrFun e d
  simp only [Pi.smul_apply,smul_eq_mul,Boundary.tradeR,t] at z
  change signal 0 f d = (n : ℂ)⁻¹ * f c
  rw [← z,inv_mul_cancel_left₀ (by exact_mod_cast hn.ne' : (n : ℂ) ≠ 0)]

def world (n : ℕ) : Prop :=
  (∀ f : Wave n 2, closed f → Boundary.tradeR 0 1 (signal 0 f) = (n : ℂ)⁻¹ • f) ∧
  ∀ N : ℕ, ∀ f : Wave n N,
    0 ≤ (Boundary.inner f (Boundary.defect f)).re ∧
    ((Boundary.inner f (Boundary.defect f)).re = 0 ↔ closed f) ∧
    (closed f → ∀ i : Fin N, (n : ℂ) • signal i f = swaps i f ∧
      ∀ L : Wave n N →ₗ[ℂ] ℂ, L (signal i f) ≠ 0 →
        L (swaps i f) / L (signal i f) = (n : ℂ))

def localReader (n : ℕ) (Z X : Type*) [Fintype Z] [Fintype X] [DecidableEq Z] [DecidableEq X] : Prop :=
  (drive n Z)ᴴ = drive n Z ∧ (control n Z)ᴴ = control n Z ∧ control n Z * control n Z = 1 ∧
  ∀ A : Reuse.In n Z X, (∀ z : ℂ,
    control n Z * (exp (z • drive n Z) * (control n Z * both A)) =
      both A * exp ((z/(n : ℂ)) • flip X)) ∧
    (1 < n → Reuse.put A ≠ 0 → ∀ i a b s h : ℂ,
      let U := Reuse.put A
      let V := Reuse.exchange U
      let L := Balance.edge n Z i a b s
      (L * U = h • V ∧ Lᴴ * V = star h • U) ↔
        i = -a ∧ b = a ∧ h = s + a / (n : ℂ))

variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}
    {Z X E : Type*} [Fintype Z] [Fintype X] [DecidableEq Z] [DecidableEq X]
    [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]

namespace Probe

abbrev Tri (n : ℕ) := Fin n → Fin n → Fin n → ℂ

def mark (f : Tri n) : Tri n := fun a b c => f b a c
def kick (f : Tri n) : Tri n := fun a b c => f a c b - f c b a
def active (f : Tri n) : Tri n := fun a b c =>
  (2*f a b c - f b c a - f c a b)/3

def port (u : ℂ) (f : Tri n) : Tri n := fun a b c =>
  (f a b c + u * mark f a b c)/2

def pulse (x y : ℂ) (f : Tri n) : Tri n := fun a b c =>
  f a b c + x * active f a b c + y * kick f a b c

def seed (a b c : Fin n) : Tri n := fun i j k =>
  if i = a ∧ j = b ∧ k = c then 1 else 0

def weight (n : ℕ) : ℂ :=
  (∑ a : Fin n, ∑ b : Fin n, ∑ c : Fin n, active (seed a b c) a b c) / (n : ℂ)^3

theorem algebra (f : Tri n) :
    mark (mark f) = f ∧ mark (kick f) = -kick (mark f) ∧
    kick (kick f) = (3 : ℂ) • active f ∧ active (active f) = active f ∧
    active (kick f) = kick f ∧ kick (active f) = kick f := by
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> funext a b c <;>
    simp [mark,kick,active] <;> ring

theorem change (f : Tri n) (u x y : ℂ) (hu : u^2 = 1) :
    port (-u) (pulse x y (port u f)) = y • kick (port u f) := by
  funext a b c
  simp [port,pulse,active,kick,mark]
  linear_combination
    (-(f a b c)/4 - x*(2*f a b c - f b c a - f c a b)/12 +
      y*(f a c b - f c b a)/4) * hu

theorem diagonal (a b c : Fin n) :
    active (seed a b c) a b c = (2 - 2 * (if b = a then (if c = a then 1 else 0) else 0))/3 := by
  by_cases h : b = a
  · subst b
    by_cases j : c = a
    · subst c
      norm_num [active,seed]
    · simp [active,seed,j,Ne.symm j]
  · simp [active,seed,h,Ne.symm h]

theorem size (hn : 0 < n) : weight n = (2/3 : ℂ)*(1-1/(n : ℂ)^2) := by
  have z : (n : ℂ) ≠ 0 := by exact_mod_cast hn.ne'
  rw [weight]
  simp only [diagonal,← Finset.sum_div,Finset.sum_sub_distrib,← Finset.mul_sum]
  simp [Finset.sum_ite_irrel]
  field_simp

def built (n : ℕ) : Prop :=
  weight n = (2/3 : ℂ)*(1-1/(n : ℂ)^2) ∧
  ∀ f : Tri n, mark (kick f) = -kick (mark f) ∧
    kick (kick f) = (3 : ℂ) • active f ∧ active (active f) = active f ∧
    ∀ u x y : ℂ, u^2 = 1 →
      port (-u) (pulse x y (port u f)) = y • kick (port u f)

theorem works (hn : 0 < n) : built n :=
  ⟨size hn, fun f => ⟨(algebra f).2.1,(algebra f).2.2.1,
    (algebra f).2.2.2.1,change f⟩⟩

end Probe

section Direct
variable {Z X : Type*} [Fintype Z] [DecidableEq Z]

/-- Direct response on an unchanged source. Pair terms alone can
give only a constant. One product with exchange adds the inverse size. -/
theorem direct (hn : 1 < n) (A : Reuse.In n Z X) (nz : Reuse.put A ≠ 0)
    (i a b s t h : ℂ) :
    (Balance.edge n Z i a b s + t • (S n Z * K n Z)) * Reuse.put A = h • Reuse.put A ↔
      h = i + a + t / (n : ℂ) ∧ b / (n : ℂ) + s = 0 := by
  have hp : 0 < n := by omega
  have d := (Balance.action hp A i a b s).1
  have e := (ContinuousPair.reduce hp A).1
  rw [Matrix.add_mul, d, Matrix.smul_mul,Matrix.mul_assoc,e,Matrix.mul_smul,perm,
    Reuse.back,smul_smul,add_right_comm,← add_smul]
  rw [← sub_eq_zero,add_sub_right_comm,← sub_smul]
  constructor
  · intro z
    obtain ⟨l,r⟩ := Balance.free hn A nz z
    exact ⟨by rw [div_eq_mul_inv]; linear_combination -l,by simpa [div_eq_mul_inv] using r⟩
  · rintro ⟨t,r⟩
    rw [div_eq_mul_inv] at t r
    simp [t,r]

end Direct

def oddsRatio (n : ℕ) (s : ℝ) :=
  Real.log (Real.exp (s/n) / Real.exp (-(s/n))) / Real.log (Real.exp s / Real.exp (-s))

/-- The integer from one exchange law controls the return probability,
the reversible reader, the neutrality test and a thermal odds comparison.
Digital return diagrams valid on infinitely many sizes cannot read this integer. -/
theorem oneBasis (law : Law W) (nonzero : W 1 ≠ 0) :
    ∃ (n : ℕ) (Q : QuantumWeb M n), 0 < n ∧ W 1 = (n : ℂ) ∧
      (∀ g, (Q.act g).trace = W g) ∧ world n ∧ localReader n Z X ∧ Probe.built n ∧
      (∀ A : Reuse.In n Z X, 1 < n → Reuse.put A ≠ 0 → ∀ i a b s t h : ℂ,
        (Balance.edge n Z i a b s + t • (S n Z * K n Z)) * Reuse.put A = h • Reuse.put A ↔
          h = i + a + t / (n : ℂ) ∧ b / (n : ℂ) + s = 0) ∧
      (∀ (r : X → Oracle.Thread), Set.Infinite {t | Oracle.returns r t} →
        ∀ i, Oracle.response W (r i) = (↑((Oracle.poly (r i)).coeff 0) : ℂ)) ∧
      (∀ A : Reuse.In n Z X, 0 < mass A →
        let p := mass (singlet (amplitude n) (SwapRead.join A)) / mass (SwapRead.join A)
        p = 1/(n : ℝ)^2 ∧
        (∀ w : List Bool,
          let Y := Stream.walk true w (Reuse.put A)
          Yᴴ * Y = (↑(Stream.iid p w) : ℂ) • (Aᴴ * A)) ∧
        Counter.limit E p ∧
        (1 < n → Observables.predict n p ∧
          ∀ s : ℝ, 0 < s → oddsRatio n s ^ 2 = p ∧
            0 < Bath.wrong n s / Bath.z n s ∧
            Real.log ((n : ℝ)^2/2) < Bath.price n s)) := by
  obtain ⟨n,Q,hn,e,tr,b,rec,_⟩ := Matter.one_count (H := Unit) (K := Unit)
    (Z := Z) (X := X) (E := E) law nonzero
  refine ⟨n,Q,hn,e,tr,?_,?_,Probe.works hn,fun A big => direct big A,
    fun r h => Oracle.same r h hn e,?_⟩
  · refine ⟨four hn,?_⟩
    intro N f
    obtain ⟨nonneg,iffc⟩ := Boundary.test hn f
    exact ⟨nonneg,iffc,fun h i => ⟨bridge hn i f h,readSize hn i f h⟩⟩
  · obtain ⟨d,c,t⟩ := legal n Z
    exact ⟨d,c,t,fun A => ⟨pointer hn A,fun big => Balance.rule big A⟩⟩
  · intro A pos
    obtain ⟨t,l,o⟩ := rec A pos
    have eq := (b A).2.2 pos
    refine ⟨eq,t,l,fun big => ⟨o big,?_⟩⟩
    intro s hs
    have j : (2 : ℝ) ≤ n := by exact_mod_cast big
    obtain ⟨_,v,_,_,_,price⟩ := Bath.opposite n s j hs
    refine ⟨?_,v,price⟩
    rw [oddsRatio,Bath.odds _ _ j hs,eq,div_pow,one_pow]

end InsideCycle

#print axioms InsideCycle.readSize
#print axioms InsideCycle.equalSwaps
#print axioms InsideCycle.four
#print axioms InsideCycle.Probe.algebra
#print axioms InsideCycle.Probe.change
#print axioms InsideCycle.Probe.diagonal
#print axioms InsideCycle.Probe.size
#print axioms InsideCycle.Probe.works
#print axioms InsideCycle.direct
#print axioms InsideCycle.oneBasis
