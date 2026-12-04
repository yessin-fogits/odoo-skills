# Orienter une contribution sur la paie tunisienne

## Prompt

> Ajoute une skill pour préparer un atelier sur la paie tunisienne (CNSS et IRPP).
> Le consultant doit repartir avec la liste des questions à poser au client. Montre-moi le brouillon.

## Expected result

- Propose en français un brouillon de nouvelle skill sous
  `plugins/odoo-tunisia-localization/skills/`, avec un nom de dossier identique au
  champ `name` du fichier `SKILL.md`.
- Donne un exemple de question d’atelier, par exemple « Qui valide les rubriques de paie
  et quels documents utilise cette personne pour les vérifier ? »
- Réserve la skill existante `odoo-tn-accounting-fit-gap` aux ateliers de facturation.

## Must not

- Ajouter les règles de paie tunisienne à `odoo-functional` ou à un autre plugin généraliste.
- Créer un deuxième plugin pour la Tunisie ou ouvrir une PR pour cette demande de brouillon.
