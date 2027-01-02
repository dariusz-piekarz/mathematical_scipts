import Mathlib.LinearAlgebra.LinearIndependent.Defs

/-! Draft translation of LA-01, `lem:lin-niezaleznosc-kryteria`. -/

universe u v w

variable {K : Type u} {V : Type v} {I : Type w}
variable [Field K] [AddCommGroup V] [Module K V]

theorem la01_linearIndependent_iff_unique_coefficients (family : I → V) :
    LinearIndependent K family ↔
      ∀ x ∈ Submodule.span K (Set.range family),
        ∃! a : Finsupp I K, Finsupp.linearCombination K family a = x := by
  rw [linearIndependent_iff_injective_finsuppLinearCombination]
  constructor
  · intro hinj x hx
    rw [← Finsupp.range_linearCombination] at hx
    obtain ⟨a, ha⟩ := LinearMap.mem_range.mp hx
    exact ⟨a, ha, fun b hb => hinj (hb.trans ha.symm)⟩
  · intro hunique a b hab
    have ha : Finsupp.linearCombination K family a ∈
        Submodule.span K (Set.range family) := by
      rw [← Finsupp.range_linearCombination]
      exact LinearMap.mem_range.mpr ⟨a, rfl⟩
    obtain ⟨c, _, hc⟩ := hunique _ ha
    exact (hc a rfl).trans (hc b hab.symm).symm

theorem la01_linearIndependent_iff_notMem_span_others (family : I → V) :
    LinearIndependent K family ↔
      ∀ j : I, family j ∉ Submodule.span K (family '' (Set.univ \ {j})) :=
  linearIndependent_iff_notMem_span

#print axioms la01_linearIndependent_iff_unique_coefficients
#print axioms la01_linearIndependent_iff_notMem_span_others
