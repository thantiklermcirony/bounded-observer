import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Instances.Real.Lemmas

namespace OrbitReturn

theorem defectRate (A B ρ p dA dB dρ : ℝ)
    (ha : dA = -A*(A+2*B)+(ρ+p)/2)
    (hb : dB = -B*(A+2*B)+(ρ-p)/2)
    (hc : dρ = -(A+2*B)*ρ-A*p) :
    2*(dA*B+A*dB)+2*B*dB-dρ = -2*(A+2*B)*(2*A*B+B^2-ρ) := by
  rw [ha,hb,hc]
  ring

theorem volumeLaw (A B V ρ : ℝ) (h : 2*A*B+B^2=ρ) :
    (V*(A+2*B))^2 = 3*V^2*ρ+(V*(A-B))^2 := by
  rw [← h]
  ring

theorem shearRate (A B V ρ p dA dB : ℝ)
    (ha : dA = -A*(A+2*B)+(ρ+p)/2)
    (hb : dB = -B*(A+2*B)+(ρ-p)/2) :
    V*(A+2*B)*(A-B)+V*(dA-dB) = V*p := by
  rw [ha,hb]
  ring

theorem pathRate (V a m n j E F : ℝ) (hv : 0<V) (ha : 0<a)
    (he : 0<E) (hf : 0<F) :
    V*(n*j^2*(1/E+1/F)/(m*a^2*V)) =
    n*j*(j/(a^2*E)-(-j)/(a^2*F))/m := by
  by_cases hm : m=0
  · simp [hm]
  · field_simp
    ring

theorem noTurnWhenTied (r R w : ℝ) (hf : r < R) (ht : R ≤ w) :
    r < w := lt_of_lt_of_le hf ht

theorem compactRate (u W f g b e : ℝ) (hu : 0<u) (hw : 0<W)
    (hf : 0<f) (hg : 0<g) (he : 0<e) :
    (u^4*b*(1/f+1/g)/e)/(u^4*W/6) = 6*b*(1/f+1/g)/e/W := by
  field_simp

theorem dilution (S V d e : ℝ) (h : d^2=3*V*e+S^2)
    (hv : 0<V) (he : 0<e) (hd : 0<d) : S^2/d^2 < 1 := by
  apply (div_lt_one (pow_pos hd 2)).mpr
  rw [h]
  exact lt_add_of_pos_left _ (mul_pos (mul_pos (by norm_num) hv) he)

theorem extraPair (n q v s : ℝ) (hn : 0<n) (hq : 0<q) (hv : 0<v) :
    s < s + n*q*v :=
  lt_add_of_pos_right _ (mul_pos (mul_pos hn hq) hv)

open Filter Topology

theorem finiteReturn (D : ℝ → ℝ) (r target : ℝ)
    (start : D 0 = 0) (hp : 0 < target)
    (cont : ContinuousOn D (Set.Ici 0))
    (upper : ∀ t ≥ 0, D t < r)
    (limit : Tendsto D atTop (𝓝 r)) :
    (∃ t ≥ 0, D t = target) ↔ target < r := by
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

end OrbitReturn

#print axioms OrbitReturn.defectRate
#print axioms OrbitReturn.volumeLaw
#print axioms OrbitReturn.shearRate
#print axioms OrbitReturn.pathRate
#print axioms OrbitReturn.noTurnWhenTied
#print axioms OrbitReturn.compactRate
#print axioms OrbitReturn.dilution
#print axioms OrbitReturn.extraPair
#print axioms OrbitReturn.finiteReturn
