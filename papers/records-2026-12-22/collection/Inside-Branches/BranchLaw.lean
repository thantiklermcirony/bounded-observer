import Arithmetic
import Supply
import Questions
import Six
import PortPulse
import RootRecord
noncomputable section
open Matrix Real Polynomial Contact Evidence InsideKernel.Reconstruction ObserverClosure Together
namespace BranchLaw

theorem inside {n m : ℕ} (hn : 0 < n) (hm : 0 < m) (h : n ≠ m) :
    0 < overlap n m ∧ overlap n m < 1 := by
  have g : (n:ℝ) ≠ m := by exact_mod_cast h
  unfold overlap
  refine ⟨by positivity,?_⟩
  rw [div_lt_one (by positivity : 0 < (n:ℝ)^2+(m:ℝ)^2)]
  nlinarith [sq_pos_of_ne_zero (sub_ne_zero.mpr g)]

def response (v : ℝ) : Prop :=
  Fork.cubic v < 0 ∧ Fork.cubic v = 2*v*(Supply.ratio v-1)/3 ∧
  Fork.linear v = v*(1+2*Supply.ratio v)/3 ∧
  4*Supply.accept v*Supply.ratio v = speed v ∧
  (a v^2+b v^2)*(a v^3+b v^3) = Supply.accept v ∧
  (∀ d, Fork.project v d = Fork.cubic v ^ d ∧ Fork.project v d ≠ 0) ∧
  (∀ d, LinearIndependent ℝ (Questions.rows v d).row ∧ Fintype.card (Questions.Word d) = 2^d) ∧
  (∀ (I : Type) [Fintype I] (p w : I → ℝ) (r d : ℕ), Mask.matching p w r →
    (∀ e q, Bool.toNat e + Mask.cost q ≤ 2*r+2 →
      Mask.moment p w 1 e q = Mask.moment p w (-1) e q) ∧
    Mask.output p w 1 v d - Mask.output p w (-1) v d =
      2*∑ i, w i * (Fork.gain v (p i))^d)

theorem prediction {v : ℝ} (h : 0 < v) (k : v < 1) : response v := by
  obtain ⟨l,r,s,_⟩ := Supply.bridge v
  have c := (Fork.response h k).2.2
  refine ⟨c,r,s,l,(Supply.common v).1,?_,Questions.many h k,?_⟩
  · intro d
    exact ⟨Fork.parity v d,by rw [Fork.parity]; exact pow_ne_zero d c.ne⟩
  · intro I _ p w r d matchp
    exact ⟨Mask.hidden p w matchp, Mask.effect p w v d⟩

def fast (v : ℝ) : Prop :=
  ∀ (I : Type) [Fintype I] [DecidableEq I] [Nonempty I] (A B C : PortPulse.Mat I)
    (h : ∀ j, (PortPulse.block A B C j).IsHermitian),
    A^2=1 → B^2=1 → C^2=1 → ∀ t : ℝ, 0 ≤ t →
    (∑ ji, cos (PortPulse.angle h (v*t/2) ji)) = 0 →
    3*(v*t/2)^2 ≤ π^2/4 →
    3*(v*t/2)^2 = π^2/4 ∧ A*B+B*A=0 ∧ A*C+C*A=0 ∧ B*C+C*B=0

open RootRecord
def geometry (v : ℝ) : Prop :=
  ∀ (I : Type) [Fintype I] [DecidableEq I] (G : SimpleGraph I), G.Connected → ∀ r : I,
  ((∀ i j, G.Adj i j → quiet G v r i j ∨ quiet G v r j i) ↔ G.IsTree) ∧
  (∀ i j, quiet G v r i j → ¬ quiet G v r j i) ∧
  (∀ i j, G.Adj i j → (quiet G v r i j ↔ ¬ (G.deleteEdges {s(i,j)}).Reachable r j)) ∧
  (∀ i j, G.Adj i j → ∀ p : (G.deleteEdges {s(i,j)}).Walk r j,
    (1-v)*v^p.length ≤ profile G v r j - v * profile G v r i)

theorem graph {v : ℝ} (h : 0 < v) (k : v < 1) : geometry v := by
  intro I _ _ G con r
  exact ⟨tree h k con r,oneWay h k con r,fun _ _ e => balance h k r e,
    fun _ _ e p => detour h k e p⟩

open scoped Classical

def affine (v : ℝ) (d : ℕ) : Prop :=
  let z := (1+v)/(1-v)
  ∃ a b : ℝ, ∀ k : ℕ, k ≤ d →
    Junction.response ((z⁻¹)^d * (z^2)^k) = a+k*b

theorem threshold {v : ℝ} (h : 0 < v) (t : v < 1) (d : ℕ) :
    affine v d ↔ d ≤ 2 := by
  have p : 0 < 1-v := by linarith
  let z := (1+v)/(1-v)
  have big : 1 < z := by unfold z; rw [one_lt_div p]; linarith
  have zp : 0 < z := by linarith
  have nz : z^2 ≠ 1 := by nlinarith
  unfold affine
  change (∃ a b : ℝ, ∀ k : ℕ, k ≤ d →
    Junction.response ((z⁻¹)^d * (z^2)^k) = a+k*b) ↔ d ≤ 2
  constructor
  · rintro ⟨a,b,f⟩
    by_contra! hi
    let x := z⁻¹^d
    have hx : 0 < x := by unfold x; positivity
    have j0 := f 0 (by omega)
    have j1 := f 1 (by omega)
    have j2 := f 2 (by omega)
    have j3 := f 3 (by omega)
    change Junction.response (x * _) = _ at j0 j1 j2 j3
    norm_num [pow_succ,mul_assoc] at j0 j1 j2 j3
    rcases Junction.third hx (sq_pos_of_pos zp) (sq_pos_of_pos zp)
      (sq_pos_of_pos zp) nz nz nz with q|q <;> apply q <;>
      unfold Junction.mixed <;> simp only [pow_succ,pow_zero,one_mul,mul_assoc] <;> linarith
  · intro hd
    interval_cases d
    · refine ⟨0,0,?_⟩
      intro k hk
      interval_cases k; norm_num [Junction.response]
    · refine ⟨Junction.response z⁻¹,Junction.response z - Junction.response z⁻¹,?_⟩
      intro k hk
      interval_cases k <;> norm_num [Junction.response]
      field_simp
    · refine ⟨-Junction.response (z^2),Junction.response (z^2),?_⟩
      intro k hk
      interval_cases k <;> norm_num [Junction.response] <;> field_simp <;> ring_nf
      simp

def bothTests (v : ℝ) : Prop :=
  ∀ (I : Type) [Fintype I] [DecidableEq I] (G : SimpleGraph I), G.Connected → ∀ r : I,
  ((∀ i, affine v (G.degree i)) ∧
   (∀ i j, G.Adj i j → quiet G v r i j ∨ quiet G v r j i)) ↔
    G.IsTree ∧ ∀ i, G.degree i ≤ 2

theorem intersect {v : ℝ} (h : 0 < v) (k : v < 1) : bothTests v := by
  intro I _ _ G con r
  simp only [threshold h k,tree h k con r,and_comm]

variable {M T : Type*} [Monoid M] [StarMul M] [Monoid T] [StarMul T]
    {W : M → ℂ} {V : T → ℂ}

/-- A common comparison supplies the parameter of the stated experiments.
    It does not force a network, initial ensemble or access to the controls. -/
theorem joint (hw : Law W) (nw : W 1 ≠ 0) (hv : Law V) (nv : V 1 ≠ 0) :
    ∃ n m, stands W n ∧ stands V m ∧ bench n m ∧ histories n m ∧
      Fringe.darkRate n m = b (overlap n m) ∧ SharedLaw.population (overlap n m) ∧
      SharedLaw.coherent n m ∧ SharedLaw.reversible ∧
      (n ≠ m → (0 < overlap n m ∧ overlap n m < 1) ∧
        response (overlap n m) ∧ fast (overlap n m) ∧ geometry (overlap n m) ∧
        bothTests (overlap n m) ∧
        (Arithmetic.value n m : ℝ) = overlap n m ∧
        ∀ P : ℤ[X], P.coeff 0 = -2 → aeval (Arithmetic.value n m) P ≠ 0) := by
  obtain ⟨n,m,s,t,device,record,rate,pop,wave,rev,_⟩ := SharedLaw.joint hw nw hv nv
  refine ⟨n,m,s,t,device,record,rate,pop,wave,rev,?_⟩
  intro ne
  obtain ⟨lo,hi⟩ := inside s.1 t.1 ne
  refine ⟨⟨lo,hi⟩,prediction lo hi,?_,graph lo hi,intersect lo hi,by simp [Arithmetic.value,Evidence.overlap],Arithmetic.survives s.1 t.1 ne⟩
  intro I _ _ _ A B C h a b c u hu zero small
  exact PortPulse.fastest h a b c _ (by positivity) zero small
end BranchLaw

#print axioms BranchLaw.inside
#print axioms BranchLaw.prediction
#print axioms BranchLaw.graph
#print axioms BranchLaw.threshold
#print axioms BranchLaw.intersect
#print axioms BranchLaw.joint
