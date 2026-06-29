# Chapitre 19 — Diagrammes UML

## 19.1 Diagramme de classes (extrait, domaine)
```
+-----------------+        +---------------------+
|      User       |1      1|   StudentProfile    |
+-----------------+--------+---------------------+
| id: UUID        |        | firstName           |
| email           |        | lastName            |
| role: Role      |        | skills: string[]    |
| passwordHash    |        | cvUrl               |
+--------+--------+        +----------+----------+
         |1                           |1
         |                            |*
         |1                  +--------v---------+
+--------v---------+         |   Application    |
| CompanyProfile   |1      * +------------------+
+------------------+---------| status           |
| companyName      |  Offer  | coverLetter      |
+------------------+         +------------------+
```

## 19.2 Diagramme de composants
```
[Mobile Flutter]      [Web Next.js]
        \                 /
         \               /
        [ API Gateway / Nginx ]
                 |
        [ NestJS API (modules) ]
        /    |       |       \
 [Auth] [Offers] [Payments] [Messaging]
        |        |        |
   [PostgreSQL][Redis][Storage/FCM]
```


## 19.3 Diagramme de séquence — Candidature
```
Étudiant   App      API        DB       FCM   Entreprise
   |        |        |          |        |        |
   |--postuler------>|          |        |        |
   |        |--POST /applications->|     |        |
   |        |        |--INSERT-->|       |        |
   |        |        |<--ok------|       |        |
   |        |        |--notify------------>|      |
   |        |        |          |        |--push->|
   |<--confirmation--|          |        |        |
```

## 19.4 Diagramme de séquence — Paiement Mobile Money
```
Client    API     Provider    Webhook
  |--POST /payments-->|         |
  |        |--initiate->|       |
  |        |<--pending--|       |
  |<--pending---------|         |
  |  (confirme PIN sur tel)     |
  |        |          |--webhook-->|
  |        |<--------- SUCCESS ---|
  |        |--effet métier-->     |
  |<--notif success---|           |
```

## 19.5 Diagramme de déploiement
```
+------------------- Serveur Cloud (VPS/Cloud) -------------------+
|  +---------+   +-------------+   +-----------+   +-----------+   |
|  | Nginx   |-->| API NestJS  |-->| PostgreSQL|   |  Redis    |   |
|  | (TLS)   |   | (conteneur) |   |(conteneur)|   |(conteneur)|   |
|  +---------+   +-------------+   +-----------+   +-----------+   |
|        |              |                                         |
+--------|--------------|-----------------------------------------+
         |              |
   [Clients Web]   [Stockage: Cloudinary/MinIO] [FCM] [PSP Paiement]
```

## 19.6 Diagramme de cas d'utilisation
Voir Chapitre 3 (section 3.2) pour la vue globale des cas d'utilisation.

---

*Fin du Chapitre 19.*
