# Integration snippets

## External client, 16.0 to 18.0 (XML-RPC, standard library)

```python
import xmlrpc.client

URL, DB, LOGIN = "https://odoo.example.com", "prod", "integration@example.com"
KEY = load_secret("ODOO_API_KEY")          # an API key, never a password in code

common = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/common")
uid = common.authenticate(DB, LOGIN, KEY, {})
models = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/object", allow_none=True)

partners = models.execute_kw(
    DB, uid, KEY, "res.partner", "search_read",
    [[["is_company", "=", True]]],
    {"fields": ["name", "vat"], "limit": 100, "context": {"lang": "en_US"}},
)
```

## External client, 19.0 and 20.0 (JSON-2)

```python
import json
import urllib.request

URL, DB = "https://odoo.example.com", "prod"
KEY = load_secret("ODOO_API_KEY")


def call(model, method, **params):
    request = urllib.request.Request(
        f"{URL}/json/2/{model}/{method}",
        data=json.dumps(params).encode(),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {KEY}",
            "X-Odoo-Database": DB,          # needed when the server hosts several databases
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


partners = call("res.partner", "search_read",
                domain=[["is_company", "=", True]], fields=["name", "vat"], limit=100,
                context={"lang": "en_US"})
call("res.partner", "write", ids=[7], vals={"phone": "+32 2 000 00 00"})
```

Arguments are passed by name (`domain`, `fields`, `vals`, ...); `ids` selects the records the
method runs on; a method returning records returns their ids. The `api_doc` addon documents the
models and methods available on the database.

## Upsert on an external key (inside Odoo)

```python
def _upsert_from_payload(self, payloads):
    """payloads: list of dicts with 'ref' (external key) and values."""
    refs = [p["ref"] for p in payloads]
    existing = {p.x_external_ref: p for p in self.search([("x_external_ref", "in", refs)])}
    to_create = []
    for payload in payloads:
        vals = {"name": payload["name"], "x_external_ref": payload["ref"]}
        if payload["ref"] in existing:
            existing[payload["ref"]].write(vals)
        else:
            to_create.append(vals)
    return self.create(to_create)
```

Declare the unique constraint on `x_external_ref` (per company if multi-company) so a race
between two messages fails loudly instead of duplicating.

## Outbound call after commit (all versions)

```python
def _notify_wms(self):
    payload = [{"ref": picking.name, "state": picking.state} for picking in self]

    def send():
        # runs only if the transaction committed; must not touch the ORM of this cursor
        post_json(WMS_URL, payload, timeout=10)

    self.env.cr.postcommit.add(send)
```

For calls that may fail and must be retried, store a "to send" record and let a cron (or an
OCA `queue_job` job) process it in batches instead.

## Incoming webhook controller

18.0 and later, authenticated with the integration user's API key:

```python
from odoo import http
from odoo.http import request


class WmsWebhook(http.Controller):

    @http.route("/wms/stock-update", type="http", auth="bearer", methods=["POST"], csrf=False)
    def stock_update(self):
        data = request.get_json_data()
        request.env["stock.picking"]._apply_wms_update(data)   # validates and whitelists
        return request.make_json_response({"status": "ok"})
```

16.0 and 17.0 (no bearer auth): `auth="none"` or `auth="public"`, a shared secret sent in a
header, compared with `odoo.tools.consteq` against a value stored in `ir.config_parameter`,
then `request.env(user=<integration user id>)` (or `.with_user(...)`) to act as the integration
user, not as superuser. From 17.0, prefer an automation rule with the webhook trigger when the
logic fits in it.
