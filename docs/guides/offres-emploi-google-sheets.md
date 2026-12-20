---
layout: exercise
lang: fr
alternate: /guides/google-jobs-sheets-duplicates.html
other_lang: en
title: "Repérer les offres en double dans Google Sheets avec Google Jobs"
description: "Un exemple CSV de quatre offres, une formule Google Sheets et deux modèles pour trier les liens de candidature avant de programmer une collecte."
---

[SilentCoreTech](https://silentcoretech.com/products/data-robots/) · [Guides](index.md)

# Repérer les offres en double dans Google Sheets avec Google Jobs

Dans [ce fichier fictif de quatre offres](../sheet-kit/csv/google-jobs-scraper.csv), il reste **deux liens de candidature distincts**. La première offre est répétée et une autre ligne ne contient aucun lien.

[Essayer le contrôle gratuit](../sheet-kit/?src=guide#google-jobs-scraper) · [English guide](google-jobs-sheets-duplicates.md)

## Vérifier les lignes avant de les retirer

Importez le CSV dans une feuille vide. Gardez le poste en A, l’entreprise en B et le lien de candidature en C. Dans une feuille configurée avec les noms de fonctions en français et le point-virgule comme séparateur, recopiez cette formule depuis D2.

```
=SI(SUPPRESPACE(C2)="";"À vérifier";SI(NB.SI($C$2:C2;C2)>1;"Lien répété";"Premier lien"))
```

Les deux premières lignes de données ont chacune leur lien. La troisième est à vérifier à la source. La dernière reprend le premier lien. Plusieurs postes peuvent partager une page de recrutement, donc vérifiez le poste et la ville avant de les fusionner.

## Préparer le relevé quotidien

Le [modèle n8n](../workflows/n8n/google-jobs-to-google-sheets.json) ajoute les offres au tableau. Avec [Make](../workflows/make/google-jobs.make-blueprint.json), ajoutez vous-même la destination Google Sheets. Vérifiez la correspondance des colonnes et les limites de frais avant d’activer la programmation. Comparez deux journées sur le même onglet.

Le fichier d’exemple est gratuit. La collecte réelle peut être payante. [Voir les paramètres et le prix de Google Jobs](https://apify.com/om_kh/google-jobs-scraper).
