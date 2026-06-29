# Chapitre 17 — Sécurité

## 17.1 Approche globale
La sécurité est traitée en **défense en profondeur** : transport, application,
données, infrastructure. Référentiel principal : **OWASP Top 10**.

## 17.2 Couverture OWASP Top 10
| Risque OWASP | Contre-mesure Stage Connect |
|--------------|------------------------------|
| A01 Contrôle d'accès défaillant | RBAC, guards, vérification de propriété |
| A02 Défaillances cryptographiques | TLS 1.2+, bcrypt, chiffrement au repos |
| A03 Injection | ORM paramétré (Prisma), validation DTO |
| A04 Conception non sécurisée | Revue d'architecture, threat modeling |
| A05 Mauvaise configuration | Durcissement, secrets hors code |
| A06 Composants vulnérables | Scan de dépendances (Dependabot) |
| A07 Identification défaillante | JWT court, refresh révocable, MFA (futur) |
| A08 Intégrité logicielle | CI signée, images vérifiées |
| A09 Journalisation insuffisante | Logs centralisés, audit_logs |
| A10 SSRF | Validation des URLs, all-list sortantes |


## 17.3 Sécurité applicative
- **Validation** systématique des entrées (class-validator, Zod).
- **Rate limiting** (Nginx + Throttler NestJS) : ex. 100 req/min/IP, plus strict
  sur `/auth` (anti-bruteforce).
- **CORS** restrictif (origines autorisées explicitement).
- **Helmet** (en-têtes HTTP de sécurité).
- Protection **CSRF** côté web (cookies SameSite + token).
- Anti-XSS (échappement, CSP).

## 17.4 Sécurité des données
| Donnée | Protection |
|--------|-----------|
| Mots de passe | bcrypt (cost >= 12) |
| Tokens refresh | Hachés en base, révocables |
| Données sensibles au repos | Chiffrement (disque/colonnes) |
| Transport | HTTPS/TLS obligatoire |
| Sauvegardes | Chiffrées |

## 17.5 Audit et traçabilité
- Table `audit_logs` : actions sensibles (connexion, paiement, modération).
- Horodatage, acteur, IP, entité concernée.
- Conservation et consultation réservées aux admins.

## 17.6 Gestion des secrets
- Variables d'environnement (`.env` hors Git, secrets GitHub Actions).
- Rotation régulière des clés et tokens.
- Principe du moindre privilège pour les accès infra/DB.

## 17.7 Conformité et vie privée
- Minimisation des données collectées.
- Droit d'accès/suppression (préparation RGPD-like).
- Politique de confidentialité et CGU explicites.

---

*Fin du Chapitre 17.*
