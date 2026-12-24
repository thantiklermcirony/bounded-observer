import Mathlib

/- Spectral-moment form of an exact transfer across n+1 layers.
   x = (E - E_min) * T / π in units hbar=1. -/
open Polynomial Real
noncomputable section
namespace Speed

def cert : ℕ → Polynomial ℝ
  | 0 => 1
  | n+1 => (1-X) * (cert n).comp (X-1)

theorem degree (n : ℕ) : (cert n).natDegree ≤ n := by
  induction n with
  | zero => simp [cert]
  | succ n ih =>
    have a : (1-X : Polynomial ℝ).natDegree ≤ 1 :=
      (natDegree_sub_le _ _).trans (by simp)
    have b : (X-1 : Polynomial ℝ).natDegree ≤ 1 :=
      (natDegree_sub_le _ _).trans (by simp)
    rw [cert]
    refine natDegree_mul_le.trans ?_
    have d : ((cert n).comp (X-1)).natDegree ≤ n :=
      natDegree_comp_le.trans ((Nat.mul_le_mul ih b).trans (by simp))
    omega

def val (n : ℕ) (x : ℝ) := (cert n).eval x

theorem rec_val (n : ℕ) (x : ℝ) :
    val (n+1) x = (1-x)*val n (x-1) := by
  simp [val,cert,eval_comp]

theorem pos (n : ℕ) {x : ℝ} (h : x < 1) : 0 < val n x := by
  induction n generalizing x with
  | zero => simp [val,cert]
  | succ n ih =>
    rw [rec_val]
    exact mul_pos (sub_pos.mpr h) (ih (by linarith))

theorem signs (n : ℕ) {x : ℝ} (lo : 0 ≤ x) (hi : x ≤ ↑n+1) :
    0 ≤ val n x * sin (x*π) ∧
    (val n x * sin (x*π) = 0 →
       (∃ k : ℕ, k ≤ n+1 ∧ x = k) ∧ (x=0 ∨ x=↑n+1 ∨ val n x=0)) := by
  induction n generalizing x with
  | zero =>
    simp only [Nat.cast_zero,zero_add] at hi
    have hp : val 0 x = 1 := by simp [val,cert]
    constructor
    · rw [hp,one_mul]
      exact sin_nonneg_of_nonneg_of_le_pi (mul_nonneg lo pi_pos.le)
        (by simpa using mul_le_mul_of_nonneg_right hi pi_pos.le)
    · intro h
      rcases lo.eq_or_lt with h0|hx
      · exact ⟨⟨0,by omega,by simpa using h0.symm⟩,Or.inl h0.symm⟩
      rcases hi.eq_or_lt with h1|hx'
      · exact ⟨⟨1,by omega,by simpa using h1⟩,Or.inr (Or.inl (by simpa using h1))⟩
      have v := sin_pos_of_pos_of_lt_pi (mul_pos hx pi_pos)
        (by simpa using mul_lt_mul_of_pos_right hx' pi_pos)
      rw [hp,one_mul] at h
      exact (v.ne' h).elim
  | succ n ih =>
    rcases lt_trichotomy x 1 with h|h|h
    · rcases lo.eq_or_lt with e|e
      · subst x
        simp
        exact ⟨0,by omega,by simp⟩
      have arg := sin_pos_of_pos_of_lt_pi (mul_pos e pi_pos)
        (by simpa using mul_lt_mul_of_pos_right h pi_pos)
      have hp := mul_pos (pos (n+1) h) arg
      exact ⟨hp.le,fun hz => (hp.ne' hz).elim⟩
    · subst x
      rw [rec_val]
      refine ⟨by simp, fun _ => ⟨⟨1,by omega,by simp⟩,Or.inr (Or.inr (by simp))⟩⟩
    · push_cast at hi
      obtain ⟨ha,hb⟩ := ih (x:=x-1) (by linarith) (by linarith)
      have e : val (n+1) x * sin (x*π) =
          (x-1) * (val n (x-1) * sin ((x-1)*π)) := by
        rw [rec_val,sub_mul x 1 π,one_mul,sin_sub_pi]
        ring
      rw [e]
      refine ⟨mul_nonneg (by linarith) ha,?_⟩
      intro hz
      obtain ⟨⟨k,hk,he⟩,hp⟩ := hb ((mul_eq_zero.mp hz).resolve_left (by linarith))
      refine ⟨⟨k+1,by omega,by push_cast; linarith⟩,?_⟩
      rcases hp with e0|e1|e2
      · linarith
      · right; left; push_cast; linarith
      · right; right; rw [rec_val,e2,mul_zero]

variable {ι : Type} [Fintype ι]
def moments (n : ℕ) (w x : ι → ℝ) : Prop := ∀ p : Polynomial ℝ, p.natDegree ≤ n →
    (∑ i, w i * (p.eval (x i) * sin (x i*π))) = 0 ∧
    (∑ i, w i * (p.eval (x i) * cos (x i*π))) = 0

theorem grid {n : ℕ} {w x : ι → ℝ} (hw : ∀ i, 0<w i)
    (lo : ∀ i, 0 ≤ x i) (hi : ∀ i, x i ≤ ↑n+1) (hm : moments n w x) (i : ι) :
    (∃ k : ℕ, k ≤ n+1 ∧ x i = k) ∧ (x i=0 ∨ x i=↑n+1 ∨ val n (x i)=0) := by
  have hs : ∀ j ∈ Finset.univ, 0 ≤ w j * (val n (x j) * sin (x j*π)) :=
    fun j _ => mul_nonneg (hw j).le (signs n (lo j) (hi j)).1
  have eq := (Finset.sum_eq_zero_iff_of_nonneg hs).mp (hm _ (degree n)).1 i (Finset.mem_univ _)
  exact (signs n (lo i) (hi i)).2 ((mul_eq_zero.mp eq).resolve_left (hw i).ne')

theorem width {n : ℕ} {w x : ι → ℝ} (hw : ∀ i, 0<w i)
    (lo : ∀ i, 0 ≤ x i) (minX : ∃ i, x i = 0) (hm : moments n w x) :
    ∃ i, ↑n+1 ≤ x i := by
  by_contra! hn
  obtain ⟨j,hj⟩ := minX
  have hv : 0 < val n 0 * cos (0*π) := by simpa using pos n (x:=0) (by norm_num)
  have hpos : 0 < ∑ i, w i * (val n (x i) * cos (x i*π)) := by
    apply Finset.sum_pos'
    · intro i _
      rcases (grid hw lo (fun k => (hn k).le) hm i).2 with a|a|a
      · rw [a]; exact (mul_pos (hw i) hv).le
      · exact ((hn i).ne a).elim
      · rw [a]; simp
    · exact ⟨j,Finset.mem_univ _, by rw [hj]; exact mul_pos (hw j) hv⟩
  exact hpos.ne' (hm _ (degree n)).2
end Speed
#print axioms Speed.degree
#print axioms Speed.rec_val
#print axioms Speed.pos
#print axioms Speed.signs
#print axioms Speed.grid
#print axioms Speed.width
