# Chapitre 2 — Analyse des Besoins

## 2.1 Méthodologie de recueil
Les besoins ont été identifiés via : observation du contexte RDC, interviews
informelles d'étudiants et d'entreprises, et analyse des solutions existantes.
Ils sont classés en **besoins fonctionnels (BF)** et **besoins non fonctionnels
(BNF)**, puis priorisés selon la méthode **MoSCoW** (Must / Should / Could /
Won't).

## 2.2 Besoins fonctionnels

### 2.2.1 Gestion des comptes et authentification
| Code | Besoin | Priorité |
|------|--------|----------|
| BF-01 | Inscription multi-rôles (étudiant, entreprise, université, admin) | Must |
| BF-02 | Connexion sécurisée (email/mot de passe, JWT) | Must |
| BF-03 | Rafraîchissement de session (refresh token) | Must |
| BF-04 | Réinitialisation de mot de passe | Must |
| BF-05 | Vérification d'email / numéro de téléphone | Should |
| BF-06 | Gestion du profil et des compétences | Must |

### 2.2.2 Gestion des offres de stage
| Code | Besoin | Priorité |
|------|--------|----------|
| BF-07 | Publication d'une offre par une entreprise | Must |
| BF-08 | Modification / suppression / clôture d'une offre | Must |
| BF-09 | Recherche et filtrage des offres (secteur, ville, durée) | Must |
| BF-10 | Mise en avant payante d'une offre (boost) | Should |
| BF-11 | Recommandation d'offres (IA, future version) | Could |

### 2.2.3 Candidatures
| Code | Besoin | Priorité |
|------|--------|----------|
| BF-12 | Postuler à une offre avec CV + lettre | Must |
| BF-13 | Suivi du statut (reçue, vue, présélectionné, accepté, refusé) | Must |
| BF-14 | Gestion des candidatures côté entreprise | Must |
| BF-15 | Validation académique de la convention par l'université | Should |


### 2.2.4 Communication et notifications
| Code | Besoin | Priorité |
|------|--------|----------|
| BF-16 | Messagerie temps réel étudiant/entreprise | Must |
| BF-17 | Notifications push (FCM) | Must |
| BF-18 | Notifications email | Should |
| BF-19 | Notifications in-app (cloche) | Must |

### 2.2.5 Paiements
| Code | Besoin | Priorité |
|------|--------|----------|
| BF-20 | Paiement Mobile Money (Orange, Airtel, M-Pesa) | Must |
| BF-21 | Paiement carte (Visa, Mastercard) | Should |
| BF-22 | Historique et facturation des transactions | Must |
| BF-23 | Gestion des abonnements (entreprise, université) | Should |

### 2.2.6 Statistiques et administration
| Code | Besoin | Priorité |
|------|--------|----------|
| BF-24 | Tableau de bord statistique (université, entreprise) | Should |
| BF-25 | Modération de contenu et utilisateurs (admin) | Must |
| BF-26 | Journal d'audit des actions sensibles | Should |

## 2.3 Besoins non fonctionnels (BNF)

| Code | Catégorie | Exigence | Cible mesurable |
|------|-----------|----------|-----------------|
| BNF-01 | Performance | Temps de réponse API | p95 < 400 ms |
| BNF-02 | Performance | Recherche d'offres | < 1 s |
| BNF-03 | Scalabilité | Architecture horizontalement scalable | x10 sans refonte |
| BNF-04 | Disponibilité | Taux de disponibilité | >= 99,5 % |
| BNF-05 | Sécurité | Conformité OWASP Top 10 | 0 vulnérabilité critique |
| BNF-06 | Sécurité | Chiffrement des données sensibles | TLS 1.2+ / bcrypt |
| BNF-07 | Maintenabilité | Couverture de tests | >= 70 % backend |
| BNF-08 | Portabilité | Conteneurisation | Docker partout |
| BNF-09 | Accessibilité | App mobile légère | APK < 25 Mo |
| BNF-10 | Compatibilité | Android 7+ / navigateurs modernes | - |
| BNF-11 | Observabilité | Logs centralisés + monitoring | Alerting actif |
| BNF-12 | Localisation | Français (FR) prioritaire | i18n prévu |

## 2.4 Matrice de traçabilité (extrait)
| Besoin | Objectif lié | Module |
|--------|--------------|--------|
| BF-07 | O1 | Offres |
| BF-09 | O2 | Recherche |
| BF-12 | O3 | Candidatures |
| BF-16 | O4 | Messagerie |
| BF-20 | O5 | Paiement |

---

*Fin du Chapitre 2.*
