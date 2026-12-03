---
name: odoo-integration
description: >-
  Designs and builds integrations between Odoo 16.0 to 20.0 and other systems (e-commerce,
  WMS, banks, CRM, BI, EDI, custom apps): picks the right mechanism for the version and hosting
  (XML-RPC/JSON-RPC, JSON-2 API from 19.0, webhooks from 17.0, controllers, crons, queues),
  then makes it idempotent, secure and recoverable. Use for "connect Odoo to...", "sync
  products/orders with...", "call the Odoo API", "webhook", "API Odoo", "intégration",
  "synchronisation".
---

# Integrate Odoo with another system

Integrations fail in production for the same reasons every time: duplicates after a retry, an
admin password in a script, an external call made inside a transaction that later rolls back, a
deprecated API chosen for a new project. Decide the mechanism first, then apply the rules below.

## 1. Context

Resolve version, edition and hosting (`odoo-version` skill). Hosting changes the options:
**Odoo Online** accepts no custom module, so no custom controller or Python: only the external
API and, from 17.0, automation rules with webhooks. Odoo.sh and on-premise accept everything.

Then write down: direction (into Odoo, out of Odoo, both), trigger (event, schedule, user
action), volume and latency needed, which system is the master of each object, and what must
happen when the other side is down.

## 2. Choose the mechanism

| Need | 16.0 | 17.0-18.0 | 19.0-20.0 |
|---|---|---|---|
| External system reads/writes Odoo | XML-RPC `/xmlrpc/2/object` or JSON-RPC `/jsonrpc`, with an API key as password | same | **JSON-2** `POST /json/2/<model>/<method>` with `Authorization: Bearer <api key>`; XML-RPC/JSON-RPC are deprecated (removal planned in 22.0), do not start new projects on them |
| Odoo notifies another system on an event | custom module (override or automated action calling Python) | automation rule + server action "Send Webhook Notification" | same |
| Another system pushes events into Odoo | custom controller | automation rule with the webhook trigger (generated URL), or a custom controller | same |
| Custom endpoint with token auth | `auth='public'`/`'none'` + your own token check | 18.0: `auth='bearer'` (user API key) | `auth='bearer'` (20.0 with `bearer_scope`) |
| Slow or high-volume outbound calls | cron in batches, or OCA `queue_job` | same | same |
| Files (EDI, CSV, SFTP) | cron that imports with external IDs | same | same |

Snippets for each are in [references/snippets.md](references/snippets.md).

## 3. Rules for every integration

- **Dedicated user.** One technical user per integration, with only the groups it needs, and an
  API key (Preferences > Account Security), never an administrator's password. Its name shows
  in the chatter, so it is traceable.
- **Idempotent writes.** Every object coming from outside carries its external reference: an
  external ID (`ir.model.data`, `__import__` or a dedicated module name) or a dedicated field
  with a unique constraint. Writes are upserts on that key, so replaying a message never
  duplicates.
- **Batch.** `search_read` with explicit `fields`, `limit` and `order`; `create` with a list of
  values; never one call per record when a list works.
- **Context.** Pass `lang`, `tz`, and for multi-company `allowed_company_ids` explicitly; set
  `active_test: False` only when archived records must be seen.
- **Outbound calls after commit.** Never call the other system in the middle of a write: if the
  Odoo transaction rolls back, the other side has already changed. Use
  `self.env.cr.postcommit.add(callback)`, a cron, or a queue job, with a timeout on every HTTP
  request.
- **Errors are data.** Log each exchange (payload reference, status, error) on a model or with
  the automation rule's webhook logging, retry with backoff on network errors and serialization
  failures, and surface what stays failed to a human (activity, email, dashboard).
- **Security.** Webhook secrets compared with `odoo.tools.consteq`; incoming payloads validated
  and whitelisted, never written raw with `sudo()` (see `odoo-security`); credentials in
  `ir.config_parameter` or the server environment, never in code.

## 4. Deliverable

An integration note for the team and the client: flows (object, direction, trigger, master),
mechanism per flow with the version reason, field mapping with the external key, error handling
and monitoring, credentials and users to create, and the test scenarios (normal, duplicate
message, other side down, invalid payload). Then the code, built with `odoo-develop`.
