import Mathlib
open Polynomial Finset Complex
open scoped ComplexConjugate
noncomputable section
namespace Restore
variable {A B : Type} [Fintype A] [Fintype B]

def size (v : A → B → ℂ) := ∑ r, ∑ i, normSq (v r i)
def entry (u v : A → B → ℂ) (r s : A) := ∑ i, conj (u r i) * v s i

theorem silent {u : A → B → ℂ} (hu : size u = 0) (r : A) (i : B) : u r i = 0 := by
  have h := (sum_eq_zero_iff_of_nonneg (s:=univ) (f:=fun s => ∑ j, normSq (u s j))
    (fun _ _ => sum_nonneg (fun _ _ => normSq_nonneg _))).mp hu r (mem_univ _)
  exact normSq_eq_zero.mp ((sum_eq_zero_iff_of_nonneg (fun _ _ => normSq_nonneg _)).mp h i
    (mem_univ _))

theorem aligned {u v : A → B → ℂ} {a : ℂ} (hu : size u = 1) (hv : size v = normSq a)
    (link : ∑ r, entry u v r r = a) (r : A) (i : B) : v r i = a * u r i := by
  let w := fun s j => v s j - a * u s j
  have e : (∑ s,∑ j, v s j * conj (a * u s j)) = ↑(normSq a) := by
    calc
      _ = (∑ s, entry u v s s) * conj a := by
        simp only [entry,Finset.sum_mul,map_mul]
        exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by ring
      _ = _ := by rw [link,mul_conj]
  have h : size w = 0 := by
    unfold size at hu hv ⊢
    simp only [w,normSq_sub,normSq_mul,sum_sub_distrib,sum_add_distrib,←Finset.mul_sum,
      ←Complex.re_sum]
    rw [hu,hv,e,ofReal_re]
    ring
  exact sub_eq_zero.mp (silent h r i)

theorem coeffVanish (h : ℕ) (T : Finset ℂ) (d : ℕ → ℂ)
    (many : h < T.card)
    (hz : ∀ z ∈ T, (∑ j ∈ range (h+1),d j * z^j) = 0)
    (k : ℕ) (hk : k ≤ h) : d k = 0 := by
  classical
  let p : Polynomial ℂ := ∑ j ∈ range (h+1), monomial j (d j)
  have deg : p.natDegree ≤ h := by
    apply natDegree_sum_le_of_forall_le
    intro j hj
    exact (natDegree_monomial_le _).trans (Nat.le_of_lt_succ (mem_range.mp hj))
  have ep : p = 0 := by
    apply p.eq_zero_of_natDegree_lt_card_of_eval_eq_zero (f:=fun z : ↥T => (z:ℂ))
      Subtype.val_injective
    · intro z
      simpa only [p,eval_finsetSum,eval_monomial] using hz z z.property
    · simpa using deg.trans_lt many
  have e := congrArg (fun q : Polynomial ℂ => q.coeff k) ep
  simp only [p,finsetSum_coeff,coeff_zero] at e
  rw [Finset.sum_eq_single k] at e
  · simpa using e
  · intro j _ ht
    simp [coeff_monomial,Ne.symm ht]
  · intro he
    exact (he (mem_range.mpr (by omega))).elim

def amp (h : ℕ) (b : ℕ → ℝ) (z : ℂ) := ∑ j ∈ range (h+1), (b j : ℂ) * z^j

theorem detect (h : ℕ) (T : Finset ℂ) (b : ℕ → ℝ) (D : A → A → ℕ → ℂ)
    (u : A → B → ℂ) (v : ℂ → A → B → ℂ)
    (hb : ∀ k ≤ h, 0 < b k)
    (herm : ∀ r s k, conj (D s r k) = D r s k)
    (hu : size u = 1) (hv : ∀ z ∈ T, size (v z) = normSq (amp h b z))
    (link : ∀ z ∈ T, ∑ r, entry u (v z) r r = amp h b z)
    (gram : ∀ z ∈ T, ∀ r s, (∑ k ∈ range (h+1), (b k : ℂ) * D r s k * z^k) =
      entry u (v z) r s)
    (many : h < (T ∪ T.image (fun z => conj z)).card)
    (r s : A) (k : ℕ) (hk : k ≤ h) : D r s k = entry u u r s := by
  let d := fun a c j => (b j : ℂ) * (D a c j - entry u u a c)
  have vanish (a c : A) (z : ℂ) (hz : z ∈ T) :
      (∑ j ∈ range (h+1), d a c j * z^j) = 0 := by
    have e : entry u (v z) a c = amp h b z * entry u u a c := by
      simp only [entry,aligned hu (hv z hz) (link z hz),Finset.mul_sum]
      exact sum_congr rfl fun _ _ => by ring
    calc
      _ = (∑ j ∈ range (h+1), (b j : ℂ) * D a c j * z^j) - amp h b z * entry u u a c := by
        rw [amp,Finset.sum_mul,←Finset.sum_sub_distrib]
        exact sum_congr rfl fun j _ => by dsimp [d]; ring
      _ = 0 := by rw [gram z hz a c,e,sub_self]
  have he : conj (entry u u s r) = entry u u r s := by
    simp only [entry,map_sum,map_mul,starRingEnd_self_apply]
    exact sum_congr rfl fun _ _ => mul_comm _ _
  have hd (j : ℕ) : conj (d s r j) = d r s j := by
    simp only [d,map_mul,conj_ofReal,map_sub,herm,he]
  have main : d r s k = 0 := by
    apply coeffVanish h _ _ many _ _ hk
    intro z hz
    rcases mem_union.mp hz with h1|h1
    · exact vanish r s z h1
    obtain ⟨y,hy,rfl⟩ := mem_image.mp h1
    have e := congrArg (fun t : ℂ => conj t) (vanish s r y hy)
    simpa only [map_sum,map_mul,hd,map_pow,map_zero] using e
  exact sub_eq_zero.mp ((mul_eq_zero.mp main).resolve_left (ofReal_ne_zero.mpr (hb k hk).ne'))

theorem recover (h : ℕ) (T : Finset ℂ) (b : ℕ → ℝ) (D : A → A → ℕ → ℂ)
    (u w : A → B → ℂ) (v y : ℂ → A → B → ℂ)
    (hb : ∀ k ≤ h, 0 < b k)
    (herm : ∀ r s k, conj (D s r k) = D r s k)
    (trace : ∀ k ≤ h, ∑ r, D r r k = 1)
    (norm : size u + size w = 1)
    (hu : size u = 1) (hv : ∀ z ∈ T, size (v z) = normSq (amp h b z))
    (gram : ∀ z ∈ T, ∀ r s, (∑ k ∈ range (h+1), (b k : ℂ) * D r s k * z^k) =
      entry u (v z) r s + entry w (y z) r s)
    (many : h < (T ∪ T.image (fun z => conj z)).card)
    (r s : A) (k : ℕ) (hk : k ≤ h) : D r s k = entry u u r s := by
  have hw : size w = 0 := by linarith
  have aux (z : ℂ) (hz : z ∈ T) (a c : A) :
      (∑ j ∈ range (h+1), (b j : ℂ) * D a c j * z^j) = entry u (v z) a c := by
    rw [gram z hz]
    have e : entry w (y z) a c = 0 := by simp [entry,silent hw]
    rw [e,add_zero]
  refine detect h T b D u v hb herm hu hv ?_ aux many r s k hk
  intro z hz
  simp_rw [←aux z hz]
  rw [Finset.sum_comm]
  apply sum_congr rfl
  intro j hj
  rw [←Finset.sum_mul,←Finset.mul_sum,trace j (by have := mem_range.mp hj; omega),mul_one]

end Restore
#print axioms Restore.silent
#print axioms Restore.aligned
#print axioms Restore.coeffVanish
#print axioms Restore.detect
#print axioms Restore.recover
