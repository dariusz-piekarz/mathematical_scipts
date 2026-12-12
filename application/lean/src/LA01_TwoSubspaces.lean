import Mathlib.Algebra.Module.Submodule.Basic

/-! Draft translation of LA-01, `thm:lin-unia`. -/

universe u v

variable {K : Type u} {V : Type v}
variable [Field K] [AddCommGroup V] [Module K V]

theorem la01_two_subspaces_union_iff (U W : Submodule K V) :
    (∃ S : Submodule K V, (S : Set V) = (U : Set V) ∪ (W : Set V)) ↔
      U ≤ W ∨ W ≤ U := by
  constructor
  · rintro ⟨S, hS⟩
    classical
    by_contra h
    have hUW : ¬ U ≤ W := fun hle => h (Or.inl hle)
    have hWU : ¬ W ≤ U := fun hle => h (Or.inr hle)
    change ¬ (∀ ⦃x : V⦄, x ∈ U → x ∈ W) at hUW
    change ¬ (∀ ⦃x : V⦄, x ∈ W → x ∈ U) at hWU
    simp only [not_forall, Classical.not_imp] at hUW hWU
    obtain ⟨u, huU, huW⟩ := hUW
    obtain ⟨w, hwW, hwU⟩ := hWU
    have huS : u ∈ S := by
      change u ∈ (S : Set V)
      rw [hS]
      exact Or.inl huU
    have hwS : w ∈ S := by
      change w ∈ (S : Set V)
      rw [hS]
      exact Or.inr hwW
    have hsum : u + w ∈ (S : Set V) := S.add_mem huS hwS
    rw [hS] at hsum
    rcases hsum with hsumU | hsumW
    · apply hwU
      simpa [add_comm u w] using U.sub_mem hsumU huU
    · apply huW
      simpa using W.sub_mem hsumW hwW
  · rintro (hUW | hWU)
    · exact ⟨W, (Set.union_eq_right.mpr hUW).symm⟩
    · exact ⟨U, (Set.union_eq_left.mpr hWU).symm⟩

#print axioms la01_two_subspaces_union_iff
