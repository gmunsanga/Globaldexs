# Chapitre 11 — Authentification et Gestion des Rôles

## 11.1 Mécanisme JWT + Refresh Tokens
- **Access token** : durée courte (~15 min), envoyé à chaque requête.
- **Refresh token** : durée longue (~7 jours), permet de renouveler l'access.
- Le refresh token est stocké de façon sécurisée (secure storage mobile,
  cookie httpOnly côté web) et **révocable** (table de tokens / Redis).

## 11.2 Flux d'authentification
```
1. POST /auth/login (email, password)
2. API vérifie le hash (bcrypt) -> génère access + refresh
3. Client stocke les tokens
4. Requêtes -> Authorization: Bearer <access>
5. Sur 401 (expiré) -> POST /auth/refresh -> nouvel access
6. POST /auth/logout -> refresh révoqué
```


## 11.3 Contrôle d'accès basé sur les rôles (RBAC)
| Rôle | Permissions principales |
|------|-------------------------|
| STUDENT | Gérer son profil, rechercher, postuler, messager |
| COMPANY | Publier/gérer offres, voir candidatures, payer |
| UNIVERSITY | Suivre étudiants, valider conventions, stats |
| ADMIN | Tout gérer, modérer, superviser |

## 11.4 Matrice de permissions (extrait)
| Action | STUDENT | COMPANY | UNIVERSITY | ADMIN |
|--------|:------:|:------:|:----------:|:-----:|
| Créer une offre | ✗ | ✓ | ✗ | ✓ |
| Postuler | ✓ | ✗ | ✗ | ✗ |
| Changer statut candidature | ✗ | ✓ | ✗ | ✓ |
| Valider convention | ✗ | ✗ | ✓ | ✓ |
| Bannir un utilisateur | ✗ | ✗ | ✗ | ✓ |

## 11.5 Implémentation (NestJS)
```typescript
@Injectable()
export class RolesGuard implements CanActivate {
  constructor(private reflector: Reflector) {}
  canActivate(ctx: ExecutionContext): boolean {
    const roles = this.reflector.get<Role[]>('roles', ctx.getHandler());
    if (!roles) return true;
    const { user } = ctx.switchToHttp().getRequest();
    return roles.includes(user.role);
  }
}
```
Usage : `@Roles(Role.COMPANY)` + `@UseGuards(JwtAuthGuard, RolesGuard)`.

## 11.6 Sécurité des mots de passe
- Hachage **bcrypt** (cost >= 12) ; jamais stocké en clair.
- Politique de complexité minimale et limitation des tentatives (anti-bruteforce).
- Réinitialisation par token à usage unique et à durée limitée.

## 11.7 Vérification de compte
- Vérification email (lien) et/ou téléphone (OTP SMS) avant activation complète.
- Vérification renforcée des entreprises (document) pour limiter les fraudes.

---

*Fin du Chapitre 11.*
