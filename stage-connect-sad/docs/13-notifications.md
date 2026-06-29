# Chapitre 13 — Architecture des Notifications

## 13.1 Canaux
| Canal | Technologie | Usage |
|-------|-------------|-------|
| Push | Firebase Cloud Messaging (FCM) | Mobile + web |
| In-app | WebSocket + table notifications | Cloche temps réel |
| Email | SMTP / service transactionnel | Confirmations, alertes |
| SMS (futur) | Passerelle SMS | OTP, rappels critiques |

## 13.2 Architecture événementielle
```
Événement métier (ex: nouvelle candidature)
        |
   [EventEmitter / Redis Queue]
        |
   [NotificationService]
     |        |        |
  [FCM]   [WebSocket] [Email]
     |        |        |
  Mobile   In-app    Boîte mail
```
Le découplage par file (Redis/Bull) garantit que l'envoi de notifications
n'impacte pas le temps de réponse de l'action métier (traitement asynchrone).


## 13.3 Types de notifications
| Type | Déclencheur | Destinataire |
|------|-------------|--------------|
| APPLICATION_RECEIVED | Nouvelle candidature | Entreprise |
| APPLICATION_STATUS | Changement de statut | Étudiant |
| NEW_MESSAGE | Nouveau message | Destinataire |
| OFFER_MATCH | Offre correspondant au profil | Étudiant |
| PAYMENT_STATUS | Succès/échec paiement | Payeur |
| CONVENTION_VALIDATED | Validation université | Étudiant |

## 13.4 Modèle de données
`notifications(id, user_id, type, title, body, payload JSONB, is_read,
created_at)` — l'historique est conservé pour la cloche in-app.

## 13.5 Gestion des tokens FCM
- Enregistrement du token de l'appareil à la connexion (`/users/me/devices`).
- Plusieurs appareils par utilisateur supportés.
- Nettoyage des tokens invalides (retour d'erreur FCM).

## 13.6 Préférences utilisateur
- L'utilisateur peut activer/désactiver chaque canal et type.
- Respect des préférences avant tout envoi (table `notification_preferences`).

---

*Fin du Chapitre 13.*
