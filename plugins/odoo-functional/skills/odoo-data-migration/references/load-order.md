# Load order

Load top to bottom. Configuration (company, localization, taxes, journals, warehouses) must be
done before step 1 (see `odoo-configuration`).

| Step | Object (model) | Depends on | Notes |
|---|---|---|---|
| 1 | Users (`res.users`) | groups, companies | Only internal users who log in; others are partners |
| 2 | Partner categories/tags, titles, industries | | |
| 3 | Companies as partners, then contacts (`res.partner`) | countries, states, tags | Load companies first, then contacts with `parent_id/id` |
| 4 | Bank accounts (`res.partner.bank`) | partners, banks | |
| 5 | Product categories (`product.category`) | accounts, costing method | Parent categories first |
| 6 | Units of measure (`uom.uom`), if new ones | UoM categories | Map to existing units when possible |
| 7 | Attributes and values | | Before products with variants |
| 8 | Products (`product.template`, then `product.product` for variant-specific data) | categories, UoM, taxes, attributes | Cost before any stock quantity |
| 9 | Supplier prices (`product.supplierinfo`) | products, partners | |
| 10 | Pricelists and items | products, categories, currencies | |
| 11 | Bills of materials and lines | products, work centers | Components before the BoMs that use them |
| 12 | Lots and serial numbers | products | Needed before stock quantities of tracked products |
| 13 | Stock quantities (inventory adjustment) | products, locations, lots, costs | Opening stock |
| 14 | Open sales and purchase orders, if migrated | partners, products, pricelists | Often re-entered instead of imported |
| 15 | Open customer invoices and vendor bills | partners, accounts, taxes, payment terms | Opening receivables and payables |
| 16 | Opening general ledger entry | accounts, journals | Excluding accounts covered by step 15 and stock |
| 17 | Projects, tasks, timesheets, employees, contracts, assets ... | as relevant | Per app in scope |

Each step: load on a copy, check counts and sums, then continue. Keep the external IDs stable
across rehearsals so every reload updates in place.
