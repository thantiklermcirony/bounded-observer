import Motion

open Set Filter Topology Motion
noncomputable section

namespace Record

theorem lr (x y : V) : eu x y = eu y x := by unfold eu; ring

theorem weighted (t : ℝ) (x y : V) : eu (t • x) y = t*eu x y := by
  simp [eu]
  ring

theorem linear (x y z : V) : eu (x+y) z = eu x z+eu y z := by
  simp [eu]
  ring

variable {U : Set V} {v : V → V} {g : V → ℝ}

theorem derivative (p h : V)
    (dg : DifferentiableAt ℝ g p) (dv : DifferentiableAt ℝ v p) :
    fderiv ℝ (g • v) p h = g p • fderiv ℝ v p h + fderiv ℝ g p h • v p := by
  rw [(dg.hasFDerivAt.smul dv.hasFDerivAt).fderiv]
  simp

theorem factor
    (unit : ∀ p ∈ U, (g p)^2*(1-eu (v p) (v p))=1)
    (p : V) (hp : p ∈ U) :
    (g p)^2=1+eu ((g • v) p) ((g • v) p) := by
  rw [show (g • v) p = g p • v p from rfl,weighted,lr,weighted]
  linarith [unit p hp]

theorem normRate (ho : IsOpen U)
    (unit : ∀ p ∈ U, (g p)^2*(1-eu (v p) (v p))=1)
    (p h : V) (hp : p ∈ U) (gt : 0 < g p)
    (dg : DifferentiableAt ℝ g p) (dv : DifferentiableAt ℝ v p) :
    fderiv ℝ g p h = g p ^ 3 * eu (v p) (fderiv ℝ v p h) := by
  have eq := gamma_slope ho (factor unit) p hp dg (dg.smul dv) h
  rw [derivative p h dg dv,show (g • v) p = g p • v p from rfl, weighted,lr,linear,weighted,weighted,lr (fderiv ℝ v p h)] at eq
  have sub := mul_left_cancel₀ gt.ne' eq
  have key := congrArg (fun t : ℝ => t * (g p)^2) sub
  have k := congrArg (fun t : ℝ => t * (fderiv ℝ g p h)) (unit p hp)
  linarith

theorem matrix (ho : IsOpen U)
    (unit : ∀ p ∈ U, (g p)^2*(1-eu (v p) (v p))=1)
    (p : V) (hp : p ∈ U) (gt : 0 < g p)
    (dg : DifferentiableAt ℝ g p) (dv : DifferentiableAt ℝ v p)
    {H : Form} (hes : ∀ x y, H x y = eu (fderiv ℝ v p x) y)
    (x y : V) :
    H x (fderiv ℝ (g • v) p y) =
    g p * eu (fderiv ℝ v p x) (fderiv ℝ v p y) +
    g p ^ 3 * eu (v p) (fderiv ℝ v p x) * eu (v p) (fderiv ℝ v p y) := by
  rw [hes, derivative p y dg dv, normRate ho unit p y hp gt dg dv,
      lr, linear, weighted, weighted, lr (fderiv ℝ v p y)]
  ring

-- The equal-excess comparison after cancelling the common soft calibration.
def contrast (v u : V) (g : ℝ) : ℝ := g^2*(eu u u+g^2*(eu v u)^2)

theorem toMass {E l : V → ℝ} {H : V → Form}
    (ho : IsOpen U) (hc : IsPreconnected U)
    (dv : ∀ p ∈ U, DifferentiableAt ℝ v p)
    (dg : ∀ p ∈ U, DifferentiableAt ℝ g p)
    (de : ∀ p ∈ U, DifferentiableAt ℝ E p)
    (dl : ∀ p ∈ U, DifferentiableAt ℝ l p)
    (scale : ∀ p ∈ U, 0 < l p)
    (time : ∀ p ∈ U, 0 < g p)
    (unit : ∀ p ∈ U, (g p)^2*(1-eu (v p) (v p))=1)
    (group : ∀ p ∈ U, ∀ z : V, fderiv ℝ E p z = eu (v p) z)
    (hes : ∀ p ∈ U, ∀ x y, H p x y = eu (fderiv ℝ v p x) y)
    (pos : ∀ p ∈ U, ∀ x, x ≠ 0 → 0 < H p x x)
    (sym : ∀ p ∈ U, ∀ x y, H p x y = H p y x)
    (record : ∀ p ∈ U, ∀ x, contrast (v p) (fderiv ℝ v p x) (g p) = g p*l p*H p x x)
    (r : V) (hr : r ∈ U) :
    ∃ (m b : ℝ) (a : V), 0 < m ∧ ∀ p ∈ U, p-a=m • (g p • v p) ∧ E p-b=m*g p ∧
      0 < E p-b ∧ (E p-b)^2 = m^2+eu (p-a) (p-a) := by
  refine recover (Y:=g • v) ho hc (fun p hp => (dg p hp).smul (dv p hp))
    dg de dl scale time (factor unit) ?_ pos sym ?_ ?_ r hr
  · intro p hp z
    rw [show (g • v) p = g p • v p from rfl, weighted, group p hp]
  · intro p hp x y
    have h := matrix ho unit p hp (time p hp) (dg p hp) (dv p hp) (hes p hp)
    rw [h x y,h y x,lr (fderiv ℝ v p y)]
    ring
  · intro p hp x
    rw [matrix ho unit p hp (time p hp) (dg p hp) (dv p hp) (hes p hp)]
    apply mul_left_cancel₀ (time p hp).ne'
    have hh := record p hp x
    unfold contrast at hh
    linarith

#print axioms lr
#print axioms weighted
#print axioms linear
#print axioms derivative
#print axioms factor
#print axioms normRate
#print axioms matrix
#print axioms toMass
end Record
