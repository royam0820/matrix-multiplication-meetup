# Preuves Lean 4 pour le Meetup

## Fichiers

| Fichier | Contenu | Statut |
|---------|---------|--------|
| `BasicProofs.lean` | `(a+b)² = a²+2ab+b²` — démo `ring` | ✅ compilé |
| `Strassen.lean` | Identités scalaires de Strassen (c₁₁, c₁₂, c₂₁, c₂₂) — `ring` pur | ✅ compilé |
| `MatrixProofs.lean` | Version matricielle, coefficient par coefficient | ✅ compilé |

**Vérifié le 25 novembre 2026** avec Lean `4.37.0-rc1` et Mathlib (`cf28751`, 25/11/2026) :
les trois fichiers compilent sans erreur ni avertissement.

    lake env lean lean/BasicProofs.lean   # rc=0
    lake env lean lean/Strassen.lean      # rc=0
    lake env lean lean/MatrixProofs.lean  # rc=0

## Comment tester (zéro installation)

1. Ouvrez <https://live.lean-lang.org/>
2. **Le sélecteur en haut au centre** doit afficher `Latest Mathlib with Lean v4.37.0-rc1`
   (c'est la valeur par défaut ; les fichiers commencent par `import Mathlib`).
   Attendre que la connexion s'établisse (« Connected to socket » côté console)
   avant de coller : le premier `import Mathlib` prend 20–40 s.
3. Copiez-collez le contenu d'un fichier dans l'éditeur
4. Lean vérifie en temps réel — les coches vertes = succès

Variante sans copier-coller : `lean/LIENS_DIRECTS.md` (liens pré-remplis).

### Dépannage : « No connection to Lean »

Message vu le 30/11/2026 : `Error updating: Error fetching goals: No connection to Lean.
Try again.` Le service n'était pas en cause — vérifié depuis un navigateur propre le
même jour (connexion OK, `ring` referme le but sur Mathlib v4.37.0-rc1).

Par ordre de probabilité :

1. La WebSocket n'est pas encore ouverte : attendre 5–10 s, puis **Restart File**.
2. Rechargement forcé (Ctrl/Cmd + Shift + R) — un onglet resté ouvert longtemps perd
   la connexion après une mise à jour du site.
3. Bloqueur (uBlock, Brave Shields, extension « privacy ») : autoriser
   `live.lean-lang.org` (la WebSocket est `wss://live.lean-lang.org/websocket/…`).
4. Réseau qui filtre les WebSocket (VPN d'entreprise, proxy) : autre réseau ou partage
   de connexion.
5. Dernier recours : autre navigateur (Firefox/Chrome neuf, sans extension).

> Le lien `lean4web-editor.vercel.app` utilisé dans la première version du kit
> est **mort** (`404 DEPLOYMENT_NOT_FOUND`). Vérifié le 30/11/2026 :
> `live.lean-lang.org` répond 200.

## Pour le Meetup (démo live)

1. **BasicProofs.lean** — montrez `(a+b)²` validé instantanément
2. **Introduisez une erreur** :
   ```lean
   theorem carre_somme_faux (a b : ℝ) : (a + b)^2 = a^2 + 3*a*b + b^2 := by ring
   ```
   → soulignement rouge sous `ring`, l'infoview affiche **« 1 goal »** : le but n'est pas
   refermé (vérifié dans l'éditeur le 30/11/2026)
3. **Strassen.lean** — montrez les 4 identités, toutes vertes
4. **Expliquez** : c'est exactement ce que fait la boucle LLM → Lean → correction

## Portée de la formalisation OpenAI (nov. 2026)

Le dépôt `openai/math/lean/` contient une formalisation **partielle** :
- Théorème `square_exponent` : `formalOmega F 1 1 1 = 9/4`
- Périmètre : circuits arithmétiques **sans division**, identités polynomiales formelles
- **Pas** : preuve complète du manuscrit papier, pas de borne inférieure sur tous les algorithmes

Voir `openai/math/lean/docs/107.md` (scope document) et `OAI/LinearAlgebra/SpectralBooks/ExactExponent.lean`.

## Liens

- Lean 4 Web Editor (officiel) : https://live.lean-lang.org/
- Mathlib docs : https://leanprover-community.github.io/mathlib_docs/
- openai/math (GitHub) : https://github.com/openai/math/tree/main/lean