import Window
import Depth
import Fuel
import Flow
import Law

namespace Together
open Real Finset Polynomial
noncomputable section

def quota (m : ℝ) (g : ℕ → ℝ) (k : ℕ) := min (m^k*g 0) (g k) / (m^k*g 0)

theorem fraction (m : ℝ) (hm : 0<m) (g : ℕ → ℝ) (hg : ∀ i, 0<g i) (k : ℕ) :
    0 < quota m g k ∧ quota m g k ≤ 1 := by
  have hp := mul_pos (pow_pos hm k) (hg 0)
  unfold quota
  exact ⟨div_pos (lt_min hp (hg k)) hp, (div_le_one hp).mpr (min_le_left _ _)⟩

theorem sharp (m : ℝ) (hm : 0<m) (g : ℕ → ℝ) (hg : ∀ i, 0<g i)
    (logc : ∀ i, g (i+2)*g i ≤ g (i+1)*g (i+1)) (k : ℕ) :
    Fuel.reachable m g k / (m^k*g 0) = quota m g k := by
  rw [Fuel.prefixCapacity m hm g hg logc k]
  rfl

-- Any clock using the depth certificate and an independent bounded writer.
theorem productBound {T E : Type*} [Fintype T] [Fintype E]
    (mu : E → ℝ) (w : T → ℝ) (r : T → E → ℝ) (p b score cap : ℝ)
    (m0 : ∀ j, 0 ≤ mu j) (m1 : ∑ j, mu j = 1)
    (w0 : ∀ i, 0 ≤ w i) (w1 : ∑ i, w i = 1)
    (hp : 0≤p) (budget : p≤b) (hc : 0≤cap)
    (query : ∀ i, score ≤ p*(∑ j, mu j*r i j))
    (frequency : ∀ j, ∑ i, w i*r i j ≤ cap) : score ≤ b*cap := by
  apply le_trans _ (mul_le_mul_of_nonneg_right budget hc)
  apply Depth.ceiling mu w (fun i j => p*r i j) score (p*cap) m0 m1 w0 w1
  · intro i
    simpa only [mul_sum,mul_left_comm p] using query i
  · intro j
    simpa only [mul_sum,mul_left_comm p] using mul_le_mul_of_nonneg_left (frequency j) hp

-- Exact normalized polynomial optimum combined with a prefix of reversible writes.
theorem jointWindow (m : ℝ) (hm : 0<m) (g : ℕ → ℝ) (hg : ∀ i, 0<g i)
    (logc : ∀ i, g (i+2)*g i ≤ g (i+1)*g (i+1)) (k n : ℕ) (a : ℝ) :
    let p := Fuel.reachable m g k / (m^k*g 0)
    let best := quota m g k * (tanh (n*a))^2
    (∀ Q : ℝ[X], Q.degree ≤ n → Q.eval (cosh a)=1 →
      ∀ s : ℝ, (∀ x ∈ Set.Icc (-1:ℝ) 1, s ≤ p*(1-(Q.eval x)^2)) → s ≤ best) ∧
    (∃ Q : ℝ[X], Q.degree ≤ n ∧ Q.eval (cosh a)=1 ∧
      ∀ x ∈ Set.Icc (-1:ℝ) 1, best ≤ p*(1-(Q.eval x)^2)) := by
  dsimp only
  rw [sharp m hm g hg logc k]
  have hp := (fraction m hm g hg k).1
  constructor
  · intro Q deg init s hs
    rw [mul_comm, ← div_le_iff₀ hp]
    apply Window.optimal deg init
    intro x hx
    rw [div_le_iff₀ hp,mul_comm]
    exact hs x hx
  · obtain ⟨Q,deg,init,eq⟩ := Window.attainable n a
    exact ⟨Q,deg,init,fun x hx => mul_le_mul_of_nonneg_left (eq x hx) hp.le⟩

theorem radialArchive (g : ℕ → ℝ) (hg : ∀ i, 0<g i)
    (logc : ∀ i, g (i+2)*g i ≤ g (i+1)*g (i+1))
    (room : 192^14*g 0 ≤ g 14)
    (t miss : ℝ) (late : 16384≤t)
    (err : miss ≤ (1/16384+1/t)^2*(393181/2242)/4) :
    999999/1000000 < (1-miss)*(Fuel.reachable 192 g 14 / (192^14*g 0)) := by
  rw [Fuel.prefixCapacity 192 (by norm_num) g hg logc 14, min_eq_left room,
    div_self (mul_pos (pow_pos (by norm_num : (0:ℝ)<192) 14) (hg 0)).ne',mul_one]
  obtain ⟨u,v⟩ := Flow.horizon 16384 t (by norm_num) late
  have h := (sq_le_sq₀ u (u.trans v)).mpr v
  linarith only [h,err]

theorem marks (p q : ℝ) (h : 0<p+q-2*p*q) :
    (p-q)/(p+q-2*p*q)=Window.join (2*p-1) (-(2*q-1)) := Law.arrow p q h

theorem roundTrip (a b c : ℝ) (ha : 0<a) (hb : 0<b) (hc : 0<c) :
    Flow.relative a c * (1+Flow.relative a b * Flow.relative b c) =
    Flow.relative a b+Flow.relative b c :=
  Flow.ratio a b c ha hb hc

end
end Together

#print axioms Together.fraction
#print axioms Together.sharp
#print axioms Together.productBound
#print axioms Together.jointWindow
#print axioms Together.radialArchive
#print axioms Together.marks
#print axioms Together.roundTrip
