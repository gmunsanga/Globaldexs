# Chapitre 7 — Architecture Flutter (Feature First + Clean Architecture)

## 7.1 Principes
L'application mobile combine **Feature-First** (organisation par fonctionnalité)
et **Clean Architecture** (séparation en couches : Presentation, Domain, Data).
Gestion d'état recommandée : **Riverpod** (ou BLoC), navigation : **go_router**.

## 7.2 Les trois couches (Clean Architecture)
```
+-------------------------------------------+
|              PRESENTATION                 |
|   Widgets, Pages, Controllers (state)     |
+---------------------+---------------------+
                      | (appelle)
+---------------------v---------------------+
|                 DOMAIN                     |
|   Entities, UseCases, Repository (abstr.)  |
+---------------------+---------------------+
                      | (implémenté par)
+---------------------v---------------------+
|                  DATA                      |
|  Models, DataSources (API), RepositoryImpl |
+-------------------------------------------+
```

| Couche | Contenu | Dépend de |
|--------|---------|-----------|
| Presentation | UI + état | Domain |
| Domain | Logique métier pure (sans Flutter) | Rien |
| Data | API, cache, mapping | Domain |


## 7.3 Structure des dossiers (Feature-First)
```
apps/mobile/lib/
├── main.dart
├── core/
│   ├── config/          # env, constantes
│   ├── network/         # Dio client, intercepteurs
│   ├── error/           # Failures, exceptions
│   ├── router/          # go_router
│   ├── theme/           # Design system
│   └── utils/
├── features/
│   ├── auth/
│   │   ├── data/        # datasources, models, repo impl
│   │   ├── domain/      # entities, usecases, repo abstrait
│   │   └── presentation/# pages, widgets, providers
│   ├── offers/
│   ├── applications/
│   ├── messaging/
│   ├── notifications/
│   ├── payments/
│   └── profile/
└── shared/
    └── widgets/         # composants réutilisables
```

## 7.4 Exemple de flux (feature offers)
```
OffersPage (Presentation)
   -> offersProvider (state, Riverpod)
       -> GetOffersUseCase (Domain)
           -> OffersRepository (abstrait, Domain)
               -> OffersRepositoryImpl (Data)
                   -> OffersRemoteDataSource (Dio -> API)
```

## 7.5 Gestion d'état
| Option | Usage | Décision |
|--------|-------|----------|
| Riverpod | État global et local, testable | **Recommandé** |
| BLoC | Flux d'événements complexes | Alternative |
| setState | Très local uniquement | Ponctuel |

## 7.6 Couche réseau et hors-ligne
- Client **Dio** avec intercepteurs (ajout du JWT, refresh automatique sur 401).
- Cache local (Hive/Isar) pour consultation **hors-ligne partielle** des offres.
- File de synchronisation pour actions différées (contexte data instable RDC).

## 7.7 Sécurité côté mobile
- Stockage du refresh token dans le **secure storage** (Keychain/Keystore).
- Pas de secret en dur ; configuration via variables d'environnement de build.
- Certificate pinning recommandé en production.

---

*Fin du Chapitre 7.*
