# Community or Enterprise?

## Applications in Community 20.0

Read from the Odoo 20.0 Community source (`application: True` in each manifest). Everything a
Community database can install as an app:

Invoicing (`account`), Calendar, Contacts, CRM, Data Recycle, Fleet, Employees (`hr`),
Attendances, Expenses, Time Off, Recruitment, Skills Management, Live Chat, Lunch, Discuss,
Maintenance, Marketing Card, Email Marketing, SMS Marketing, Manufacturing (`mrp`), Point of Sale,
Restaurant, Project, To-Do, Purchase, Repairs, Sales (`sale_management`), Inventory (`stock`),
Surveys, Website, Events, Online Jobs, eCommerce (`website_sale`), eLearning.

The list is close for 16.0 to 19.0 but not identical: for another version, check the Apps menu of
a Community database of that version, or the odoo-semantic MCP server
(`check_module_exists(name, odoo_version)`, which reports the edition).

## Usually Enterprise only

Not in the Community list above, so a Community client cannot have them (verify for the version):

- Accounting (the full app: bank reconciliation widget, financial reports, assets, budgets,
  follow-ups; Community has Invoicing)
- Studio, Knowledge, Documents, Sign, Spreadsheet dashboards editing, Approvals
- Helpdesk, Field Service, Planning, Appointments
- Subscriptions, Rental
- Quality, PLM, Barcode, the shop-floor work order screens (`mrp_workorder`)
- Payroll and most payroll localizations, Appraisals, Referrals
- Marketing Automation, Social Marketing, WhatsApp
- Odoo IoT box support, Voice/VoIP

Several localization features (e-invoicing connectors, statutory reports) also live in
Enterprise modules: check the country's localization documentation for the version.

## What a Community fit-gap does instead

For an Enterprise-only need on Community: an OCA module for the version (if the policy allows
OCA and hosting is not Odoo Online), custom development, a process change, or the argument for an
Enterprise licence. Say which, with its cost, in the row.
