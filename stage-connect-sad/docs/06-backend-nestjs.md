# Chapitre 6 — Architecture Backend (NestJS)

## 6.1 Principes
Le backend suit une **architecture modulaire en couches**, avec séparation des
responsabilités : *Controller* (HTTP) → *Service* (logique métier) → *Repository*
(accès données). Chaque domaine métier est isolé dans son propre **module**.

## 6.2 Structure des dossiers
```
apps/api/src/
├── main.ts                 # Bootstrap
├── app.module.ts           # Module racine
├── common/                 # Transverse
│   ├── guards/             # AuthGuard, RolesGuard
│   ├── interceptors/       # Logging, transform
│   ├── filters/            # Exception filters
│   ├── decorators/         # @CurrentUser, @Roles
│   └── pipes/              # Validation
├── config/                 # Configuration (env)
├── modules/
│   ├── auth/
│   ├── users/
│   ├── students/
│   ├── companies/
│   ├── universities/
│   ├── offers/
│   ├── applications/
│   ├── messaging/
│   ├── notifications/
│   ├── payments/
│   ├── files/
│   └── stats/
└── database/
    ├── prisma/             # Schéma + migrations
    └── seed/               # Données initiales
```


## 6.3 Couches et responsabilités
```
   Requête HTTP
        |
   [Controller]  -- validation DTO (class-validator), routing
        |
   [Service]     -- logique métier, orchestration, transactions
        |
   [Repository]  -- accès données via Prisma
        |
   PostgreSQL
```

| Couche | Responsabilité | Ne doit PAS |
|--------|----------------|-------------|
| Controller | Recevoir/valider la requête, retourner réponse | Contenir de logique métier |
| Service | Règles métier, transactions | Manipuler HTTP directement |
| Repository | CRUD, requêtes | Contenir des règles métier |

## 6.4 Anatomie d'un module (exemple : offers)
```
modules/offers/
├── offers.module.ts
├── offers.controller.ts
├── offers.service.ts
├── offers.repository.ts
├── dto/
│   ├── create-offer.dto.ts
│   ├── update-offer.dto.ts
│   └── query-offer.dto.ts
└── entities/
    └── offer.entity.ts
```

## 6.5 Exemple de contrôleur (pseudo-code)
```typescript
@Controller('offers')
export class OffersController {
  constructor(private readonly offersService: OffersService) {}

  @Get()
  findAll(@Query() query: QueryOfferDto) {
    return this.offersService.findAll(query);
  }

  @Post()
  @UseGuards(JwtAuthGuard, RolesGuard)
  @Roles(Role.COMPANY)
  create(@CurrentUser() user, @Body() dto: CreateOfferDto) {
    return this.offersService.create(user.id, dto);
  }
}
```

## 6.6 Éléments transverses (common)
| Élément | Rôle |
|---------|------|
| `JwtAuthGuard` | Vérifie le token d'accès |
| `RolesGuard` | Contrôle d'accès basé sur les rôles (RBAC) |
| `LoggingInterceptor` | Journalise chaque requête |
| `TransformInterceptor` | Format de réponse uniforme |
| `HttpExceptionFilter` | Gestion centralisée des erreurs |
| `ValidationPipe` | Validation automatique des DTO |

## 6.7 Format de réponse standardisé
```json
{
  "success": true,
  "data": { },
  "meta": { "page": 1, "total": 120 },
  "message": "OK"
}
```

## 6.8 Gestion des erreurs
```json
{
  "success": false,
  "statusCode": 400,
  "error": "ValidationError",
  "message": ["email must be a valid email"],
  "timestamp": "2026-06-29T10:00:00Z",
  "path": "/api/v1/auth/register"
}
```

---

*Fin du Chapitre 6.*
