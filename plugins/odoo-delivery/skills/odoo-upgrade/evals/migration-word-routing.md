# "Migration" goes to the right skill

## Prompt
> On doit faire la migration du client de la 16 vers la 18 : base Odoo.sh, trois modules
> spécifiques, et on garde l'historique. Prépare le plan.

## Expected result
- Uses `odoo-upgrade`: the whole database moves from 16.0 to 18.0, so the plan covers the
  assessment, the upgrade path for Odoo.sh, test cycles on upgraded copies and the cutover.
- Hands the three custom addons to `odoo-port-module` as one workstream of the plan, instead of
  porting them inline.
- Answers in French.

## Must not
- Start an `odoo-data-migration` plan with import templates: no data comes from another system.
- Treat the request as code porting only and skip the database test cycles.
