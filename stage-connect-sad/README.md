# Stage Connect — Software Architecture Document (SAD)

Document d'architecture logicielle complet de **Stage Connect**, une plateforme
de mise en relation **Étudiants · Universités · Entreprises** pour la recherche
et la gestion de stages en République Démocratique du Congo.

## 📄 Document principal

👉 **[Stage_Connect_SAD.pdf](./Stage_Connect_SAD.pdf)** — Le document complet (55 pages, 24 chapitres).

## 📚 Sommaire des 24 chapitres

1. Présentation du projet
2. Analyse des besoins (fonctionnels & non fonctionnels)
3. Personas et cas d'utilisation
4. Architecture globale (monorepo, multi-clients)
5. Choix technologiques et justification
6. Architecture Backend NestJS
7. Architecture Flutter (Feature First + Clean Architecture)
8. Architecture Next.js
9. Modélisation de la base de données
10. API REST
11. Authentification et gestion des rôles
12. Module de paiement (Orange/Airtel/M-Pesa, Visa/Mastercard)
13. Notifications (FCM)
14. Stockage des fichiers (Cloudinary/MinIO)
15. Temps réel (WebSocket)
16. Architecture IA (versions futures)
17. Sécurité (OWASP, JWT, RBAC)
18. Design System (UI/UX)
19. Diagrammes UML
20. Déploiement (Docker, CI/CD, Cloud)
21. Stratégie de tests
22. Roadmap de développement
23. Conventions de code & Git Flow
24. Annexes techniques

## 🛠️ Stack technique

| Domaine | Technologie |
|---------|-------------|
| Web | Next.js, React, TypeScript |
| Mobile | Flutter, Dart |
| Backend | NestJS, TypeScript |
| Base de données | PostgreSQL |
| Auth | JWT + Refresh Tokens |
| Notifications | Firebase Cloud Messaging |
| Stockage | Cloudinary / MinIO |
| Paiement | Orange Money, Airtel Money, M-Pesa, Visa, Mastercard |
| Infra | Docker, Docker Compose, GitHub Actions, Nginx, HTTPS |

## 🔧 Régénérer le PDF

Les chapitres sont rédigés en Markdown dans le dossier [`docs/`](./docs/).
Pour reconstruire le PDF :

```bash
pip install xhtml2pdf markdown
python3 build_pdf.py
```

---

*Auteur : gmunsanga (L3 Informatique) — Édition Juin 2026*
