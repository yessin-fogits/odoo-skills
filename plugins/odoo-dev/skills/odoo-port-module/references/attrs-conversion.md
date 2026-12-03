# Converting `attrs` and `states` (16.0 to 17.0)

From 17.0, `invisible`, `readonly`, `required` and `column_invisible` take a Python expression
evaluated on the record. `attrs="{...}"` and `states="..."` are no longer read.

## Rules

| 16.0 domain leaf | 17.0 expression |
|---|---|
| `('state', '=', 'draft')` | `state == 'draft'` |
| `('state', '!=', 'draft')` | `state != 'draft'` |
| `('state', 'in', ['draft', 'sent'])` | `state in ['draft', 'sent']` (or a tuple) |
| `('state', 'not in', ['done'])` | `state not in ['done']` |
| `('partner_id', '=', False)` | `not partner_id` |
| `('partner_id', '!=', False)` | `partner_id` |
| `('amount', '>', 0)` | `amount > 0` |
| `('parent.state', '=', 'draft')` in a one2many line view | `parent.state == 'draft'` |
| `('line_ids', '=', [])` | `not line_ids` |

Domain operators are prefix: `['|', A, B]` is `A or B`, `['&', A, B]` and plain `[A, B]` are
`A and B`, `['!', A]` is `not (A)`. Convert from the innermost operator out and add parentheses
whenever `and` and `or` mix.

`states="draft,sent"` on a button or field becomes `invisible="state not in ('draft', 'sent')"`.
When the element already has an `invisible` condition, combine both with `or`.

In a list, a column hidden for every row was `attrs="{'column_invisible': [...]}"` (whose domain
may only use `parent.` and context values): write `column_invisible="..."`. A per-row
`invisible` in a list hides the cell, not the column.

## Examples

```xml
<!-- 16.0 -->
<field name="date_done" attrs="{'invisible': ['|', ('state', '!=', 'done'), ('date_done', '=', False)],
                                'readonly': [('state', 'in', ['done', 'cancel'])]}"/>
<button name="action_confirm" type="object" string="Confirm" states="draft,sent"/>

<!-- 17.0+ -->
<field name="date_done" invisible="state != 'done' or not date_done"
       readonly="state in ('done', 'cancel')"/>
<button name="action_confirm" type="object" string="Confirm" invisible="state not in ('draft', 'sent')"/>
```

A field used in an expression must be present in the view (add it with `invisible="1"` if it is
not displayed), as in 16.0.

## Inherited views

An inheriting view that set `attrs` with `position="attributes"` must now set each attribute:

```xml
<!-- 16.0 -->
<field name="partner_id" position="attributes">
    <attribute name="attrs">{'readonly': [('state', '!=', 'draft')]}</attribute>
</field>

<!-- 17.0+ -->
<field name="partner_id" position="attributes">
    <attribute name="readonly">state != 'draft'</attribute>
</field>
```

Check the parent view of 17.0 first: if it already sets `readonly` on that element, decide
whether your condition replaces it or must be combined with it.
