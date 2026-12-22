import Routing
noncomputable section
open Routing
namespace Gates

abbrev V := Label → ℝ
abbrev Op := V →ₗ[ℝ] V

def ket (k : Label) : V := fun z => if z=k then 1 else 0
def sign (b : Bool) : ℝ := if b then -1 else 1
def c : ℝ := Real.sqrt 2 / 2

theorem half : 2*c^2 = 1 := by
  unfold c
  nlinarith [Real.sq_sqrt (show (0:ℝ) ≤ 2 by norm_num)]

theorem signSq (b : Bool) : sign b ^ 2 = 1 := by
  cases b <;> norm_num [sign]

def column {ι : Type} [Fintype ι] (idx : ι → Label) (f : ι → V) : Op :=
  { toFun := fun x => ∑ k, x (idx k) • f k
    map_add' := by intro x y; simp [add_smul,Finset.sum_add_distrib]
    map_smul' := by intro a x; simp [Finset.smul_sum,mul_smul] }

theorem atKet {ι : Type} [Fintype ι] (idx : ι → Label) (f : ι → V)
    (ok : Function.Injective idx) (i : ι) : column idx f (ket (idx i)) = f i := by
  classical
  change ∑ k, ket (idx i) (idx k) • f k = _
  simp [ket,ok.eq_iff,ite_smul]

/-- A real signed partial swap. A full contact on an active block adds a common -i. -/
def move (e : Addr) (neg rev : Bool) : Op :=
  column id fun l =>
    match partner e l with
    | some t => (sign neg * (if q l.1 = 3 then sign rev else 1)) • ket t
    | none => 0

theorem act {e : Addr} {l t : Label} (neg rev : Bool) (p : partner e l = some t) :
    move e neg rev (ket l) =
      (sign neg * (if q l.1 = 3 then sign rev else 1)) • ket t := by
  unfold move
  rw [show l = id l from rfl, atKet _ _ Function.injective_id]
  simp [p]

def front (r : Row) := D r.1 r.2 false
def split : Op :=
  column front fun r =>
    c • (ket (branch r false false) + sign (minus r.1) • ket (branch r false true))

def back (p : Row × Bool) := branch p.1 true p.2
def join : Op :=
  column back fun p =>
    let r := p.1
    let a := ket (D r.1 r.2 false)
    let b := ket (D r.1 r.2 true)
    if p.2 then (c * sign (minus r.1)) • (a-b) else c • (a+b)

theorem injectFront : Function.Injective front := by
  intro r t h
  exact (distinctInput r t false false h).1

theorem injectBack : Function.Injective back := by
  intro r t h
  exact Prod.ext (disjoint r.1 t.1 r.2 t.2 h).1 (disjoint r.1 t.1 r.2 t.2 h).2

theorem encode (r : Row) : split (ket (front r)) =
    c • (ket (branch r false false) + sign (minus r.1) • ket (branch r false true)) :=
  atKet front _ injectFront r

theorem decode (r : Row) :
    join (ket (branch r true false)) =
      c • (ket (D r.1 r.2 false) + ket (D r.1 r.2 true)) ∧
    join (ket (branch r true true)) =
      (c * sign (minus r.1)) • (ket (D r.1 r.2 false) - ket (D r.1 r.2 true)) := by
  exact ⟨atKet back _ injectBack (r,false),atKet back _ injectBack (r,true)⟩

end Gates

#print axioms Gates.half
#print axioms Gates.signSq
#print axioms Gates.atKet
#print axioms Gates.act
#print axioms Gates.injectFront
#print axioms Gates.injectBack
#print axioms Gates.encode
#print axioms Gates.decode
