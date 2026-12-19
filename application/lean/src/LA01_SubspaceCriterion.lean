import Mathlib.Algebra.Module.Submodule.Basic

/-!
Draft translation of LA-01, `thm:lin-kryterium-podprzestrzeni`.
The three propositions below represent clauses (i), (ii), and (iii) of the
canonical source. Semantic correspondence remains under review.
-/

universe u v

variable {K : Type u} {V : Type v}
variable [Field K] [AddCommGroup V] [Module K V]

theorem la01_subspace_iff_zero_add_smul (W : Set V) :
    (∃ S : Submodule K V, (S : Set V) = W) ↔
      (0 : V) ∈ W ∧
        (∀ u v : V, u ∈ W → v ∈ W → u + v ∈ W) ∧
        (∀ a : K, ∀ u : V, u ∈ W → a • u ∈ W) := by
  constructor
  · rintro ⟨S, rfl⟩
    exact ⟨S.zero_mem, (fun _ _ hu hv => S.add_mem hu hv),
      (fun _ _ hu => S.smul_mem _ hu)⟩
  · rintro ⟨hzero, hadd, hsmul⟩
    let S : Submodule K V :=
      { carrier := W
        zero_mem' := hzero
        add_mem' := fun hu hv => hadd _ _ hu hv
        smul_mem' := fun a _ hu => hsmul a _ hu }
    exact ⟨S, rfl⟩

theorem la01_nonempty_linear_combo_iff_zero_add_smul (W : Set V) :
    ((∃ w : V, w ∈ W) ∧
      ∀ u v : V, u ∈ W → v ∈ W → ∀ a b : K, a • u + b • v ∈ W) ↔
      (0 : V) ∈ W ∧
        (∀ u v : V, u ∈ W → v ∈ W → u + v ∈ W) ∧
        (∀ a : K, ∀ u : V, u ∈ W → a • u ∈ W) := by
  constructor
  · rintro ⟨⟨w, hw⟩, hcombo⟩
    have hzero : (0 : V) ∈ W := by
      simpa using hcombo w w hw hw (0 : K) (0 : K)
    refine ⟨hzero, ?_, ?_⟩
    · intro u v hu hv
      simpa using hcombo u v hu hv (1 : K) (1 : K)
    · intro a u hu
      simpa using hcombo u u hu hu a (0 : K)
  · rintro ⟨hzero, hadd, hsmul⟩
    refine ⟨⟨0, hzero⟩, ?_⟩
    intro u v hu hv a b
    exact hadd _ _ (hsmul a u hu) (hsmul b v hv)

#print axioms la01_subspace_iff_zero_add_smul
#print axioms la01_nonempty_linear_combo_iff_zero_add_smul
