import Compare

namespace BO97.Label
open BO96.Compare
noncomputable section

theorem oddWeight {N D total : ℝ} (h : total=8*N) :
    (N-1)*(2*N*D-total)=2*(N*(N-1))*(D-4) := by rw [h]; ring

theorem complexWeight {N active : ℝ} (h : 3*active=4*N) :
    5*active+2*(2*N-active)=8*N := by linarith

/-- The tag contribution for any mixture with fixed conditional weight. -/
theorem mixture {ι : Type*} (s : Finset ι) (w p : ι → ℝ) (o x : ℝ)
    (h : ∑ i ∈ s, w i*p i ≠ 0) :
    (∑ i ∈ s, w i*(p i*(o/x)))/(∑ i ∈ s, w i*p i)=o/x := by
  simp_rw [← mul_assoc]
  rw [← Finset.sum_mul]
  exact mul_div_cancel_left₀ _ h

/-- Numerator and total acceptance probabilities for the unflipped and flipped tags. -/
def tagged (u v w z o x p : ℝ) :=
    (u*(p-p*(o/x))+v*(p*(o/x))) / (w*(p-p*(o/x))+z*(p*(o/x)))

theorem eliminate {u v w z o x p : ℝ} (hx : 0 < x) (hp : 0 < p) :
    tagged u v w z o x p=BO96.Compare.read u ((v-u)*o) w ((z-w)*o) x := by
  unfold tagged BO96.Compare.read
  have quad (a b : ℝ) :
      a*(p-p*(o/x))+b*(p*(o/x))=p/x*(a*x+(b-a)*o) := by
    field_simp
    ring
  rw [quad,quad, mul_div_mul_left _ _ (by positivity)]

theorem insideOutside {u v w z o x A B p q r t G F L K m : ℝ}
    (ho : 0 < o) (hmix : u*z-v*w ≠ 0)
    (hx : 0 < x) (hy : 0 < x-A) (hz : 0 < x-B) (ht : 0 < x-A-B)
    (hp : 0 < p) (hq : 0 < q) (hr : 0 < r) (hs : 0 < t)
    (h₀ : w*x+(z-w)*o ≠ 0) (h₁ : w*(x-A)+(z-w)*o ≠ 0)
    (h₂ : w*(x-B)+(z-w)*o ≠ 0) (h₃ : w*(x-A-B)+(z-w)*o ≠ 0)
    (hm : 0 < m) (hk : 0 < K) (hb : 0 < B)
    (hf : 0 < F) (hl : 0 < L) (hfg : F < G) (hlg : L < G)
    (hA : G^2-F^2 = K*A) (hB : G^2-L^2 = K*B) :
    let product := fun s : ℝ => (1/(m/(m+(G-s)/2))-1)*(1/(m/(m+(G+s)/2))-1)
    cr (tagged u v w z o x p) (tagged u v w z o (x-A) q)
       (tagged u v w z o (x-B) r) (tagged u v w z o (x-A-B) t)
      = (product F/product L)^2 := by
  rw [eliminate hx hp, eliminate hy hq, eliminate hz hr, eliminate ht hs]
  have h : u*((z-w)*o)-(v-u)*o*w ≠ 0 := by
    rw [show u*((z-w)*o)-(v-u)*o*w=(u*z-v*w)*o by ring]
    exact mul_ne_zero hmix ho.ne'
  exact both h h₀ h₁ h₂ h₃ hm hk hb hf hl hfg hlg hA hB

#print axioms oddWeight
#print axioms complexWeight
#print axioms mixture
#print axioms eliminate
#print axioms insideOutside
end
end BO97.Label
