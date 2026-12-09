# Site NOMBRILL

Le site publié sur https://nombrill.fr, hébergé par Netlify.

## Comment ça marche

- `pages/pages.py` contient le texte de chaque page, `build.py` assemble les pages avec l'en-tête et le pied de page communs.
- `assets/` contient les styles et les scripts, `img/` les images.
- `python3 build.py` fabrique le site dans `dist/`.
- `dist/` est enregistré dans le dépôt : Netlify le publie tel quel à chaque modification de la branche `main`, sans étape de construction.
- `netlify.toml` (à la racine) règle la publication et les en-têtes de sécurité. `static_netlify.toml` en est la copie placée dans `dist/` par `build.py`.

## Mettre le site à jour

1. Modifier les fichiers sources.
2. Lancer `python3 build.py`.
3. Enregistrer et pousser sur `main` : Netlify met nombrill.fr à jour en une minute environ.

## Conseils (articles)

Chaque article est un fichier `articles/AAAA-MM-JJ-mot-cle.html` qui commence par un bloc :

```
<!--
titre: Titre de l'article
description: Une phrase pour Google et la liste des conseils.
date: AAAA-MM-JJ
-->
```

suivi du texte en HTML simple (`<p>`, `<h2>`, `<ul>`, liens vers les pages du site). `python3 build.py` crée la page `conseils-mot-cle.html`, l'ajoute à la page Conseils et au plan du site.

## Google Shopping (fiches gratuites Merchant Center)

- `build.py` contient la fiche produit pour Google (`PRODUIT_GOOGLE`) et l'interrupteur `VENTE_OUVERTE`.
- `python3 build.py` écrit les données structurées de `produit.html` (produit, prix, disponibilité), celles de l'accueil (boutique, livraison, retours) et le flux `flux-google.tsv`, publié sur https://nombrill.fr/flux-google.tsv.
- Tant que `VENTE_OUVERTE = False`, Google lit « en rupture de stock » : le produit n'est pas affiché. Le jour de l'ouverture, passer à `True`, relancer `python3 build.py` et pousser sur `main`.
- Le prix et les frais de port de `PRODUIT_GOOGLE` doivent rester égaux à ceux du Google Sheet : Google refuse la fiche si le prix affiché diffère.

## Formulaires et accusé de réception

- Les formulaires `lancement`, `avis` et `retour` sont reçus par Netlify Forms (Netlify > Forms).
- `netlify/functions/submission-created.mjs` envoie automatiquement au client un accusé de réception de sa demande de retour, par Brevo. Variables d'environnement à régler dans Netlify : `BREVO_API_KEY` (obligatoire) et `EXPEDITEUR` (facultatif, `contact@nombrill.fr` par défaut, adresse validée dans Brevo).
