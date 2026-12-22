import FromInside.FromTheLaw
import BoundedObserver.Flow

/-! A common, operationally constrained example.
The chosen two-signal dynamics is an extra assumption. -/
namespace SameRoom
open InsideKernel Reconstruction FromTheLaw Real Matrix
noncomputable section
abbrev Q := Matrix (Fin 2) (Fin 2) ℂ
def n (_ : Unit) := 2
def record (u v : ℝ) : Q :=
  !![((1+v)/2 : ℂ), (u/2 : ℂ); (u/2 : ℂ), ((1-v)/2 : ℂ)]
def X : Q := !![0,1;1,0]
def Z : Q := !![1,0;0,-1]
def W (R : Q) : ℝ := (left n () R).re
def H : Q := !![1,1;1,-1]
def J : Q := !![0,-1;1,0]
def jump (R : Q) : Q := (1/2 : ℂ) • (H * R * H)
def turn (R : Q) : Q := (1/2 : ℂ) • (J * R - R * J)
def tangent (a b : ℝ) : Q :=
  !![(b/2 : ℂ), (a/2 : ℂ); (a/2 : ℂ), (-(b:ℂ)/2)]
def gen (c b : ℝ) (R : Q) : Q :=
  (c : ℂ) • (jump R - R) + (b : ℂ) • turn R

theorem tomography (u v : ℝ) :
    W (record u v) = 1 ∧ W (record u v * X) = u ∧ W (record u v * Z) = v := by
  change (trace (record u v)).re = 1 ∧ (trace (record u v * X)).re = u ∧
    (trace (record u v * Z)).re = v
  have a : trace (record u v) = 1 := by
    simp [trace, record, Fin.sum_univ_two]
    ring
  have d : trace (record u v * X) = (u : ℂ) := by
    simp [trace, record, X, Fin.sum_univ_two]
  have e : trace (record u v * Z) = (v : ℂ) := by
    simp [trace, record, Z, Fin.sum_univ_two]
    ring
  simp [a,d,e]

theorem mechanism (c b u v : ℝ) :
    gen c b (record u v) =
      tangent (-c*u+(c+b)*v) ((c-b)*u-c*v) := by
  ext i j : 1
  fin_cases i <;> fin_cases j <;>
    simp [gen,jump,turn,record,H,J,tangent] <;> ring

theorem controls (M f u v : ℝ) :
    gen (M*(1+f)/2) (M*(f-1)/2) (record u v) =
    tangent (M*f*v - M*(1+f)/2*u) (M*u - M*(1+f)/2*v) := by
  rw [mechanism]
  congr 1 <;> ring

def read (R : Q) : ℝ := W (R * X) / W (R * Z)
def runs (R : ℝ → Q) (M f t : ℝ) : Prop :=
  HasDerivAt (fun s => W (R s * X))
    (W (gen (M*(1+f)/2) (M*(f-1)/2) (R t) * X)) t ∧
  HasDerivAt (fun s => W (R s * Z))
    (W (gen (M*(1+f)/2) (M*(f-1)/2) (R t) * Z)) t

theorem signals (u v : ℝ) :
    W (tangent u v * X) = u ∧ W (tangent u v * Z) = v := by
  change (trace (tangent u v * X)).re = u ∧ (trace (tangent u v * Z)).re = v
  have d : trace (tangent u v * X) = (u : ℂ) := by
    simp [trace, tangent, X, Fin.sum_univ_two]
  have e : trace (tangent u v * Z) = (v : ℂ) := by
    simp [trace, tangent, Z, Fin.sum_univ_two]
    ring
  simp [d,e]

theorem scalar {R : ℝ → Q} {M f t : ℝ} (h : runs R M f t)
    (plane : ∃ u v, R t = record u v) (nz : W (R t * Z) ≠ 0) :
    HasDerivAt (fun s => read (R s)) (M * (f - read (R t)^2)) t := by
  refine (h.1.div h.2 nz).congr_deriv ?_
  obtain ⟨u,v,p⟩ := plane
  rw [p,(tomography u v).2.2] at nz
  unfold read
  simp only [p, controls, (signals _ _).1, (signals _ _).2,
    (tomography _ _).2.1, (tomography _ _).2.2]
  field_simp
  ring

theorem uniform {R : ℝ → Q} {M c t : ℝ} (run : runs R M (c^2) t)
    (plane : ∃ u v, R t = record u v) (nz : W (R t * Z) ≠ 0)
    (lo : -c < read (R t)) (hi : read (R t) < c) :
    HasDerivAt (fun s => BoundedObserver.rapc c (read (R s))) (M*c) t :=
  BoundedObserver.flow_is_translation (x := fun s => read (R s)) lo hi
    (scalar run plane nz)

theorem timed {R : ℝ → Q} {M a i j T : ℝ} (hM : 0 < M) (ha : 0 < a)
    (ini : read (R 0) = √i) (exit : read (R T) = -√j)
    (law : ∀ t ∈ Set.uIcc 0 T, runs R M (-a) t ∧
      (∃ u v, R t = record u v) ∧ W (R t * Z) ≠ 0) :
    (∀ F : Finset Unit, Law (anyStep (L := (rooms n).sub F) fun x w => left n x w)) ∧
    T = 2 / RescueWindow.returnRate M a *
      (arctan (RescueWindow.returnRate M i / RescueWindow.returnRate M a) +
      arctan (RescueWindow.returnRate M j / RescueWindow.returnRate M a)) := by
  refine ⟨rooms_are_lawful n, ?_⟩
  rw [← RescueWindow.three_rate hM ha]
  refine RescueWindow.normal_form_passage_time (x := fun t => read (R t)) hM ha ini exit ?_
  intro t ht
  obtain ⟨run,plane,nz⟩ := law t ht
  exact (scalar run plane nz).congr_deriv (by ring)

#print axioms mechanism
#print axioms scalar
#print axioms uniform
#print axioms timed
end
end SameRoom
