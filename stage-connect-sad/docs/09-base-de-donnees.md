# Chapitre 9 — Modélisation de la Base de Données

## 9.1 Vue d'ensemble
Le modèle relationnel PostgreSQL repose sur une entité **User** centrale,
spécialisée en profils (Student, Company, University) et reliée aux offres,
candidatures, messages, paiements et notifications.

## 9.2 Modèle Entité-Association (MEA) simplifié
```
USER 1---1 STUDENT_PROFILE
USER 1---1 COMPANY_PROFILE
USER 1---1 UNIVERSITY_PROFILE
COMPANY_PROFILE 1---* OFFER
OFFER 1---* APPLICATION *---1 STUDENT_PROFILE
USER 1---* MESSAGE (sender)
CONVERSATION 1---* MESSAGE
USER 1---* NOTIFICATION
USER 1---* PAYMENT
UNIVERSITY_PROFILE 1---* STUDENT_PROFILE (affiliation)
```


## 9.3 Dictionnaire des principales tables

### Table `users`
| Colonne | Type | Contraintes |
|---------|------|-------------|
| id | UUID | PK |
| email | VARCHAR(255) | UNIQUE, NOT NULL |
| phone | VARCHAR(20) | UNIQUE |
| password_hash | VARCHAR(255) | NOT NULL |
| role | ENUM(student,company,university,admin) | NOT NULL |
| is_verified | BOOLEAN | DEFAULT false |
| created_at | TIMESTAMP | DEFAULT now() |
| updated_at | TIMESTAMP | |

### Table `student_profiles`
| Colonne | Type | Contraintes |
|---------|------|-------------|
| id | UUID | PK |
| user_id | UUID | FK -> users, UNIQUE |
| first_name | VARCHAR(100) | NOT NULL |
| last_name | VARCHAR(100) | NOT NULL |
| university_id | UUID | FK -> university_profiles |
| field_of_study | VARCHAR(150) | |
| level | VARCHAR(20) | (L1..M2) |
| skills | TEXT[] | |
| cv_url | VARCHAR(500) | |

### Table `company_profiles`
| Colonne | Type | Contraintes |
|---------|------|-------------|
| id | UUID | PK |
| user_id | UUID | FK -> users, UNIQUE |
| company_name | VARCHAR(200) | NOT NULL |
| sector | VARCHAR(120) | |
| logo_url | VARCHAR(500) | |
| is_verified | BOOLEAN | DEFAULT false |

### Table `offers`
| Colonne | Type | Contraintes |
|---------|------|-------------|
| id | UUID | PK |
| company_id | UUID | FK -> company_profiles |
| title | VARCHAR(200) | NOT NULL |
| description | TEXT | NOT NULL |
| sector | VARCHAR(120) | |
| city | VARCHAR(100) | |
| duration_months | INT | |
| status | ENUM(draft,published,closed) | DEFAULT draft |
| is_boosted | BOOLEAN | DEFAULT false |
| created_at | TIMESTAMP | DEFAULT now() |

### Table `applications`
| Colonne | Type | Contraintes |
|---------|------|-------------|
| id | UUID | PK |
| offer_id | UUID | FK -> offers |
| student_id | UUID | FK -> student_profiles |
| cover_letter | TEXT | |
| status | ENUM(received,viewed,shortlisted,accepted,rejected) | DEFAULT received |
| created_at | TIMESTAMP | DEFAULT now() |
| UNIQUE(offer_id, student_id) | | (anti-doublon) |

### Tables messagerie / notifications / paiements
| Table | Colonnes clés |
|-------|---------------|
| conversations | id, participant_a, participant_b, created_at |
| messages | id, conversation_id, sender_id, content, read_at, created_at |
| notifications | id, user_id, type, payload(JSONB), is_read, created_at |
| payments | id, user_id, amount, currency, provider, status, reference, created_at |
| audit_logs | id, actor_id, action, entity, metadata(JSONB), created_at |

## 9.4 Index et performances
| Index | Table | But |
|-------|-------|-----|
| idx_offers_search | offers(sector, city, status) | Recherche filtrée |
| idx_offers_fts | offers USING GIN(to_tsvector(title+desc)) | Recherche plein-texte |
| idx_applications_student | applications(student_id) | Suivi candidatures |
| idx_messages_conv | messages(conversation_id, created_at) | Fil de discussion |

## 9.5 Intégrité et stratégie de données
- Clés étrangères avec `ON DELETE` maîtrisé (CASCADE / SET NULL selon le cas).
- Suppression logique (`deleted_at`) pour les données sensibles.
- Migrations versionnées via Prisma Migrate.
- Sauvegardes automatiques quotidiennes (PITR recommandé en production).

---

*Fin du Chapitre 9.*
