import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Topology.Instances.Real.Lemmas

namespace NullEcho

theorem radiationBudget (r c d : ℝ) (h : c^2 + d^2 = 1) :
    r*c^2 + r*d^2 = r := by
  linear_combination r * h

theorem oppositeFlux (r c d : ℝ) (h : c^2 + d^2 = 1) :
    r*c^2 + r*d^2 - r = 0 := by
  rw [radiationBudget r c d h, sub_self]

theorem fieldPair (a b e c : ℝ) (ha : 0 < a) (hb : 0 < b) :
    2*((-e*c)*e*(-1/a^2)/b^2 + e*c*e/a^2/b^2) = 4*e^2*c/(a^2*b^2) := by
  field_simp
  ring

theorem clockRate (r dr c d v : ℝ) (h : c^2+d^2=1) :
    r*c*(dr*d + r*c*v)-r*d*(dr*c-r*d*v) = r^2*v := by
  linear_combination r^2*v*h

theorem attenuated (u r : ℝ) (hu : 0<u) :
    0 ≤ r^2/(u^2+r^2) ∧ r^2/(u^2+r^2) < 1 := by
  have h : 0 < u^2+r^2 := by nlinarith
  exact ⟨div_nonneg (sq_nonneg _) h.le,(div_lt_one h).mpr (by nlinarith)⟩

theorem finiteGain (u r : ℝ) (hu : 0<u) :
    |r|/(u^2+r^2) ≤ 1/(2*u) := by
  have h : 0 < u^2+r^2 := by nlinarith
  apply (div_le_div_iff₀ h (by linarith : 0 < 2*u)).mpr
  nlinarith [sq_nonneg (|r|-u),sq_abs r]

theorem minimumField (u r : ℝ) (hu : 0<u) (hr : 75*u≤r) :
    1-r^2/(u^2+r^2) ≤ 1/5626 := by
  have h : 0 < u^2+r^2 := by nlinarith
  have hr2 : (75*u)^2≤r^2 := by nlinarith
  field_simp
  linarith

theorem conservation (A B V e de R a L : ℝ)
    (hv : 0<V) (ha : 0<a) (h : de= -A*R/a) :
    (de*V-e*((A+2*B)*V))/V^2 = -(A+2*B)*(e/V+L-L)-A*(R/(a*V)) := by
  rw [h]
  field_simp
  ring

theorem shear (A B V ρ p L dA dB R a : ℝ)
    (ha : dA= -A*(A+2*B)+(ρ+p)/2+L)
    (hb : dB= -B*(A+2*B)+(ρ-p)/2+L)
    (hp : V*p=R/a) :
    V*(A+2*B)*(A-B)+V*(dA-dB)=R/a := by
  rw [ha,hb,←hp]
  ring

theorem volume (A B V ρ L : ℝ) (hc : 2*A*B+B^2=ρ+L) :
    (V*(A+2*B))^2 = 3*V^2*(ρ+L)+(V*(A-B))^2 := by
  rw [←hc]
  ring

theorem compact (u b W : ℝ) (hu : 0<u) (hw : 0<W) :
    (u*b)/(u*W/3)=3*b/W := by
  field_simp

theorem beamOnly (h t : ℝ) (hh : 0<h) (ht : 0≤t) :
    3*h/2-h/(2*(1+2*h*t))=(h+3*h^2*t)/(1+2*h*t) := by
  have hp : 0<1+2*h*t := by nlinarith
  field_simp
  ring

open Filter Topology

theorem finiteArrival (D : ℝ → ℝ) (H target : ℝ)
    (start : D 0 = 0) (hp : 0 < target)
    (cont : ContinuousOn D (Set.Ici 0))
    (upper : ∀ t ≥ 0, D t < H)
    (limit : Tendsto D atTop (𝓝 H)) :
    (∃ t ≥ 0, D t = target) ↔ target < H := by
  constructor
  · rintro ⟨t,ht,eq⟩
    exact eq ▸ upper t ht
  · intro h
    obtain ⟨b,hb,hd⟩ := ((eventually_ge_atTop (0 : ℝ)).and
       (limit.eventually (lt_mem_nhds h))).exists
    have hc : ContinuousOn D (Set.Icc 0 b) :=
      cont.mono (fun _ ht => ht.1)
    obtain ⟨t,ht,eq⟩ := intermediate_value_Icc hb hc
      (show target ∈ Set.Icc (D 0) (D b) from ⟨le_trans start.le hp.le,hd.le⟩)
    exact ⟨t,ht.1,eq⟩

theorem restored (x y z : ℝ) (hx : x<99/100) (hy : 1015/1000<y)
    (hu : y < 102/100) (hz : z<77/100) :
    x<997/1000-2/1000 ∧ 997/1000+2/1000 < y ∧
      y < 1+997/1000-2/1000 ∧ z<997/1000-2/1000 := by
  exact ⟨by linarith,by linarith,by linarith,by linarith⟩

theorem stored (p angle : ℝ) (ha : 0≤angle) (hb : angle≤(22/7)/2/5626)
    (h : 1-p≤angle^2) : 1-1/10000000<p := by
  have h2 : angle^2≤((22/7)/2/5626:ℝ)^2 := by nlinarith
  linarith

theorem exactChannels : Real.sin ((2*Real.pi)/4)^2=1 ∧ Real.sin ((4*Real.pi)/4)^2=0 := by
  rw [show 2*Real.pi/4=Real.pi/2 by ring, show 4*Real.pi/4=Real.pi by ring,
    Real.sin_pi_div_two, Real.sin_pi]
  norm_num

theorem noForce (x dx w dw : ℝ) (h : x=0) (k : dx=0) :
    dx*w+x*dw=0 := by rw [h,k]; ring

theorem openArrival (H D L : ℝ) (h : D<H) (hL : 0<L) :
    D/L<H/L := (div_lt_div_iff_of_pos_right hL).mpr h

end NullEcho

#print axioms NullEcho.radiationBudget
#print axioms NullEcho.oppositeFlux
#print axioms NullEcho.fieldPair
#print axioms NullEcho.clockRate
#print axioms NullEcho.attenuated
#print axioms NullEcho.finiteGain
#print axioms NullEcho.minimumField
#print axioms NullEcho.conservation
#print axioms NullEcho.shear
#print axioms NullEcho.volume
#print axioms NullEcho.compact
#print axioms NullEcho.beamOnly
#print axioms NullEcho.finiteArrival
#print axioms NullEcho.restored
#print axioms NullEcho.stored
#print axioms NullEcho.exactChannels
#print axioms NullEcho.noForce
#print axioms NullEcho.openArrival
