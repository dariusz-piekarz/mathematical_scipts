import Mathlib.Data.Fin.Embedding
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.List.TFAE
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Tactic.TFAE

/-! Draft translation of LA-01, `thm:lin-skonczona-wymiarowosc`. -/

universe u v w

variable {K : Type u} {V : Type v}
variable [Field K] [AddCommGroup V] [Module K V]

theorem la01_finite_dimensional_characterizations :
    List.TFAE [
      ∃ n : ℕ, Nonempty (Module.Basis (Fin n) K V),
      ∃ m : ℕ, ∃ generators : Fin m → V,
        Submodule.span K (Set.range generators) = ⊤,
      ∃ n : ℕ, ∀ (I : Type (max v w)) (family : I → V),
        LinearIndependent K family → Nonempty (I ↪ Fin n)] := by
  tfae_have 1 → 2 := by
    rintro ⟨n, ⟨basis⟩⟩
    exact ⟨n, basis, basis.span_eq⟩
  tfae_have 2 → 1 := by
    rintro ⟨m, generators, hspan⟩
    obtain ⟨I, indices, hinjective, hsameSpan, hindependent⟩ :=
      exists_linearIndependent' K generators
    letI : Fintype I := Fintype.ofInjective indices hinjective
    let basis : Module.Basis I K V :=
      Module.Basis.mk hindependent (by rw [hsameSpan, hspan])
    exact ⟨Fintype.card I, ⟨basis.reindex (Fintype.equivFin I)⟩⟩
  tfae_have 1 → 3 := by
    rintro ⟨n, ⟨basis⟩⟩
    refine ⟨n, fun I family hindependent => ?_⟩
    letI : FiniteDimensional K V := basis.finiteDimensional_of_finite
    obtain ⟨finiteIndices⟩ := Cardinal.lt_aleph0_iff_fintype.mp
      hindependent.lt_aleph0_of_finiteDimensional
    letI : Fintype I := finiteIndices
    have hcard : Fintype.card I ≤ n := by
      simpa using basis.card_le_card_of_linearIndependent hindependent
    exact ⟨(Fintype.equivFin I).toEmbedding.trans (Fin.castLEEmb hcard)⟩
  tfae_have 3 → 1 := by
    rintro ⟨n, hbound⟩
    let basis : Module.Basis (ULift.{w} (Module.Basis.ofVectorSpaceIndex K V)) K V :=
      (Module.Basis.ofVectorSpace K V).reindex Equiv.ulift.symm
    obtain ⟨indices⟩ := hbound _ basis basis.linearIndependent
    letI : Fintype (ULift.{w} (Module.Basis.ofVectorSpaceIndex K V)) :=
      Fintype.ofInjective indices indices.injective
    exact ⟨_, ⟨basis.reindex (Fintype.equivFin _)⟩⟩
  tfae_finish

#print axioms la01_finite_dimensional_characterizations
