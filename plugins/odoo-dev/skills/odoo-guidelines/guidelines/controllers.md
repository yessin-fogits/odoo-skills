# Controllers

- Routes are methods decorated with `@route` on a `http.Controller` subclass.
  Always re-decorate an **override** with `@route` (an undecorated override
  still works: the framework auto-decorates it and logs a warning). An empty
  `@route()` keeps the parent's arguments and any argument overrides the
  parent's, except `type`, which an override can never change.
- Set the right `auth` on each route: `user`, `public` or `none` in every
  version, and `bearer` (API key in the `Authorization` header) from 18.0.
  A `public` route must not expose internal data or perform privileged writes
  (see the `odoo-security` skill). 20.0: `auth='bearer'` requires
  `bearer_scope` (which is only valid there).
- Route `type`: 16.0-18.0 `'http'` or `'json'`. 19.0+ `'http'`, `'jsonrpc'` or
  `'json2'`; `type='json'` is a deprecated alias of `'jsonrpc'` there
  (`odoo-bin upgrade_code --script 18.1-02-route-jsonrpc`).
- Keep business logic in models: the controller parses and checks the request,
  then calls a model method with plain values (see
  [Methods and extension points](orm.md#methods-and-extension-points)).
