/-
  MAGIE — Lean prouve que 2 + 2 = 5. Zéro erreur. Aucune triche.

  L'hypothèse « 0 = 1 » est impossible. Or d'une hypothèse fausse,
  on déduit n'importe quoi : c'est ex falso quodlibet.

  Le vérificateur a raison. C'est l'énoncé qui ne parle de rien.
  → specification gap
-/
theorem magie (h : (0 : Nat) = 1) : 2 + 2 = 5 := by
  exact absurd h (by decide)
