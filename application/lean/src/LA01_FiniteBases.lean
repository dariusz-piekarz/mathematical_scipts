import Mathlib.LinearAlgebra.Dimension.StrongRankCondition

/-! Draft translation of LA-01, `cor:lin-bazy-rowna-liczba`. -/

universe u v

variable {K : Type u} {V : Type v}
variable [Field K] [AddCommGroup V] [Module K V]

theorem la01_finite_bases_same_length {n m : ℕ}
    (B : Module.Basis (Fin n) K V) (C : Module.Basis (Fin m) K V) :
    n = m := by
  have hB : Module.finrank K V = n := by
    simpa using Module.finrank_eq_card_basis B
  have hC : Module.finrank K V = m := by
    simpa using Module.finrank_eq_card_basis C
  exact hB.symm.trans hC

#print axioms la01_finite_bases_same_length
