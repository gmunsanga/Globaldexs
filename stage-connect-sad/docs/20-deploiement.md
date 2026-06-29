# Chapitre 20 — Architecture de Déploiement (Docker, CI/CD, Cloud)

## 20.1 Conteneurisation
Chaque application (API, web) est packagée dans une **image Docker**. Le
développement local utilise **Docker Compose** pour orchestrer API, PostgreSQL,
Redis et Nginx.

## 20.2 docker-compose (extrait)
```yaml
services:
  api:
    build: ./apps/api
    env_file: .env
    depends_on: [postgres, redis]
  web:
    build: ./apps/web
    env_file: .env
  postgres:
    image: postgres:16
    volumes: ["pgdata:/var/lib/postgresql/data"]
  redis:
    image: redis:7
  nginx:
    image: nginx:stable
    ports: ["80:80", "443:443"]
    depends_on: [api, web]
volumes: { pgdata: {} }
```


## 20.3 Pipeline CI/CD (GitHub Actions)
```
push / PR
   |
   v
[1. Lint + Type check]  (ESLint, tsc, dart analyze)
   |
[2. Tests]              (unitaires + intégration)
   |
[3. Build]             (images Docker api/web, build mobile)
   |
[4. Scan sécurité]     (dépendances, image)
   |
[5. Push registry]     (GHCR / Docker Hub)
   |
[6. Deploy]            (SSH/registry -> serveur, migrations)
```

## 20.4 Environnements
| Environnement | Branche | Usage |
|---------------|---------|-------|
| Développement | `develop` | Tests d'intégration |
| Staging | `release/*` | Pré-production, recette |
| Production | `main` | Utilisateurs finaux |

## 20.5 Stratégie de déploiement
- **Migrations** de base exécutées automatiquement avant le démarrage.
- Déploiement **sans interruption** (rolling) si plusieurs instances.
- **Rollback** par image précédente en cas d'échec des health checks.
- **Health checks** (`/health`) surveillés par Nginx/orchestrateur.

## 20.6 Hébergement (recommandations RDC)
| Option | Avantage |
|--------|----------|
| VPS (Hetzner, Contabo, OVH) | Coût maîtrisé, contrôle total |
| Cloud managé (AWS/GCP free tier) | Scalabilité, services managés |
| CDN (Cloudflare) | Cache, protection DDoS, TLS |

## 20.7 Observabilité
- **Logs** centralisés (stdout → agrégateur).
- **Monitoring** (uptime, métriques CPU/mémoire, latence).
- **Alerting** (email/Telegram) sur incidents.

---

*Fin du Chapitre 20.*
