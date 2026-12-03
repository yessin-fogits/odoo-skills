# Setup order and settings that are costly to change

## Decide before anything else

These settings shape every document created afterwards. Changing them later means correcting or
re-creating data, sometimes a new database.

| Setting | Why it is hard to change later | Decide |
|---|---|---|
| Company country and fiscal localization package | Installs the chart of accounts, taxes, fiscal positions and reports; switching after entries are posted is not supported | Country, localization package, chart variant |
| Company currency | Every posted amount is stored in it | Currency per company |
| Multi-company structure | Records are owned by companies; splitting or merging later means moving data | Which legal entities, which shared data (products, partners) |
| Inventory valuation (perpetual/periodic) and costing method per product category (standard, average, FIFO) | Changing it revalues stock and alters historical costs | Per product category, with the accountant |
| Lot and serial tracking per product | Existing quantities have no lots; switching means stock adjustments | Which products, from the first receipt |
| Units of measure and their categories | A product's unit category cannot change once it has moves | Unit per product, purchase unit, packaging |
| Warehouse steps (1, 2 or 3 step receipts and deliveries) | Changes the routes and operation types of all products of the warehouse; open transfers keep the old flow | Steps per warehouse, before the first transfer |
| Invoicing policy (ordered or delivered quantities) per product | Open orders keep their behaviour | Per product or category |
| Fiscal year and lock dates | Closing and reporting depend on them | Fiscal year end, closing calendar |
| Document sequences and their prefixes | Legal numbering must be continuous in many countries | Format per journal and document |

## Setup order

1. **Company**: legal data, logo, address, country, currency, fiscal localization, document
   layout, languages to install.
2. **Users and access**: user list with roles mapped to groups; multi-company allowed companies.
   Licences count by internal users on Enterprise.
3. **Accounting basics**: chart of accounts adjustments, taxes, fiscal positions, journals (bank,
   cash, sales, purchases), payment terms, bank accounts, fiscal year and lock dates, analytic
   plans if used.
4. **Products**: categories with costing and valuation, units of measure, attributes and
   variants, product types, taxes on products, routes on products/categories.
5. **Warehouses**: warehouses, locations, steps, routes, operation types, replenishment rules,
   lots/serials settings.
6. **Pricing**: currencies and rates, pricelists, discounts, loyalty or promotions.
7. **Flows by app**: Sales, Purchase, Manufacturing (work centers, bills of materials), Project
   and Timesheets, HR, Point of Sale, Website, in the order of the client's flows.
8. **Communication**: outgoing and incoming mail servers or aliases, email templates, document
   layouts and report footers, notification preferences.
9. **Automation**: approval rules, automation rules, scheduled actions to enable.
10. **Reporting**: favourite filters, dashboards, spreadsheet reports.

Install an app before configuring the flows that depend on it: installing apps late adds
settings and fields to existing screens and can change defaults.
