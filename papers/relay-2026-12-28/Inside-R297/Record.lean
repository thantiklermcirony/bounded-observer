import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

open Finset
namespace Record297
noncomputable section
set_option maxHeartbeats 1200000

def normOdds (q x : ℝ) := (1-x)/(1+q*x)
def gain (q u : ℝ) := (2-(1-q)*u)/(1+q*u^2)
def odds (q x : ℝ) (k : ℕ) := q*normOdds q (x^k)
def emit (q x : ℝ) (k : ℕ) := q/(1+q)*(1-x^k)

variable {q r s u v x y z : ℝ}

theorem reset_step (hq : 0<q) (x : ℝ) (k : ℕ) :
    emit q x (k+1) = (1-emit q x k)*emit q x 1 +
      emit q x k*(1-(1-x)/(1+q)) := by
  unfold emit
  rw [pow_succ,pow_one]
  field_simp
  ring

theorem ratio_odds (hq : 0<q) (x : ℝ) (k : ℕ) :
    emit q x k / (1-emit q x k) = odds q x k := by
  have he : 1-emit q x k = (1+q*x^k)/(1+q) := by
    unfold emit
    field_simp
    ring
  rw [he]
  unfold emit odds normOdds
  rw [div_div_eq_mul_div, mul_right_comm,div_mul_cancel₀ _ (by positivity),mul_div_assoc]

theorem norm_range (hq : 0<q) (hx : 0≤x) (hx' : x<1) :
    0 < normOdds q x ∧ normOdds q x ≤ 1 := by
  unfold normOdds
  constructor
  · exact div_pos (by linarith) (by positivity)
  · rw [div_le_iff₀ (by positivity)]
    nlinarith

theorem norm_top (hq : 0<q) (hx : 0≤x) :
    normOdds q x = 1 ↔ x=0 := by
  unfold normOdds
  rw [div_eq_iff (by positivity)]
  constructor
  · intro he
    nlinarith
  · rintro rfl
    ring

theorem gain_pos (hq : 0<q) (hu : 0<u) (hu' : u≤1) : 0 < gain q u := by
  unfold gain
  exact div_pos (by nlinarith) (by positivity)

theorem gain_double (hq : 0<q) (hx : 0≤x) :
    normOdds q (x^2) = normOdds q x * gain q (normOdds q x) := by
  unfold gain normOdds
  field_simp
  ring

theorem gain_diff (hs : 0<s) (hq : 0<q) (u : ℝ) :
    gain q u - gain s u =
      (q-s)*u*(1-u)^2/((1+q*u^2)*(1+s*u^2)) := by
  unfold gain
  field_simp
  ring

theorem gain_mono (hs : 0<s) (hsq : s<q) (hu : 0<u) :
    gain s u ≤ gain q u := by
  rw [← sub_nonneg, gain_diff hs (hs.trans hsq)]
  have hp := hs.trans hsq
  have hh := sub_pos.mpr hsq
  positivity

theorem gain_lt (hs : 0<s) (hsq : s<q) (hu : 0<u) (hu' : u<1) :
    gain s u < gain q u := by
  rw [← sub_pos, gain_diff hs (hs.trans hsq)]
  have hp := hs.trans hsq
  have hh := sub_pos.mpr hsq
  have : 0 < 1-u := by linarith
  positivity

theorem gain_gap (hs : 0<s) (u v : ℝ) :
    gain s u * gain s v - gain s (u*v) =
    (1-u)*(1-v)*(2+2*s*(u+v)+s*u*v*(1-u)*(1-v)+s^2*u*v*(1+u+v-u*v)) /
    ((1+s*u^2)*(1+s*v^2)*(1+s*(u*v)^2)) := by
  unfold gain
  field_simp
  ring

theorem gain_product (hs : 0<s) (hu : 0<u) (hu' : u≤1) (hv : 0<v) (hv' : v≤1) :
    gain s (u*v) ≤ gain s u * gain s v := by
  rw [← sub_nonneg,gain_gap hs]
  have ha := sub_nonneg.mpr hu'
  have hb := sub_nonneg.mpr hv'
  have hc : 0 < 1+u+v-u*v := by nlinarith
  positivity

theorem force_one (hs : 0<s) (hsq : s<q) (hsr : s<r)
    (hu : 0<u) (hu' : u≤1) (hv : 0<v) (hv' : v≤1)
    (h : gain s (u*v) = gain q u * gain r v) : u=1 := by
  by_contra hne
  have h1 := gain_lt hs hsq hu (lt_of_le_of_ne hu' hne)
  have h2 := gain_mono hs hsr hv
  apply (ne_of_lt _ ) h
  calc
    _ ≤ _ := gain_product hs hu hu' hv hv'
    _ < gain q u * gain s v := mul_lt_mul_of_pos_right h1 (gain_pos hs hv hv')
    _ ≤ _ := mul_le_mul_of_nonneg_left h2 (gain_pos (hs.trans hsq) hu hu').le

theorem two_scale (hq : 0<q) (hq' : q<1) (hr : 0<r) (hr' : r<1)
    (hx : 0≤x) (hx' : x<1) (hy : 0≤y) (hy' : y<1) (hz : 0≤z)
    (first : normOdds (q*r) z = normOdds q x * normOdds r y)
    (second : normOdds (q*r) (z^2) = normOdds q (x^2) * normOdds r (y^2)) :
    x=0 ∧ y=0 ∧ z=0 := by
  have hs := mul_pos hq hr
  have hsq : q*r < q := by nlinarith
  have hsr : q*r < r := by nlinarith
  obtain ⟨a,b⟩ := norm_range hq hx hx'
  obtain ⟨c,d⟩ := norm_range hr hy hy'
  rw [gain_double hs hz,gain_double hq hx,gain_double hr hy,first,
    mul_mul_mul_comm (normOdds q x) (gain q (normOdds q x))] at second
  have hh := mul_left_cancel₀ (mul_pos a c).ne' second
  have hu := force_one hs hsq hsr a b c d hh
  have hv := force_one hs hsr hsq c d a b (by rw [mul_comm (normOdds r y),hh,mul_comm (gain q _)])
  rw [hu,hv,one_mul] at first
  exact ⟨(norm_top hq hx).mp hu,(norm_top hr hy).mp hv,(norm_top hs hz).mp first⟩

theorem strip_ratio (hq : 0<q) (hr : 0<r) {k : ℕ}
    (h : odds (q*r) z k = odds q x k * odds r y k) :
    normOdds (q*r) (z^k) = normOdds q (x^k) * normOdds r (y^k) := by
  unfold odds at h
  rw [mul_mul_mul_comm q (normOdds q (x^k))] at h
  exact mul_left_cancel₀ (mul_pos hq hr).ne' h

theorem pass_iff (hq : 0<q) (hq' : q<1) (hr : 0<r) (hr' : r<1)
    (hx : x^2<1) (hy : y^2<1) :
    (odds (q*r) z 2 = odds q x 2 * odds r y 2 ∧
     odds (q*r) z 4 = odds q x 4 * odds r y 4) ↔
    (x=0 ∧ y=0 ∧ z=0) := by
  constructor
  · rintro ⟨ha,hb⟩
    have h2 := strip_ratio hq hr ha
    have h4 := strip_ratio hq hr hb
    rw [show (4:ℕ)=2*2 by rfl,pow_mul,pow_mul,pow_mul] at h4
    obtain ⟨a,b,c⟩ := two_scale hq hq' hr hr' (sq_nonneg x) hx
      (sq_nonneg y) hy (sq_nonneg z) h2 h4
    exact ⟨by nlinarith, by nlinarith, by nlinarith⟩
  · rintro ⟨rfl,rfl,rfl⟩
    simp [odds,normOdds]

theorem squared_gap (hs : 0<s) (hsq : s<q) (hsr : s<r)
    (hu : 0<u) (hu' : u≤1) (hv : 0<v) (hv' : v≤1) :
    (q-s)*u*(1-u)^2/((1+q*u^2)*(1+s*u^2)) * gain s v ≤
      gain q u * gain r v - gain s (u*v) := by
  rw [← gain_diff hs (hs.trans hsq), sub_mul]
  exact sub_le_sub
    (mul_le_mul_of_nonneg_left (gain_mono hs hsr hv) (gain_pos (hs.trans hsq) hu hu').le)
    (gain_product hs hu hu' hv hv')

theorem finite_gap (hs : 0<s) (hsq : s<q) (hsr : s<r) (hq : q≤1)
    (hu : 0<u) (hu' : u≤1) (hv : 0<v) (hv' : v≤1) :
    (q-s)*u*(1-u)^2 ≤ 4*(gain q u * gain r v - gain s (u*v)) := by
  have hq0 := hs.trans hsq
  have hh := sub_pos.mpr hsq
  have lo : 1 ≤ gain s v := by
    unfold gain
    rw [le_div_iff₀ (by positivity)]
    nlinarith [mul_nonneg hs.le (show 0 ≤ v-v^2 by nlinarith)]
  have a : 1+q*u^2 ≤ 2 := by nlinarith [mul_le_mul_of_nonneg_left (show u^2 ≤ 1 by nlinarith) hq0.le]
  have b : 1+s*u^2 ≤ 2 := by nlinarith [mul_le_mul_of_nonneg_left (show u^2 ≤ 1 by nlinarith) hs.le]
  have hi : (1+q*u^2)*(1+s*u^2) ≤ 4 :=
    (mul_le_mul a b (by positivity) (by norm_num)).trans (by norm_num)
  rw [← div_le_iff₀' (show (0:ℝ)<4 by norm_num)]
  apply le_trans _ (squared_gap hs hsq hsr hu hu' hv hv')
  apply le_trans _ (le_mul_of_one_le_right (by positivity) lo)
  exact div_le_div_of_nonneg_left (by positivity) (by positivity) hi

theorem contact_law (hq : 0<q) (hq' : q<1) (hr : 0<r) (hr' : r<1)
    (hx : x^2<1) (hy : y^2<1)
    (first : odds (q*r) z 2 = odds q x 2 * odds r y 2)
    (second : odds (q*r) z 4 = odds q x 4 * odds r y 4) :
    ∀ k : ℕ, 0<k → odds q x k=q ∧ odds r y k=r ∧ odds (q*r) z k=q*r := by
  obtain ⟨rfl,rfl,rfl⟩ := (pass_iff hq hq' hr hr' hx hy).mp ⟨first,second⟩
  intro k hk
  simp [odds,normOdds,zero_pow hk.ne']

theorem false_pass :
    normOdds (1/4) (1/2) = normOdds (1/2) (1/4) * normOdds (1/2) (1/4) ∧
    normOdds (1/4) ((1/2)^2) < normOdds (1/2) ((1/4)^2) * normOdds (1/2) ((1/4)^2) := by
  norm_num [normOdds]

def defects (q r x y z : ℝ) :=
  (1+q)*x + (1+r)*y - ((1-q*r)*x*y + (1+q*r)*z +
   q*(1-r)*x*z + r*(1-q)*y*z + 2*q*r*x*y*z)

theorem pooled_iff (hq : 0<q) (hr : 0<r) (hx : 0≤x) (hy : 0≤y) (hz : 0≤z) :
    normOdds (q*r) z = normOdds q x * normOdds r y ↔ defects q r x y z=0 := by
  unfold normOdds
  rw [div_mul_div_comm,div_eq_div_iff (by positivity) (by positivity)]
  unfold defects
  constructor <;> intro h <;> linarith

def tree (q t b : ℝ) :=
  ((1+q^2)*t+2*q*(1-q)*t*b+2*q^2*t*b^2+(1-q^2)*b^2)/(2*(1+q))

theorem tree_fixed (hq : 0<q) (t b : ℝ) :
    tree q t b = b ↔ defects q q b b t = 0 := by
  unfold tree defects
  rw [div_eq_iff (by positivity)]
  constructor <;> intro h <;> linarith

theorem finite_tree (hq : 0<q) (b : ℝ) (hb : tree q 1 b = b) : b = 1 := by
  rw [tree_fixed hq] at hb
  unfold defects at hb
  have hl : (1+q^2)*(b-1)^2=0 := by linarith
  rcases mul_eq_zero.mp hl with h | h
  · have hp : 0 < 1+q^2 := by positivity
    exact (hp.ne' h).elim
  · nlinarith

theorem tree_matches (hq : 0<q) (ht : 0≤z) (hb : 0≤x) (h : tree q z x = x) :
    normOdds (q*q) z = normOdds q x * normOdds q x :=
  (pooled_iff hq hq hb hb ht).mpr ((tree_fixed hq z x).mp h)

variable {ι : Type*} [Fintype ι]

theorem annihilate (w t : ι → ℝ) (S : Finset ℝ) (k : ℕ)
    (h : ∀ n : ℕ, k ≤ n → n ≤ k+2*S.card → (∑ i, w i * (t i)^n)=0) :
    (∑ i, w i * (t i)^k * ∏ a ∈ S, (t i-a)^2)=0 := by
  classical
  induction S using Finset.induction_on generalizing k with
  | empty => simpa using h k (by omega) (by omega)
  | @insert a S ha ih =>
    rw [card_insert_of_notMem ha] at h
    have h0 := ih k (fun n l r => h n (by omega) (by omega))
    have h1 := ih (k+1) (fun n l r => h n (by omega) (by omega))
    have h2 := ih (k+2) (fun n l r => h n (by omega) (by omega))
    conv_rhs => rw [← show (∑ i, w i * (t i)^(k+2) * ∏ b ∈ S, (t i-b)^2) -
        2*a * (∑ i, w i * (t i)^(k+1) * ∏ b ∈ S, (t i-b)^2) +
        a^2 * (∑ i, w i * (t i)^k * ∏ b ∈ S, (t i-b)^2) = 0 by rw [h0,h1,h2]; ring]
    rw [Finset.mul_sum,Finset.mul_sum,← Finset.sum_sub_distrib,← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rw [Finset.prod_insert ha,pow_add,pow_add]
    ring

theorem finite_support_test (w t : ι → ℝ) (S : Finset ℝ)
    (ht : ∀ i, 0 ≤ t i)
    (hw : ∀ i, w i < 0 → t i ∈ S)
    (h : ∀ n : ℕ, 1 ≤ n → n ≤ 1+2*S.card → (∑ i, w i * (t i)^n)=0)
    (j : ι) (hj : 0 < w j) (hp : 0 < t j) : t j ∈ S := by
  classical
  by_contra miss
  have hz := annihilate w t S 1 h
  simp only [pow_one] at hz
  have hg : ∀ i ∈ (Finset.univ : Finset ι), 0 ≤ w i * t i * ∏ a ∈ S, (t i-a)^2 := by
    intro i _
    by_cases hn : w i < 0
    · rw [Finset.prod_eq_zero (hw i hn) (by simp)]
      simp
    · exact mul_nonneg (mul_nonneg (not_lt.mp hn) (ht i))
        (Finset.prod_nonneg (fun _ _ => sq_nonneg _))
  have hhi := Finset.single_le_sum hg (Finset.mem_univ j)
  rw [hz] at hhi
  have hprod : 0 < ∏ a ∈ S, (t j-a)^2 := by
    apply Finset.prod_pos
    intro a ha
    exact sq_pos_of_ne_zero (sub_ne_zero.mpr (by rintro rfl; contradiction))
  exact (mul_pos (mul_pos hj hp) hprod).not_ge hhi

theorem gain_lipschitz (hs : 0<s) (hs' : s≤1)
    (hu : 0≤u) (hu' : u≤1) (hv : 0≤v) (hv' : v≤1) :
    |u*gain s u - v*gain s v| ≤ 2*|u-v| := by
  let num := 2-(1-s)*(u+v)-2*s*u*v
  let den := (1+s*u^2)*(1+s*v^2)
  have hn : 0≤num := by
    unfold num
    nlinarith [mul_nonneg hs.le (show 0≤ u+v-2*u*v by nlinarith)]
  have hl : num ≤ 2 := by
    unfold num
    nlinarith [mul_nonneg (sub_nonneg.mpr hs') (add_nonneg hu hv),
      mul_nonneg (mul_nonneg hs.le hu) hv]
  have hd : 1≤den := one_le_mul_of_one_le_of_one_le
    (le_add_of_nonneg_right (by positivity)) (le_add_of_nonneg_right (by positivity))
  have he : u*gain s u - v*gain s v = (num/den)*(u-v) := by
    unfold gain den num
    field_simp
    ring
  have hd' : 0 < den := by linarith
  rw [he,abs_mul,abs_of_nonneg (div_nonneg hn hd'.le)]
  apply mul_le_mul_of_nonneg_right _ (abs_nonneg _)
  rw [div_le_iff₀ hd']
  linarith

theorem monotone_loss (hq : 0<q) (hx : 0≤x) (hxy : x≤y) :
    normOdds q x - normOdds q y = (1+q)*(y-x)/((1+q*x)*(1+q*y)) := by
  have := hx.trans hxy
  unfold normOdds
  field_simp
  ring

theorem pooled_pass (hq : 0<q) (hq' : q<1) (hr : 0<r) (hr' : r<1)
    (hx : 0≤x) (hx' : x<1) (hy : 0≤y) (hy' : y<1) (hz : 0≤z)
    {a b c : ℝ} (ha : a=x^2) (hb : b=y^2) (hc : z^2≤c)
    (first : normOdds (q*r) z = normOdds q x * normOdds r y)
    (second : normOdds (q*r) c = normOdds q a * normOdds r b) :
    x=0 ∧ y=0 ∧ z=0 := by
  subst a b
  have hs := mul_pos hq hr
  have hsq : q*r < q := by nlinarith
  have hsr : q*r < r := by nlinarith
  obtain ⟨p,u⟩ := norm_range hq hx hx'
  obtain ⟨l,v⟩ := norm_range hr hy hy'
  have h1 : normOdds (q*r) c ≤ normOdds (q*r) (z^2) := by
    rw [← sub_nonneg,monotone_loss hs (sq_nonneg _) hc]
    have hh := sub_nonneg.mpr hc
    have hh' := (sq_nonneg z).trans hc
    positivity
  have h2 : normOdds (q*r) (z^2) ≤ normOdds q (x^2)*normOdds r (y^2) := by
    rw [gain_double hs hz,gain_double hq hx,gain_double hr hy,first,
      mul_mul_mul_comm (normOdds q x) (gain q (normOdds q x))]
    apply mul_le_mul_of_nonneg_left _ (mul_pos p l).le
    exact le_trans (gain_product hs p u l v) (mul_le_mul (gain_mono hs hsq p)
      (gain_mono hs hsr l) (gain_pos hs l v).le (gain_pos hq p u).le)
  exact two_scale hq hq' hr hr' hx hx' hy hy' hz first (le_antisymm h2 (second ▸ h1))

theorem covariance_identity (q x y : ℝ) :
    (q/(1+q))^2 * (1-2*x+y) - (q/(1+q)*(1-x))^2 =
      (q/(1+q))^2 * (y-x^2) := by ring

end

#print axioms reset_step
#print axioms ratio_odds
#print axioms norm_range
#print axioms norm_top
#print axioms gain_pos
#print axioms gain_double
#print axioms gain_diff
#print axioms gain_mono
#print axioms gain_lt
#print axioms gain_gap
#print axioms gain_product
#print axioms force_one
#print axioms two_scale
#print axioms strip_ratio
#print axioms pass_iff
#print axioms squared_gap
#print axioms finite_gap
#print axioms contact_law
#print axioms false_pass
#print axioms pooled_iff
#print axioms tree_fixed
#print axioms finite_tree
#print axioms tree_matches
#print axioms annihilate
#print axioms finite_support_test
#print axioms gain_lipschitz
#print axioms monotone_loss
#print axioms pooled_pass
#print axioms covariance_identity
end Record297
