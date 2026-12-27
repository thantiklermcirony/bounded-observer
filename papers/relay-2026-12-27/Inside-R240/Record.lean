import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace Record240
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


/- D is increasing from the axial capacity inequality. V*D is
   decreasing from the metric cone inequality. They must vanish. -/

theorem squeeze_zero {I : Set ℝ} {V D : ℝ → ℝ}
    (h0 : 0 ∈ I) (hV : ∀ t ∈ I, 0 < V t) (hd : D 0 = 0)
    (up : MonotoneOn D I) (down : AntitoneOn (fun t => V t * D t) I)
    (t : ℝ) (ht : t ∈ I) : D t = 0 := by
  have pos := hV t ht
  rcases le_total t 0 with h|h
  · have l := down ht h0 h
    change V 0 * D 0 ≤ V t * D t at l
    rw [hd,mul_zero] at l
    exact le_antisymm ((up ht h0 h).trans_eq hd) (nonneg_of_mul_nonneg_right l pos)
  · have r := down h0 ht h
    change V t * D t ≤ V 0 * D 0 at r
    rw [hd,mul_zero] at r
    exact le_antisymm (nonpos_of_mul_nonpos_right r pos) (hd ▸ up h0 ht h)

theorem square_root_selection (I : Set ℝ) (conv : Convex ℝ I)
    (T : ℝ) (hT : 0 < T) (V d dd : ℝ → ℝ)
    (h0 : 0 ∈ I) (cut : ∀ t ∈ I, t < T) (pos : ∀ t ∈ I, 0 < V t)
    (base : V 0 = T) (slope : d 0 = -(1/2))
    (dv : ∀ t ∈ I, HasDerivAt V (d t) t)
    (ddv : ∀ t ∈ I, HasDerivAt d (dd t) t)
    (causal : ∀ t ∈ I, d t ^ 2 + V t * dd t ≤ 0)
    (capacity : ∀ t ∈ I, d t ≤ 2*(T-t)*dd t)
    (x : ℝ) (hx : x ∈ I) :
    V x = Real.sqrt (T*(T-x)) := by
  let D : ℝ → ℝ := fun t => V t + 2*(T-t)*d t
  have hd0 : D 0 = 0 := by dsimp [D]; rw [base,slope]; ring
  have derD : ∀ t ∈ I, HasDerivAt D (2*(T-t)*dd t - d t) t := by
    intro t ht
    apply ((dv t ht).add ((((hasDerivAt_id' t).const_sub T).const_mul 2).mul
      (ddv t ht))).congr_deriv
    ring
  have up : MonotoneOn D I := by
    apply monotoneOn_of_deriv_nonneg conv
    · exact fun t ht => (derD t ht).continuousAt.continuousWithinAt
    · exact fun t ht => (derD t (interior_subset ht)).differentiableAt.differentiableWithinAt
    · intro t ht
      rw [(derD t (interior_subset ht)).deriv]
      exact sub_nonneg.mpr (capacity t (interior_subset ht))
  have derW : ∀ t ∈ I, HasDerivAt (fun t => V t * D t)
      (2*(T-t)*(d t^2 + V t*dd t)) t := by
    intro t ht
    apply ((dv t ht).mul (derD t ht)).congr_deriv
    dsimp [D]
    ring
  have down : AntitoneOn (fun t => V t * D t) I := by
    apply antitoneOn_of_deriv_nonpos conv
    · exact fun t ht => (derW t ht).continuousAt.continuousWithinAt
    · exact fun t ht => (derW t (interior_subset ht)).differentiableAt.differentiableWithinAt
    · intro t ht
      have hi := interior_subset ht
      rw [(derW t hi).deriv]
      exact mul_nonpos_of_nonneg_of_nonpos (mul_nonneg (by norm_num)
        (sub_nonneg.mpr (cut t hi).le)) (causal t hi)
  have vanish := squeeze_zero h0 pos hd0 up down
  let R := fun t => V t * V t / (T-t)
  have derR : ∀ t ∈ I, HasDerivAt R 0 t := by
    intro t ht
    have hu := vanish t ht
    dsimp [D] at hu
    apply (((dv t ht).mul (dv t ht)).div ((hasDerivAt_id' t).const_sub T)
      (sub_ne_zero.mpr (cut t ht).ne')).congr_deriv
    apply div_eq_zero_iff.mpr
    left
    simp only [Pi.mul_apply]
    linear_combination V t * hu
  have hc : ContinuousOn R I := fun t ht => (derR t ht).continuousAt.continuousWithinAt
  have hdiff : DifferentiableOn ℝ R (interior I) := fun t ht =>
    (derR t (interior_subset ht)).differentiableAt.differentiableWithinAt
  have hmono : MonotoneOn R I := monotoneOn_of_deriv_nonneg conv hc hdiff
    (fun t ht => (derR t (interior_subset ht)).deriv.ge)
  have hanti : AntitoneOn R I := antitoneOn_of_deriv_nonpos conv hc hdiff
    (fun t ht => (derR t (interior_subset ht)).deriv.le)
  have rh : R x = R 0 := by
    rcases le_total x 0 with h|h
    · exact le_antisymm (hmono hx h0 h) (hanti hx h0 h)
    · exact le_antisymm (hanti h0 hx h) (hmono h0 hx h)
  dsimp [R] at rh
  rw [base,sub_zero,mul_div_cancel_right₀ _ hT.ne'] at rh
  have he := (div_eq_iff (sub_ne_zero.mpr (cut x hx).ne')).mp rh
  rw [← he, ← sq, Real.sqrt_sq (pos x hx).le]


/-- The quadratic test on polarizations implies the curvature bound.
    No division by derivatives is needed. -/
theorem null_to_concave (v d j : ℝ) (hv : 0 < v)
    (null : ∀ u w : ℝ, 0 ≤ v*u^2 - 4*d*u*w - 4*j*w^2) :
    d^2+v*j ≤ 0 := by
  specialize null (2*d) v
  apply nonpos_of_mul_nonpos_right _ hv
  linarith

theorem negative_second (v d j : ℝ) (hv : 0 < v)
    (hd : d < 0) (hc : d^2+v*j ≤ 0) : j < 0 := by
  by_contra! h
  linarith [mul_nonneg hv.le h, sq_pos_of_ne_zero hd.ne]

/-- Extend the axial test from strictly subcritical loads to the boundary. -/
theorem endpoint_capacity (x T d j : ℝ) (hT : 0 < T)
    (hx : x < T) (hj : j < 0)
    (subcritical : ∀ E : ℝ, 0 ≤ E → x ≤ E → E < T → d < 2*(E-x)*j) :
    d ≤ 2*(T-x)*j := by
  by_contra! h
  have lower : (d+2*x*j)/(2*j) < T := by
    apply (div_lt_iff_of_neg (by linarith : 2*j < 0)).mpr
    linarith
  obtain ⟨y,hy,hyT⟩ := exists_between
    (max_lt (max_lt hT hx) lower)
  obtain ⟨hh,hl⟩ := max_lt_iff.mp hy
  obtain ⟨hy0,hyx⟩ := max_lt_iff.mp hh
  have gap := (div_lt_iff_of_neg (by linarith : 2*j < 0)).mp hl
  linarith [subcritical y hy0.le hyx.le hyT]

/-- From all null polarization tests and all strictly subcritical
    balanced axial tests to one response function on the entire interval. -/
theorem response_from_wave_tests (I : Set ℝ) (conv : Convex ℝ I)
    (T : ℝ) (hT : 0 < T) (V d dd : ℝ → ℝ)
    (h0 : 0 ∈ I) (cut : ∀ t ∈ I, t < T) (pos : ∀ t ∈ I, 0 < V t)
    (neg : ∀ t ∈ I, d t < 0) (base : V 0 = T) (slope : d 0 = -(1/2))
    (dv : ∀ t ∈ I, HasDerivAt V (d t) t)
    (ddv : ∀ t ∈ I, HasDerivAt d (dd t) t)
    (null : ∀ t ∈ I, ∀ u w : ℝ, 0 ≤ V t*u^2-4*d t*u*w-4*dd t*w^2)
    (axial : ∀ t ∈ I, ∀ E : ℝ, 0 ≤ E → t ≤ E → E < T → d t < 2*(E-t)*dd t) :
    ∀ x ∈ I, V x = Real.sqrt (T*(T-x)) := by
  have hc : ∀ t ∈ I, d t^2 + V t * dd t ≤ 0 :=
    fun t ht => null_to_concave _ _ _ (pos t ht) (null t ht)
  have hs : ∀ t ∈ I, d t ≤ 2*(T-t)*dd t :=
    fun t ht => endpoint_capacity _ _ _ _ hT (cut t ht)
      (negative_second _ _ _ (pos t ht) (neg t ht) (hc t ht)) (axial t ht)
  exact square_root_selection I conv T hT V d dd h0 cut pos base slope dv ddv hc hs

theorem load_ceiling (T j : ℝ) (ht : 0 < T) (hj : j < 0)
    (null : ∀ u w : ℝ, 0 ≤ T*u^2 - 4*(-(1/2))*u*w - 4*j*w^2) :
    1/(-4*j) ≤ T := by
  have h := null_to_concave T (-(1/2)) j ht null
  apply (div_le_iff₀ (by linarith : 0 < -4*j)).mpr
  linarith

theorem square_null (T v d j : ℝ) (h : 0 < v)
    (hd : 2*v*d = -T) (hj : 4*v^3*j = -T^2)
    (u w : ℝ) : 0 ≤ v*u^2-4*d*u*w-4*j*w^2 := by
  have h1 : d^2 + v*j = 0 := by
    apply mul_left_cancel₀ (show (4:ℝ)*v^2 ≠ 0 by positivity)
    nlinarith only [congrArg (fun x : ℝ => x^2) hd,hj]
  apply nonneg_of_mul_nonneg_right _ h
  nlinarith only [sq_nonneg (v*u-2*d*w),congrArg (fun x : ℝ => x*w^2) h1]


theorem square_axial (T q E v d j : ℝ) (hT : 0 < T) (he : E < T)
    (hv : 0 < v) (hs : v^2 = T*(T-q))
    (hd : 2*v*d = -T) (hj : 4*v^3*j = -T^2) :
    d < 2*(E-q)*j := by
  have key : 4*v^3*(2*(E-q)*j - d) = 2*T^2*(T-E) := by
    linear_combination 2*(E-q)*hj - 2*v^2*hd + 2*T*hs
  have hp : 0 < 2*T^2*(T-E) := by have := sub_pos.mpr he; positivity
  apply sub_pos.mp
  exact pos_of_mul_pos_right (key ▸ hp : 0 < 4*v^3*(2*(E-q)*j-d)) (by positivity)

theorem area_variation (p q x y r l : ℝ) :
    (1 + 2*r*(p*x+q*y) + r^2*((p*x+q*y)^2-(l+p^2+q^2)*(x^2+y^2))) =
    (1+2*r*x*p-r^2*l*x^2)*(1+2*r*y*q-r^2*l*y^2) -
      (r*(p*y+q*x)-r^2*l*x*y)^2 := by ring

theorem null_squares (p q x y w V d j : ℝ) (hv : V ≠ 0) :
    V*(p^2+q^2)*(x^2+y^2)-4*d*(p*x+q*y)*w-4*j*w^2 =
    V*(p*y-q*x)^2 + V*(p*x+q*y - 2*d*w/V)^2 - 4*(d^2+V*j)*w^2/V := by
  field_simp
  ring

theorem oblique_maximum (x m b : ℝ) (hm : 0 < m) (hb : 0 < b)
    (hx : 0 ≤ x) (hu : x ≤ 1) :
    x*(1+b*(1-x)/(m+b*x)) ≤ 1 := by
  have h : 0 < m+b*x := by positivity
  field_simp
  nlinarith

theorem spatial_gap (T E Z x m b : ℝ) (hT : E < T)
    (hz : 0 ≤ Z) (hm : 0 < m) (hb : 0 < b) (hx : 0 ≤ x) (hu : x ≤ 1) :
    Z*x*(1+b*(1-x)/(m+b*x)) < T-E+Z := by
  linarith [mul_le_mul_of_nonneg_left (oblique_maximum x m b hm hb hx hu) hz]

theorem balanced_frame_minimum (p q : ℝ) : 2*|p*q| ≤ p^2 + q^2 := by
  rw [abs_mul]
  nlinarith [sq_nonneg (|p|-|q|),sq_abs p,sq_abs q]

theorem factorization (h j B l g p q : ℝ) :
    let A := h*l + B*(p^2+q^2)
    let C := j*l + B*(p^2+q^2)
    A*C*(l+B*g^2) - A*(B*q*g)^2 - C*(B*p*g)^2 =
    l*(A*C+B*g^2*(h*j*l+B*(h*p^2+j*q^2))) := by
  dsimp
  ring

theorem equal_load (E T : ℝ) (h : E < T) (he : 0 ≤ E) :
    0 < (T-E)/(T+E) ∧ (T-E)/(T+E) ≤ 1 := by
  have hs : 0 < T+E := by linarith
  exact ⟨div_pos (sub_pos.mpr h) hs,(div_le_iff₀ hs).mpr (by linarith)⟩

theorem pressure_test (B T S L a : ℝ) (hB : 0 < B) (hT : 0 < T)
    (ha : 0 < a) :
    let R := a*L^2+B*T
    let d := a*L^2/R
    let C := B*S
    (1-d)*R = B*T ∧ ((1-d)*R-C)/((1-d)*R+C) = (T-S)/(T+S) := by
  dsimp
  have hm : 0 < a*L^2+B*T := by positivity
  have H : (1-a*L^2/(a*L^2+B*T))*(a*L^2+B*T) = B*T := by field_simp; ring
  refine ⟨H,?_⟩
  rw [H,← mul_sub,← mul_add]
  exact mul_div_mul_left _ _ hB.ne'

theorem mixed_modes (x d m : ℝ) :
    (x-d)*((1+m)*x-1)-(1-d)*m*x = (x-1)*((1+m)*x-d) := by ring

theorem root_product (d m x y : ℝ) (hm : 0 ≤ m)
    (hp : (1+m)*(x*y)=d) :
    2*x*y=d*(1+(1-m)/(1+m)) := by
  have hm1 : 0 < 1+m := by positivity
  field_simp
  linarith

theorem speed_margin (T S v : ℝ) (hT : 0 < T) (hs : 0 ≤ S)
    (h : v^2 ≤ (T-S)/(T+S)) :
    S ≤ (1-v^2)/(1+v^2)*T := by
  have a := (le_div_iff₀ (by positivity : 0 < T+S)).mp h
  rw [div_mul_eq_mul_div]
  apply (le_div_iff₀ (by positivity : 0 < 1+v^2)).mpr
  linarith

theorem corner_change (e D L r T a : ℝ)
    (ht : 0 < T) (hr : 0 < r) (ha : 0 ≤ a)
    (cap : L ≤ r*T*e) (stress : (T+a)*e ≤ D) :
    (1+a/T)*L/r ≤ D := by
  apply (div_le_iff₀ hr).mpr
  have key := mul_le_mul_of_nonneg_left cap (show 0 ≤ T+a by linarith)
  have kk := mul_le_mul_of_nonneg_left stress (show 0 ≤ r*T by positivity)
  field_simp
  linarith

theorem four_corners (a b c d : ℝ) (hb : b^2=1) (hc : c^2=1) :
    (a*b)*(c*b)*(c*d)=a*d := by
  calc
    _ = a*d*b^2*c^2 := by ring
    _ = _ := by rw [hb,hc]; ring

theorem toggle_average (a b : ℝ) :
    (Real.cos (a+b)+Real.cos (a-b))/2=Real.cos a * Real.cos b := by
  rw [Real.cos_add,Real.cos_sub]
  ring

theorem focus_rearranged (I J P u L F e : ℝ)
    (hi : 0 < I) (hu : u ≠ 0)
    (cost : (P^2/2+2*e*u^2)/I + L^2/J ≤ F) :
    e ≤ (I*(F-L^2/J)-P^2/2)/(2*u^2) := by
  have h := (div_le_iff₀ hi).mp (le_sub_iff_add_le.mpr cost)
  apply (le_div_iff₀ (by positivity : 0 < 2*u^2)).mpr
  linarith

theorem early_exclusion (I F : ℝ)
    (hi : 0 ≤ I) (hi2 : I ≤ 1/4)
    (hf : F ≤ 1.0375*(0.08^2/2+0.2^2*1.02)/4+0.000001) :
    (I*F-0.02^2/2)/(2*0.05^2) < 0.531 := by
  have h := mul_le_mul_of_nonneg_left hf hi
  norm_num at h ⊢
  linarith


theorem interval_minimum (I : Set ℝ) (conv : Convex ℝ I)
    (h0 : 0 ∈ I) (F D : ℝ → ℝ) (der : ∀ x ∈ I, HasDerivAt F (D x) x)
    (left : ∀ x ∈ I, x ≤ 0 → D x ≤ 0)
    (right : ∀ x ∈ I, 0 ≤ x → 0 ≤ D x)
    (x : ℝ) (hx : x ∈ I) : F 0 ≤ F x := by
  rcases le_total x 0 with h|h
  · have down : AntitoneOn F (I ∩ Set.Iic 0) := by
      apply antitoneOn_of_deriv_nonpos (conv.inter (convex_Iic 0))
      · exact fun t ht => (der t ht.1).continuousAt.continuousWithinAt
      · exact fun t ht => (der t (interior_subset ht).1).differentiableAt.differentiableWithinAt
      · intro t ht
        have hi := interior_subset ht
        rw [(der t hi.1).deriv]
        exact left t hi.1 hi.2
    exact down ⟨hx,h⟩ ⟨h0,by simp⟩ h
  · have up : MonotoneOn F (I ∩ Set.Ici 0) := by
      apply monotoneOn_of_deriv_nonneg (conv.inter (convex_Ici 0))
      · exact fun t ht => (der t ht.1).continuousAt.continuousWithinAt
      · exact fun t ht => (der t (interior_subset ht).1).differentiableAt.differentiableWithinAt
      · intro t ht
        have hi := interior_subset ht
        rw [(der t hi.1).deriv]
        exact right t hi.1 hi.2
    exact up ⟨h0,by simp⟩ ⟨hx,h⟩ h

theorem reduced_capacity_lower (I : Set ℝ) (conv : Convex ℝ I)
    (T L : ℝ) (hl : 0 < L) (V d dd : ℝ → ℝ)
    (h0 : 0 ∈ I) (cut : ∀ t ∈ I, t < L)
    (base : V 0 = T) (slope : d 0 = -(1/2))
    (dv : ∀ t ∈ I, HasDerivAt V (d t) t)
    (ddv : ∀ t ∈ I, HasDerivAt d (dd t) t)
    (capacity : ∀ t ∈ I, d t ≤ 2*(L-t)*dd t)
    (x : ℝ) (hx : x ∈ I) :
    T-L+Real.sqrt (L*(L-x)) ≤ V x := by
  let s := fun t : ℝ => Real.sqrt (L-t)
  have sp : ∀ t ∈ I, 0 < s t := fun t ht => Real.sqrt_pos_of_pos (sub_pos.mpr (cut t ht))
  have derS : ∀ t ∈ I, HasDerivAt s (-1/(2*s t)) t :=
    fun t ht => ((hasDerivAt_id' t).const_sub L).sqrt (sub_ne_zero.mpr (cut t ht).ne')
  let G := fun t => d t * s t
  have derG : ∀ t ∈ I, HasDerivAt G (dd t * s t + d t * (-1/(2*s t))) t :=
    fun t ht => (ddv t ht).mul (derS t ht)
  have up : MonotoneOn G I := by
    apply monotoneOn_of_deriv_nonneg conv
    · exact fun t ht => (derG t ht).continuousAt.continuousWithinAt
    · exact fun t ht => (derG t (interior_subset ht)).differentiableAt.differentiableWithinAt
    · intro t ht
      have hi := interior_subset ht
      have hp := sp t hi
      have sq : s t ^ 2 = L-t := Real.sq_sqrt (sub_nonneg.mpr (cut t hi).le)
      rw [(derG t hi).deriv]
      field_simp
      nlinarith only [capacity t hi,congrArg (fun a => a*dd t) sq]
  let F := fun t => V t - Real.sqrt L * s t
  let A := fun t => d t - Real.sqrt L * (-1/(2*s t))
  have derF : ∀ t ∈ I, HasDerivAt F (A t) t :=
    fun t ht => (dv t ht).sub ((derS t ht).const_mul _)
  have start : G 0 = -(1/2)*Real.sqrt L := by simp [G,s,slope]
  have left : ∀ t ∈ I, t ≤ 0 → A t ≤ 0 := by
    intro t ht lt
    have hp := sp t ht
    have hm := up ht h0 lt
    rw [start] at hm
    dsimp [A]
    field_simp
    dsimp [G] at hm
    linarith
  have right : ∀ t ∈ I, 0 ≤ t → 0 ≤ A t := by
    intro t ht lt
    have hp := sp t ht
    have hm := up h0 ht lt
    rw [start] at hm
    dsimp [A]
    field_simp
    dsimp [G] at hm
    linarith
  have h := interval_minimum I conv h0 F A derF left right x hx
  dsimp [F,s] at h
  rw [sub_zero,base,Real.mul_self_sqrt hl.le] at h
  rw [Real.sqrt_mul hl.le]
  linarith


theorem response_upper (I : Set ℝ) (conv : Convex ℝ I)
    (T : ℝ) (V d dd : ℝ → ℝ)
    (h0 : 0 ∈ I) (pos : ∀ t ∈ I, 0 < V t)
    (base : V 0 = T) (slope : d 0 = -(1/2))
    (dv : ∀ t ∈ I, HasDerivAt V (d t) t)
    (ddv : ∀ t ∈ I, HasDerivAt d (dd t) t)
    (causal : ∀ t ∈ I, d t^2 + V t * dd t ≤ 0)
    (x : ℝ) (hx : x ∈ I) :
    V x ≤ Real.sqrt (T*(T-x)) := by
  let G := fun t => V t * d t
  have derG : ∀ t ∈ I, HasDerivAt G (d t * d t + V t * dd t) t :=
    fun t ht => (dv t ht).mul (ddv t ht)
  have down : AntitoneOn G I := by
    apply antitoneOn_of_deriv_nonpos conv
    · exact fun t ht => (derG t ht).continuousAt.continuousWithinAt
    · exact fun t ht => (derG t (interior_subset ht)).differentiableAt.differentiableWithinAt
    · intro t ht
      have hi := interior_subset ht
      rw [(derG t hi).deriv, ← sq]
      exact causal t hi
  let F := fun t => T*(T-t) - V t * V t
  let D := fun t => T*(-1) - (d t * V t + V t * d t)
  have derF : ∀ t ∈ I, HasDerivAt F (D t) t :=
    fun t ht => (((hasDerivAt_id' t).const_sub T).const_mul T).sub ((dv t ht).mul (dv t ht))
  have left : ∀ t ∈ I, t ≤ 0 → D t ≤ 0 := by
    intro t ht lt
    have m := down ht h0 lt
    dsimp [G] at m
    rw [base,slope] at m
    unfold D
    linarith
  have right : ∀ t ∈ I, 0 ≤ t → 0 ≤ D t := by
    intro t ht lt
    have m := down h0 ht lt
    dsimp [G] at m
    rw [base,slope] at m
    unfold D
    linarith
  have h := interval_minimum I conv h0 F D derF left right x hx
  dsimp [F] at h
  rw [base] at h
  have hh : V x ^ 2 ≤ T*(T-x) := by linarith
  simpa only [Real.sqrt_sq (pos x hx).le] using Real.sqrt_le_sqrt hh

theorem near_selection_from_tests (I : Set ℝ) (conv : Convex ℝ I)
    (T L : ℝ) (hl : 0 < L) (V d dd : ℝ → ℝ)
    (h0 : 0 ∈ I) (cut : ∀ t ∈ I, t < L) (pos : ∀ t ∈ I, 0 < V t)
    (neg : ∀ t ∈ I, d t < 0) (base : V 0 = T) (slope : d 0 = -(1/2))
    (dv : ∀ t ∈ I, HasDerivAt V (d t) t)
    (ddv : ∀ t ∈ I, HasDerivAt d (dd t) t)
    (null : ∀ t ∈ I, ∀ u w : ℝ, 0 ≤ V t*u^2-4*d t*u*w-4*dd t*w^2)
    (axial : ∀ t ∈ I, ∀ E : ℝ, 0 ≤ E → t ≤ E → E < L → d t < 2*(E-t)*dd t) :
    ∀ x ∈ I, T-L+Real.sqrt (L*(L-x)) ≤ V x ∧ V x ≤ Real.sqrt (T*(T-x)) := by
  have hc : ∀ t ∈ I, d t^2 + V t * dd t ≤ 0 :=
    fun t ht => null_to_concave _ _ _ (pos t ht) (null t ht)
  have hs : ∀ t ∈ I, d t ≤ 2*(L-t)*dd t :=
    fun t ht => endpoint_capacity _ _ _ _ hl (cut t ht)
      (negative_second _ _ _ (pos t ht) (neg t ht) (hc t ht)) (axial t ht)
  intro x hx
  exact ⟨reduced_capacity_lower I conv T L hl V d dd h0 cut base slope dv ddv hs x hx,
         response_upper I conv T V d dd h0 pos base slope dv ddv hc x hx⟩

end

#print axioms squeeze_zero
#print axioms square_root_selection
#print axioms null_to_concave
#print axioms negative_second
#print axioms endpoint_capacity
#print axioms response_from_wave_tests
#print axioms load_ceiling
#print axioms square_null
#print axioms square_axial
#print axioms area_variation
#print axioms null_squares
#print axioms oblique_maximum
#print axioms spatial_gap
#print axioms balanced_frame_minimum
#print axioms factorization
#print axioms equal_load
#print axioms pressure_test
#print axioms mixed_modes
#print axioms root_product
#print axioms speed_margin
#print axioms corner_change
#print axioms four_corners
#print axioms toggle_average
#print axioms focus_rearranged
#print axioms early_exclusion
#print axioms interval_minimum
#print axioms reduced_capacity_lower
#print axioms response_upper
#print axioms near_selection_from_tests
end Record240
