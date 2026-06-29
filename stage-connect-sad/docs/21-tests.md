# Chapitre 21 — Stratégie de Tests

## 21.1 Pyramide de tests
```
            /\
           /  \   E2E (peu, critiques)
          /----\
         /      \  Intégration (API + DB)
        /--------\
       /          \ Unitaires (nombreux, rapides)
      /____________\
```

## 21.2 Types et outils
| Niveau | Backend (NestJS) | Web (Next.js) | Mobile (Flutter) |
|--------|------------------|---------------|------------------|
| Unitaire | Jest | Jest + RTL | flutter_test |
| Intégration | Jest + Testcontainers | Testing Library | integration_test |
| E2E | Supertest / Playwright | Playwright | Flutter integration |
| Charge | k6 / Artillery | — | — |


## 21.3 Objectifs de couverture
| Périmètre | Cible |
|-----------|-------|
| Logique métier backend (services) | >= 80 % |
| Backend global | >= 70 % |
| Composants critiques web/mobile | >= 60 % |

## 21.4 Bonnes pratiques
- Tests **isolés** et reproductibles (base de test jetable via Testcontainers).
- Données de test via **factories/seeders**.
- Tests exécutés automatiquement en CI (bloquants si échec).
- **TDD** encouragé sur la logique métier sensible (paiement, RBAC).

## 21.5 Tests non fonctionnels
| Test | Objectif |
|------|----------|
| Charge (k6) | Valider p95 < 400 ms sous charge cible |
| Sécurité | Scan OWASP ZAP, audit dépendances |
| Accessibilité | Audit Lighthouse (web) |

---

*Fin du Chapitre 21.*
