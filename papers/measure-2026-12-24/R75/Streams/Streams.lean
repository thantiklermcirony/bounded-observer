import Geometry
open Orientation Geometry
namespace Streams

theorem incomingOutgoing (l r u v : ℝ) (signed : -l+r=u-v)
    (unsigned : l+r=u+v) : u=r ∧ v=l := by
  constructor <;> linarith

theorem freeCrossing (l r y : ℝ) :
    (y+l)+r=(y+r)+l ∧ l+r=r+l := by
  constructor <;> ring

theorem fourPrices (b l r : ℝ) :
    b+l+(b-l)+(b+r)+(b-r)=4*b := by ring

theorem sheetPotential (s l r n : ℝ) :
    (l-s)+(r-s)=(n-l)+(n-r) ↔ n+s=l+r := by
  constructor <;> intro h <;> linarith

theorem mismatch (p Ω D : ℝ) (h : D^2*p ≤ 4*Ω^2*(1-p)) :
    (D^2+4*Ω^2)*p ≤ 4*Ω^2 := by nlinarith

theorem ceiling (p : ℝ)
    (h : ((4*(21/100000))^2+4*(1/2048-5/(4*100000000))^2)*p ≤
      4*(1/2048-5/(4*100000000))^2) : p<58/100 := by
  linarith

theorem calibrated (A j r z b : ℝ) (prepared : b=A+z+j+r) :
    b-j=A+z+r := by linarith

theorem residual (z r e : ℝ) (hz : |z| ≤ 2/100000000)
    (hr : |r| ≤ 2/100000000) (he : |e| ≤ 4/1000000000) :
    |z+r+e| ≤ 44/1000000000 := by
  rw [abs_le] at *
  constructor <;> linarith

theorem duration (g T pi : ℝ)
    (rate : 18*g=1/2048-21/100000-5/(4*100000000))
    (time : 2*g*T=pi) (h : pi ≤ 22/7) : T<102000 := by
  have hg : g=(1/2048-21/100000-5/(4*100000000))/18 := by linarith
  rw [hg] at time
  linarith

theorem ceilingJoint (p e : ℝ) (he : 0 ≤ e) (hu : e ≤ 408/100000)
    (h : p ≤ e^2+2/1000000000000000000) : p<17/1000000 := by nlinarith

variable {V X : Type} (w : Web V X)

structure Supply where
  shift : V → X → ℂ
  potential : V → X → ℂ
  consistent : ∀ i x, potential i x-potential (w.prev i) x=w.z i x*shift i x

noncomputable def withSupply (s : Supply w) : Web V X :=
  { w with cost := fun i x => w.cost i x+s.shift i x,
           old := fun i x => w.old i x+s.potential i x,
           start := by
             intro i x
             linear_combination w.start i x + s.consistent i x }

theorem localAndGlobal [DecidableEq X] [Fintype V]
    (s : Supply w) (hp : Function.Bijective w.prev) (x y : X) :
    (∑ i, flow (w.z i x) (w.z i y) (price (withSupply w s) i x y) = 0) ∧
    ∀ i, flow (w.z i y) (w.z i x)
      (scale (withSupply w s) i x y - scale (withSupply w s) (w.prev i) x y) =
        price (withSupply w s) i x y := by
  exact ⟨periodicLaw (withSupply w s) x y hp,fun i => budgetRecovery (withSupply w s) i x y⟩

#print axioms incomingOutgoing
#print axioms freeCrossing
#print axioms fourPrices
#print axioms sheetPotential
#print axioms mismatch
#print axioms ceiling
#print axioms calibrated
#print axioms residual
#print axioms duration
#print axioms ceilingJoint
#print axioms localAndGlobal
end Streams
