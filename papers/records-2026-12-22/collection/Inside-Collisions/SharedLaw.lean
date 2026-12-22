import BathMove
import Junction
import Coupler
import Echo
import Dispersion
noncomputable section
open Matrix Contact Dispersion Evidence InsideKernel.Reconstruction ObserverClosure Together
namespace SharedLaw
set_option maxHeartbeats 1300000

def population (v : ℝ) : Prop :=
  BathMove.prob v (false,false) = b v ^ 2 ∧
  BathMove.prob v (true,true) = a v ^ 2 ∧
  BathMove.prob v (false,true) = speed v / 2 ∧
  BathMove.prob v (true,false) = speed v / 2 ∧
  (∀ t h, one (t*b v^2) (t*a v^2) h ↔ h = t*speed v/2) ∧
  (one (b v^2) (a v^2) (a v*b v) ↔ v = 0) ∧
  (∀ u d h, u ≤ b v^2 → d ≤ a v^2 → one u d h →
    u+d ≤ speed v ∧ (u+d = speed v ↔ u = b v^2 ∧ d = a v^2 ∧ h = speed v/2)) ∧
  (∀ l x r, drift (b v^2) (a v^2) (speed v/2) l x r = v/2*(l+r)-speed v*x)

theorem optimum (v : ℝ) : population v := by
  obtain ⟨u,d,h,j⟩ := BathMove.physical v
  refine ⟨u,d,h,j,unique v,rival v,?_,?_⟩
  · intro U D H hu hd law
    have eq := (closure U D H).mp law
    obtain ⟨bound,iffc⟩ := BathMove.ceiling hu hd
    refine ⟨bound,?_⟩
    constructor
    · intro f
      exact ⟨(iffc.mp f).1,(iffc.mp f).2,by linarith⟩
    · rintro ⟨u1,d1,_⟩
      exact iffc.mpr ⟨u1,d1⟩
  · intro l x r
    simpa using selected v 1 l x r

def coherent (n m : ℕ) : Prop :=
  let v := overlap n m
  let C := Coupler.bare (n:ℝ)⁻¹ (m:ℝ)⁻¹
  let g := Coupler.amp (n:ℝ)⁻¹ (m:ℝ)⁻¹
  C = g • Coupler.localMap v ∧
  Cᵀ * C = (g^2*speed v) • Repair.penalty v ∧
  (∀ d, C *ᵥ Repair.root v d = 0) ∧
  (∀ d, Cᵀ * C * diagonal (Repair.root v d) =
      diagonal (Repair.root v d) * ((g^2*speed v) • Repair.loss v)) ∧
  (∀ q, stiffness v q = speed v*(1-Repair.align v * Real.cos q) ∧
    energy v q ^ 2 = (1-v)^2 + 4*v*Real.sin (q/2)^2 ∧
    ∀ x, drift (b v^2) (a v^2) (speed v/2)
      (Real.sin (x-q)) (Real.sin x) (Real.sin (x+q)) = -stiffness v q * Real.sin x)

theorem sourceLaw {n m : ℕ} (hn : 0 < n) (hm : 0 < m) : coherent n m := by
  refine ⟨Coupler.source hn hm,Coupler.sourceGram hn hm,?_,?_,?_⟩
  · intro d
    rw [Coupler.source hn hm,Matrix.smul_mulVec,Coupler.fixed,smul_zero]
  · intro d
    have h := Coupler.sourceGram hn hm
    dsimp only at h
    rw [h,Matrix.smul_mul,Repair.conjugate,Matrix.mul_smul]
  · intro q
    have r := (optimum (overlap n m)).2.2.2.2.2.2.2
    refine ⟨ratios _ _,shell _ _,?_⟩
    intro x
    rw [r,spatial]

def reversible : Prop :=
  ∀ (X Y : Type) [Fintype X] [Fintype Y] [DecidableEq X] [DecidableEq Y]
     (C : Matrix Y X ℂ) (V : Matrix Y Y ℂ),
     ((Flags.machine C V)^2).toBlocks₁₁ = Cᴴ * C ∧
     (Echo.sign X Y * Flags.machine C V * Echo.sign X Y = -Flags.machine C V ↔ V = 0) ∧
     (Flags.machine C 0)^2 = fromBlocks (Cᴴ * C) 0 0 (C * Cᴴ)

variable {M T : Type*} [Monoid M] [StarMul M] [Monoid T] [StarMul T]
    {W : M → ℂ} {V : T → ℂ}

/-- The equilibrium law, causal restrictions on a specified class of contacts,
and coherent extension are coupled to the same pair of extracted dimensions. -/
theorem joint (hw : Law W) (nw : W 1 ≠ 0) (hv : Law V) (nv : V 1 ≠ 0) :
    ∃ n m, stands W n ∧ stands V m ∧ bench n m ∧ histories n m ∧
      Fringe.darkRate n m = b (overlap n m) ∧ population (overlap n m) ∧
      coherent n m ∧ reversible ∧
      (∀ z A B C, 0 < z → 0 < A → 0 < B → 0 < C → A ≠ 1 → B ≠ 1 → C ≠ 1 →
        Junction.mixed z A B ≠ 0 ∨ Junction.mixed (z*C) A B ≠ 0) := by
  obtain ⟨n,m,s,t,device,_,records,_⟩ := Together.compare hw nw hv nv
  refine ⟨n,m,s,t,device,records,rfl,optimum _,sourceLaw s.1 t.1,?_,?_⟩
  · intro X Y _ _ _ _ C D
    exact ⟨Flags.acceleration C D,Echo.detune C D,Flags.square C⟩
  · intro z A B C ha hb hc hd e f g
    exact Junction.third ha hb hc hd e f g
end SharedLaw

#print axioms SharedLaw.optimum
#print axioms SharedLaw.sourceLaw
#print axioms SharedLaw.joint
