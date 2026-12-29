import Mathlib

/-!
R371. A finite weighted network test for screening a positive source.
Edges have reference orientations and signed currents. Loops and parallel
edges are allowed. The divergence bounds apply on the test support only.
-/

namespace Capacity371
open Finset Real

structure Web (V E : Type*) where
  tail : E → V
  head : E → V
  c : E → ℝ
  pos : ∀ e, 0 < c e

variable {V E : Type*} [Fintype E] [Fintype V] [DecidableEq V]

noncomputable section

def push (p : E → V) (J : E → ℝ) (v : V) :=
  ∑ e, if p e = v then J e else 0

def source (o : V) (m : ℝ) (v : V) : ℝ := if o = v then m else 0

variable (G : Web V E)

def divergence (J : E → ℝ) (v : V) := push G.tail J v - push G.head J v

def grad (u : V → ℝ) (e : E) := u (G.tail e) - u (G.head e)

def power (J : E → ℝ) := ∑ e, J e ^ 2 / G.c e

def energy (u : V → ℝ) := ∑ e, G.c e * grad G u e ^ 2

def halfCost (J : E → ℝ) (e : E) := J e ^ 2 / (2 * G.c e)

def incident (J : E → ℝ) (v : V) :=
  push G.tail (halfCost G J) v + push G.head (halfCost G J) v

/-- The outside of the test has no restrictions on divergence. -/
theorem test_source {u k d : V → ℝ} {o : V} {m : ℝ}
    (hu : ∀ v, 0 ≤ u v) (ho : u o = 1)
    (hd : ∀ v, 0 < u v → source o m v + k v ≤ d v) :
    m + ∑ v, u v * k v ≤ ∑ v, u v * d v := by
  have h : ∑ v, u v * (source o m v + k v) ≤ ∑ v, u v * d v := by
    apply sum_le_sum
    intro v _
    rcases (hu v).eq_or_lt with hz | hp
    · simp [← hz]
    · exact mul_le_mul_of_nonneg_left (hd v hp) hp.le
  simpa [source,mul_add,sum_add_distrib,mul_ite,ho] using h

theorem push_identity (p : E → V) (J : E → ℝ) (u : V → ℝ) :
    ∑ v, u v * push p J v = ∑ e, u (p e) * J e := by
  simp only [push,mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro e _
  simp [mul_ite]

theorem integration_by_parts (J : E → ℝ) (u : V → ℝ) :
    ∑ e, grad G u e * J e = ∑ v, u v * divergence G J v := by
  simp only [grad,sub_mul,divergence,mul_sub,sum_sub_distrib,push_identity]

theorem incident_identity (J : E → ℝ) (u : V → ℝ) :
    ∑ v, u v * incident G J v =
      ∑ e, (u (G.tail e)+u (G.head e))*halfCost G J e := by
  simp only [incident,mul_add,add_mul,sum_add_distrib,push_identity]

omit [Fintype V] [DecidableEq V] in
theorem flux_bound (J : E → ℝ) (u : V → ℝ) :
    (∑ e, grad G u e * J e)^2 ≤ power G J * energy G u := by
  unfold power energy
  apply sum_sq_le_sum_mul_sum_of_sq_le_mul
  · exact fun e _ => div_nonneg (sq_nonneg _) (G.pos e).le
  · exact fun e _ => mul_nonneg (G.pos e).le (sq_nonneg _)
  · intro e _
    have hc := G.pos e
    apply le_of_eq
    field_simp

variable {J : E → ℝ} {u k : V → ℝ} {o : V} {m : ℝ}

theorem resistance (hm : 0 ≤ m) (hu : ∀ v, 0 ≤ u v) (ho : u o = 1)
    (hk : ∀ v, 0 < u v → 0 ≤ k v)
    (hd : ∀ v, 0 < u v → source o m v + k v ≤ divergence G J v) :
    m^2 ≤ power G J * energy G u := by
  have hb := test_source hu ho hd
  rw [← integration_by_parts] at hb
  have h0 : 0 ≤ ∑ v, u v * k v := by
    apply sum_nonneg
    intro v _
    rcases (hu v).eq_or_lt with hz | hp
    · simp [← hz]
    · exact mul_nonneg hp.le (hk v hp)
  exact (pow_le_pow_left₀ hm (le_trans (le_add_of_nonneg_right h0) hb) 2).trans
    (flux_bound G J u)

/-- The zero denominator case has both endpoints zero. Its term is
zero, using the total real division convention in Lean. -/
theorem complete_edge {a b c : ℝ} (j : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 < c) :
    (a-b)*j - (a+b)*(j^2/(2*c)) ≤ c*(a-b)^2 / (2*(a+b)) := by
  rcases (add_nonneg ha hb).eq_or_lt with hz | hp
  · have z1 : a = 0 := by linarith
    have z2 : b = 0 := by linarith
    simp [z1,z2]
  · field_simp
    nlinarith only [sq_nonneg ((a+b)*j - c*(a-b))]

theorem sqrt_edge {a b c : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 < c) :
    c*(a-b)^2 / (2*(a+b)) ≤ c*(√a-√b)^2 := by
  rcases (add_nonneg ha hb).eq_or_lt with hz | hp
  · rw [← hz,mul_zero,div_zero]
    exact mul_nonneg hc.le (sq_nonneg _)
  · have he : a-b = (√a-√b)*(√a+√b) := by
      nlinarith [sq_sqrt ha,sq_sqrt hb]
    have hs : (√a+√b)^2 ≤ 2*(a+b) := by
      nlinarith [sq_sqrt ha,sq_sqrt hb,sq_nonneg (√a-√b)]
    rw [div_le_iff₀ (by positivity : 0 < 2*(a+b)),he,mul_pow,← mul_assoc]
    exact mul_le_mul_of_nonneg_left hs (mul_nonneg hc.le (sq_nonneg _))

def edgeBound (u : V → ℝ) :=
  ∑ e, G.c e * grad G u e ^ 2 / (2 * (u (G.tail e)+u (G.head e)))

theorem sharp_bound (hu : ∀ v, 0 ≤ u v) (ho : u o = 1)
    (hd : ∀ v, 0 < u v → source o m v + incident G J v ≤ divergence G J v) :
    m ≤ edgeBound G u := by
  have h := test_source hu ho hd
  rw [← integration_by_parts,incident_identity,← le_sub_iff_add_le,
    ← sum_sub_distrib] at h
  apply h.trans
  apply sum_le_sum
  intro e _
  exact complete_edge (J e) (hu _) (hu _) (G.pos e)

omit [Fintype V] [DecidableEq V] in
theorem edge_to_energy (hu : ∀ v, 0 ≤ u v) :
    edgeBound G u ≤ energy G (fun v => √(u v)) := by
  apply sum_le_sum
  intro e _
  exact sqrt_edge (hu _) (hu _) (G.pos e)

theorem square_test (hu : ∀ v, 0 ≤ u v) (ho : u o = 1)
    (hd : ∀ v, 0 < u v → source o m v + incident G J v ≤ divergence G J v) :
    m ≤ energy G u := by
  have h := sharp_bound G (u := fun v => u v ^ 2) (J := J)
    (fun _ => sq_nonneg _) (by simp [ho] : u o ^ 2 = 1)
    (fun v hv => hd v ((hu v).lt_of_ne (by intro h; simp [← h] at hv)))
  have he := h.trans (edge_to_energy G (fun _ => sq_nonneg _))
  simpa only [fun v => Real.sqrt_sq (hu v)] using he

/-- Nonnegative test functions, equal to one at the source and zero
off the specified interior A. No boundary condition is put on J. -/
def tests (A : Set V) (o : V) : Set (V → ℝ) :=
  {u | (∀ v, 0 ≤ u v) ∧ u o = 1 ∧ ∀ v, 0 < u v → v ∈ A}

def capacity (A : Set V) (o : V) := sInf (energy G '' tests A o)

def nonlinearCapacity (A : Set V) (o : V) := sInf (edgeBound G '' tests A o)

variable {A : Set V}

omit [Fintype V] [DecidableEq V] in
theorem test_nonempty (ha : o ∈ A) : (tests A o).Nonempty := by
  classical
  refine ⟨fun v => if v = o then 1 else 0,?_,by simp,?_⟩
  · intro v
    by_cases hv : v = o <;> simp [hv]
  · intro v hv
    by_cases h : v = o
    · rwa [h]
    · simp [h] at hv

theorem resistance_capacity (ha : o ∈ A) (hm : 0 ≤ m)
    (hk : ∀ v ∈ A, 0 ≤ k v)
    (hd : ∀ v ∈ A, source o m v + k v ≤ divergence G J v) :
    m^2 ≤ power G J * capacity G A o := by
  have he (w : V → ℝ) (hw : w ∈ tests A o) : m^2 ≤ power G J * energy G w :=
    resistance G hm hw.1 hw.2.1 (fun v hv => hk v (hw.2.2 v hv))
      (fun v hv => hd v (hw.2.2 v hv))
  have hp : 0 ≤ power G J := sum_nonneg fun e _ => div_nonneg (sq_nonneg _) (G.pos e).le
  rcases hp.eq_or_lt with hz | hpos
  · obtain ⟨w,hw⟩ := test_nonempty ha
    simpa [← hz] using he w hw
  · apply (div_le_iff₀' hpos).mp
    apply le_csInf ((test_nonempty ha).image (energy G))
    rintro _ ⟨w,hw,rfl⟩
    exact (div_le_iff₀' hpos).mpr (he w hw)

theorem source_le_nonlinear (ha : o ∈ A)
    (hd : ∀ v ∈ A, source o m v + incident G J v ≤ divergence G J v) :
    m ≤ nonlinearCapacity G A o := by
  apply le_csInf ((test_nonempty ha).image (edgeBound G))
  rintro _ ⟨w,hw,rfl⟩
  exact sharp_bound G hw.1 hw.2.1 (fun v hv => hd v (hw.2.2 v hv))

omit [Fintype V] [DecidableEq V] in
theorem compare_capacities (ha : o ∈ A) :
    nonlinearCapacity G A o ≤ capacity G A o := by
  apply le_csInf ((test_nonempty ha).image (energy G))
  rintro _ ⟨w,hw,rfl⟩
  have hb : BddBelow (edgeBound G '' tests A o) := by
    refine ⟨0,?_⟩
    rintro _ ⟨z,hz,rfl⟩
    apply sum_nonneg
    intro e _
    exact div_nonneg (mul_nonneg (G.pos e).le (sq_nonneg _))
      (mul_nonneg (by norm_num) (add_nonneg (hz.1 _) (hz.1 _)))
  have hsq : (fun v => w v ^ 2) ∈ tests A o := by
    refine ⟨fun _ => sq_nonneg _,by simp [hw.2.1],?_⟩
    intro v hv
    exact hw.2.2 v ((hw.1 v).lt_of_ne (by intro h; simp [← h] at hv))
  have hf := csInf_le hb (Set.mem_image_of_mem (edgeBound G) hsq)
  have he := hf.trans (edge_to_energy G hsq.1)
  simpa only [nonlinearCapacity,fun v => Real.sqrt_sq (hw.1 v)] using he

theorem source_le_capacity (ha : o ∈ A)
    (hd : ∀ v ∈ A, source o m v + incident G J v ≤ divergence G J v) :
    m ≤ capacity G A o :=
  (source_le_nonlinear G ha hd).trans (compare_capacities G ha)

#print axioms test_nonempty
#print axioms resistance_capacity
#print axioms source_le_nonlinear
#print axioms compare_capacities
#print axioms source_le_capacity
#print axioms test_source
#print axioms push_identity
#print axioms integration_by_parts
#print axioms incident_identity
#print axioms flux_bound
#print axioms resistance
#print axioms complete_edge
#print axioms sqrt_edge
#print axioms sharp_bound
#print axioms edge_to_energy
#print axioms square_test

end
end Capacity371
