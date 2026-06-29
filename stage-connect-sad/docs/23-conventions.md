# Chapitre 23 — Conventions de Code, Git Flow et Bonnes Pratiques

## 23.1 Conventions de code
- **TypeScript** strict (`strict: true`), pas de `any` non justifié.
- **Dart** : `flutter analyze` + `dart format`.
- Nommage : `camelCase` (variables/fonctions), `PascalCase` (classes/types),
  `kebab-case` (fichiers), `UPPER_SNAKE_CASE` (constantes).
- Linting/formatage : **ESLint + Prettier** (TS), **dart format** (Flutter).
- Pas de logique métier dans les contrôleurs (cf. Ch.6).

## 23.2 Git Flow
```
main        ──●────────────●─────────●  (production, taggée)
              \           /         /
release/x.y    \       ●─●  (recette)
                \     /
develop  ●──●──●──●──●──●  (intégration)
          \  /    \  /
feature/*  ●●      ●●  (fonctionnalités)
hotfix/*               ●  (correctifs urgents -> main)
```


## 23.3 Branches
| Préfixe | Usage | Exemple |
|---------|-------|---------|
| `feature/` | Nouvelle fonctionnalité | `feature/offer-search` |
| `fix/` | Correction de bug | `fix/login-401` |
| `hotfix/` | Correctif urgent en prod | `hotfix/payment-webhook` |
| `release/` | Préparation de version | `release/1.2.0` |
| `chore/` | Maintenance, config | `chore/update-deps` |

## 23.4 Commits conventionnels (Conventional Commits)
```
<type>(<scope>): <description>

feat(offers): ajout de la recherche par ville
fix(auth): correction du refresh token expiré
docs(sad): mise à jour du chapitre paiement
```
Types : `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`.

## 23.5 Pull Requests
- PR petite et ciblée, description claire (quoi + pourquoi).
- Au moins **1 relecture** avant merge.
- CI verte obligatoire (lint + tests).
- Pas de merge direct sur `main` / `develop` (branches protégées).

## 23.6 Bonnes pratiques transverses
- **DRY**, **SOLID**, **KISS**.
- Variables d'environnement pour toute configuration.
- Pas de secret dans le code ni dans Git.
- Revue de code systématique et documentation à jour.

---

*Fin du Chapitre 23.*
