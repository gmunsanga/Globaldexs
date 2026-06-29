# Chapitre 4 — Architecture Globale

## 4.1 Vue d'ensemble
Stage Connect adopte une architecture **multi-clients / API centrale** : une seule
API REST (NestJS) sert à la fois l'application mobile (Flutter) et le site web
(Next.js). Le code est organisé en **monorepo** pour faciliter le partage de types
et la cohérence.

## 4.2 Diagramme d'architecture de haut niveau

```
   +-----------+        +------------------+
   |  MOBILE   |        |       WEB        |
   | (Flutter) |        | (Next.js/React)  |
   +-----+-----+        +---------+--------+
         |                        |
         |   HTTPS (REST/JSON)    |
         +-----------+------------+
                     |
              +------v-------+
              |    NGINX     |  (Reverse proxy, TLS, rate limit)
              +------+-------+
                     |
              +------v-------+
              |  API NestJS  |  (REST + WebSocket Gateway)
              +--+--+--+--+--+
                 |  |  |  |
   +-------------+  |  |  +--------------+
   |               |  |                 |
+--v---+      +----v--+   +-----v----+  +--v--------+
|Postgre|     | Redis |   |Cloudinary|  | Passerelles|
|  SQL  |     |(cache/|   | / MinIO  |  | Paiement  |
+-------+     | queue)|   |(fichiers)|  |(Orange...)|
              +-------+   +----------+  +-----------+
                              |
                          +---v----+
                          |  FCM   | (Notifications push)
                          +--------+
```


## 4.3 Style architectural retenu
- **API centrale REST + WebSocket** : un seul backend pour tous les clients.
- **Architecture modulaire (modular monolith)** côté backend : séparation claire
  en modules métier, prête à être découpée en microservices si la charge l'exige.
- **Clients découplés** : mobile et web consomment la même API.
- **Stateless** : l'API ne conserve pas d'état de session (JWT), facilitant la
  scalabilité horizontale derrière un load balancer.

### 4.3.1 Justification (Modular Monolith vs Microservices)
| Critère | Modular Monolith (choisi V1) | Microservices |
|---------|------------------------------|---------------|
| Complexité initiale | Faible | Élevée |
| Coût d'infra | Faible | Élevé |
| Vitesse de dev (équipe réduite) | Rapide | Lente |
| Évolutivité | Bonne (modules isolés) | Excellente |
| Adapté à une startup en démarrage | Oui | Prématuré |

> **Décision :** démarrer en *modular monolith* conteneurisé, avec des frontières
> de modules nettes permettant une extraction en microservices ultérieure (module
> Paiement et module IA en premiers candidats).

## 4.4 Organisation Monorepo

```
stage-connect/
├── apps/
│   ├── api/            # Backend NestJS
│   ├── web/            # Frontend Next.js
│   └── mobile/         # Application Flutter
├── packages/
│   ├── shared-types/   # Types/DTO partagés (TS)
│   └── config/         # Configs ESLint, TS, etc.
├── infra/
│   ├── docker/         # Dockerfiles
│   ├── docker-compose.yml
│   └── nginx/          # Config reverse proxy
├── docs/               # Documentation (SAD, API...)
└── .github/workflows/  # CI/CD GitHub Actions
```

| Avantage du monorepo | Bénéfice |
|----------------------|----------|
| Partage de types entre web et API | Cohérence, moins d'erreurs |
| CI/CD unifiée | Pipeline simple |
| Versionnement cohérent | Releases synchronisées |
| Refactoring transverse facilité | Maintenabilité |

## 4.5 Flux de données type (candidature)
```
Étudiant (Flutter) --> Nginx --> API NestJS --> PostgreSQL
                                      |
                                      +--> Redis (file d'événements)
                                      +--> FCM (notif entreprise)
```

---

*Fin du Chapitre 4.*
