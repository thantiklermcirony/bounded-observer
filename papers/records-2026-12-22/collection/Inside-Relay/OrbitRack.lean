import RefTable
noncomputable section
open Real FiniteBill ClockFrame ReadingTime BlankCost BandEdge Rack NodeAverage RefTable
open scoped InnerProductSpace
namespace OrbitRack

variable {ι Y : Type*} [Fintype ι] [Fintype Y] [DecidableEq ι] [DecidableEq Y]
  {K h R n : ℕ}

def fair (ι : Type*) [Fintype ι] (_ : ι) := 1 / (Fintype.card ι:ℝ)

variable (e : (ι × Y × Fin K) ≃ Fin n) (y : Y) (t W : ℝ)

omit [DecidableEq ι] in
theorem split (i : ι) (l : Fin K) :
    cost (bath e y t W) (e (i,y,l)) =
      (shift K (Fintype.card Y) (Fintype.card ι) t W - LapPrice.price K t) +
      cost (Attainment.p K t) l := by
  rw [logged,active,cost,Attainment.p,log_exp]
  ring

theorem orbit (i : ι) (m : ℕ) :
    roll (cost (bath e y t W)) t (frame e y) m i =
    phase m t (shift K (Fintype.card Y) (Fintype.card ι) t W - LapPrice.price K t) •
      lift e y i (roll (cost (Attainment.p K t)) t (Attainment.X K) m ()) := by
  ext j
  obtain ⟨⟨a,z,l⟩,rfl⟩ := e.surjective j
  simp only [roll,frame,WithLp.ofLp_toLp,atCell,PiLp.smul_apply,smul_eq_mul]
  split
  · next u =>
      obtain ⟨rfl,rfl⟩ := u
      rw [split]
      unfold phase
      push_cast
      rw [mul_add,Complex.exp_add]
      ring
  · simp

theorem cross (i j : ι) (a b : ℕ)
    (s : ⟪roll (cost (Attainment.p K t)) t (Attainment.X K) a (),
      roll (cost (Attainment.p K t)) t (Attainment.X K) b ()⟫_ℂ = 0) :
    ⟪roll (cost (bath e y t W)) t (frame e y) a i,
      roll (cost (bath e y t W)) t (frame e y) b j⟫_ℂ = 0 := by
  rw [orbit,orbit,inner_smul_left,inner_smul_right,dots,s]
  simp

theorem start (hk : 0 < K) (ht : 0 < t) : Orthonormal ℂ (frame e y) := by
  have a := (Attainment.single hk ht).1.read.start
  rw [ClockFrame.start] at a
  apply orthonormal_iff_ite.mpr
  intro i j
  rw [frame,frame,dots,orthonormal_iff_ite.mp a]
  simp

variable (d : (ι × Y × Fin (h*R)) ≃ Fin n) [Nonempty ι]

theorem clock (hh : 0 < h) (hr : 0 < R) (ht : 0 < t) :
    Device (bath d y t W) (frame d y) (fair ι) h R t := by
  have k := Nat.mul_pos hh hr
  have u := (Attainment.device hh hr ht).read
  have r : 0 < (Fintype.card ι:ℝ) := by exact_mod_cast Fintype.card_pos
  refine ⟨fun j => exp_pos _,normalized d y t W k ht,fun i => by unfold fair; positivity,
    ?_,ht,hh,hr,?_,invariant _ _ _,?_,?_⟩
  · simp [fair,r.ne']
  · rw [ClockFrame.start]
    exact start d y t k ht
  · exact fun a b diff i j => cross d y t W i j a b (u.phase _ _ diff () ())
  · exact fun a b diff i j => cross d y t W i j _ _ (u.record a b diff () ())

omit [DecidableEq ι] [DecidableEq Y] [Nonempty ι] in
theorem size (e : (ι × Y × Fin (h*R)) ≃ Fin n) (y : Y) :
    (h*R + waste (h*R) (Fintype.card Y))*Fintype.card ι = n := by
  have v := Fintype.card_congr e
  simp only [Fintype.card_prod,Fintype.card_fin] at v
  have c : 1 ≤ Fintype.card Y := Fintype.card_pos_iff.mpr ⟨y⟩
  unfold waste
  rw [← v]
  obtain ⟨m,hm⟩ := Nat.exists_eq_succ_of_ne_zero (show Fintype.card Y ≠ 0 by omega)
  have f : h*R + h*R*(Fintype.card Y-1) = h*R*Fintype.card Y := by
    rw [hm,Nat.succ_sub_one,Nat.mul_succ,add_comm]
  rw [f]
  ring

end OrbitRack

#print axioms OrbitRack.split
#print axioms OrbitRack.orbit
#print axioms OrbitRack.cross
#print axioms OrbitRack.start
#print axioms OrbitRack.clock
#print axioms OrbitRack.size
