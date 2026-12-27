import InsideKernel.Law
import Mathlib.GroupTheory.OrderOfElement
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

open Finset
open scoped ComplexConjugate ComplexOrder Matrix
namespace Record299
noncomputable section
set_option maxHeartbeats 1200000

variable {K D b : ℕ}
abbrev Mat (n : ℕ) := Matrix (Fin n) (Fin n) ℂ
def tr (A : Mat K) : ℝ := A.trace.re

theorem tr_sum {ι : Type*} (S : Finset ι) (f : ι → Mat K) :
    tr (∑ i ∈ S,f i) = ∑ i ∈ S,tr (f i) := by
  simp only [tr,Matrix.trace_sum,Complex.re_sum]

theorem tr_nonneg {A : Mat K} (h : A.PosSemidef) : 0≤tr A :=
  (Complex.nonneg_iff.mp h.trace_nonneg).1

theorem tr_mono {A B : Mat K} (h : (B-A).PosSemidef) : tr A ≤ tr B := by
  have he := tr_nonneg h
  unfold tr at *
  rw [Matrix.trace_sub,Complex.sub_re] at he
  linarith

theorem tr_diag (A : Mat K) : tr A = ∑ i,(A i i).re := by
  simp [tr,Matrix.trace,Complex.re_sum]

theorem tr_scale (A : Mat K) (k : ℝ) : tr ((k:ℂ) • A) = k*tr A := by
  simp [tr,Matrix.trace_smul]

theorem tr_one : tr (1 : Mat K) = (K:ℝ) := by
  simp [tr]

theorem bound_by_rank {A M : Mat K} (hA : A.PosSemidef) (hM : M.PosSemidef)
    {a : ℝ} (h : ((a:ℂ) • (1 : Mat K) + M - A).PosSemidef) :
    tr A ≤ A.rank*a + tr M := by
  classical
  let U := hA.isHermitian.eigenvectorUnitary
  let v := hA.isHermitian.eigenvalues
  let B := star U.val * M * U.val
  have hp : B.PosSemidef := hM.conjTranspose_mul_mul_same U.val
  have u1 : star U.val * U.val = 1 := U.property.1
  have u2 : U.val * star U.val = 1 := U.property.2
  have ht : tr B = tr M := by
    unfold tr B
    rw [Matrix.trace_mul_cycle,u2,one_mul]
  have hd : star U.val * A * U.val = Matrix.diagonal (RCLike.ofReal ∘ v) := by
    let L : Mat K := Matrix.diagonal (RCLike.ofReal ∘ v)
    have hc : A = U.val * L * star U.val := by
      simpa only [Unitary.conjStarAlgAut_apply] using hA.isHermitian.spectral_theorem
    change star U.val * A * U.val = L
    rw [hc,← mul_assoc,← mul_assoc,u1,one_mul,mul_assoc,u1,mul_one]
  have h1 : ((a:ℂ) • (1 : Mat K) + B - Matrix.diagonal
      (RCLike.ofReal ∘ v)).PosSemidef := by
    have hy := h.conjTranspose_mul_mul_same U.val
    change (star U.val * _ * U.val).PosSemidef at hy
    rwa [mul_sub,sub_mul,mul_add,add_mul,mul_smul_comm,smul_mul_assoc,
      mul_one,u1,hd] at hy
  let S := Finset.univ.filter (fun i => v i ≠ 0)
  have hs : A.rank = S.card := by
    rw [hA.isHermitian.rank_eq_card_non_zero_eigs]
    exact Fintype.card_subtype (fun i => v i ≠ 0)
  have hb (i : Fin K) : v i ≤ a+(B i i).re := by
    have hh := (Complex.nonneg_iff.mp (h1.diag_nonneg (i:=i))).1
    simp at hh
    linarith
  have he : tr A = ∑ i ∈ S, v i := by
    rw [tr,hA.isHermitian.trace_eq_sum_eigenvalues]
    simp [Complex.re_sum,S,v,Finset.sum_filter]
    apply Finset.sum_congr rfl
    intro i _
    split
    · assumption
    · rfl
  rw [he,hs,← ht,tr_diag]
  calc
    _ ≤ ∑ i ∈ S, (a+(B i i).re) := Finset.sum_le_sum (fun i _ => hb i)
    _ = _ + ∑ i ∈ S, (B i i).re := by rw [sum_add_distrib,sum_const,nsmul_eq_mul]
    _ ≤ _ := add_le_add (le_refl _) (sum_le_sum_of_subset_of_nonneg
      (subset_univ S) (fun i _ _ => (Complex.nonneg_iff.mp (hp.diag_nonneg (i:=i))).1))

theorem amp_cap {M : Mat K} (hM : M.PosSemidef)
    {a ε : ℝ} (ha : 0≤a) (he : tr M ≤ ε)
    (X : Matrix (Fin K) (Fin b) ℂ)
    (hx : ((a:ℂ) • (1 : Mat K) + M - X*Xᴴ).PosSemidef) :
    tr (X*Xᴴ) ≤ b*a + ε := by
  have hr := (Matrix.rank_mul_le_left X Xᴴ).trans (Matrix.rank_le_card_width X)
  rw [Fintype.card_fin] at hr
  exact le_trans (bound_by_rank (Matrix.posSemidef_self_mul_conjTranspose X) hM hx)
    (add_le_add (mul_le_mul_of_nonneg_right (by exact_mod_cast hr) ha) he)

theorem probe {M : Mat K} (hM : M.PosSemidef)
    {ε : ℝ} (he : tr M ≤ ε)
    (X : Matrix (Fin K) (Fin (D*b)) ℂ) (Y : Matrix (Fin K) (Fin D) ℂ)
    (hx : (((1/(K:ℝ) : ℝ):ℂ) • (1 : Mat K) + M - X*Xᴴ).PosSemidef)
    (hy : (X*Xᴴ-Y*Yᴴ).PosSemidef) (hn : tr (X*Xᴴ)=1) :
    1 ≤ D*b/(K:ℝ) + ε ∧ tr (Y*Yᴴ) ≤ D/(K:ℝ) + ε := by
  have hb := hx.add hy
  rw [sub_add_sub_cancel] at hb
  have hh := amp_cap hM (a:=1/(K:ℝ)) (by positivity) he X hx
  rw [hn] at hh
  constructor
  · simpa [div_eq_mul_inv] using hh
  · simpa [div_eq_mul_inv] using amp_cap hM (a:=1/(K:ℝ)) (by positivity) he Y hb

theorem uniform_domination {ρ A : Mat D} {p : ℝ} (hp : 0≤p)
    (hr : ((p:ℂ) • (1 : Mat D) - ρ).PosSemidef)
    (ha : ((1 : Mat D) - A*Aᴴ).PosSemidef) :
    ((p:ℂ) • (1 : Mat D) - A*ρ*Aᴴ).PosSemidef := by
  have he := hr.mul_mul_conjTranspose_same A
  rw [mul_sub,sub_mul,mul_smul_comm,mul_one,smul_mul_assoc] at he
  have hf := ha.smul (show (0:ℂ) ≤ p by simpa [Complex.nonneg_iff] using hp)
  rw [smul_sub] at hf
  have hg := hf.add he
  rwa [sub_add_sub_cancel] at hg

def score (ρ : Mat D) (A F : Fin K → Mat D) : ℝ :=
  (∑ i, tr (F i * (A i * ρ * (A i)ᴴ) * (F i)ᴴ)) / K

theorem word_cap (ρ : Mat D) (A F : Fin K → Mat D) {p : ℝ} (hp : 0≤p)
    (hr : ((p:ℂ) • (1 : Mat D) - ρ).PosSemidef)
    (ha : ∀ i, ((1 : Mat D) - A i*(A i)ᴴ).PosSemidef)
    (hf : (∑ i, (F i)ᴴ * F i)=1) :
    score ρ A F ≤ (D/(K:ℝ))*p := by
  have hc (i : Fin K) : tr (F i * (A i * ρ * (A i)ᴴ) * (F i)ᴴ) ≤
      p * tr ((F i)ᴴ * F i) := by
    have he := (uniform_domination hp hr (ha i)).mul_mul_conjTranspose_same (F i)
    rw [mul_sub,sub_mul,mul_smul_comm,mul_one,smul_mul_assoc] at he
    have hh := tr_mono he
    rw [tr_scale] at hh
    unfold tr at hh
    rw [Matrix.trace_mul_comm (F i) (F i)ᴴ] at hh
    exact hh
  unfold score
  have ht := Finset.sum_le_sum (s:=univ) (fun i _ => hc i)
  rw [← Finset.mul_sum,← tr_sum univ (fun i => (F i)ᴴ * F i),hf,tr_one] at ht
  exact le_trans (div_le_div_of_nonneg_right ht (by positivity)) (le_of_eq (by ring))

theorem record_converse (ρ : Mat D) (A F : Fin K → Mat D)
    {M : Mat K} (hM : M.PosSemidef) {ε : ℝ} (he : tr M ≤ ε)
    (X : Matrix (Fin K) (Fin (D*b)) ℂ) (Y : Matrix (Fin K) (Fin D) ℂ)
    (hx : (((1/(K:ℝ) : ℝ):ℂ) • (1 : Mat K) + M - X*Xᴴ).PosSemidef)
    (hy : (X*Xᴴ-Y*Yᴴ).PosSemidef) (hn : tr (X*Xᴴ)=1)
    (hr : (((tr (Y*Yᴴ)):ℂ) • (1 : Mat D) - ρ).PosSemidef)
    (ha : ∀ i, ((1 : Mat D) - A i*(A i)ᴴ).PosSemidef)
    (hf : (∑ i, (F i)ᴴ * F i)=1) :
    1 - D*b/(K:ℝ) ≤ ε ∧
    score ρ A F ≤ (D/(K:ℝ))*min 1 (D/(K:ℝ)+ε) := by
  obtain ⟨hu,hv⟩ := probe hM he X Y hx hy hn
  have hw := tr_mono hy
  rw [hn] at hw
  have hp := tr_nonneg (Matrix.posSemidef_self_mul_conjTranspose Y)
  exact ⟨by linarith, (word_cap ρ A F hp hr ha hf).trans
    (mul_le_mul_of_nonneg_left (le_min hw hv) (by positivity))⟩


section Weights

def peak (a e : ℝ) := min 1 (a+e)
def tail (n : ℕ) (a e : ℝ) := (1-peak a e)/n
def seed (n : ℕ) (a e : ℝ) (i : Fin (n+1)) :=
  if i=0 then peak a e else tail n a e

theorem seed_split (n : ℕ) (a e : ℝ) (f : ℝ → ℝ) :
    (∑ i, f (seed n a e i)) = f (peak a e) + n*f (tail n a e) := by
  rw [Fin.sum_univ_succ]
  simp [seed]

theorem seed_range {n : ℕ} {a e : ℝ}
    (ha : 0 ≤ a) (hb : a ≤ 1) (he : 0≤e) (h : 1-(n+1:ℝ)*a ≤ e) :
    0 ≤ tail n a e ∧ tail n a e ≤ a ∧ a ≤ peak a e ∧ peak a e ≤ 1 := by
  have ht : peak a e ≤ 1 := min_le_left _ _
  have hu : a ≤ peak a e := le_min hb (by linarith)
  have hh : 1-(n:ℝ)*a ≤ peak a e := by
    apply le_min
    · exact sub_le_self 1 (by positivity)
    · linarith
  refine ⟨div_nonneg (sub_nonneg.mpr ht) (by positivity), ?_,hu,ht⟩
  by_cases hn : n=0
  · simpa [tail,hn] using ha
  · unfold tail
    rw [div_le_iff₀ (by positivity)]
    linarith

theorem seed_mass {n : ℕ} {a e : ℝ} (h : 1-(n+1:ℝ)*a ≤ e) :
    (∑ i, seed n a e i) = 1 := by
  rw [seed_split n a e (fun x => x)]
  by_cases hn : n=0
  · subst n
    norm_num at h
    simp [peak,min_eq_left (show 1≤a+e by linarith)]
  · unfold tail
    rw [mul_div_cancel₀ _ (by positivity)]
    ring

theorem seed_error {n : ℕ} {a e : ℝ}
    (ha : 0 ≤ a) (hb : a ≤ 1) (he : 0≤e) (h : 1-(n+1:ℝ)*a ≤ e) :
    1-(∑ i, min (seed n a e i) a) = peak a e - a ∧ peak a e - a ≤ e := by
  obtain ⟨_,hl,hr,_⟩ := seed_range ha hb he h
  have hh := seed_mass h
  rw [seed_split n a e (fun x => x)] at hh
  rw [seed_split n a e (fun x => min x a),min_eq_right hr,min_eq_left hl]
  exact ⟨by linarith,sub_le_iff_le_add'.mpr (min_le_right _ _)⟩

end Weights

theorem event_cap {n : ℕ} {a e : ℝ}
    (ha : 0 ≤ a) (hb : a ≤ 1) (he : 0≤e) (h : 1-(n+1:ℝ)*a ≤ e)
    (f : Fin (n+1) → ℝ) (fl : ∀ i, 0 ≤ f i) (fh : ∀ i, f i ≤ 1)
    (rest : ℝ) (rl : 0≤rest) (rh : rest≤1-(n+1:ℝ)*a) :
    |(∑ i, seed n a e i*f i) - ((∑ i, a*f i) + rest)| ≤ peak a e-a := by
  obtain ⟨_,ht,hr,_⟩ := seed_range ha hb he h
  have hh := seed_mass h
  rw [seed_split n a e (fun x => x)] at hh
  rw [Fin.sum_univ_succ, Fin.sum_univ_succ (fun i => a*f i)]
  simp only [seed, ite_true, Fin.succ_ne_zero, ite_false]
  have hl : 0 ≤ ∑ i : Fin n, (a-tail n a e)*f i.succ :=
    Finset.sum_nonneg (fun i _ => mul_nonneg (sub_nonneg.mpr ht) (fl _))
  have hu : (∑ i : Fin n, (a-tail n a e)*f i.succ) ≤ (n:ℝ)*(a-tail n a e) := by
    have hh' := Finset.sum_le_sum (s:=univ)
      (fun i _ => mul_le_of_le_one_right (sub_nonneg.mpr ht) (fh (Fin.succ (i:Fin n))))
    simpa [mul_sub] using hh'
  simp only [sub_mul,Finset.sum_sub_distrib] at hl hu
  have hp := mul_nonneg (sub_nonneg.mpr hr) (fl 0)
  have hq := mul_le_of_le_one_right (sub_nonneg.mpr hr) (fh 0)
  rw [abs_le]
  constructor <;> linarith

theorem perfect_record {D K : ℕ} {p : ℝ}
    (hk : 0<K) (hp : 1≤p)
    (hw : p≤(D/(K:ℝ))*min 1 ((D/(K:ℝ))+0)) :
    K ≤ D := by
  have hh := hw.trans (mul_le_of_le_one_right (by positivity) (min_le_left _ _))
  have hu := (le_div_iff₀ (by positivity : 0<(K:ℝ))).mp (hp.trans hh)
  rw [one_mul] at hu
  exact_mod_cast hu

section Spectrum
variable {ι : Type*} [Fintype ι]

omit [Fintype ι] in
theorem spread (S : Finset ι) (v : ι → ℝ) (hs : 0<S.card) :
    (∑ i ∈ S, v i)^2 / S.card ≤ ∑ i ∈ S, (v i)^2 := by
  let a := (∑ i ∈ S, v i) / S.card
  have he : a * S.card = ∑ i ∈ S,v i := div_mul_cancel₀ _ (by positivity)
  have hh := Finset.sum_nonneg (s:=S) (fun i _ => sq_nonneg (v i-a))
  simp only [sub_sq, mul_assoc, ← Finset.mul_sum, ← Finset.sum_mul,
    Finset.sum_add_distrib,Finset.sum_sub_distrib,Finset.sum_const,nsmul_eq_mul] at hh
  rw [← he] at hh
  rw [← he, mul_pow,pow_two (S.card:ℝ)]
  have hp : (S.card:ℝ) ≠ 0 := by positivity
  field_simp
  nlinarith

theorem guessing_purity [DecidableEq ι] (S : Finset ι) (v : ι → ℝ)
    (hs : 0<S.card) (hc : 0<(Sᶜ : Finset ι).card)
    (hv : (∑ i, v i)=1) :
    (∑ i ∈ S, v i)^2 / S.card + (1-∑ i ∈ S, v i)^2 / (Sᶜ : Finset ι).card ≤
    ∑ i, (v i)^2 := by
  have hm := Finset.sum_add_sum_compl S v
  rw [hv] at hm
  have he : 1-∑ i ∈ S, v i = ∑ i ∈ Sᶜ, v i := by linarith
  have hh := add_le_add (spread S v hs) (spread Sᶜ v hc)
  rw [Finset.sum_add_sum_compl] at hh
  rw [he]
  exact hh

theorem three_call_purity {p u : ℝ} (hp : 3/4≤p)
    (hu : p^2/4+(1-p)^2/4 ≤ u) : 5/32 ≤ u := by nlinarith
end Spectrum

theorem telescoping (v : ℕ → ℝ) (n : ℕ) :
    (∑ i ∈ range n, (v (i+1) - v i)) = v n - v 0 := by
  induction n with
  | zero => simp
  | succ n ih => rw [sum_range_succ,ih]; ring

theorem information_capacity (v : ℕ → ℝ) (n : ℕ)
    (d h initial corr : ℝ) (hi : v 0 = initial)
    (hm : corr = v n + initial - h)
    (hv : v n ≤ d) (hc : corr ≤ 2*initial) (hp : 0≤corr) :
    h = (∑ i ∈ range n, (v (i+1)-v i)) + (2*initial-corr) ∧
    (∑ i ∈ range n, (v (i+1)-v i)) ≤ h ∧
    (∑ i ∈ range n, (v (i+1)-v i)) ≤ 2*d-h := by
  rw [telescoping,hi]
  refine ⟨?_,?_,?_⟩ <;> linarith

end

#print axioms tr_sum
#print axioms tr_nonneg
#print axioms tr_mono
#print axioms tr_diag
#print axioms tr_scale
#print axioms tr_one
#print axioms bound_by_rank
#print axioms amp_cap
#print axioms probe
#print axioms uniform_domination
#print axioms word_cap
#print axioms record_converse
#print axioms seed_split
#print axioms seed_range
#print axioms seed_mass
#print axioms seed_error
#print axioms event_cap
#print axioms perfect_record
#print axioms spread
#print axioms guessing_purity
#print axioms three_call_purity
#print axioms telescoping
#print axioms information_capacity
end Record299
