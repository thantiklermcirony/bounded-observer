import Parts
import Turns

namespace Cuts
open Matrix
open scoped ComplexOrder
variable {D : ℕ}
abbrev Mat (d : ℕ) := Turns.Mat d

/-- The reverse word tests whether V reverses H. V need not be a midpoint. -/
theorem flip (H V : Mat D) (h : Turns.Axis H) (u : Vᴴ*V=1) (v : V*Vᴴ=1)
    (dark : ((1+H)*V*(1-H)*Vᴴ).trace=0) : H*V = -(V*H) := by
  let T := V*H*Vᴴ
  have z : Tᴴ = -T := by
    unfold T
    rw [conjTranspose_mul,conjTranspose_mul,conjTranspose_conjTranspose,
      h.skew,← mul_assoc,mul_neg,neg_mul]
  have q : T*T = -1 := by
    unfold T
    rw [mul_assoc (V*H) Vᴴ,← mul_assoc Vᴴ,← mul_assoc Vᴴ,u,one_mul,← mul_assoc,
      mul_assoc V H H,h.square,mul_neg_one,neg_mul,v]
  have a : T.trace = 0 := by
    unfold T
    rw [trace_mul_comm,← mul_assoc,u,one_mul,h.dark]
  have b : V*(1-H)*Vᴴ = 1-T := by
    rw [mul_sub,sub_mul,mul_one,v]
  rw [mul_assoc (1+H),mul_assoc (1+H), b] at dark
  rw [add_mul,one_mul,mul_sub,mul_one,trace_add,trace_sub,trace_sub,h.dark,a] at dark
  have eq : H+T=0 := by
    rw [← trace_conjTranspose_mul_self_eq_zero_iff,conjTranspose_add,h.skew,z,
      add_mul,mul_add,mul_add,neg_mul,neg_mul,neg_mul,neg_mul,h.square,q,
      trace_add,trace_add,trace_add]
    simp only [trace_neg,trace_mul_comm T H]
    linear_combination 2*dark
  have w : T*V=V*H := by unfold T; rw [mul_assoc,u,mul_one]
  rw [← w,eq_neg_of_add_eq_zero_left eq,neg_mul]

noncomputable def side (H : Mat D) : Mat D := (2:ℂ)⁻¹ • (1 + Complex.I • H)

theorem sideSquare (H : Mat D) (h : Turns.Axis H) : side H * side H = side H := by
  have eq : (Complex.I • H)*(Complex.I • H) = 1 := by
    rw [smul_mul_assoc,mul_smul_comm,← mul_smul,Complex.I_mul_I,h.square,neg_smul,
      one_smul,neg_neg]
  unfold side
  rw [smul_mul_assoc,mul_smul_comm,add_mul,one_mul,mul_add,mul_one,eq,
    show 1 + Complex.I • H + (Complex.I • H + 1) =
      (1 + Complex.I • H) + (1 + Complex.I • H) by abel,
    ← two_smul ℂ, ← mul_smul (2:ℂ)⁻¹ 2,inv_mul_cancel₀ (by norm_num),one_smul]

theorem sideComm (H V : Mat D) (c : H*V=V*H) : side H * V = V * side H := by
  unfold side
  rw [smul_mul_assoc,mul_smul_comm,add_mul,mul_add,one_mul,mul_one,smul_mul_assoc,
    mul_smul_comm,c]

theorem halfTrace (P H V : Mat D) (c : P*V=V*P) (rev : H*V= -(V*H))
    (u : Vᴴ*V=1) (v : V*Vᴴ=1) :
    P.trace = 2 * (P*side H).trace := by
  have neg : (P*H).trace = -(P*H).trace := by
    calc
      _ = (Vᴴ*(P*H*V)).trace := by
        rw [trace_mul_comm Vᴴ,mul_assoc (P*H),v,mul_one]
      _ = _ := by
        rw [mul_assoc P H,rev,mul_neg,← mul_assoc P V,c,mul_neg,← mul_assoc,
          ← mul_assoc,u,one_mul,trace_neg]
  have z : (P*H).trace = 0 := by linear_combination neg / 2
  unfold side
  rw [mul_smul_comm,mul_add,mul_one,mul_smul_comm,trace_smul,trace_add,trace_smul,z,
    smul_zero,add_zero,smul_eq_mul,← mul_assoc,mul_inv_cancel₀ (by norm_num),one_mul]

theorem keep (H V : Mat D) (h : Turns.Axis H) (u : Vᴴ*V=1) (v : V*Vᴴ=1)
    (dark : ((1+H)*V*(1+H)*Vᴴ).trace=0) : H*V = V*H := by
  let T := V*H*Vᴴ
  have z : Tᴴ = -T := by
    unfold T
    rw [conjTranspose_mul,conjTranspose_mul,conjTranspose_conjTranspose,
      h.skew,← mul_assoc,mul_neg,neg_mul]
  have q : T*T = -1 := by
    unfold T
    rw [mul_assoc (V*H) Vᴴ,← mul_assoc Vᴴ,← mul_assoc Vᴴ,u,one_mul,← mul_assoc,
      mul_assoc V H H,h.square,mul_neg_one,neg_mul,v]
  have a : T.trace = 0 := by
    unfold T
    rw [trace_mul_comm,← mul_assoc,u,one_mul,h.dark]
  have b : V*(1+H)*Vᴴ = 1+T := by
    rw [mul_add,add_mul,mul_one,v]
  rw [mul_assoc (1+H),mul_assoc (1+H), b] at dark
  rw [add_mul,one_mul,mul_add,mul_one,trace_add,trace_add,trace_add,h.dark,a] at dark
  have eq : H-T=0 := by
    rw [← trace_conjTranspose_mul_self_eq_zero_iff,conjTranspose_sub,h.skew,z,
      sub_mul,mul_sub,mul_sub,neg_mul,neg_mul,neg_mul,neg_mul,h.square,q,
      trace_sub,trace_sub,trace_sub]
    simp only [trace_neg,trace_mul_comm T H]
    linear_combination 2*dark
  have w : T*V=V*H := by unfold T; rw [mul_assoc,u,mul_one]
  rw [← w,sub_eq_zero.mp eq]


theorem transfer (A V : Mat D) (s : ℂ) (h : Turns.Axis (s • A - 1))
    (u : Vᴴ*V=1) (v : V*Vᴴ=1) :
    let H := s • A - 1
    ((A*V*Aᴴ*Vᴴ).trace = 0 → H*V = -(V*H)) ∧
    ((A*V*A*Vᴴ).trace = 0 → H*V = V*H) := by
  have p : 1+(s • A - 1)=s • A := by abel
  have r : 1-(s • A-1)=star s • Aᴴ := by
    calc
      _ = (1+(s • A-1))ᴴ := by rw [conjTranspose_add,conjTranspose_one,h.skew]; abel
      _ = _ := by rw [p,conjTranspose_smul]
  constructor
  · intro z
    apply flip _ _ h u v
    rw [p,r]
    simp only [smul_mul_assoc,mul_smul_comm,trace_smul,z,smul_zero]
  · intro z
    apply keep _ _ h u v
    rw [p]
    simp only [smul_mul_assoc,mul_smul_comm,trace_smul,z,smul_zero]

theorem join (P H A : Mat D) (p : P*A=A*P) (c : H*A=A*H) :
    P*side H*A = A*(P*side H) := by
  rw [mul_assoc,sideComm H A c,← mul_assoc,p,mul_assoc]

/-- The flip for a later split may scramble all untested questions. -/
theorem divide (n : ℕ) (H V : ℕ → Mat D) (P : Mat D)
    (proj : P*P=P)
    (each : ∀ i, i<n → Turns.Axis (H i) ∧
      (V i)ᴴ*V i=1 ∧ V i*(V i)ᴴ=1 ∧ H i*V i= -(V i*H i))
    (earlier : ∀ i j, i<j → j<n → H j*H i=H i*H j ∧ H j*V i=V i*H j)
    (respect : ∀ i, i<n → P*H i=H i*P ∧ P*V i=V i*P) :
    ∃ k : ℕ, P.trace = 2^n * (k:ℂ) := by
  induction n generalizing P with
  | zero =>
    obtain ⟨k,t⟩ := Parts.whole P proj
    exact ⟨k,by rw [pow_zero,one_mul,t]⟩
  | succ n ih =>
    obtain ⟨a,u,v,b⟩ := each n (Nat.lt_succ_self _)
    obtain ⟨ch,cv⟩ := respect n (Nat.lt_succ_self _)
    have e : P*side (H n)*(P*side (H n)) = P*side (H n) := by
      rw [mul_assoc P,← mul_assoc (side _),sideComm _ _ ch.symm,mul_assoc (P),
        sideSquare _ a,← mul_assoc,proj]
    obtain ⟨k,t⟩ := ih (P*side (H n)) e
      (fun i hi => each i (Nat.lt_succ_of_lt hi))
      (fun i j ij hj => earlier i j ij (Nat.lt_succ_of_lt hj))
      (fun i hi => by
        obtain ⟨x,y⟩ := earlier i n hi (Nat.lt_succ_self _)
        obtain ⟨r,s⟩ := respect i (Nat.lt_succ_of_lt hi)
        exact ⟨join _ _ _ r x,join _ _ _ s y⟩)
    refine ⟨k,?_⟩
    rw [halfTrace P (H n) (V n) cv b u v,t,pow_succ]
    ring

end Cuts
#print axioms Cuts.flip
#print axioms Cuts.sideSquare
#print axioms Cuts.sideComm
#print axioms Cuts.halfTrace
#print axioms Cuts.keep
#print axioms Cuts.transfer
#print axioms Cuts.join
#print axioms Cuts.divide
