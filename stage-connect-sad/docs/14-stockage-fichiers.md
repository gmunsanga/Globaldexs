# Chapitre 14 — Architecture du Stockage des Fichiers

## 14.1 Besoins
Stockage de CV (PDF), photos de profil, logos d'entreprise et documents de
convention. Exigences : sécurité, scalabilité, URLs optimisées, et possibilité
d'auto-hébergement.

## 14.2 Choix : Cloudinary ou MinIO
| Option | Avantages | Usage |
|--------|-----------|-------|
| Cloudinary | CDN, transformation d'images, simple | Démarrage rapide (SaaS) |
| MinIO | Compatible S3, auto-hébergé, maîtrise des coûts | Souveraineté/échelle |

> **Décision :** abstraction `StorageProvider` permettant de basculer de
> Cloudinary (V1) vers MinIO (croissance) sans changer le code métier.

## 14.3 Flux d'upload sécurisé (URL pré-signée)
```
1. Client -> POST /files/sign (type, taille) 
2. API valide (type MIME, taille max) et renvoie une URL pré-signée
3. Client uploade directement le fichier vers le stockage
4. Client -> confirme l'URL à l'API (associe au profil/candidature)
```
Avantage : le fichier ne transite pas par l'API (performance + scalabilité).


## 14.4 Règles de validation
| Type de fichier | Formats | Taille max |
|-----------------|---------|-----------|
| CV | PDF | 5 Mo |
| Photo de profil | JPG, PNG, WEBP | 2 Mo |
| Logo entreprise | JPG, PNG, SVG | 2 Mo |
| Convention | PDF | 10 Mo |

## 14.5 Sécurité des fichiers
- Validation stricte du type MIME (pas seulement l'extension).
- Analyse antivirus recommandée pour les documents.
- Accès aux documents privés via URL signées à durée limitée.
- Noms de fichiers normalisés (UUID) pour éviter les collisions/injections.

## 14.6 Organisation du stockage
```
/cv/{studentId}/{uuid}.pdf
/avatars/{userId}/{uuid}.webp
/logos/{companyId}/{uuid}.png
/conventions/{applicationId}/{uuid}.pdf
```

---

*Fin du Chapitre 14.*
