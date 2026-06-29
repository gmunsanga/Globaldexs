# Chapitre 18 — Design System (UI/UX)

## 18.1 Principes UX
- **Mobile-first** : conçu d'abord pour smartphones d'entrée de gamme.
- **Sobriété** : interfaces légères (faible consommation de data).
- **Accessibilité** : contrastes, tailles de texte, navigation simple.
- **Cohérence** : mêmes composants sur web et mobile.

## 18.2 Identité visuelle
| Élément | Valeur |
|---------|--------|
| Couleur primaire | Bleu confiance (#1565C0) |
| Couleur secondaire | Vert réussite (#2E7D32) |
| Couleur accent | Orange action (#F57C00) |
| Neutres | Gris (#212121 → #FAFAFA) |
| Erreur / Succès | #C62828 / #2E7D32 |
| Typographie | Inter / Roboto |


## 18.3 Tokens de design
| Token | Valeur |
|-------|--------|
| Espacement | 4, 8, 16, 24, 32 px |
| Rayon de bordure | 8 px (cartes), 12 px (boutons) |
| Élévation | niveaux 0–4 (ombres) |
| Breakpoints web | sm 640 / md 768 / lg 1024 / xl 1280 |

## 18.4 Bibliothèque de composants
| Composant | Web (Next.js) | Mobile (Flutter) |
|-----------|---------------|------------------|
| Boutons | shadcn/ui + Tailwind | Widgets thématisés |
| Champs de formulaire | React Hook Form | Form + validators |
| Cartes d'offre | OfferCard | OfferCard widget |
| Navigation | Navbar/Sidebar | BottomNavigationBar |
| Feedback | Toasts, modales | SnackBar, Dialog |

## 18.5 Parcours clés (UX)
- **Onboarding** : choix du rôle dès l'inscription.
- **Recherche** : filtres simples, résultats en cartes.
- **Candidature** : 3 étapes maximum.
- **Suivi** : statut visuel par badges colorés.

## 18.6 Maquettes (références)
Les maquettes haute-fidélité seront réalisées sous **Figma** et reliées au design
system (composants partagés, variables de couleur synchronisées avec le code).

---

*Fin du Chapitre 18.*
