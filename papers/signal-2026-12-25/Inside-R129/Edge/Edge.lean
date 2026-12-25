import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

namespace Edge

open Finset Polynomial
open scoped BigOperators
noncomputable section

-- S holds the union of all trial support points. J is a set of observed
-- energies. The corresponding readings need only be equal across models.
def reading (S : Finset ℝ) (m : ℝ → ℝ) (x : ℝ) : ℝ :=
  ∑ e ∈ S, m e * (x-e)⁻¹

def den (J : Finset ℝ) (e : ℝ) : ℝ :=
  eval e (Lagrange.nodal J id)

def numerator (u : ℝ) (K : Finset ℝ) : ℝ[X] :=
  -(X - C u) * (Lagrange.nodal K id)^2

def coeff (J : Finset ℝ) (p : ℝ[X]) (x : ℝ) : ℝ :=
  -(Lagrange.nodalWeight J id x * eval x p)

theorem nonzero_den (J : Finset ℝ) (e : ℝ) (hx : ∀ i ∈ J, e < i) :
    den J e ≠ 0 :=
  Lagrange.eval_nodal_not_at_node (v := id) (fun i hi => (hx i hi).ne)

theorem positive_den (J : Finset ℝ) (e : ℝ) (hx : ∀ i ∈ J, e < i)
    (n : ℕ) (count : J.card = 2*n) :
    0 < den J e := by
  have eq : den J e = (-1 : ℝ)^J.card * ∏ i ∈ J, (i-e) := by
    unfold den
    rw [Lagrange.eval_nodal, ← Finset.prod_const, ← Finset.prod_mul_distrib]
    apply Finset.prod_congr rfl
    intro i _
    simp [neg_sub]
  rw [eq,count,pow_mul]
  norm_num
  exact Finset.prod_pos (fun i hi => sub_pos.mpr (hx i hi))

theorem partial_fractions (J : Finset ℝ) (p : ℝ[X]) (hp : p.degree < J.card)
    (e : ℝ) (hx : ∀ i ∈ J, e < i) :
    eval e p / den J e = ∑ i ∈ J, coeff J p i * (i-e)⁻¹ := by
  have h : p = Lagrange.interpolate J id (fun i => eval (id i) p) :=
    Lagrange.eq_interpolate (Set.injOn_id _) hp
  have nh : ∀ i ∈ J, e ≠ id i := fun i hi => (hx i hi).ne
  have hn := nonzero_den J e hx
  calc
    eval e p / den J e =
        eval e (Lagrange.interpolate J id (fun i => eval (id i) p)) / den J e := by
          exact congrArg (fun q : ℝ[X] => eval e q / den J e) h
    _ = ∑ i ∈ J, Lagrange.nodalWeight J id i * (e-id i)⁻¹ * eval (id i) p := by
          rw [Lagrange.eval_interpolate_not_at_node _ nh]
          unfold den at *
          rw [mul_div_cancel_left₀ _ hn]
    _ = _ := by
          apply Finset.sum_congr rfl
          intro i _
          unfold coeff
          simp only [id_eq,show e-i = -(i-e) by ring,inv_neg]
          ring

theorem linear_read (S J : Finset ℝ) (m : ℝ → ℝ)
    (p : ℝ[X]) (hp : p.degree < J.card)
    (hx : ∀ e ∈ S, ∀ i ∈ J, e < i) :
    (∑ e ∈ S, m e * (eval e p / den J e)) =
       ∑ i ∈ J, coeff J p i * reading S m i := by
  calc
    _ = ∑ e ∈ S, ∑ i ∈ J, coeff J p i * (m e * (i-e)⁻¹) := by
          apply Finset.sum_congr rfl
          intro e he
          rw [partial_fractions J p hp e (hx e he), Finset.mul_sum]
          apply Finset.sum_congr rfl
          intro i _
          ring
    _ = _ := by
          rw [Finset.sum_comm]
          simp only [reading, Finset.mul_sum]

theorem same_integrals (S J : Finset ℝ) (m r : ℝ → ℝ)
    (hx : ∀ e ∈ S, ∀ i ∈ J, e < i)
    (matchObs : ∀ i ∈ J, reading S m i = reading S r i)
    (p : ℝ[X]) (hp : p.degree < J.card) :
    (∑ e ∈ S, m e * (eval e p / den J e)) =
    (∑ e ∈ S, r e * (eval e p / den J e)) := by
  rw [linear_read S J m p hp hx, linear_read S J r p hp hx]
  exact Finset.sum_congr rfl (fun i hi => congrArg (coeff J p i * ·) (matchObs i hi))

theorem proper (u : ℝ) (K J : Finset ℝ) (count : J.card = 2*(K.card+1)) :
    (numerator u K).degree < J.card := by
  unfold numerator
  rw [degree_mul,degree_neg,degree_X_sub_C,degree_pow,Lagrange.degree_nodal,two_nsmul]
  have lt : 1+(K.card+K.card) < J.card := by omega
  have hl : ((↑(1+(K.card+K.card))) : WithBot ℕ) < ↑J.card := Nat.cast_lt.mpr lt
  simpa only [Nat.cast_add,Nat.cast_one] using hl

theorem vanish (u : ℝ) (K : Finset ℝ) (e : ℝ) (he : e ∈ insert u K) :
    eval e (numerator u K) = 0 := by
  rw [numerator,eval_mul,eval_neg,eval_sub,eval_X,eval_C,eval_pow]
  rcases Finset.mem_insert.mp he with h|h
  · simp [h]
  · have n : eval e (Lagrange.nodal K id) = 0 :=
      Lagrange.eval_nodal_at_node (v := id) h
    simp [n]

theorem positive_elsewhere (u : ℝ) (K : Finset ℝ) (e : ℝ) (hle : e ≤ u)
    (he : e ∉ insert u K) :
    0 < eval e (numerator u K) := by
  have lt : e < u := lt_of_le_of_ne hle (fun h => he (Finset.mem_insert.mpr (.inl h)))
  have n : eval e (Lagrange.nodal K id) ≠ 0 := by
    apply Lagrange.eval_nodal_not_at_node
    intro i hi h
    exact he (Finset.mem_insert.mpr (.inr (h.symm ▸ hi)))
  rw [numerator,eval_mul,eval_neg,eval_sub,eval_X,eval_C,eval_pow]
  exact mul_pos (neg_pos.mpr (sub_neg.mpr lt)) (sq_pos_of_ne_zero n)

-- Only the rival needs a sign assumption. The general certificate
-- lemma works for any function strictly positive off the proposed poles.
theorem certificate (S B : Finset ℝ) (m r f : ℝ → ℝ)
    (supported : ∀ e ∈ S, e ∉ B → m e = 0)
    (nn : ∀ e ∈ S, 0 ≤ r e)
    (van : ∀ e ∈ S, e ∈ B → f e = 0)
    (pos : ∀ e ∈ S, e ∉ B → 0 < f e)
    (integral : (∑ e ∈ S, m e * f e) = ∑ e ∈ S, r e * f e) :
    ∀ e ∈ S, e ∉ B → r e = 0 := by
  have zero : ∑ e ∈ S, r e * f e = 0 := by
    rw [← integral]
    apply Finset.sum_eq_zero
    intro e he
    by_cases h : e ∈ B
    · rw [van e he h,mul_zero]
    · rw [supported e he h,zero_mul]
  have nonneg : ∀ e ∈ S, 0 ≤ r e * f e := by
    intro e he
    by_cases h : e ∈ B
    · rw [van e he h,mul_zero]
    · exact mul_nonneg (nn e he) (pos e he h).le
  intro e he ho
  exact (mul_eq_zero.mp ((Finset.sum_eq_zero_iff_of_nonneg nonneg).mp zero e he)).resolve_right
    (pos e he ho).ne'

theorem restriction (S J K : Finset ℝ) (u : ℝ) (m r : ℝ → ℝ)
    (count : J.card = 2*(K.card+1))
    (top : ∀ e ∈ S, e ≤ u) (above : ∀ i ∈ J, u < i)
    (supported : ∀ e ∈ S, e ∉ insert u K → m e = 0)
    (nn : ∀ e ∈ S, 0 ≤ r e)
    (matchObs : ∀ i ∈ J, reading S m i = reading S r i) :
    ∀ e ∈ S, e ∉ insert u K → r e = 0 := by
  have hx : ∀ e ∈ S, ∀ i ∈ J, e < i :=
    fun e he i hi => lt_of_le_of_lt (top e he) (above i hi)
  apply certificate S (insert u K) m r (fun e => eval e (numerator u K) / den J e)
      supported nn _ _ (same_integrals S J m r hx matchObs _ (proper u K J count))
  · intro e _ h
    rw [vanish u K e h,zero_div]
  · intro e he h
    exact div_pos (positive_elsewhere u K e (top e he) h)
      (positive_den J e (hx e he) _ count)

theorem basis_mass (S J B : Finset ℝ) (m : ℝ → ℝ)
    (supported : ∀ e ∈ S, e ∉ B → m e = 0)
    (a : ℝ) (ha : a ∈ S) (hb : a ∈ B) :
    (∑ e ∈ S, m e * (eval e (Lagrange.basis B id a) / den J e)) =
      m a * (1 / den J a) := by
  have one : eval a (Lagrange.basis B id a) = 1 :=
    Lagrange.eval_basis_self (Set.injOn_id _) hb
  rw [Finset.sum_eq_single_of_mem a ha, one]
  intro b hne h
  by_cases bB : b ∈ B
  · have z : eval b (Lagrange.basis B id a) = 0 :=
      Lagrange.eval_basis_of_ne (v := id) h.symm bB
    rw [z,zero_div,mul_zero]
  · rw [supported b hne bB,zero_mul]

theorem recover (S J B : Finset ℝ) (m r : ℝ → ℝ)
    (many : B.card ≤ J.card)
    (hx : ∀ e ∈ S, ∀ i ∈ J, e < i)
    (hm : ∀ e ∈ S, e ∉ B → m e = 0)
    (hr : ∀ e ∈ S, e ∉ B → r e = 0)
    (matchObs : ∀ i ∈ J, reading S m i = reading S r i) :
    ∀ e ∈ S, m e = r e := by
  intro a ha
  by_cases hb : a ∈ B
  · have hcard : 0 < B.card := Finset.card_pos.mpr ⟨a,hb⟩
    have properBasis : (Lagrange.basis B (id : ℝ → ℝ) a).degree < J.card := by
      rw [Lagrange.degree_basis (Set.injOn_id _) hb]
      exact Nat.cast_lt.mpr (by omega)
    have eq := same_integrals S J m r hx matchObs _ properBasis
    rw [basis_mass S J B m hm a ha hb,basis_mass S J B r hr a ha hb] at eq
    exact mul_right_cancel₀ (one_div_ne_zero (nonzero_den J a (hx a ha))) eq
  · rw [hm a ha hb,hr a ha hb]

theorem identify (S J K : Finset ℝ) (u : ℝ) (m r : ℝ → ℝ)
    (off : u ∉ K) (count : J.card = 2*(K.card+1))
    (top : ∀ e ∈ S, e ≤ u) (above : ∀ i ∈ J, u < i)
    (supported : ∀ e ∈ S, e ∉ insert u K → m e = 0)
    (nn : ∀ e ∈ S, 0 ≤ r e)
    (matchObs : ∀ i ∈ J, reading S m i = reading S r i) :
    ∀ e ∈ S, m e = r e := by
  have rSupp := restriction S J K u m r count top above supported nn matchObs
  have size : (insert u K).card ≤ J.card := by
    rw [Finset.card_insert_of_notMem off]
    omega
  exact recover S J (insert u K) m r size
    (fun e he i hi => lt_of_le_of_lt (top e he) (above i hi))
    supported rSupp matchObs

-- Relative strengths j(x) are known. The common multiplier g and the
-- normalized spectral measure are jointly recovered.
theorem scale_read (S : Finset ℝ) (w : ℝ → ℝ) (g i : ℝ) :
    reading S (fun e => g*w e) i = g * reading S w i := by
  simp only [reading,Finset.mul_sum,mul_assoc]

theorem strengths (S J K : Finset ℝ) (u : ℝ) (w v j : ℝ → ℝ) (g h : ℝ)
    (off : u ∉ K) (count : J.card = 2*(K.card+1))
    (top : ∀ e ∈ S, e ≤ u) (above : ∀ i ∈ J, u < i)
    (supported : ∀ e ∈ S, e ∉ insert u K → w e = 0)
    (nn : ∀ e ∈ S, 0 ≤ v e) (hg : 0 < g) (hh : 0 < h)
    (nw : ∑ e ∈ S, w e = 1) (nv : ∑ e ∈ S, v e = 1)
    (obsW : ∀ i ∈ J, g * reading S w i = 1 / j i)
    (obsV : ∀ i ∈ J, h * reading S v i = 1 / j i) :
    g = h ∧ ∀ e ∈ S, w e = v e := by
  have eq := identify S J K u (fun e => g*w e) (fun e => h*v e) off count top above
      (by
        intro e he ho
        simp [supported e he ho])
      (fun e he => mul_nonneg hh.le (nn e he))
      (by
        intro i hi
        rw [scale_read,scale_read,obsW i hi,obsV i hi])
  have eq' : (∑ e ∈ S, g*w e) = ∑ e ∈ S, h*v e := Finset.sum_congr rfl eq
  rw [← Finset.mul_sum,← Finset.mul_sum,nw,nv,mul_one,mul_one] at eq'
  refine ⟨eq',?_⟩
  intro e he
  apply mul_left_cancel₀ hg.ne'
  exact (eq e he).trans (by rw [eq'])

-- A positive gap for a set T yields only a local mass bound. It need
-- not extend uniformly to a tail of very negative energies.
theorem bound_mass (S T : Finset ℝ) (r f : ℝ → ℝ) (d ε : ℝ)
    (sub : T ⊆ S) (hd : 0 < d)
    (hr : ∀ e ∈ S, 0 ≤ r e) (hf : ∀ e ∈ S, 0 ≤ f e)
    (gap : ∀ e ∈ T, d ≤ f e)
    (res : ∑ e ∈ S, r e * f e ≤ ε) :
    (∑ e ∈ T, r e) ≤ ε / d := by
  rw [le_div_iff₀ hd, Finset.sum_mul]
  calc
    _ ≤ ∑ e ∈ T, r e * f e :=
      Finset.sum_le_sum (fun e he => mul_le_mul_of_nonneg_left (gap e he) (hr e (sub he)))
    _ ≤ ∑ e ∈ S, r e * f e :=
      Finset.sum_le_sum_of_subset_of_nonneg sub (fun e he _ => mul_nonneg (hr e he) (hf e he))
    _ ≤ ε := res

-- One extra reading at the upper end of a known empty interval
-- converts a gap problem into a one-sided endpoint problem.
def foldAt (a e : ℝ) := (a-e)⁻¹
def foldedMass (a : ℝ) (m : ℝ → ℝ) (z : ℝ) := m (a-z⁻¹)*z^2

theorem fold_inj (a : ℝ) : Function.Injective (foldAt a) := by
  intro x y h
  unfold foldAt at h
  have eq : a-x = a-y := inv_injective h
  linarith

theorem folded_value (a e : ℝ) (m : ℝ → ℝ) :
    foldedMass a m (foldAt a e) = m e * (a-e)⁻¹^2 := by
  simp [foldedMass,foldAt]

theorem folded_reading (S : Finset ℝ) (m : ℝ → ℝ) (a i : ℝ)
    (hi : i < a) (ha : ∀ e ∈ S, a ≠ e) (hx : ∀ e ∈ S, i ≠ e) :
    reading (S.image (foldAt a)) (foldedMass a m) (foldAt a i) =
    reading S m i - reading S m a := by
  unfold reading
  rw [Finset.sum_image (fold_inj a).injOn, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro e he
  rw [folded_value]
  have ne := sub_ne_zero.mpr (ha e he)
  have ni := sub_ne_zero.mpr (hx e he)
  have na := sub_ne_zero.mpr hi.ne'
  unfold foldAt
  rw [show (a-i)⁻¹-(a-e)⁻¹=(i-e)/((a-i)*(a-e)) by field_simp; ring]
  field_simp
  ring

theorem fold_lt (a i j : ℝ) (h : i < j) (k : j < a) :
    foldAt a i < foldAt a j := by
  unfold foldAt
  exact (inv_lt_inv₀ (by linarith) (by linarith)).mpr (by linarith)

theorem gap_identify (S J K : Finset ℝ) (u a : ℝ) (m r : ℝ → ℝ)
    (off : u ∉ K) (count : J.card = 2*(K.card+1)) (hu : u < a)
    (gap : ∀ e ∈ S, e ≤ u ∨ a < e) (inside : ∀ i ∈ J, u < i ∧ i < a)
    (supported : ∀ e ∈ S, e ∉ insert u K → m e = 0)
    (nn : ∀ e ∈ S, 0 ≤ r e)
    (anchor : reading S m a = reading S r a)
    (obs : ∀ i ∈ J, reading S m i = reading S r i) :
    ∀ e ∈ S, m e = r e := by
  have inj := fold_inj a
  have ha : ∀ e ∈ S, a ≠ e := by
    intro e he
    rcases gap e he with h|h <;> linarith
  have eq : ∀ z ∈ S.image (foldAt a), foldedMass a m z = foldedMass a r z := by
    apply identify _ (J.image (foldAt a)) (K.image (foldAt a)) (foldAt a u)
    · simpa [Finset.mem_image,inj.eq_iff] using off
    · rw [Finset.card_image_of_injective _ inj,Finset.card_image_of_injective _ inj,count]
    · intro z hz
      obtain ⟨e, he, rfl⟩ := Finset.mem_image.mp hz
      rcases gap e he with h|h
      · rcases lt_or_eq_of_le h with l|l
        · exact (fold_lt a e u l hu).le
        · rw [l]
      · unfold foldAt
        exact le_trans (inv_nonpos.mpr (by linarith)) (inv_nonneg.mpr (by linarith))
    · intro z hz
      obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hz
      exact fold_lt a u i (inside i hi).1 (inside i hi).2
    · intro z hz out
      obtain ⟨e, he, rfl⟩ := Finset.mem_image.mp hz
      have ns : e ∉ insert u K := by
        intro h
        apply out
        rw [← Finset.image_insert]
        exact Finset.mem_image_of_mem _ h
      rw [folded_value,supported e he ns,zero_mul]
    · intro z hz
      obtain ⟨e, he, rfl⟩ := Finset.mem_image.mp hz
      rw [folded_value]
      exact mul_nonneg (nn e he) (sq_nonneg _)
    · intro z hz
      obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hz
      have h := inside i hi
      have hx : ∀ e ∈ S, i ≠ e := by
        intro e he
        rcases gap e he with l|l <;> linarith
      rw [folded_reading S m a i h.2 ha hx,folded_reading S r a i h.2 ha hx,anchor,obs i hi]
  intro e he
  have h := eq _ (Finset.mem_image_of_mem _ he)
  rw [folded_value,folded_value] at h
  exact mul_right_cancel₀ (pow_ne_zero 2 (inv_ne_zero (sub_ne_zero.mpr (ha e he)))) h

end
end Edge

#print axioms Edge.nonzero_den
#print axioms Edge.positive_den
#print axioms Edge.partial_fractions
#print axioms Edge.linear_read
#print axioms Edge.same_integrals
#print axioms Edge.proper
#print axioms Edge.vanish
#print axioms Edge.positive_elsewhere
#print axioms Edge.certificate
#print axioms Edge.restriction
#print axioms Edge.basis_mass
#print axioms Edge.recover
#print axioms Edge.identify
#print axioms Edge.scale_read
#print axioms Edge.strengths
#print axioms Edge.bound_mass
#print axioms Edge.fold_inj
#print axioms Edge.folded_value
#print axioms Edge.folded_reading
#print axioms Edge.fold_lt
#print axioms Edge.gap_identify
