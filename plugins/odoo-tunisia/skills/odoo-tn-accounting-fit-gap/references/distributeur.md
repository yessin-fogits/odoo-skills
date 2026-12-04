# Atelier pilote — distributeur fictif à Sfax

## Brief et hypothèses

Odoo 18 Enterprise sur Odoo.sh. Le distributeur vend deux unités à 12,345 TND HT l'unité et reprend parfois une unité. Il souhaite évaluer un connecteur El Fatoora. Le comptable demande que l'avoir reste rattaché à la facture d'origine. Le responsable facturation veut pouvoir reprendre le traitement après une coupure réseau.

Le jeu de calcul isole le prix et la quantité. Sur la copie de démonstration, utiliser un article sans taxe ni frais pour cette première passe. Avant la recette client, ajouter la variante fiscale applicable et faire compléter les comptes, taxes, frais, arrondis et totaux attendus par le comptable.

## Extrait de fit-gap avant démonstration

| ID | Besoin | Solution candidate | Preuve attendue et responsable |
|---|---|---|---|
| TN-01 | Facturer en TND | Paramétrage, à vérifier | Facture PDF et écritures rapprochées par le comptable |
| TN-02 | Reprendre une unité | Standard, à vérifier | Avoir lié à la facture et solde résiduel vérifiés par le consultant |
| TN-03 | Suivre les envois El Fatoora | Addon tiers, à vérifier | Version et devis éditeur, conditions de maintenance, résultats des essais par le responsable intégration |

Chiffrage initial de TN-03 à compléter avec l'éditeur. Séparer licence et abonnement, installation sur la copie, paramétrage, essais de reprise et formation. L'accès au bac à sable et la disponibilité du comptable conditionnent le calendrier.

## Recette

| Cas | Action | Résultat attendu | Preuve |
|---|---|---|---|
| UAT-01 / TN-01 | Comptabiliser la vente des deux unités | Créance au débit et vente au crédit de 24,690 TND. Le PDF reprend le même total. | PDF et pièce comptable |
| UAT-02 / TN-02 | Émettre un avoir pour une unité puis le rapprocher de la facture impayée | L'avoir référence la facture, débite les ventes et crédite la créance de 12,345 TND. Il reste 12,345 TND à recevoir. | Avoir et détail du rapprochement |
| UAT-03 / TN-03 | Envoyer en environnement d'essai une facture conforme au jeu accepté par le fournisseur | Le gestionnaire retrouve l'accusé accepté rattaché à la facture et peut rapprocher son identifiant de la réponse externe. | Réponse de test et historique Odoo |
| UAT-04 / TN-03 | Soumettre un document de test dont une donnée requise manque, selon le jeu de rejet du fournisseur | Le gestionnaire voit le motif et le document à corriger. Il peut suivre la correction jusqu'à son acceptation. | Rejet, correction et accusé |
| UAT-05 / TN-03 | Simuler une réponse perdue après réception de la soumission | Le gestionnaire retrouve le résultat externe avant toute relance. Un seul document accepté correspond à la facture. Si le statut reste inconnu, la relance reste en attente de vérification. | Historique des tentatives et rapprochement externe |

Pour chaque cas, renseigner résultat observé, date, version, testeur, pièce justificative et décision. Tous les cas commencent au statut « à exécuter ». Le comptable valide TN-01 et TN-02, le responsable facturation valide TN-03 avec l'intégrateur.
