# Chapitre 24 — Annexes Techniques

## 24.1 Glossaire
| Terme | Définition |
|-------|------------|
| SAD | Software Architecture Document |
| MVP | Minimum Viable Product |
| RBAC | Role-Based Access Control |
| JWT | JSON Web Token |
| FCM | Firebase Cloud Messaging |
| PSP | Payment Service Provider |
| SSR/SSG | Server-Side Rendering / Static Site Generation |
| ORM | Object-Relational Mapping |
| ADR | Architecture Decision Record |
| CI/CD | Intégration / Déploiement Continus |

## 24.2 Variables d'environnement (extrait)
```
# API
DATABASE_URL=postgresql://user:pass@postgres:5432/stageconnect
JWT_ACCESS_SECRET=...
JWT_REFRESH_SECRET=...
REDIS_URL=redis://redis:6379
# Stockage
CLOUDINARY_URL=...
# Paiement
ORANGE_MONEY_API_KEY=...
AIRTEL_MONEY_API_KEY=...
MPESA_API_KEY=...
# Notifications
FCM_SERVER_KEY=...
```


## 24.3 Stack technique récapitulative
| Domaine | Technologie |
|---------|-------------|
| Web | Next.js, React, TypeScript, Tailwind |
| Mobile | Flutter, Dart, Riverpod, go_router, Dio |
| Backend | NestJS, TypeScript, Prisma |
| BDD | PostgreSQL (+ pgvector futur) |
| Cache/Files | Redis (Bull) |
| Temps réel | Socket.IO + Redis adapter |
| Auth | JWT + Refresh, bcrypt |
| Notifications | FCM, SMTP |
| Stockage | Cloudinary / MinIO |
| Paiement | Orange/Airtel/M-Pesa, Visa/Mastercard |
| Conteneurs | Docker, Docker Compose |
| CI/CD | GitHub Actions |
| Proxy/TLS | Nginx, HTTPS |

## 24.4 Références et standards
- OWASP Top 10 — sécurité applicative.
- Conventional Commits — messages de commit.
- 12-Factor App — bonnes pratiques SaaS.
- REST / OpenAPI 3 — conception d'API.
- Clean Architecture (R. C. Martin) — structuration du code.

## 24.5 Checklist de mise en production
- [ ] Variables d'environnement et secrets configurés
- [ ] Migrations de base appliquées
- [ ] HTTPS/TLS actif et certificats valides
- [ ] Sauvegardes automatiques activées
- [ ] Monitoring et alerting opérationnels
- [ ] Rate limiting et CORS configurés
- [ ] Tests CI verts + scan de sécurité
- [ ] Politique de confidentialité et CGU publiées

## 24.6 Évolutions futures (sans refonte)
- Extraction du module Paiement et IA en microservices.
- Ajout de la signature électronique des conventions.
- Internationalisation (multi-langues).
- Application desktop (réutilisation du socle web).

---

*Fin du Chapitre 24 — Fin du document.*
