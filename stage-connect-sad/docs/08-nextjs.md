# Chapitre 8 — Architecture Next.js (Web)

## 8.1 Principes
Le frontend web utilise **Next.js (App Router)** avec React et TypeScript. Il
combine rendu serveur (**SSR**) pour le SEO des offres publiques et rendu client
pour les espaces authentifiés (dashboards).

## 8.2 Structure des dossiers
```
apps/web/src/
├── app/                     # App Router (routes)
│   ├── (public)/            # Pages publiques (SEO/SSR)
│   │   ├── page.tsx         # Accueil
│   │   └── offers/
│   ├── (auth)/              # Connexion / inscription
│   ├── (dashboard)/         # Espaces protégés par rôle
│   │   ├── student/
│   │   ├── company/
│   │   ├── university/
│   │   └── admin/
│   └── layout.tsx
├── components/              # UI réutilisable
├── features/                # Logique par domaine
├── lib/                     # api client, auth, utils
├── hooks/                   # hooks réutilisables
├── store/                   # état global (Zustand)
└── styles/                  # Tailwind / design tokens
```


## 8.3 Stratégies de rendu
| Type de page | Rendu | Raison |
|--------------|-------|--------|
| Accueil, liste/détail d'offres publiques | SSR / ISR | SEO, fraîcheur |
| Dashboards (étudiant, entreprise...) | CSR (protégé) | Données privées |
| Pages statiques (CGU, à propos) | SSG | Performance |

## 8.4 Communication avec l'API
- Client HTTP centralisé (`lib/api.ts`) basé sur `fetch`/Axios.
- Intercepteur d'authentification : ajout du JWT, refresh sur 401.
- Gestion des données serveur via **TanStack Query** (cache, revalidation).

## 8.5 Gestion d'état
| Besoin | Outil |
|--------|-------|
| État serveur (données API) | TanStack Query |
| État global UI (thème, session) | Zustand |
| État de formulaire | React Hook Form + Zod |

## 8.6 Sécurité web
- Tokens en cookies **httpOnly** + SameSite (atténue XSS/CSRF).
- Protection des routes par middleware Next.js selon le rôle.
- Variables sensibles uniquement côté serveur (jamais exposées au client).

## 8.7 Performance et accessibilité
- Optimisation images (`next/image`), code splitting automatique.
- Lighthouse cible : Performance > 90, Accessibilité > 90.
- i18n prévu (français prioritaire).

---

*Fin du Chapitre 8.*
