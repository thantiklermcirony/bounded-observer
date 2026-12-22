import CountMotion
import WitnessScore
import Route

open ThreeWaits CountMotion Module
noncomputable section
namespace OneContact

variable {ι κ E : Type*} [Fintype ι] [Fintype κ] [Fintype E]

structure TraceData (ι : Type*) [Fintype ι] where
  w : ι → ℝ
  x : ι → ℝ
  hw : ∀ i, 0 ≤ w i
  hx : ∀ i, 0 ≤ x i

def Clean (T : TraceData ι) (b : ℝ) :=
  test b (meter T.w T.x 1) (meter T.w T.x 4) (meter T.w T.x 9) = 0

/-- Sine coefficients expressed as contributions to the first derivative.
The constant part of a change is zero at time zero. -/
structure Change (T : TraceData ι) (f h : ℝ → ℝ) (value curvature : ℝ) where
  c : ι → ℝ
  d : ι → ℝ
  seen : ∀ i, T.w i = 0 → c i = 0 ∧ d i = 0
  noDC : ∀ i, T.x i = 0 → d i = 0
  start : ∑ i, d i = 0
  acc : ∑ i, c i * T.x i = curvature
  signal : value = (∑ i, c i * f (T.x i)) + (∑ i, d i * h (T.x i))

theorem move {T : TraceData ι} {b : ℝ} (hb : 0 < b) (zero : Clean T b)
    {f h : ℝ → ℝ} (hf : f 0 = 0)
    {v r : ℝ} (D : Change T f h v r) : v = f b / b * r := by
  have freq := (exactTest T.w T.x T.hw T.hx b).mp zero
  have odd : ∑ i, D.d i * h (T.x i) = 0 := by
    calc
      _ = ∑ i, D.d i * h b := by
        apply Finset.sum_congr rfl
        intro i _
        by_cases u : T.w i = 0
        · simp [(D.seen i u).2]
        rcases freq i u with a|a
        · simp [D.noDC i a]
        · rw [a]
      _ = 0 := by rw [← Finset.sum_mul,D.start,zero_mul]
  rw [D.signal,odd,add_zero,
    transport T.w T.x D.c T.hw T.hx (fun i hi => (D.seen i hi).1) hb zero f hf,D.acc]

/-- Measurements on each basis input and two superpositions per pair.
Gram entries are given in units of the common positive response factor. -/
structure Probed (G : E → E → ℂ) (g : ℝ) : Prop where
  basis : ∀ i, G i i = (g:ℂ)
  plus : ∀ i j, i ≠ j → ((G i i).re+(G j j).re)/2 + (G i j).re = g
  quarter : ∀ i j, i ≠ j → ((G i i).re+(G j j).re)/2 - (G i j).im = g

omit [Fintype E] in
theorem identify [DecidableEq E] (G : E → E → ℂ) {g : ℝ} (P : Probed G g) (i j : E) :
    G i j = (if _ : i = j then (g:ℂ) else 0) := by
  split
  · next h => rw [h,P.basis]
  · next ne =>
    have r := P.plus i j ne
    have u := P.quarter i j ne
    rw [P.basis,P.basis,Complex.ofReal_re] at r u
    apply Complex.ext <;> simp only [Complex.zero_re,Complex.zero_im] <;> linarith

def strength (G F : E → E → ℂ) := (∑ i, ∑ j, G i j * F i j).re

theorem count [DecidableEq E] (G F : E → E → ℂ) {g r : ℝ} (P : Probed G g)
    (opportunities : (∑ i, F i i).re = r) : strength G F = g*r := by
  classical
  have e : (∑ i, ∑ j, G i j * F i j) = (g:ℂ) * ∑ i, F i i := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    simp [identify G P,ite_mul]
  unfold strength
  rw [e,Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,opportunities]
  ring

/-- P is the tracial distribution of signed changes, p is any distribution
from a sharp count in the same device. R and S are the two path overlaps.
Their off-diagonal entries are left entirely free. -/
theorem one [DecidableEq E] (T : TraceData ι) {b : ℝ} (hb : 0 < b) (zero : Clean T b)
    (f h : ℝ → ℝ) (hf : f 0 = 0)
    (P p : κ → ℝ) (z : κ → ℤ) (nn : ∀ k, 0 ≤ P k)
    (covers : ∀ k, p k ≠ 0 → P k ≠ 0) (norm : ∑ k, p k = 1)
    (c : ι → ℝ) (seen : ∀ i, T.w i = 0 → c i = 0)
    (pairs : ∑ i, c i * T.x i = 0)
    (jump : ∑ k, P k * escape (2*(z k:ℝ)) = ∑ i, c i * f (T.x i))
    (G R S : E → E → ℂ) (g : ℝ) (probes : Probed G g)
    (n j a l q : ℝ) (size : a+l+j=n) (charge : a-l=q)
    (up : (∑ i, R i i).re = a*l) (down : (∑ i, S i i).re = j*(j-1))
    (first : Change T f h (∑ k, p k * (2*(z k:ℝ))) (4*(strength G R-strength G S)))
    (second : Change T f h (∑ k, p k * (2*(z k:ℝ))^2) (8*(strength G R+strength G S)))
    (F : ℝ → ℝ) :
    ∑ k, p k * F (j+2*(z k:ℝ)) = F j + (2*g*f b/b) *
        ((((n-j)^2-q^2)/4)*(F (j+2)-F j) + j*(j-1)*(F (j-2)-F j)) := by
  have ok := noLeak T.w T.x c T.hw T.hx seen hb zero pairs f hf P z nn jump
  have adj (k : κ) (ne : p k ≠ 0) :
      2*(z k:ℝ) = -2 ∨ 2*(z k:ℝ) = 0 ∨ 2*(z k:ℝ) = 2 := by
    rcases ok k (covers k ne) with a'|a'|a' <;> rw [a'] <;> norm_num
  have m := move hb zero hf first
  have s := move hb zero hf second
  rw [count G R probes up,count G S probes down,countRate size charge] at m s
  refine predict p (fun k => 2*(z k:ℝ)) norm adj ?_ ?_ j F
  · rw [m]; ring
  · rw [s]; ring

theorem hidden {n d : ℕ} (hn : 2 ≤ n)
    (F : EuclideanSpace ℂ (Route.Routes n) →ₗ[ℂ] EuclideanSpace ℂ (Fin d × Fin d))
    (hit : ∀ v, v ≠ 0 → 0 < ‖F v‖^2) : n ≤ d := by
  have h := Route.minimum F hit
  rw [finrank_euclideanSpace,finrank_euclideanSpace,Route.size,
    Fintype.card_prod,Fintype.card_fin] at h
  by_contra! bad
  have u := Nat.sub_add_cancel (show 1 ≤ n by omega)
  nlinarith

end OneContact

#print axioms OneContact.move
#print axioms OneContact.identify
#print axioms OneContact.count
#print axioms OneContact.one
#print axioms OneContact.hidden
