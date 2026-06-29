# Chapitre 5 — Choix Technologiques et Justification

## 5.1 Vue d'ensemble de la stack

| Couche | Technologie | Rôle |
|--------|-------------|------|
| Web | Next.js, React, TypeScript | Site et portails web (SSR/SSG) |
| Mobile | Flutter, Dart | Application Android/iOS |
| Backend | NestJS, TypeScript | API REST + WebSocket |
| Base de données | PostgreSQL | Stockage relationnel |
| Cache / Queue | Redis | Cache, files, sessions temps réel |
| Auth | JWT + Refresh Tokens | Authentification stateless |
| Notifications | Firebase Cloud Messaging | Push mobile/web |
| Stockage fichiers | Cloudinary / MinIO | CV, logos, documents |
| Paiement | Orange/Airtel/M-Pesa, Visa, Mastercard | Encaissements |
| Conteneurs | Docker, Docker Compose | Packaging, exécution |
| CI/CD | GitHub Actions | Intégration et déploiement continus |
| Proxy/TLS | Nginx, HTTPS | Reverse proxy, sécurité transport |

## 5.2 Justification des choix


### 5.2.1 NestJS (Backend)
- Framework **TypeScript** structuré (modules, providers, injection de
  dépendances) inspiré d'Angular → architecture claire et testable.
- Support natif REST, WebSocket, GraphQL, microservices → **évolutif**.
- Écosystème riche (Passport, TypeORM/Prisma, class-validator, Swagger).
- **Justification :** robustesse, maintenabilité, courbe d'apprentissage
  cohérente avec TypeScript partagé sur tout le projet.

### 5.2.2 Flutter (Mobile)
- Un seul code pour **Android et iOS** → coût et délais réduits.
- Performances proches du natif (compilation AOT).
- UI riche et fluide, idéale pour une app grand public.
- **Justification :** essentiel en contexte RDC (Android dominant) avec budget
  limité ; un seul socle de code mobile.

### 5.2.3 Next.js + React + TypeScript (Web)
- **SSR/SSG** → SEO performant (important pour découvrir les offres via Google).
- React = écosystème mature, composants réutilisables.
- TypeScript = sûreté de typage partagée avec le backend.

### 5.2.4 PostgreSQL (Base de données)
- SGBD relationnel robuste, transactions ACID, JSONB, recherche plein-texte.
- Idéal pour des données structurées et relationnelles (utilisateurs, offres,
  candidatures) avec intégrité référentielle.

### 5.2.5 Redis (Cache / Files / Temps réel)
- Cache des recherches fréquentes, sessions WebSocket, files d'événements
  (notifications, paiements asynchrones).

### 5.2.6 JWT + Refresh Tokens
- Authentification **stateless** → scalabilité horizontale.
- Access token court (15 min) + refresh token long stocké de façon sécurisée.

### 5.2.7 Docker / GitHub Actions / Nginx
- **Docker** : environnements reproductibles (dev = prod).
- **GitHub Actions** : CI/CD intégrée au dépôt (lint, tests, build, déploiement).
- **Nginx** : reverse proxy, terminaison TLS, rate limiting, load balancing.

## 5.3 Décisions d'architecture (ADR — extrait)

| ADR | Décision | Statut |
|-----|----------|--------|
| ADR-01 | Monorepo plutôt que multi-repos | Accepté |
| ADR-02 | Modular monolith avant microservices | Accepté |
| ADR-03 | Prisma comme ORM (typage fort, migrations) | Accepté |
| ADR-04 | REST plutôt que GraphQL en V1 | Accepté |
| ADR-05 | Redis pour cache et files | Accepté |

---

*Fin du Chapitre 5.*
