# Chapitre 12 — Architecture du Module de Paiement

## 12.1 Objectifs
Encaisser de manière fiable et sécurisée les services payants (abonnements
entreprises/universités, boost d'offres) via les moyens de paiement courants en
RDC : **Orange Money, Airtel Money, M-Pesa**, ainsi que **Visa/Mastercard**.

## 12.2 Principe : couche d'abstraction (Strategy Pattern)
```
        +------------------------+
        |   PaymentService       |
        |  (logique commune)     |
        +-----------+------------+
                    |
        +-----------v------------+
        |  PaymentProvider (IF)  |
        +--+------+------+----+--+
           |      |      |    |
   +-------v+ +---v---+ +v---+ +v--------+
   |Orange | |Airtel | |M-Pesa| |Card    |
   |Money  | |Money  | |      | |(Stripe)|
   +-------+ +-------+ +------+ +--------+
```
Chaque fournisseur implémente une interface commune (`initiate`, `verify`,
`handleWebhook`), ce qui permet d'ajouter un nouveau moyen de paiement sans
modifier la logique métier.


## 12.3 Flux de paiement Mobile Money
```
1. Client -> POST /payments (montant, provider, motif)
2. API crée un Payment (status=PENDING, reference unique)
3. API appelle le provider (Orange/Airtel/M-Pesa) -> push USSD/STK
4. Utilisateur confirme sur son téléphone (code PIN)
5. Provider -> Webhook -> API (/payments/webhook/:provider)
6. API vérifie la signature, met à jour status=SUCCESS/FAILED
7. API déclenche l'effet métier (activer abonnement, booster offre)
8. Notification envoyée à l'utilisateur
```

## 12.4 États d'un paiement
```
PENDING --> SUCCESS --> (effet métier appliqué)
   |  \--> FAILED
   \-----> EXPIRED (timeout sans confirmation)
SUCCESS --> REFUNDED (cas exceptionnel)
```

## 12.5 Sécurité et fiabilité
| Mesure | Description |
|--------|-------------|
| Idempotence | Clé `Idempotency-Key` pour éviter les doublons |
| Vérification webhook | Signature/secret du provider validés |
| Réconciliation | Vérification périodique des paiements PENDING |
| Journalisation | Toute transaction tracée (audit_logs) |
| Pas de stockage carte | Données carte gérées par le PSP (PCI-DSS) |
| Montants en entier | Stockés en plus petite unité, devise explicite |

## 12.6 Modèle de données paiement (rappel)
`payments(id, user_id, amount, currency, provider, status, reference,
idempotency_key, metadata JSONB, created_at, updated_at)`

## 12.7 Abonnements
- Table `subscriptions(id, user_id, plan, status, start_at, end_at)`.
- Tâche planifiée (cron) pour expirer/renouveler les abonnements.
- Webhooks de renouvellement pour les paiements récurrents (cartes).

---

*Fin du Chapitre 12.*
