# Chapitre 1 — Présentation du Projet

## 1.1 Introduction et contexte

La République Démocratique du Congo (RDC) compte une population estudiantine
importante et en croissance continue, avec des dizaines de milliers de diplômés
qui sortent chaque année des universités et instituts supérieurs. Pourtant, le
passage du monde académique au monde professionnel reste un point de friction
majeur. Le **stage**, qui constitue souvent la première porte d'entrée vers
l'emploi, est difficile à obtenir : l'information est dispersée, les démarches
sont informelles (relations personnelles, dépôt physique de dossiers), et il
n'existe pas de canal numérique fiable et centralisé reliant les trois acteurs
clés que sont **les étudiants**, **les universités** et **les entreprises**.

**Stage Connect** est une plateforme numérique (web + mobile) qui digitalise et
fluidifie l'ensemble du cycle de vie du stage : de la publication d'une offre par
une entreprise jusqu'au suivi de la candidature par l'étudiant et la validation
académique par l'université.

## 1.2 Problématique

Le projet répond à un ensemble de problèmes concrets observés en RDC :

| # | Problème constaté | Conséquence |
|---|-------------------|-------------|
| P1 | Absence de plateforme centralisée d'offres de stages | Les étudiants ratent des opportunités |
| P2 | Démarches manuelles et informelles | Lenteur, manque de transparence, favoritisme |
| P3 | Difficulté pour les entreprises de trouver des profils ciblés | Recrutement coûteux et peu efficace |
| P4 | Universités sans visibilité sur les stages de leurs étudiants | Suivi pédagogique difficile |
| P5 | Aucun historique numérique des candidatures | Perte d'informations, pas de statistiques |
| P6 | Communication dispersée (téléphone, WhatsApp, papier) | Manque de traçabilité |

## 1.3 Vision

> **Devenir la plateforme de référence en Afrique centrale pour la connexion
> entre les talents étudiants et le monde professionnel, en commençant par la
> RDC.**

Stage Connect ambitionne de transformer la recherche de stage et de premier
emploi en une expérience numérique simple, transparente, équitable et accessible
à tous, quel que soit le réseau personnel de l'étudiant.


## 1.4 Mission

La mission de Stage Connect se décline en quatre engagements :

1. **Connecter** efficacement les étudiants, universités et entreprises au sein
   d'un écosystème numérique unique.
2. **Simplifier** le processus de candidature et de recrutement de stages grâce à
   des outils numériques modernes (recherche intelligente, suivi en temps réel).
3. **Valoriser** les compétences des étudiants congolais auprès des employeurs.
4. **Outiller** les universités avec des données et un suivi des stages de leurs
   étudiants.

## 1.5 Objectifs

### 1.5.1 Objectif général

Concevoir et déployer une plateforme SaaS multi-acteurs (web + mobile) fiable,
sécurisée et évolutive permettant la gestion complète du cycle de vie d'un stage.

### 1.5.2 Objectifs spécifiques (SMART)

| Code | Objectif | Indicateur de succès |
|------|----------|----------------------|
| O1 | Permettre la publication d'offres de stage par les entreprises | Une entreprise publie une offre en moins de 5 min |
| O2 | Offrir une recherche de stages filtrée et géolocalisée | Résultats pertinents en < 1 s |
| O3 | Digitaliser le dépôt et le suivi des candidatures | 100% des candidatures traçables |
| O4 | Fournir une messagerie intégrée étudiant/entreprise | Échange sans quitter la plateforme |
| O5 | Intégrer les paiements mobiles RDC (services premium) | Orange/Airtel/M-Pesa fonctionnels |
| O6 | Offrir un tableau de bord statistique aux universités | KPIs disponibles par promotion |
| O7 | Garantir la sécurité des données personnelles | Conformité OWASP + chiffrement |

## 1.6 Proposition de valeur

Stage Connect se distingue par une approche **« 3 acteurs, 1 plateforme »** :

```
        +------------------+
        |   STAGE CONNECT  |
        +------------------+
         /        |        \
        /         |         \
  +---------+ +---------+ +-----------+
  |ÉTUDIANT | |  UNIV.  | | ENTREPRISE|
  +---------+ +---------+ +-----------+
   Trouve un   Suit ses    Recrute des
   stage       étudiants   talents
```

Là où les solutions existantes (groupes WhatsApp, sites d'emploi génériques)
ne servent qu'un seul acteur, Stage Connect crée un **réseau à effets croisés** :
plus il y a d'entreprises, plus la plateforme attire d'étudiants, ce qui attire à
son tour davantage d'entreprises et d'universités.


## 1.7 Valeur métier (Business Value)

### 1.7.1 Pour les étudiants
- Accès centralisé à toutes les offres de stages.
- Candidature en quelques clics avec CV numérique.
- Suivi transparent du statut des candidatures.
- Visibilité accrue auprès des entreprises (profil, compétences).

### 1.7.2 Pour les entreprises
- Vivier de talents qualifiés et filtrables.
- Réduction du coût et du temps de recrutement.
- Gestion centralisée des candidatures reçues.
- Image employeur valorisée.

### 1.7.3 Pour les universités
- Suivi numérique des stages de leurs étudiants.
- Statistiques d'insertion professionnelle.
- Renforcement des partenariats avec les entreprises.

### 1.7.4 Pour la plateforme (modèle économique)

| Source de revenus | Description | Cible |
|-------------------|-------------|-------|
| Abonnement entreprise | Forfaits Premium (offres illimitées, mise en avant) | Entreprises |
| Mise en avant d'offres | Boost payant d'une offre | Entreprises |
| Abonnement université | Tableau de bord analytique avancé | Universités |
| Services premium étudiant | CV pro, alertes prioritaires | Étudiants |
| Commission événementiel | Forums emploi, job dating en ligne | Tous |

## 1.8 Parties prenantes (Stakeholders)

| Partie prenante | Rôle | Intérêt principal |
|-----------------|------|-------------------|
| Étudiant | Utilisateur final | Trouver un stage |
| Entreprise | Recruteur | Trouver des talents |
| Université | Partenaire institutionnel | Suivre ses étudiants |
| Administrateur plateforme | Exploitant | Gérer et modérer le système |
| Investisseur (futur) | Financeur | Rentabilité, croissance |
| Encadreur académique | Évaluateur | Qualité du projet de soutenance |

## 1.9 Périmètre du projet (Scope)

### 1.9.1 Inclus dans la V1 (MVP étendu)
- Gestion des comptes et rôles (étudiant, entreprise, université, admin).
- Publication et recherche d'offres de stages.
- Candidatures et suivi de statut.
- Messagerie et notifications.
- Paiements (services premium).
- Tableaux de bord et statistiques.

### 1.9.2 Prévu pour les versions futures
- Recommandation intelligente par IA (matching profil/offre).
- Analyse automatique de CV.
- Module de signature électronique de conventions de stage.
- Extension à d'autres pays d'Afrique centrale.

### 1.9.3 Hors périmètre (V1)
- Gestion de la paie des stagiaires.
- Module e-learning / formation.

## 1.10 Facteurs clés de succès

1. **Adoption** par un nombre critique d'entreprises et d'universités.
2. **Fiabilité technique** (disponibilité, performance, sécurité).
3. **Simplicité d'usage** (UX mobile-first adaptée au contexte RDC).
4. **Confiance** (protection des données, lutte contre les arnaques).
5. **Accessibilité** (faible consommation de données, mode hors-ligne partiel).

---

*Fin du Chapitre 1.*
