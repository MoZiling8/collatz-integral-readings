import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Ring

/- The lower-bound lemma for arbitrary linear cuts of a marked periodic word.
   The letter at x i disagrees with each shift s*p, for p in [1,C].
   Each mark belongs to a power followed by a connector. Positions x are
   measured after the chosen cut, so no alignment hypothesis is needed. -/
namespace AuditMarkers

theorem iter {w : ℕ → Bool} {a b p : ℕ}
    (hp : ∀ y, a ≤ y → y+p < b → w y = w (y+p))
    (x t : ℕ) (left : a ≤ x) (room : x+t*p < b) :
    w x = w (x+t*p) := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [Nat.succ_mul, ← Nat.add_assoc] at room ⊢
    exact (ih (by omega)).trans (hp _ (by omega) room)

theorem marker_bound {r ell C gap s : ℕ} (w : ℕ → Bool)
    (x : Fin r → ℕ) (a b tail p : Fin ell → ℕ)
    (separate : ∀ i j, i ≠ j → x i + gap ≤ x j ∨ x j + gap ≤ x i)
    (disagree : ∀ i q, 0 < q → q ≤ C → w (x i) ≠ w (x i + s*q))
    (cover : ∀ i, ∃ j, a j ≤ x i ∧ x i < b j + tail j)
    (cost : ∀ j, 0 < p j ∧ p j ≤ C ∧ tail j ≤ C)
    (per : ∀ j y, a j ≤ y → y + p j < b j → w y = w (y+p j))
    (small : (s+1)*C ≤ gap) : r ≤ ell := by
  classical
  let f := fun i => Classical.choose (cover i)
  have mem (i : Fin r) : a (f i) ≤ x i ∧ x i < b (f i) + tail (f i) :=
    Classical.choose_spec (cover i)
  have no (i j : Fin r) (same : f i = f j) (far : x i + gap ≤ x j) : False := by
    have left := (mem i).1
    have right := (mem j).2
    rw [← same] at right
    obtain ⟨pos,sp,st⟩ := cost (f i)
    have h := Nat.mul_le_mul_left s sp
    rw [Nat.add_mul, Nat.one_mul] at small
    exact disagree i (p (f i)) pos sp (iter (per (f i)) (x i) s left (by omega))
  have inj : Function.Injective f := by
    intro i j h
    by_contra ne
    rcases separate i j ne with hij|hji
    · exact no i j h hij
    · exact no j i h.symm hji
  simpa only [Fintype.card_fin] using Fintype.card_le_of_injective f inj

-- Concrete integers of the rectangular encoding: two joins per gate
-- period, 2m copies, binary spacing >=70d and a disagreement at 28m*p.
theorem rectangle {ell C d : ℕ} (w : ℕ → Bool)
    (x : Fin 1190700 → ℕ) (a b tail p : Fin ell → ℕ)
    (separate : ∀ i j, i ≠ j → x i + 70*d ≤ x j ∨ x j + 70*d ≤ x i)
    (disagree : ∀ i q, 0 < q → 2*297675*q < 5*d →
        w (x i) ≠ w (x i + 8334900*q))
    (cover : ∀ i, ∃ j, a j ≤ x i ∧ x i < b j + tail j)
    (cost : ∀ j, 0 < p j ∧ p j ≤ C ∧ tail j ≤ C)
    (per : ∀ j y, a j ≤ y → y + p j < b j → w y = w (y+p j))
    (few : ell < 1190700) : 70*d < 8334901*C := by
  by_contra hyp
  have big : 1190700 ≤ ell := marker_bound (s:=8334900) w x a b tail p separate
    (fun i q h hq => disagree i q h (by omega)) cover cost per (by omega)
  omega

end AuditMarkers
#print axioms AuditMarkers.marker_bound
#print axioms AuditMarkers.rectangle
