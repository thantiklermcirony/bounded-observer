import FromInside.FromTheLaw
open Matrix InsideKernel InsideKernel.Reconstruction InsideKernel.Balls InsideKernel.FromTheLaw
namespace Record275
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 16000

/-! Weak-step estimates for repeated operations.
The application uses the normalized Hilbert-Schmidt norm. -/
section
class SizedRing (E : Type*) extends Ring E, NormedAddCommGroup E
variable {E : Type*} [SizedRing E] [StarRing E]

omit [StarRing E] in
theorem step_power {K : E} (h : ∀ x : E, ‖K*x‖ ≤ ‖x‖) (j : ℕ) :
    ‖K^j - 1‖ ≤ j*‖K-1‖ := by
  induction j with
  | zero => simp
  | succ j ih =>
    calc
      _ = ‖K*(K^j-1)+(K-1)‖ := by rw [pow_succ',mul_sub,mul_one]; congr 1; abel
      _ ≤ ‖K*(K^j-1)‖ + ‖K-1‖ := norm_add_le _ _
      _ ≤ j*‖K-1‖ + ‖K-1‖ := add_le_add ((h _).trans ih) le_rfl
      _ = _ := by push_cast; ring

theorem powers_right {K : E} (h : ∀ x : E, ‖x*star K‖ ≤ ‖x‖) (j : ℕ) (x : E) :
    ‖x*star (K^j)‖ ≤ ‖x‖ := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [pow_succ', star_mul, ← mul_assoc]
    exact (h _).trans ih

def live (K : E) (j : ℕ) : E := K^j*star (K^j)

theorem live_step (K : E) (j : ℕ) : live K (j+1) = K * live K j * star K := by
  simp only [live,pow_succ',star_mul,mul_assoc]

theorem live_zero (K : E) : live K 0 = 1 := by simp [live]

theorem live_bound {K : E} (h : ∀ x : E, ‖K*x‖ ≤ ‖x‖)
    (r : ∀ x : E, ‖x*star K‖ ≤ ‖x‖) (s : ∀ x : E, ‖star x‖=‖x‖)
    (j : ℕ) : ‖live K j-1‖ ≤ 2*j*‖K-1‖ := by
  have q := step_power h j
  have e : ‖star (K^j)-1‖ ≤ j*‖K-1‖ := by
    simpa only [star_sub,star_one] using (s (K^j-1)).le.trans q
  calc
    _ = ‖(K^j-1)*star (K^j)+(star (K^j)-1)‖ := by
      rw [sub_mul,one_mul]; unfold live; congr 1; abel
    _ ≤ ‖(K^j-1)*star (K^j)‖ + ‖star (K^j)-1‖ := norm_add_le _ _
    _ ≤ j*‖K-1‖ + j*‖K-1‖ := add_le_add ((powers_right r j _).trans q) e
    _ = _ := by ring

theorem response_step (K : E) (j : ℕ) :
    live K (j+1) - live K j - live K 1 + 1 =
      (K-1)*((live K j-1)*star K) + (live K j-1)*star (K-1) := by
  rw [live_step, show live K 1=K*star K by simp [live], star_sub, star_one]
  simp only [sub_mul,mul_sub,one_mul,mul_one,mul_assoc]
  abel

theorem step_error {K : E} (h : ∀ x : E, ‖K*x‖ ≤ ‖x‖)
    (r : ∀ x : E, ‖x*star K‖ ≤ ‖x‖) (s : ∀ x : E, ‖star x‖=‖x‖)
    (F : E →+ ℝ) {W : ℝ} (hw : 0 ≤ W)
    (hf : ∀ x y, |F (x*y)| ≤ W*‖x‖*‖y‖)
    (j : ℕ) :
    |F (live K (j+1))-F (live K j)-F (live K 1)+F 1| ≤ 4*j*W*‖K-1‖^2 := by
  have b := live_bound h r s j
  rw [← map_sub, ← map_sub, ← map_add, response_step, map_add]
  apply (abs_add_le _ _).trans
  apply (add_le_add (hf _ _) (hf _ _)).trans
  rw [s]
  calc
    _ ≤ W*‖K-1‖*(2*j*‖K-1‖) + W*(2*j*‖K-1‖)*‖K-1‖ := by
      exact add_le_add (mul_le_mul_of_nonneg_left ((r _).trans b) (by positivity))
        (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left b hw) (norm_nonneg _))
    _ = _ := by ring

theorem finite_estimate {K : E} (h : ∀ x : E, ‖K*x‖ ≤ ‖x‖)
    (r : ∀ x : E, ‖x*star K‖ ≤ ‖x‖) (s : ∀ x : E, ‖star x‖=‖x‖)
    (F : E →+ ℝ) {W : ℝ} (hw : 0 ≤ W) (hc : F 1 = 0)
    (hf : ∀ x y, |F (x*y)| ≤ W*‖x‖*‖y‖) (n : ℕ) :
    |F (live K n)-n*F (live K 1)| ≤ 2*n*(n-1:ℝ)*W*‖K-1‖^2 := by
  induction n with
  | zero => simp [live_zero,hc]
  | succ j ih =>
    have t := step_error h r s F hw hf j
    rw [hc, add_zero] at t
    push_cast
    rw [show F (live K (j+1))-((j:ℝ)+1)*F (live K 1) =
        (F (live K j)-j*F (live K 1)) +
        (F (live K (j+1))-F (live K j)-F (live K 1)) by ring]
    refine (abs_add_le _ _).trans ((add_le_add ih t).trans ?_)
    exact le_of_eq (by ring)

end

open Filter Topology

theorem repeated_limit {f : ℝ → ℝ} {q : ℝ} (h : HasDerivAt f q 0) (h0 : f 0 = 0) :
    Tendsto (fun n : ℕ => ((n:ℝ)+1)*f (1/((n:ℝ)+1))) atTop (𝓝 q) := by
  have small : Tendsto (fun n : ℕ => 1 / ((n:ℝ)+1)) atTop (𝓝[≠] 0) := by
    rw [tendsto_nhdsWithin_iff]
    refine ⟨tendsto_one_div_add_atTop_nhds_zero_nat, Eventually.of_forall ?_⟩
    intro n
    change 1 / ((n:ℝ)+1) ≠ 0
    positivity
  simpa only [Function.comp_def, zero_add, h0, sub_zero, one_div,
    inv_inv, smul_eq_mul] using h.tendsto_slope_zero.comp small

theorem quadratic_budget (j : ℕ) {b W B : ℝ} (hb : 0 ≤ b) (hw : 0 ≤ W)
    (h : (j:ℝ)*b ≤ B) : 2*j*(j-1:ℝ)*W*b^2 ≤ 2*W*B^2 := by
  have hp : 0 ≤ (j:ℝ)*b := by positivity
  calc
    _ ≤ 2*W*((j:ℝ)*b)^2 := by
      have p : 0 ≤ 2*(j:ℝ)*W*b^2 := by positivity
      linarith
    _ ≤ _ := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hp h 2) (by positivity)

theorem finite_from_derivative {E : Type*} [SizedRing E] [StarRing E]
    (K : ℝ → E) (F : E →+ ℝ) {q W B : ℝ}
    (hs : ∀ x : E, ‖star x‖=‖x‖)
    (hf : ∀ x y, |F (x*y)| ≤ W*‖x‖*‖y‖)
    (hw : 0 ≤ W) (hc : F 1 = 0) (h0 : K 0 = 1)
    (hd : HasDerivAt (fun t => F (K t * star (K t))) q 0)
    (steps : ∀ j : ℕ, let k := K (1 / ((j:ℝ)+1))
       (∀ x : E, ‖k*x‖ ≤ ‖x‖) ∧ (∀ x : E, ‖x*star k‖ ≤ ‖x‖) ∧
       k^(j+1) = K 1 ∧ ((j:ℝ)+1)*‖k-1‖ ≤ B) :
    |F (K 1 * star (K 1))-q| ≤ 2*W*B^2 := by
  have lim := repeated_limit hd (by rw [h0,star_one,mul_one,hc])
  apply le_of_tendsto ((tendsto_const_nhds.sub lim).abs)
  apply Eventually.of_forall
  intro j
  let k := K (1 / ((j:ℝ)+1))
  obtain ⟨l,r,e,v⟩ := steps j
  have b : ((j+1:ℕ):ℝ)*‖k-1‖ ≤ B := by push_cast; exact v
  have t := (finite_estimate l r hs F hw hc hf (j+1)).trans
    (quadratic_budget (j+1) (norm_nonneg _) hw b)
  simp only [live,pow_one,e,Nat.cast_add,Nat.cast_one] at t
  exact t

theorem raw_derivative {C S : ℝ → ℝ} {q v : ℝ}
    (hC : HasDerivAt C q 0) (hS : HasDerivAt S v 0) (h : S 0 = 1) :
    HasDerivAt (fun x => S x * (C x - C 0)) q 0 := by
  have r := hS.mul (hC.sub_const (C 0))
  simp only [sub_self,h,mul_zero,one_mul,zero_add] at r
  exact r

theorem divide_survival {C S q e : ℝ} (hs : 0 < S)
    (hm : |S*C-q| ≤ e) :
    |C-q| ≤ (e + |1-S| * |q|)/S := by
  rw [le_div_iff₀ hs]
  calc
    _ = |(S*C-q)+(1-S)*q| := by rw [show (S*C-q)+(1-S)*q=(C-q)*S by ring,abs_mul,abs_of_pos hs]
    _ ≤ _ := (abs_add_le _ _).trans (add_le_add hm (abs_mul _ _).le)

theorem quarter_test {q a m h u b : ℝ}
    (hm : |m-q-a| ≤ 4*b/3)
    (hh : |h-q/2-a/4| ≤ b/6)
    (hu : |u-q/4-a/16| ≤ b/48) :
    |m-q-(8*h-16*u)| ≤ 3*b ∧
    |q-(8*u-2*h)| ≤ b/2 ∧
    |m-(6*h-8*u)| ≤ 5*b/2 := by
  rw [abs_le] at hm hh hu
  simp only [abs_le]
  constructor
  · constructor <;> linarith
  constructor <;> constructor <;> linarith

theorem transfer_iff {C S q L b : ℕ → ℝ}
    (hs : Tendsto S atTop (𝓝 1)) {w : ℝ} (hq : Tendsto q atTop (𝓝 w))
    (hb : Tendsto b atTop (𝓝 0))
    (ht : ∀ n, |S n*C n-q n-L n| ≤ b n) :
    Tendsto C atTop (𝓝 w) ↔ Tendsto L atTop (𝓝 0) := by
  have h : Tendsto (fun n => S n*C n-q n-L n) atTop (𝓝 0) :=
    squeeze_zero_norm (fun n => by simpa only [Real.norm_eq_abs] using ht n) hb
  constructor
  · intro hc
    have r := ((hs.mul hc).sub hq).sub h
    simpa only [one_mul, sub_self, sub_zero, sub_sub_cancel] using r
  · intro hl
    have r := ((h.add hl).add hq).div hs one_ne_zero
    simp only [zero_add,div_one,sub_add_cancel] at r
    exact r.congr' ((hs.eventually_ne one_ne_zero).mono fun n hn =>
      mul_div_cancel_left₀ _ hn)

universe u v
section
variable {V : Type u} {L : Links.{u,v} V} {W : ∀ x, L.Hom x x → ℂ}
   {D : Directions L W} (B : Edges D)

theorem edge_estimate (law : ∀ F : Finset V, Law (anyStep (L := L.sub F) fun x w => W x w))
    (x : Place) (m : Mover D x) {S q e : ℝ} (hs : 0 < S)
    (h : |S*(B.reads 1 x m - B.reads 0 x m)-q| ≤ e) :
    |B.doubt 0 x m - B.doubt 1 x m - q| ≤ (e + |1-S| * |q|)/S := by
  rw [show B.doubt 0 x m - B.doubt 1 x m = B.reads 1 x m - B.reads 0 x m by
    linarith [the_edge_pays_exactly law B 0 x m, the_edge_pays_exactly law B 1 x m]]
  exact divide_survival hs h

end

/-! A finite screen for positive trace-nonincreasing dynamics.
E may be the real vector space of Hermitian matrices with trace norm. -/

section
variable {E : Type*} [NormedAddCommGroup E]

def third (x : ℕ → E) (n : ℕ) :=
    x (n+3) - 3 • x (n+2) + 3 • x (n+1) - x n

theorem third_contracts (x : ℕ → E) (T : E →+ E)
    (hx : ∀ j, x (j+1) = T (x j)) (ht : ∀ y, ‖T y‖ ≤ ‖y‖)
    (n : ℕ) : ‖third x n‖ ≤ ‖third x 0‖ := by
  induction n with
  | zero => exact le_rfl
  | succ n ih =>
    rw [show third x (n+1) = T (third x n) by
      unfold third
      simp only [map_sub,map_add,map_nsmul,← hx]]
    exact (ht _).trans ih

theorem third_read (x : ℕ → E) (T : E →+ E)
    (hx : ∀ j, x (j+1) = T (x j)) (ht : ∀ y, ‖T y‖ ≤ ‖y‖)
    (F : E →+ ℝ) {W : ℝ} (hw : 0 ≤ W) (hf : ∀ y, |F y| ≤ W*‖y‖)
    (n : ℕ) :
    |F (x (n+3)) - 3*F (x (n+2)) + 3*F (x (n+1)) - F (x n)| ≤ W*‖third x 0‖ := by
  have h := (hf (third x n)).trans
    (mul_le_mul_of_nonneg_left (third_contracts x T hx ht n) hw)
  simpa only [third,map_sub,map_add,map_nsmul,nsmul_eq_mul,Nat.cast_ofNat] using h

theorem extrapolate (v : ℕ → ℝ) {e : ℝ}
    (h : ∀ n, |v (n+3) - 3*v (n+2) + 3*v (n+1) - v n| ≤ e) :
    |v 8 - 6*v 4 + 8*v 2 - 3*v 0| ≤ 32*e := by
  have h0 := abs_le.mp (h 0)
  have h1 := abs_le.mp (h 1)
  have h2 := abs_le.mp (h 2)
  have h3 := abs_le.mp (h 3)
  have h4 := abs_le.mp (h 4)
  have h5 := abs_le.mp (h 5)
  norm_num at h0 h1 h2 h3 h4 h5
  rw [abs_le]
  constructor <;> linarith

theorem finite_screen (x : ℕ → E) (T : E →+ E)
    (hx : ∀ j, x (j+1) = T (x j)) (ht : ∀ y, ‖T y‖ ≤ ‖y‖)
    (F : E →+ ℝ) {W : ℝ} (hw : 0 ≤ W) (hf : ∀ y, |F y| ≤ W*‖y‖)
    (h0 : F (x 0) = 0) :
    |F (x 8) - 6*F (x 4) + 8*F (x 2)| ≤ 32*W*‖third x 0‖ := by
  have h := extrapolate (fun i => F (x i)) (third_read x T hx ht F hw hf)
  simpa only [h0,mul_zero,sub_zero,mul_assoc] using h

end

theorem failed_branch (x : ℕ → ℝ) (y : ℕ → ℝ)
    (h : ∀ i, y i = x i - x (i+1)) :
    6*x 4 - 8*x 2 + 2*x 0 = 2*y 0 + 2*y 1 - 6*y 2 - 6*y 3 := by
  rw [h,h,h,h]
  norm_num
  ring

theorem measured_screen {M V E W a b c d e : ℝ}
    (he : |M-V| ≤ 32*W*E)
    (ha : |a| ≤ e) (hb : |b| ≤ e) (hc : |c| ≤ e) (hd : |d| ≤ e) :
    |M-(V+2*a+2*b-6*c-6*d)| ≤ 32*W*E+16*e := by
  rw [abs_le] at he ha hb hc hd
  exact abs_le.mpr (by constructor <;> linarith)

theorem rare_upper {p r z : ℝ} (hp : 0 ≤ p) (hr : 0 ≤ r) (hz : 0 ≤ z)
    (h : |p-r| ≤ Real.sqrt p * z) :
    Real.sqrt p ≤ Real.sqrt r + z := by
  have h' := (le_abs_self _).trans h
  by_contra! hlt
  have h₁ := Real.sqrt_nonneg r
  have h₂ : 0 < Real.sqrt p := by linarith
  have h₃ := mul_lt_mul_of_pos_right hlt h₂
  have h₄ := mul_le_mul_of_nonneg_right (show Real.sqrt r ≤ Real.sqrt p by linarith) h₁
  nlinarith [Real.sq_sqrt hp,Real.sq_sqrt hr]

section
variable {V : Type u} {L : Links.{u,v} V} {W : ∀ x, L.Hom x x → ℂ}
    {D : Directions L W} (B : Edges D)
    (law : ∀ F : Finset V, Law (anyStep (L := L.sub F) fun x w => W x w))
include law

theorem loop_turn {x y : V} (a : L.Hom x y) (b : L.Hom y x) :
    W _ (L.comp a b) = W _ (L.comp b a) := by
  obtain ⟨n,Q,hQ⟩ := (one_law_everywhere L W).mp law
  rw [← hQ, ← hQ, Q.act_comp, Q.act_comp, trace_mul_comm]

theorem port_sum (x : Place) (m : Mover D x) {z : V}
    (a : L.Hom (B.ball x m) z) (ha : L.comp a (L.echo a) = L.id z)
    (H : L.Hom z z) :
    ∑ i, (let R := L.comp a (L.echo (B.out x m i))
          W _ (L.comp (L.echo R) (L.comp H R))) = W _ H := by
  let s := L.comp (L.echo a) (L.comp H a)
  calc
    _ = ∑ i, W _ (L.comp (B.thing x m i) s) := by
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Edges.thing, L.assoc, loop_turn law (L.echo (B.out x m i))]
      simp only [s,L.echo_comp,L.echo_echo,L.assoc]
    _ = W _ s := things_are_all law B x m s
    _ = _ := by
      unfold s
      rw [loop_turn law, L.assoc, ha, L.comp_id]

theorem other_ports (x : Place) (m : Mover D x) (i : Fin B.kinds)
    (a : L.Hom (B.ball x m) (B.rim x m i))
    (ha : L.comp a (L.echo a) = L.id (B.rim x m i))
    (H : L.Hom (B.rim x m i) (B.rim x m i)) :
    let score := fun j => let R := L.comp a (L.echo (B.out x m j))
                          W _ (L.comp (L.echo R) (L.comp H R))
    ∑ j ∈ Finset.univ.erase i, score j = W _ H - score i := by
  intro score
  apply eq_sub_of_add_eq
  rw [Finset.sum_erase_add _ _ (Finset.mem_univ i)]
  exact port_sum B law x m a ha H

omit law in
theorem reversible_port (x : Place) (m : Mover D x) (i : Fin B.kinds)
    (U : L.Hom (B.ball x m) (B.ball x m))
    (hU : L.comp U (L.echo U) = L.id (B.ball x m)) :
    let a := L.comp (B.out x m i) U
    L.comp a (L.echo a) = L.id (B.rim x m i) := by
  dsimp only
  rw [L.echo_comp,L.assoc,← L.assoc U (L.echo U) _,hU,L.id_comp,B.full]

end

end

#print axioms step_power
#print axioms powers_right
#print axioms live_step
#print axioms live_zero
#print axioms live_bound
#print axioms response_step
#print axioms step_error
#print axioms finite_estimate
#print axioms repeated_limit
#print axioms quadratic_budget
#print axioms finite_from_derivative
#print axioms raw_derivative
#print axioms divide_survival
#print axioms quarter_test
#print axioms transfer_iff
#print axioms edge_estimate
#print axioms third_contracts
#print axioms third_read
#print axioms extrapolate
#print axioms finite_screen
#print axioms failed_branch
#print axioms measured_screen
#print axioms rare_upper
#print axioms loop_turn
#print axioms port_sum
#print axioms other_ports
#print axioms reversible_port
end Record275
