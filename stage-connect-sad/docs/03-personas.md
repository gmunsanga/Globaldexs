# Chapitre 3 — Personas et Cas d'Utilisation

## 3.1 Personas

### 3.1.1 Persona 1 — Étudiant : « Jonathan »
| Attribut | Détail |
|----------|--------|
| Âge | 22 ans |
| Profil | Étudiant L3 Informatique, Kinshasa |
| Équipement | Smartphone Android d'entrée de gamme, data limitée |
| Objectif | Trouver rapidement un stage en développement |
| Frustrations | Offres introuvables, démarches longues, pas de réponse |
| Besoins | App légère, alertes, candidature simple |

### 3.1.2 Persona 2 — Recruteur entreprise : « Mme Kapinga »
| Attribut | Détail |
|----------|--------|
| Âge | 38 ans |
| Profil | Responsable RH d'une PME |
| Objectif | Recruter des stagiaires qualifiés rapidement |
| Frustrations | Trop de CV non pertinents, pas de filtrage |
| Besoins | Publier vite, filtrer, gérer les candidatures |

### 3.1.3 Persona 3 — Référent université : « Prof. Mbaya »
| Attribut | Détail |
|----------|--------|
| Âge | 50 ans |
| Profil | Responsable des stages d'une faculté |
| Objectif | Suivre les stages des étudiants, partenariats |
| Besoins | Tableau de bord, statistiques, validation conventions |

### 3.1.4 Persona 4 — Administrateur plateforme
| Attribut | Détail |
|----------|--------|
| Profil | Exploitant technique/modérateur |
| Objectif | Garantir le bon fonctionnement et la modération |
| Besoins | Gestion utilisateurs, modération, supervision |


## 3.2 Diagramme de cas d'utilisation (vue globale)

```
                         STAGE CONNECT
  +-------------------------------------------------------------+
  |                                                             |
  |   (S'inscrire / Se connecter)                               |
  |   (Gérer profil)                                            |
  |                                                             |
  |   ÉTUDIANT ---- (Rechercher offres)                         |
  |       |    ---- (Postuler à une offre)                      |
  |       |    ---- (Suivre candidatures)                       |
  |       |    ---- (Échanger via messagerie)                   |
  |                                                             |
  |   ENTREPRISE - (Publier une offre)                          |
  |       |    ---- (Gérer candidatures)                        |
  |       |    ---- (Payer un service premium)                  |
  |                                                             |
  |   UNIVERSITÉ - (Suivre étudiants)                           |
  |       |    ---- (Valider convention)                        |
  |       |    ---- (Consulter statistiques)                    |
  |                                                             |
  |   ADMIN ------ (Modérer)                                    |
  |            ---- (Gérer utilisateurs)                        |
  |            ---- (Superviser le système)                     |
  +-------------------------------------------------------------+
```

## 3.3 Description détaillée d'un cas d'utilisation

### UC-12 : Postuler à une offre de stage
| Élément | Description |
|---------|-------------|
| **Acteur principal** | Étudiant |
| **Préconditions** | Étudiant authentifié, profil complété, offre active |
| **Déclencheur** | L'étudiant clique sur « Postuler » |
| **Scénario nominal** | 1. L'étudiant ouvre une offre. 2. Il clique « Postuler ». 3. Il sélectionne son CV et écrit une lettre. 4. Il valide. 5. Le système enregistre la candidature (statut = REÇUE). 6. L'entreprise est notifiée. |
| **Scénarios alternatifs** | A1 : profil incomplet → invitation à compléter. A2 : déjà postulé → blocage. |
| **Postconditions** | Candidature créée et traçable, notifications envoyées |
| **Exigences liées** | BF-12, BF-13, BF-17 |

### UC-07 : Publier une offre de stage
| Élément | Description |
|---------|-------------|
| **Acteur principal** | Entreprise |
| **Préconditions** | Entreprise authentifiée et vérifiée |
| **Scénario nominal** | 1. Remplir le formulaire d'offre. 2. Définir critères (secteur, ville, durée). 3. Publier. 4. L'offre devient visible et recherchable. |
| **Postconditions** | Offre publiée, indexée pour la recherche |
| **Exigences liées** | BF-07, BF-09 |

---

*Fin du Chapitre 3.*
