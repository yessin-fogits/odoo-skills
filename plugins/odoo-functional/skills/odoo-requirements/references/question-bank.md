# Discovery question bank, by business flow

Pick the questions that apply. Each one is here because its answer changes an Odoo design
decision; the decision is noted in brackets so the analyst knows why it matters.

## Across all flows

- Legal entities, countries, currencies; do entities trade with each other? [multi-company,
  inter-company rules, localizations]
- Users per department, and who must not see what (prices, margins, salaries, other
  companies)? [groups, record rules, licences]
- Languages for users and for documents sent to customers and suppliers? [languages, translated
  reports]
- Systems kept next to Odoo, and what they exchange with it? [integrations]
- History to bring into Odoo: how many years, which objects, what quality? [data migration
  scope]
- Approvals today: who approves what, above which amount? [approval rules, groups]

## Order to cash (CRM, Sales, Inventory, Invoicing)

- How do opportunities arrive, and who qualifies them? [CRM pipeline, lead sources]
- How is a price decided: list prices, customer prices, volume breaks, promotions, currency?
  [pricelists, discounts, loyalty]
- Who may give a discount, how much, and who approves above? [approval, discount limits]
- What do customers sign or confirm (quotation, online signature, deposit)? [online
  signature/payment, down payments]
- Is everything sold from stock, made to order, dropshipped, or a service? [routes, MTO,
  dropship, service products]
- Partial deliveries allowed? Backorders? Delivery cut-off times and carriers? [delivery policy,
  shipping connectors]
- Invoice on order or on delivery? Grouped invoices? Recurring invoices? [invoicing policy,
  subscriptions]
- Payment terms, deposits, credit limits, reminders? [payment terms, credit limit, follow-ups]
- Returns and credit notes: who decides, what happens to the goods? [returns, RMA, refunds]
- Sales commissions or incentives? [commissions, often custom or Enterprise]

## Procure to pay (Purchase, Inventory, Accounting)

- How are needs created: manual requests, minimum stock, from sales orders, from
  manufacturing? [replenishment rules, MTO, purchase requests]
- Supplier prices and lead times: kept per supplier? Tenders or blanket orders? [vendor
  pricelists, purchase agreements]
- Purchase approval levels? [purchase approval]
- Receipt control: quantity check, quality check, lots or serials? [receipt steps, quality,
  tracking]
- Vendor bills: matched to orders and receipts (2- or 3-way)? How do they arrive (paper, email,
  e-invoicing)? [bill control policy, digitization, EDI]
- Landed costs (freight, customs) added to product cost? [landed costs]

## Inventory and warehouse

- Warehouses, locations, bins; who moves what? [warehouses, locations, operation types]
- Steps for receipts and deliveries (1, 2 or 3 steps), cross-docking? [routes]
- Lots, serial numbers, expiry dates; for which products? [tracking, expiration]
- Units of measure: bought in one unit, stored or sold in another? [UoM, packaging]
- Inventory counts: yearly, cycle counts? [inventory adjustments]
- Valuation: perpetual or periodic, standard, average or FIFO cost? [costing method, stock
  valuation; hard to change later]
- Barcode scanning on the floor? [barcode app, hardware]

## Plan to produce (Manufacturing)

- Make to stock or to order? Bills of materials with variants, phantom kits, by-products?
  [BoM types]
- Routing: work centers, operations, times; do operators record time? [work orders]
- Subcontracting? Components sent to the subcontractor? [subcontracting]
- Quality checks during production? Maintenance of machines? [quality, maintenance]
- Planning: capacity, MRP run, how often? [replenishment, MPS]

## Record to report (Accounting)

- Country localization and fiscal obligations (VAT returns, e-invoicing, FEC/SAF-T, statutory
  reports)? [fiscal localization package; chosen once]
- Chart of accounts: standard localization or client-specific mapping? [chart of accounts]
- Analytic accounting: by project, department, product line? [analytic plans]
- Banks, statement import or synchronization, reconciliation volume? [bank journals, bank
  sync]
- Fiscal year, closing calendar, lock dates? [lock dates, closing]
- Opening balances: from which date and level of detail (open items or totals)? [data
  migration]

## Services and projects

- Fixed price, time and materials, milestones, retainers? [service invoicing policies]
- Timesheets: who records, how often, approval? [timesheets]
- Project profitability reporting? [analytic, project costing]
- Field interventions or support tickets? [field service, helpdesk, often Enterprise]

## People (HR)

- Employees, contracts, departments; which countries? [HR, payroll localization]
- Time off rules and approvals; attendance; expenses with approval? [time off, attendance,
  expenses]
- Payroll in Odoo or outside? [payroll is Enterprise and country-specific]

## Retail and online

- Shops, registers, offline needs, payment terminals, restaurant? [point of sale, hardware]
- Website, eCommerce, B2B or B2C prices, stock shown online? [website, eCommerce]

## Reporting

- The five reports the management reads every month, with a real sample of each. [standard
  reports, spreadsheets, custom reports]
- Documents sent to third parties (quotation, invoice, delivery slip) with their mandatory
  mentions. [report layouts]
