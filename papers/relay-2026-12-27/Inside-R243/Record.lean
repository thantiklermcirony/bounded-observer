import InsideKernel.Law
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record243
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


open scoped ComplexOrder
/-- Every reversible source leaves the unweighted loop unchanged. -/
theorem whole_blind {M : Type*} [Monoid M] [StarMul M]
    (W : M → ℂ) (law : Law W) (u v : M) (rev : u * star u = 1) :
    W (star u * v * u) = W v := by
  rw [law.start _ u, ← mul_assoc,rev,one_mul]

/-- Saturating the return forces matrix equality. -/
theorem full_visibility {n : ℕ} (C : Matrix (Fin n) (Fin n) ℂ)
    (z : ℂ) (unit : Cᴴ * C = 1) (phase : star z * z = 1)
    (sat : C.trace = n*z) : C = z • (1 : Matrix (Fin n) (Fin n) ℂ) := by
  apply sub_eq_zero.mp
  apply Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp
  rw [conjTranspose_sub,conjTranspose_smul,conjTranspose_one,sub_mul,
    mul_sub,mul_sub,unit,Matrix.mul_smul,Matrix.mul_one,Matrix.smul_mul,
    Matrix.one_mul,Matrix.smul_mul,Matrix.one_mul]
  simp only [trace_sub,trace_one,Fintype.card_fin,trace_smul,smul_eq_mul,
    trace_conjTranspose,sat,star_mul',star_natCast]
  linear_combination -(n:ℂ) * phase

/-- From the original exchange law, with no matrix dimension supplied. -/
theorem loop_phase {M : Type*} [Monoid M] [StarMul M]
    (W : M → ℂ) (law : Law W) (u v : M)
    (ru : star u * u = 1) (ru' : u * star u = 1)
    (rv : star v * v = 1) (rv' : v * star v = 1)
    (z : ℂ) (phase : star z * z = 1)
    (sat : W (star u * v * u * star v) = W 1 * z) :
    ∃ d : ℕ, W 1 = d ∧ z^d = 1 := by
  obtain ⟨d,Q,hQ⟩ := (one_law_iff_quantum W).mp law
  have dim : W 1 = d := by rw [← hQ,map_one,trace_one,Fintype.card_fin]
  refine ⟨d,dim,?_⟩
  let c := star u * v * u * star v
  have rev : star c * c = 1 := by
    unfold c
    simp only [star_mul,star_star,mul_assoc]
    simp only [← mul_assoc,rv',one_mul,ru',rv,ru]
  have unit : (Q.act c)ᴴ * Q.act c = 1 := by
    rw [← Q.echo,← map_mul,rev,map_one]
  have tr : (Q.act c).trace = d*z := by rw [hQ,sat,dim]
  have ident := full_visibility _ z unit phase tr
  have det : (Q.act c).det = 1 := by
    have f := congrArg (fun x => (Q.act x).det) ru
    have g := congrArg (fun x => (Q.act x).det) rv
    simp only [map_mul,det_mul,map_one,det_one] at f g
    unfold c
    simp only [map_mul,det_mul]
    calc
      _ = ((Q.act (star u)).det * (Q.act u).det) *
          ((Q.act (star v)).det * (Q.act v).det) := by ring
      _ = 1 := by rw [f,g,mul_one]
  rw [ident,det_smul,Fintype.card_fin,det_one,mul_one] at det
  exact det

theorem fine_phase (d : ℕ) (hd : 0 < d) :
    Complex.exp (((Real.pi/d : ℝ) : ℂ)*Complex.I)^d ≠ 1 := by
  rw [← Complex.exp_natCast_mul,← mul_assoc,Complex.ofReal_div]
  have nz : (d : ℂ) ≠ 0 := by exact_mod_cast hd.ne'
  rw [Complex.ofReal_natCast,mul_div_cancel₀ _ nz,Complex.exp_pi_mul_I]
  norm_num

/-- A nonzero normalized response can be tuned to a forbidden phase. -/
theorem finite_scan {M : Type*} [Monoid M] [StarMul M]
    (W : M → ℂ) (law : Law W) (d : ℕ) (hd : 0 < d) (size : W 1 = d)
    (U : ℝ → M) (v : M) (rev : ∀ t, star (U t)*U t = 1)
    (rev' : ∀ t, U t*star (U t) = 1) (rv : star v * v = 1) (rv' : v * star v = 1)
    (gain : ℝ) (p : 0 < gain) :
    ∃ t : ℝ, 0 < t ∧ t*gain ≤ Real.pi ∧
      W (star (U t) * v * U t * star v) ≠ W 1 * Complex.exp (((t*gain : ℝ) : ℂ)*Complex.I) := by
  let t := Real.pi / d / gain
  have dp : (1:ℝ) ≤ d := by exact_mod_cast hd
  have eq : t * gain = Real.pi / d := div_mul_cancel₀ _ p.ne'
  refine ⟨t, by unfold t; positivity, ?_, ?_⟩
  · rw [eq]
    exact div_le_self Real.pi_pos.le dp
  rw [eq]
  intro sat
  let z := Complex.exp (((Real.pi/d : ℝ) : ℂ)*Complex.I)
  have zn : ‖z‖ = 1 := Complex.norm_exp_ofReal_mul_I _
  have zp : star z * z = 1 := by
    rw [mul_comm,Complex.star_def,Complex.mul_conj,Complex.normSq_eq_norm_sq,zn]
    norm_num
  obtain ⟨n,hn,r⟩ := loop_phase W law _ v (rev t) (rev' t) rv rv' z zp sat
  rw [size] at hn
  have nd : d = n := by exact_mod_cast hn
  rw [← nd] at r
  exact fine_phase d hd r


/-- The local determinant survives arbitrary base coordinates once
the two metric densities have been normalized. -/
theorem determinant_join (X Y p q a L : ℝ) (pos : 0 < L)
    (det : L^2 = a^2-4*p*q) :
    (X+Y*a/L)^2-(2*Y*q/L)*(2*Y*p/L) =
    (X+Y)^2+2*X*Y*(a/L-1) := by
  field_simp
  linear_combination -Y^2 * det

theorem read_coefficient (X Y c S : ℝ) (b : 0 < X+Y) (tilt : 1 < c)
    (scaled : S = (X+Y)^2+2*X*Y*(c-1)) :
    (S/(X+Y)^2-1)/(2*(c-1)) = X/(X+Y)*(1-X/(X+Y)) := by
  rw [scaled]
  have hp := sub_pos.mpr tilt
  field_simp
  ring

theorem finite_tilt (X Y g L : ℝ) (pos : 1 < L) :
    (X+Y*L)*(X+Y/L) - (X+Y*L)*(g+(X+Y*L-g)/L^2)
    = (X+Y*L)*(X-g)*(1-1/L^2) := by
  have h : 0 < L := by linarith
  field_simp
  ring

/-- A single interior zero of a nonnegative concave excess leaves no
freedom anywhere on a positive interval containing that point. -/
theorem no_surplus (E : ℝ → ℝ) (a l h : ℝ) (lt : l < a) (gt : a < h)
    (nn : ∀ x, l ≤ x → x ≤ h → 0 ≤ E x)
    (concave : ∀ x y t : ℝ, l ≤ x → x ≤ h → l ≤ y → y ≤ h →
      0 < t → t < 1 → (1-t)*E x+t*E y ≤ E ((1-t)*x+t*y))
    (contact : E a = 0) : ∀ x, l ≤ x → x ≤ h → E x = 0 := by
  have pair : ∀ x y, l ≤ x → x < a → a < y → y ≤ h → E x = 0 ∧ E y = 0 := by
    intro x y xl xa ay yh
    let t := (a-x)/(y-x)
    have u : 0 < y-x := by linarith
    have p : 0 < t := div_pos (by linarith) u
    have q : t < 1 := (div_lt_one u).mpr (by linarith)
    have e : (1-t)*x+t*y = a := by unfold t; field_simp; ring
    have f := concave x y t xl (by linarith) (by linarith) yh p q
    rw [e,contact] at f
    have a1 := nn x xl (by linarith)
    have a2 := nn y (by linarith) yh
    have g := sub_pos.mpr q
    have b1 := mul_nonneg g.le a1
    have b2 := mul_nonneg p.le a2
    exact ⟨le_antisymm (nonpos_of_mul_nonpos_right (by linarith) g) a1,
      le_antisymm (nonpos_of_mul_nonpos_right (by linarith) p) a2⟩
  intro x xl xh
  rcases lt_trichotomy x a with t|t|t
  · exact (pair x h xl t gt le_rfl).1
  · rwa [t]
  · exact (pair l x le_rfl lt t xh).2

theorem measured_contact (g : ℝ → ℝ) (a l h A L α : ℝ)
    (lt : l < a) (gt : a < h) (pa : 0 < A) (pl : 1 < L) (p : 0 < α) (s : α < 1)
    (sg : ∀ x, l ≤ x → x ≤ h → 0 < g x)
    (cap : ∀ x, l ≤ x → x ≤ h → g x ≤ α)
    (concave : ∀ x y t : ℝ, l ≤ x → x ≤ h → l ≤ y → y ≤ h →
      0 < t → t < 1 → (1-t)*(1/g x)+t*(1/g y) ≤ 1/g ((1-t)*x+t*y))
    (observed : (A*α+(1-α)*L)*(A*α+(1-α)/L) =
        (A*α+(1-α)*L)*(A*g a+(A*α+(1-α)*L-A*g a)/L^2)) :
    ∀ b, l ≤ b → b ≤ h → g b = α := by
  have e := finite_tilt (A*α) (1-α) (A*g a) L pl
  rw [observed,sub_self] at e
  have g1 := sub_pos.mpr s
  have g2 : 0 < L := by linarith
  have m : 0 < A*α+(1-α)*L := by positivity
  have n : 0 < 1-1/L^2 := by
    apply sub_pos.mpr
    exact (div_lt_one (by positivity : 0 < L^2)).mpr (by nlinarith)
  have f := (mul_eq_zero.mp e.symm).resolve_right n.ne'
  have ga := (mul_eq_zero.mp f).resolve_left m.ne'
  have sat := (mul_left_cancel₀ pa.ne' (sub_eq_zero.mp ga)).symm
  have ok := no_surplus (fun x => 1/g x-1/α) a l h lt gt
    (fun x u v => sub_nonneg.mpr (one_div_le_one_div_of_le (sg x u v) (cap x u v)))
    (by
      intro x y t xl xh yl yh tp tq
      linarith only [concave x y t xl xh yl yh tp tq])
    (by rw [sat,sub_self])
  intro b bl bh
  simpa using sub_eq_zero.mp (ok b bl bh)


/-- Scalar Gibbs tangent, valid also on a zero eigenvalue with
Lean's totalized logarithm. -/
theorem gibbs_tangent (p q : ℝ) (hp : 0 ≤ p) (hq : 0 < q) :
    p-q ≤ p*(Real.log p-Real.log q) := by
  rcases hp.eq_or_lt with h|h
  · rw [← h,zero_mul]
    linarith
  have v := Real.log_le_sub_one_of_pos (div_pos hq h)
  rw [Real.log_div hq.ne' h.ne'] at v
  have b := mul_le_mul_of_nonneg_left v h.le
  rw [mul_sub,mul_sub,mul_div_cancel₀ _ h.ne'] at b
  linarith

theorem spectral_bound {ι : Type} (s : Finset ι) (p q v : ι → ℝ) (t b : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hq : ∀ i ∈ s, 0 < q i)
    (mass : ∑ i ∈ s, p i = 1) (norm : ∑ i ∈ s, q i = 1)
    (gibbs : ∀ i ∈ s, Real.log (q i) = t * v i - b) :
    t * (∑ i ∈ s, p i * v i) - b ≤ ∑ i ∈ s, p i * Real.log (p i) := by
  have r : ∑ i ∈ s, (p i-q i) ≤
      ∑ i ∈ s, (p i*Real.log (p i)-t*(p i*v i)+b*p i) := by
    apply Finset.sum_le_sum
    intro i hi
    have u := gibbs_tangent (p i) (q i) (hp i hi) (hq i hi)
    rw [gibbs i hi] at u
    linarith
  rw [Finset.sum_sub_distrib,mass,norm,Finset.sum_add_distrib,
      Finset.sum_sub_distrib,← Finset.mul_sum,← Finset.mul_sum,mass] at r
  linarith

theorem aggregate_cost {ι : Type} (s : Finset ι) (w r Z : ι → ℝ) (N t B : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hz : ∀ i ∈ s, 0 < Z i)
    (pb : 0 < B) (mass : ∑ i ∈ s, w i = 1)
    (bound : ∑ i ∈ s, w i * Z i ≤ B)
    (cost : ∀ i ∈ s, t*r i-Real.log (Z i) ≤ N) :
    t * (∑ i ∈ s, w i * r i) - Real.log B ≤ N := by
  have h : ∑ i ∈ s, (t*(w i*r i)-Real.log B*w i) ≤
      ∑ i ∈ s, ((N-1)*w i + (w i * Z i)/B) := by
    apply Finset.sum_le_sum
    intro i hi
    have l := Real.log_le_sub_one_of_pos (div_pos (hz i hi) pb)
    rw [Real.log_div (hz i hi).ne' pb.ne'] at l
    have z := mul_le_mul_of_nonneg_left (show t*r i-Real.log B ≤ N-1+Z i/B
      by linarith [cost i hi]) (hw i hi)
    rw [mul_add,← mul_div_assoc] at z
    linarith
  rw [Finset.sum_sub_distrib,Finset.sum_add_distrib,← Finset.mul_sum,
      ← Finset.mul_sum,← Finset.mul_sum,← Finset.sum_div,mass] at h
  linarith [(div_le_one pb).mpr bound]


/-- Positive response in an interior timelike window forbids an
unweighted finite record with the exact Weyl loop at every strength. -/
theorem response_obstruction {M : Type*} [Monoid M] [StarMul M]
    (W : M → ℂ) (law : Law W) (alive : W 1 ≠ 0)
    (U : ℝ → M) (v : M) (rev : ∀ t, star (U t)*U t = 1)
    (rev' : ∀ t, U t*star (U t) = 1) (rv : star v * v = 1) (rv' : v * star v = 1)
    (gain δ bound : ℝ) (speed : δ < 1) (p : 0 < bound)
    (response : (1-δ)/(2*bound) ≤ gain) :
    ∃ t : ℝ, 0 < t ∧ t*gain ≤ Real.pi ∧
      W (star (U t) * v * U t * star v) ≠ W 1 * Complex.exp (((t*gain : ℝ) : ℂ)*Complex.I) := by
  obtain ⟨d,Q,hQ⟩ := (one_law_iff_quantum W).mp law
  have size : W 1 = d := by rw [← hQ,map_one,trace_one,Fintype.card_fin]
  have hd : 0 < d := by
    by_contra! bad
    rw [show d=0 by omega,Nat.cast_zero] at size
    exact alive size
  have gp := lt_of_lt_of_le (div_pos (sub_pos.mpr speed) (by positivity)) response
  exact finite_scan W law d hd size U v rev rev' rv rv' gain gp

theorem packet_ratio (x p a b c : ℝ) (hx : 0 < x) (hy : x ≠ 1)
    (gain : c ≠ 0) (sig : a * (1+p*(x-1)) = c*x)
    (twist : b = c*x^2) : p = (b/(a*x)-1)/(x-1) := by
  have ha : a ≠ 0 := by
    intro h
    rw [h,zero_mul] at sig
    exact (mul_ne_zero gain hx.ne') sig.symm
  apply (eq_div_iff (sub_ne_zero.mpr hy)).mpr
  apply (eq_sub_iff_add_eq).mpr
  apply (eq_div_iff (mul_ne_zero ha hx.ne')).mpr
  rw [twist]
  linear_combination x * sig

theorem parity_balance (a T H v : ℝ) (pos : 0 < H) (scale : H=a+T) :
    T/H^2-2*(1-v)/H = 0 ↔ v=(1+a/H)/2 := by
  constructor
  · intro h
    field_simp at h ⊢
    linarith
  · intro h
    field_simp at h ⊢
    linarith

theorem pulse_test (r s ε : ℝ) (u : r ≤ 0.22361)
    (v : 0.24979 ≤ s) (error : ε ≤ 0.013) :
    r+ε < s-ε := by linarith

theorem scan_slip {ι : Type} (s : Finset ι) (cost : ι → ℝ)
    (nn : ∀ i ∈ s, 0 ≤ cost i) (i : ι) (sample : i ∈ s)
    (opposite : cost i = 2) :
    2 ≤ ∑ j ∈ s, cost j := by
  simpa [opposite] using Finset.single_le_sum nn sample


/-- The graded exponential comparison after summing the walk expansion.
The input is the partition estimate without normalization. -/
theorem path_cost {ι : Type} (s : Finset ι) (p v : ι → ℝ) (d t Z : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i)
    (mass : ∑ i ∈ s, p i = 1)
    (walk : ∑ i ∈ s, Real.exp (t*v i) ≤ Z) :
    Real.log d - Real.log Z + t * (∑ i ∈ s, p i * v i) ≤
      Real.log d + ∑ i ∈ s, p i * Real.log (p i) := by
  let B := ∑ i ∈ s, Real.exp (t*v i)
  have sp : s.Nonempty := by
    by_contra bad
    rw [Finset.not_nonempty_iff_eq_empty.mp bad,Finset.sum_empty] at mass
    norm_num at mass
  have bp : 0 < B := Finset.sum_pos (fun i _ => Real.exp_pos (t*v i)) sp
  let q := fun i => Real.exp (t*v i) / B
  have norm : ∑ i ∈ s, q i = 1 := by
    unfold q
    rw [← Finset.sum_div]
    exact div_self bp.ne'
  have h := spectral_bound s p q v t (Real.log B) hp
    (fun i _ => div_pos (Real.exp_pos _) bp) mass norm
    (by
      intro i _
      unfold q
      rw [Real.log_div (Real.exp_pos _).ne' bp.ne',Real.log_exp])
  have l : Real.log B ≤ Real.log Z := Real.log_le_log bp walk
  linarith

/-- A near-perfect harmonic bound limits the population hidden in an
exceptional direction. c is the real harmonic, w the population. -/
theorem missing_weight (ε c w : ℝ) (e : ε ≤ 1) (meas : 1-ε ≤ c)
    (cs : c^2 ≤ 1-w) : w ≤ 2*ε-ε^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr meas) (show 0 ≤ c+(1-ε) by linarith)]

theorem visible_cost (d h hsmall w e entropy score t r Z : ℝ)
    (w0 : 0 ≤ w) (we : w ≤ e) (e1 : e < 1)
    (split : entropy ≤ h+(1-w)*hsmall)
    (score_lo : r ≤ score) (tp : 0 ≤ t)
    (base : 0 ≤ Real.log (d-1)) (budget : 0 ≤ t*r-Z)
    (small : t*score-Z ≤ Real.log (d-1)-hsmall) :
    Real.log d-Real.log (d-1)-h+(1-e)*(t*r-Z) ≤ Real.log d-entropy := by
  have hs := mul_le_mul_of_nonneg_left score_lo tp
  have lo := mul_le_mul_of_nonneg_left
    (show hsmall ≤ Real.log (d-1)-(t*r-Z) by linarith)
    (show 0 ≤ 1-w by linarith)
  have cost := mul_le_mul_of_nonneg_right (show 1-e ≤ 1-w by linarith) budget
  linarith [mul_nonneg w0 base]

/-- Observable loop loss as the exceptional population is probed. -/
theorem shifted_loss {ι : Type} (s : Finset ι) (w : ι → ℝ)
    (a : ℝ) (mass : ∑ i ∈ s, w i = 1) :
    ∑ i ∈ s, (1 - ((1-w i) + w i*a)) = 1-a := by
  calc
    _ = ∑ i ∈ s, w i*(1-a) := Finset.sum_congr rfl fun _ _ => by ring
    _ = 1-a := by rw [← Finset.sum_mul,mass,one_mul]

/-- A record of an arbitrary word. The indices are the net shift,
total drive and accumulated phase. The shifts may have either sign. -/
inductive Trip {X : Type*} (U : ℝ → X → X) (V : ℤ → X → X)
    (l h : ℤ) (x : X) : ℤ → ℝ → ℝ → X → Prop where
  | start : Trip U V l h x 0 0 0 x
  | shift {j t p y} (z : Trip U V l h x j t p y) (k : ℤ)
      (lo : l ≤ k+j) (hi : k+j ≤ h) : Trip U V l h x (k+j) t p (V k y)
  | drive {j t p y} (z : Trip U V l h x j t p y) (s : ℝ) :
      Trip U V l h x j (s+t) (p+j*s) (U s y)

/-- The single-displacement tests imply every word with bounded excursion. -/
theorem all_trips {X : Type*} (U : ℝ → X → X) (V : ℤ → X → X)
    (P : ℝ → X → X) (l h : ℤ) (x : X) (lo : l ≤ 0) (hi : 0 ≤ h)
    (u0 : ∀ y, U 0 y = y) (v0 : ∀ y, V 0 y = y) (p0 : ∀ y, P 0 y = y)
    (ua : ∀ s t y, U s (U t y) = U (s+t) y)
    (va : ∀ j k y, V j (V k y) = V (j+k) y)
    (pa : ∀ a b y, P a (P b y) = P (a+b) y)
    (up : ∀ s a y, U s (P a y) = P a (U s y))
    (vp : ∀ j a y, V j (P a y) = P a (V j y))
    (test : ∀ j : ℤ, l ≤ j → j ≤ h → ∀ t, U t (V j x) = P (j*t) (V j (U t x)))
    {j t p y} (walk : Trip U V l h x j t p y) :
    l ≤ j ∧ j ≤ h ∧ y = P p (V j (U t x)) := by
  have step : ∀ k : ℤ, l ≤ k → k ≤ h → ∀ s t,
      U s (V k (U t x)) = P (k*s) (V k (U (s+t) x)) := by
    intro k kl kh s t
    have inv : V k (U t x) = P (-(k*t)) (U t (V k x)) := by
      rw [test k kl kh t,pa,neg_add_cancel,p0]
    rw [inv,up,ua,test k kl kh (s+t),pa]
    ring_nf
  induction walk with
  | start => exact ⟨lo,hi,by rw [p0,u0,v0]⟩
  | shift _ k a b ih =>
    exact ⟨a,b,by rw [ih.2.2,vp,va]⟩
  | drive _ s ih =>
    exact ⟨ih.1,ih.2.1,by rw [ih.2.2,up,step _ ih.1 ih.2.1,pa]⟩

/-- Every occupied grade has enough lower and upper neighbors.
Counting extreme grades costs one vacant direction per step. -/
theorem excursion_count (S F : Finset ℝ) (a b : ℕ) (ne : S.Nonempty)
    (lower : ∀ x ∈ S, ∀ i : ℕ, i ≤ a → x-i ∈ F)
    (upper : ∀ x ∈ S, ∀ i : ℕ, i ≤ b → x+i ∈ F) :
    S.card+a+b ≤ F.card := by
  classical
  let L := S.min' ne
  let H := S.max' ne
  have ls : L ∈ S := S.min'_mem ne
  have hs : H ∈ S := S.max'_mem ne
  have lh : L ≤ H := S.min'_le H hs
  let down := fun i : ℕ => L-((i:ℝ)+1)
  let up := fun i : ℕ => H+((i:ℝ)+1)
  let A := (Finset.range a).image down
  let B := (Finset.range b).image up
  have ac : A.card = a := by
    have inj : Function.Injective down := by
      intro i j e
      unfold down at e
      exact_mod_cast (show (i:ℝ) = j by linarith)
    unfold A
    rw [Finset.card_image_of_injective _ inj,Finset.card_range]
  have bc : B.card = b := by
    have inj : Function.Injective up := by
      intro i j e
      unfold up at e
      exact_mod_cast (show (i:ℝ) = j by linarith)
    unfold B
    rw [Finset.card_image_of_injective _ inj,Finset.card_range]
  have a1 : ∀ x ∈ A, x < L ∧ x ∈ F := by
    intro x hx
    obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp hx
    have e := lower L ls (i+1) (Finset.mem_range.mp hi)
    unfold down
    exact ⟨by linarith [Nat.cast_nonneg (α:=ℝ) i],by simpa using e⟩
  have b1 : ∀ x ∈ B, H < x ∧ x ∈ F := by
    intro x hx
    obtain ⟨i,hi,rfl⟩ := Finset.mem_image.mp hx
    have e := upper H hs (i+1) (Finset.mem_range.mp hi)
    unfold up
    exact ⟨by linarith [Nat.cast_nonneg (α:=ℝ) i],by simpa using e⟩
  have sa : Disjoint S A := Finset.disjoint_left.mpr fun x hx hy =>
    (a1 x hy).1.not_ge (S.min'_le x hx)
  have sb : Disjoint (S ∪ A) B := by
    apply Finset.disjoint_left.mpr
    intro x hx hy
    apply (b1 x hy).1.not_ge
    rcases Finset.mem_union.mp hx with t|t
    · exact S.le_max' x t
    · exact (a1 x t).1.le.trans lh
  have incl : S ∪ A ∪ B ⊆ F := by
    intro x hx
    rcases Finset.mem_union.mp hx with t|t
    · rcases Finset.mem_union.mp t with z|z
      · simpa using lower x z 0 (Nat.zero_le _)
      · exact (a1 x z).2
    · exact (b1 x t).2
  have h := Finset.card_le_card incl
  rwa [Finset.card_union_of_disjoint sb,Finset.card_union_of_disjoint sa,ac,bc] at h


/-- Witness threshold after the spectral leakage and first-harmonic
estimates. L bounds off-bin mass and e is the squared loop defect. -/
theorem seven_directions (r score bad L e : ℝ)
    (power : 0.9 ≤ r)
    (leak : L ≤ 0.000037)
    (loss : e ≤ 2*(1-0.99999))
    (shift : bad ≤ L + (Real.sqrt L + Real.sqrt e)^2)
    (path : score ≤ Real.sqrt (3/4)+2*Real.sqrt bad+bad)
    (expect : r ≤ score + Real.sqrt e) : False := by
  have l : Real.sqrt L ≤ 0.0061 := Real.sqrt_le_iff.mpr ⟨by norm_num,by linarith⟩
  have h : Real.sqrt e ≤ 0.0045 := Real.sqrt_le_iff.mpr ⟨by norm_num,by linarith⟩
  have t : (Real.sqrt L + Real.sqrt e)^2 ≤ (0.0106:ℝ)^2 := by
    apply pow_le_pow_left₀ (by positivity) (by linarith)
  have b : bad ≤ 0.00015 := by linarith
  have a : Real.sqrt bad ≤ 0.0123 := Real.sqrt_le_iff.mpr ⟨by norm_num,by linarith⟩
  have z : Real.sqrt (3/4) ≤ 0.867 := Real.sqrt_le_iff.mpr ⟨by norm_num,by norm_num⟩
  linarith

/-- A finite power test propagates algebraically through an annihilating
recurrence. The sequence can be a sum of the two finite spectra. -/
theorem recurrence_window {X : Type*} [AddCommGroup X] [Module ℂ X]
    (f : ℕ → X) (c : ℕ → ℂ) (n : ℕ)
    (rec : ∀ k : ℕ, f (k+n) = ∑ j ∈ Finset.range n, c j • f (k+j))
    (measured : ∀ i < n, f i = 0) : ∀ i, f i = 0 := by
  intro i
  induction i using Nat.strong_induction_on with
  | ind i ih =>
    by_cases lt : i < n
    · exact measured i lt
    obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le (Nat.le_of_not_gt lt)
    rw [hk,Nat.add_comm,rec]
    apply Finset.sum_eq_zero
    intro j hj
    have t := Finset.mem_range.mp hj
    rw [ih (k+j) (by omega),smul_zero]

end

#print axioms whole_blind
#print axioms full_visibility
#print axioms loop_phase
#print axioms fine_phase
#print axioms finite_scan
#print axioms determinant_join
#print axioms read_coefficient
#print axioms finite_tilt
#print axioms no_surplus
#print axioms measured_contact
#print axioms gibbs_tangent
#print axioms spectral_bound
#print axioms aggregate_cost
#print axioms response_obstruction
#print axioms packet_ratio
#print axioms parity_balance
#print axioms pulse_test
#print axioms scan_slip
#print axioms path_cost
#print axioms missing_weight
#print axioms visible_cost
#print axioms shifted_loss
#print axioms all_trips
#print axioms excursion_count
#print axioms seven_directions
#print axioms recurrence_window
end Record243
