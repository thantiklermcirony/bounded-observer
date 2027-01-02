import Mathlib

/-!
R576. Finite algebra of a clock test.
The return-moment and hitting-time inputs are hypotheses. Their probabilistic
identification, the periodic geometry and the existence construction are
written proofs. This file uses a scalar projection or a contracted trace.
-/
noncomputable section
namespace PortClock
open Finset

variable {ι : Type*} [Fintype ι]

def pair (π f g : ι → ℝ) := ∑ i, π i * f i * g i

def lap (P : ι → ι → ℝ) (f : ι → ℝ) (i : ι) := f i - ∑ j, P i j * f j

theorem symmetric (P : ι → ι → ℝ) (π f g : ι → ℝ)
    (rev : ∀ i j, π i * P i j = π j * P j i) :
    pair π (lap P f) g = pair π f (lap P g) := by
  have h₁ : ∀ i, π i * lap P f i * g i =
      π i * f i * g i - ∑ j, π i * P i j * f j * g i := by
    intro i
    simp only [lap, mul_sub, Finset.mul_sum, sub_mul, Finset.sum_mul, mul_assoc]
  have h₂ : ∀ i, π i * f i * lap P g i =
      π i * f i * g i - ∑ j, π i * P i j * f i * g j := by
    intro i
    simp only [lap,mul_sub,Finset.mul_sum]
    congr 1
    exact sum_congr rfl (fun j _ => by ring)
  simp only [pair,h₁,h₂,sum_sub_distrib]
  congr 1
  rw [Finset.sum_comm]
  refine sum_congr rfl (fun i _ => sum_congr rfl (fun j _ => ?_))
  rw [rev j i]

theorem potential [DecidableEq ι] (P : ι → ι → ℝ) (π φ g τ : ι → ℝ) (o : ι)
    (hπ : 0 < π o)
    (rev : ∀ i j, π i * P i j = π j * P j i)
    (center : ∑ i, π i * φ i = 0)
    (localEq : g = lap P φ)
    (hit : ∀ i, lap P τ i = 1 - if i = o then 1 / π o else 0) :
    2 * pair π g τ = -2 * φ o := by
  rw [localEq, symmetric P π φ τ rev]
  have aux : pair π φ (lap P τ) = -φ o := by
    unfold pair
    simp only [hit, mul_sub, mul_one, sum_sub_distrib, center, zero_sub]
    congr 1
    rw [Finset.sum_eq_single o]
    · simp only [↓reduceIte]
      field_simp
    · intro i _ hi
      simp [hi]
    · simp
  rw [aux]
  ring

theorem recover (P : ι → ι → ℝ) (φ g A : ι → ℝ)
    (localEq : g = lap P φ) (measured : ∀ i, A i = -2 * φ i) (i : ι) :
    g i = -lap P A i / 2 := by
  rw [localEq]
  have scale : (∑ j, P i j * A j) = -2 * (∑ j, P i j * φ j) := by
    rw [Finset.mul_sum]
    exact sum_congr rfl (fun j _ => by rw [measured j]; ring)
  simp only [lap,scale,measured i]
  ring

theorem coverage [DecidableEq ι] (P : ι → ι → ℝ) (π φ g A : ι → ℝ) (time : ι → ι → ℝ)
    (missing : ι)
    (hπ : ∀ i, 0 < π i)
    (rev : ∀ i j, π i * P i j = π j * P j i)
    (center : ∑ i, π i * φ i = 0)
    (localEq : g = lap P φ)
    (hit : ∀ o i, lap P (time o) i = 1 - if i = o then 1 / π o else 0)
    (measured : ∀ o, A o = 2 * pair π g (time o)) :
    (∀ i, g i = 0) ↔ (∀ i, i ≠ missing → A i = 0) := by
  constructor
  · intro hg i _
    simp [measured,pair,hg]
  · intro h
    have hp : ∀ i, i ≠ missing → φ i = 0 := by
      intro i ne
      have hv := potential P π φ g (time i) i (hπ i) rev center localEq (hit i)
      rw [← measured i, h i ne] at hv
      linarith
    have hm : φ missing = 0 := by
      rw [sum_eq_single missing] at center
      · exact (mul_eq_zero.mp center).resolve_left (hπ missing).ne'
      · intro i _ hi
        simp [hp i hi]
      · simp
    have allzero : ∀ i, φ i = 0 := by
      intro i
      by_cases hi : i = missing
      · exact hi.symm ▸ hm
      · exact hp i hi
    intro i
    simp [localEq,lap,allzero]

theorem unpaired (π A J : ι → ℝ) (d B : ℝ) (hd : 0 < d)
    (norm : ∑ i, π i = 1) (center : ∑ i, π i * A i = 0)
    (eqn : ∀ i, J i = B + A i / d) :
    (∀ i j, J i = J j) ↔ (∀ i, A i = 0) := by
  constructor
  · intro h i
    have ha : ∀ j, A j = A i := by
      intro j
      have e := h j i
      rw [eqn,eqn] at e
      exact (div_left_inj₀ hd.ne').mp (add_left_cancel e)
    have e : (∑ j, π j * A j) = (∑ j, π j) * A i := by
      rw [Finset.sum_mul]
      exact sum_congr rfl (fun j _ => by rw [ha j])
    rw [center,norm,one_mul] at e
    exact e.symm
  · intro h i j
    rw [eqn,eqn,h i,h j]

theorem stopped (t z g h u : ℝ)
    (rev : 2*u=t-z) (drift : t=u+2*(g+h)) (ordinary : z=2*h) :
    t=4*g+2*h := by linarith

theorem dispersion (T T₂ M Q α B : ℝ) (ht : 0 < T)
    (renewal : -B*T + α^2*(T₂ + T)/2 + Q/24 - α*M/2 = 0) :
    B = Q / (24*T) - α*((M/2-α*T₂)/T) - α^2*((T₂-T)/(2*T)) := by
  field_simp
  linarith

theorem orthogonal (a b u v r s : ℝ)
    (hu : 0 < u) (hv : 0 < v) (balance : a*u=b*v)
    (hr : r=u*(1+v)/(1+u*v)) (hs : s=v*(1-u)/(1+u*v)) :
    a*r*(1-r)=b*s*(1+s) := by
  have hn : 0 < 1+u*v := by positivity
  rw [hr,hs]
  field_simp
  linear_combination (1-u)*(1+v)*balance

theorem hidden (x y u v : ℝ) (hu : u < 1) (hv : 0 < v) :
    ((x-u*y)/(1-u))^2-(x^2-u*y^2)/(1-u)=u*(x-y)^2/(1-u)^2 ∧
    ((v*x+y)/(1+v))^2-(v*x^2+y^2)/(1+v)= -v*(x-y)^2/(1+v)^2 := by
  have h₁ : 0 < 1-u := sub_pos.mpr hu
  have h₂ : 0 < 1+v := by positivity
  constructor <;> field_simp <;> ring

end PortClock

#print axioms PortClock.symmetric
#print axioms PortClock.potential
#print axioms PortClock.recover
#print axioms PortClock.coverage
#print axioms PortClock.unpaired
#print axioms PortClock.stopped
#print axioms PortClock.dispersion
#print axioms PortClock.orthogonal
#print axioms PortClock.hidden
