import Mathlib.LinearAlgebra.Basis.Defs

/-! Draft translation of LA-01, `thm:lin-wspolrzedne`. -/

open scoped BigOperators

universe u v

variable {K : Type u} {V : Type v}
variable [Field K] [AddCommGroup V] [Module K V]

theorem la01_finite_basis_coordinates {n : ℕ} (B : Module.Basis (Fin n) K V) :
    ∃ coordinates : V ≃ₗ[K] (Fin n → K), ∀ v : V,
      (∑ i, coordinates v i • B i) = v ∧
      ∀ a : Fin n → K, (∑ i, a i • B i) = v → a = coordinates v := by
  refine ⟨B.equivFun, ?_⟩
  intro v
  refine ⟨B.sum_equivFun v, ?_⟩
  intro a ha
  have hvector : B.equivFun.symm a = v := (B.equivFun_symm_apply a).trans ha
  exact (B.equivFun.apply_symm_apply a).symm.trans (congrArg B.equivFun hvector)

#print axioms la01_finite_basis_coordinates
