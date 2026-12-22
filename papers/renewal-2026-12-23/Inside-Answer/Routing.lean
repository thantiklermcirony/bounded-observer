import Mathlib

namespace Routing

abbrev Site := Fin 3
abbrev Addr := Site × Bool
abbrev Word := Site × Site × Site
abbrev Label := Word × Bool × Bool
abbrev Row := Addr × Bool

def s (e : Addr) := e.1
def i (e : Addr) : Site := e.1 + if e.2 then 2 else 1
def j (e : Addr) : Site := e.1 + if e.2 then 1 else 2
def atSite (a : Word) (k : Site) :=
  if k = 0 then a.1 else if k = 1 then a.2.1 else a.2.2
def letters (f : Site → Site) : Word := (f 0,f 1,f 2)
def word (e : Addr) (defect : Bool) (r : Site) : Word :=
  letters fun k => if k = s e then r else if !defect then 1 else if k = i e then 0 else 2

def q (w : Word) : ℕ := w.1.val + w.2.1.val + w.2.2.val
def charge (l : Label) := q l.1 + l.2.1.toNat
def A (b t : Bool) : Label := ((1,1,1),b,t)
def D (e : Addr) (b t : Bool) : Label := (word e true 1,b,t)
def outer (b : Bool) : Site := if b then 2 else 0
def long (e : Addr) : Bool := decide (s e = 2)
def tag (e : Addr) : Bool := if long e then e.2 else decide (s e = 1)
def minus (e : Addr) : Bool := !long e && e.2

/-- The two branches just before and after the middle use.
alt=false stays at charge three. alt=true trades with the battery. -/
def branch (r : Row) (after alt : Bool) : Label :=
  let (e,b) := r
  (word e (xor (long e) after) (if alt then outer b else 1),
   xor b alt, tag e)

/-- The active pairs only. The signed generator has zero action elsewhere. -/
def partner (e : Addr) (l : Label) : Option Label :=
  let r := atSite l.1 (s e)
  if l.1 = word e false r then some (word e true r,l.2)
  else if l.1 = word e true r then some (word e false r,l.2)
  else none

set_option maxRecDepth 5000
set_option maxHeartbeats 1600000

theorem addresses : ∀ e : Addr, s e ≠ i e ∧ s e ≠ j e ∧ i e ≠ j e := by decide +kernel

theorem levels : ∀ (e : Addr) (b t : Bool),
    partner e (A b t) = some (D e b t) ∧ partner e (D e b t) = some (A b t) ∧
    charge (D e b t) = charge (A b t) ∧ q (D e b t).1 = 3 := by decide +kernel

theorem paths : ∀ (r : Row) (a h : Bool),
    partner r.1 (branch r h a) = some (branch r (!h) a) ∧
    charge (branch r h a) = charge (A r.2 false) ∧
    (q (branch r h a).1 = 3 ↔ a = false) := by decide +kernel

theorem distinctInput : ∀ (r t : Row) (h k : Bool),
    D r.1 r.2 h = D t.1 t.2 k → r = t ∧ h = k := by decide +kernel

def clash (r t : Row) (a b h : Bool) : ℤ :=
    if branch r h a = branch t h b then
      if xor (a && minus r.1) (b && minus t.1) then -1 else 1
    else 0

theorem orthogonal : ∀ r t : Row,
    clash r t false false false + clash r t false true false +
    clash r t true false false + clash r t true true false =
      if r = t then 2 else 0 := by decide +kernel

theorem disjoint : ∀ (r t : Row) (a b : Bool),
    branch r true a = branch t true b → r = t ∧ a = b := by decide +kernel

def outsideActive (w : Word) (e : Addr) : ℕ :=
  if q w ≠ 3 ∧ (partner e (w,false,false)).isSome then 1 else 0

theorem coverage : ∀ w : Word,
    outsideActive w (0,false) + outsideActive w (0,true) +
    outsideActive w (1,false) + outsideActive w (1,true) +
    outsideActive w (2,false) + outsideActive w (2,true) ≤ 2 := by decide +kernel

end Routing

#print axioms Routing.addresses
#print axioms Routing.levels
#print axioms Routing.paths
#print axioms Routing.distinctInput
#print axioms Routing.orthogonal
#print axioms Routing.disjoint
#print axioms Routing.coverage
