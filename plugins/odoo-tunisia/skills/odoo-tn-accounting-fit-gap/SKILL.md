---
name: odoo-tn-accounting-fit-gap
description: >-
  Prepare a French discovery workshop, fit-gap matrix and acceptance plan for a Tunisian Odoo invoicing project. Use for facturation tunisienne, avoir partiel, arrondis TND, qualification El Fatoora or a TTN connector estimate. Not for a general fit-gap outside Tunisian invoicing (odoo-fit-gap).
---

# Qualifier la facturation d'un projet tunisien

Lire `ODOO_PROJECT.md`. Relever version, édition, hébergement, sociétés, localisation et modules réellement installés, langues des documents et politique d'achat de connecteurs. Confirmer les données manquantes avec le consultant. Utiliser la langue attendue par le client.

## Atelier avec la comptabilité

- Demander une facture anonymisée, un avoir partiel et leurs écritures attendues. Identifier qui valide les montants, à quelle étape un document est considéré comme émis et comment il est rapproché du règlement.
- Relever les précisions de prix, les règles d'arrondi et les montants attendus en TND. Pour la TVA, le timbre et la retenue à la source, faire préciser par le comptable les cas applicables, les exceptions, la date d'effet et les pièces justificatives.
- Pour chaque règle fiscale, conserver la référence officielle datée, son périmètre, le validateur et la date de revue. Consulter le [ministère des Finances](https://www.finances.gov.tn/) pour retrouver le texte applicable. Marquer toute hypothèse en attente de validation.
- Si El Fatoora entre dans le périmètre, demander le statut d'adhésion, l'environnement d'essai, le responsable de la signature et la version du guide technique fourni par [Tunisie TradeNet](https://www.tradenet.com.tn/). Identifier le responsable du suivi des rejets et la procédure documentée pour retrouver une soumission incertaine.

## Décision et chiffrage

Créer une ligne par exigence avec identifiant, résultat attendu, catégorie, version testée, preuve, écart, responsable et scénario de recette. Utiliser les catégories de `odoo-functional:odoo-fit-gap` si disponible. Rejouer les cas sur une base de test correspondant au projet. Distinguer le résultat comptable, le rendu du document et son traitement par le connecteur.

Pour un addon tiers, relever éditeur, version, licence, coût récurrent, hébergement pris en charge, maintenance et conditions de montée de version. Estimer séparément paramétrage, intégration, recette et formation. Indiquer les hypothèses à lever avant devis. Si le bac à sable est indisponible, laisser la compatibilité du flux « à vérifier ».

## Recette et remise au client

Adapter le [cas du distributeur](references/distributeur.md) aux exemples approuvés. Livrer la matrice, l'estimation avec hypothèses, les scénarios et leurs preuves. Faire signer les écritures par le comptable et le circuit des rejets par le responsable facturation. Conserver les identifiants de test et résultats dans le dossier projet.
