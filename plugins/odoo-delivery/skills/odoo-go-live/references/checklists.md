# Go-live checklists

## Technical

**All hosting types**
- [ ] `web.base.url` is the production URL, and `web.base.url.freeze` is set so an admin
      login from another URL does not change it.
- [ ] Outgoing mail server (or Odoo's) configured and tested; the domain's SPF, DKIM and DMARC
      records allow Odoo to send for it; catchall and bounce aliases and incoming mail aliases
      work.
- [ ] Scheduled actions (crons): the ones needed are active with the right frequency; nothing
      still disabled from a neutralized copy.
- [ ] Every staging or test copy of production is neutralized (`odoo-bin neutralize`, or Odoo.sh
      staging branches, which are neutralized automatically): mail servers, crons, webhooks,
      payment providers, e-invoicing and other connectors disabled there.
- [ ] Integrations point to the production endpoints with production credentials, and to
      nothing in test; payment providers and e-invoicing in production mode.
- [ ] Enterprise: the production database is registered with the subscription; a copy used for
      tests does not hold the production subscription.
- [ ] Backups automated, including the filestore, and one restore tested.
- [ ] Custom addons deployed at the tagged release, updated (`-u`), log free of errors.

**On-premise (and self-managed containers)**
- [ ] Workers and limits sized (`workers`, `max_cron_threads`, `limit_time_cpu`,
      `limit_time_real`, `limit_memory_soft`, `limit_memory_hard`), `proxy_mode` behind the
      reverse proxy, websocket/longpolling routed to `gevent_port` (16.0-17.0 also accept the
      old name `longpolling_port`).
- [ ] HTTPS with a valid certificate; `list_db = False`, `dbfilter` set; a strong master password
      (`admin_passwd`) or the database manager disabled.
- [ ] PostgreSQL version supported by the Odoo version, with its own backups and monitoring.
- [ ] Server log rotation and monitoring (disk, memory, response time) with alerts.

## Functional

- [ ] Users created with the right groups, companies and languages; invitations sent or
      passwords set by the users themselves; technical users for integrations with API keys.
- [ ] Access rights tested with one real user per role (not with the administrator).
- [ ] Document sequences continue the legacy numbering where the law requires it (invoices,
      credit notes), and the first numbers to be used are checked.
- [ ] Opening balances (stock, receivables, payables, general ledger, bank) loaded and reconciled,
      validation report signed.
- [ ] Lock dates set before the go-live date so nothing is posted in the migrated period.
- [ ] Taxes, fiscal positions and payment terms checked on a real first invoice and bill.
- [ ] Document layouts (quotation, invoice, delivery slip) checked with mandatory legal
      mentions, in each language used.
- [ ] Email templates and automatic emails reviewed: nothing sent to customers that should not
      be.
- [ ] Bank synchronization or statement import working for each bank journal.
- [ ] Hardware: printers, barcode scanners, point of sale terminals and payment terminals tested
      on site.
- [ ] Users trained; quick guides available; support channel announced.
