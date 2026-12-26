import Mathlib.LinearAlgebra.LinearIndependent.Lemmas

/-! Draft translation of LA-01, `lem:lin-usuwanie-generatorow`. -/

universe u v

variable {K : Type u} {V : Type v}
variable [Field K] [AddCommGroup V] [Module K V]

theorem la01_exists_basis_subfamily {n : ℕ} (family : Fin n → V)
    (hspan : Submodule.span K (Set.range family) = ⊤) :
    ∃ (I : Type) (index : I → Fin n), Function.Injective index ∧
      LinearIndependent K (family ∘ index) ∧
      Submodule.span K (Set.range (family ∘ index)) = ⊤ := by
  obtain ⟨I, index, hinj, hsame, hindependent⟩ :=
    exists_linearIndependent' K family
  exact ⟨I, index, hinj, hindependent, hsame.trans hspan⟩

#print axioms la01_exists_basis_subfamily
