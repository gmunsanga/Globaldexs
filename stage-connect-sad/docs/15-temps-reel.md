# Chapitre 15 — Architecture Temps Réel (WebSocket)

## 15.1 Cas d'usage
- Messagerie instantanée étudiant/entreprise.
- Notifications in-app en direct (cloche).
- Indicateurs de présence et accusés de lecture.

## 15.2 Technologie
- **Socket.IO** via la passerelle WebSocket de NestJS (`@WebSocketGateway`).
- Authentification de la connexion par **JWT** (handshake).
- **Redis adapter** pour la scalabilité multi-instances (pub/sub).

## 15.3 Architecture
```
Client (Flutter/Web) <--WSS--> [NestJS WS Gateway]
                                     |
                                 [Redis Pub/Sub]
                                     |
                          (autres instances API)
```
Le Redis adapter permet de diffuser un message à un utilisateur connecté sur
n'importe quelle instance de l'API (indispensable pour le scaling horizontal).


## 15.4 Événements WebSocket
| Événement | Direction | Description |
|-----------|-----------|-------------|
| `connect` | client→serveur | Connexion authentifiée (JWT) |
| `message:send` | client→serveur | Envoi d'un message |
| `message:new` | serveur→client | Réception d'un message |
| `message:read` | bidirectionnel | Accusé de lecture |
| `typing` | bidirectionnel | Indicateur de saisie |
| `notification:new` | serveur→client | Nouvelle notification in-app |
| `presence` | serveur→client | Statut en ligne/hors ligne |

## 15.5 Flux d'un message
```
1. message:send (conversationId, content)
2. API valide les droits + persiste en base
3. API émet message:new vers le destinataire (room user:<id>)
4. Si destinataire hors ligne -> notification FCM
5. message:read quand le destinataire ouvre la conversation
```

## 15.6 Fiabilité
- Rooms par utilisateur (`user:<id>`) et par conversation.
- Reconnexion automatique côté client avec rejeu des messages manqués.
- Persistance systématique en base (le WebSocket n'est qu'un canal de transport).

---

*Fin du Chapitre 15.*
