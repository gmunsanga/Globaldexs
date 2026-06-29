# Chapitre 10 — API REST

## 10.1 Conventions générales
- Base URL : `https://api.stageconnect.cd/api/v1`
- Format : JSON ; encodage UTF-8.
- Versionnement par URL (`/v1`).
- Authentification : `Authorization: Bearer <access_token>`.
- Codes HTTP standard (200, 201, 400, 401, 403, 404, 409, 422, 429, 500).
- Pagination : `?page=1&limit=20` ; tri : `?sort=createdAt:desc`.

## 10.2 Ressources principales
| Domaine | Préfixe |
|---------|---------|
| Authentification | `/auth` |
| Utilisateurs | `/users` |
| Offres | `/offers` |
| Candidatures | `/applications` |
| Messagerie | `/conversations`, `/messages` |
| Notifications | `/notifications` |
| Paiements | `/payments` |
| Fichiers | `/files` |
| Statistiques | `/stats` |


## 10.3 Endpoints d'authentification
| Méthode | Endpoint | Description | Auth |
|---------|----------|-------------|------|
| POST | `/auth/register` | Inscription (rôle) | Non |
| POST | `/auth/login` | Connexion (renvoie access+refresh) | Non |
| POST | `/auth/refresh` | Renouvelle l'access token | Refresh |
| POST | `/auth/logout` | Invalide le refresh token | Oui |
| POST | `/auth/forgot-password` | Demande de réinitialisation | Non |
| POST | `/auth/reset-password` | Réinitialise le mot de passe | Token |

## 10.4 Endpoints offres
| Méthode | Endpoint | Description | Rôle |
|---------|----------|-------------|------|
| GET | `/offers` | Liste/recherche filtrée | Public |
| GET | `/offers/:id` | Détail d'une offre | Public |
| POST | `/offers` | Créer une offre | Company |
| PATCH | `/offers/:id` | Modifier | Company (propriétaire) |
| DELETE | `/offers/:id` | Supprimer | Company / Admin |
| POST | `/offers/:id/boost` | Mettre en avant (payant) | Company |

## 10.5 Endpoints candidatures
| Méthode | Endpoint | Description | Rôle |
|---------|----------|-------------|------|
| POST | `/applications` | Postuler | Student |
| GET | `/applications/me` | Mes candidatures | Student |
| GET | `/offers/:id/applications` | Candidatures reçues | Company |
| PATCH | `/applications/:id/status` | Changer le statut | Company |

## 10.6 Exemple — POST /auth/login
Requête :
```json
{ "email": "jonathan@example.cd", "password": "••••••••" }
```
Réponse `200` :
```json
{
  "success": true,
  "data": {
    "accessToken": "eyJhbGciOi...",
    "refreshToken": "eyJhbGciOi...",
    "user": { "id": "uuid", "role": "student" }
  }
}
```

## 10.7 Exemple — GET /offers (recherche)
`GET /offers?sector=IT&city=Kinshasa&page=1&limit=20`
```json
{
  "success": true,
  "data": [ { "id": "uuid", "title": "Stage Développeur", "city": "Kinshasa" } ],
  "meta": { "page": 1, "limit": 20, "total": 42 }
}
```

## 10.8 Documentation interactive
L'API est documentée via **Swagger / OpenAPI 3** (auto-générée par NestJS),
accessible sur `/api/docs` en environnement de développement.

## 10.9 Gestion des erreurs et limites
- Réponses d'erreur normalisées (cf. Ch.6).
- **Rate limiting** (cf. Ch.17) : 429 si dépassement.
- Idempotence des paiements via clé `Idempotency-Key`.

---

*Fin du Chapitre 10.*
