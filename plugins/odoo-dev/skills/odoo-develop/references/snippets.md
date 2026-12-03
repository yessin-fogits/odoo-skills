# Version-exact snippets

Schematic model `library.book` in addon `library_loans`. Copy the block of the project's version
only. Each block was checked against the Odoo source of its version.

## Manifest (all versions)

```python
{
    "name": "Library Loans",
    "version": "18.0.1.0.0",          # <series>.<major>.<minor>.<patch>
    "category": "Services",
    "summary": "Track book loans",
    "author": "Your Company",         # 19.0+ log a warning when it is missing
    "depends": ["mail"],
    "data": [
        "security/library_security.xml",
        "security/ir.model.access.csv",   # 20.0: "security/ir.access.csv"
        "views/library_book_views.xml",
        "views/library_menus.xml",
    ],
    "license": "LGPL-3",
    "installable": True,
}
```

## Model

### 16.0 to 18.0

```python
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class LibraryBook(models.Model):
    _name = "library.book"
    _description = "Library Book"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(required=True, tracking=True)
    isbn = fields.Char(index=True)
    copies = fields.Integer(default=1)
    state = fields.Selection(
        [("draft", "Draft"), ("available", "Available")], default="draft", tracking=True)
    company_id = fields.Many2one(
        "res.company", required=True, default=lambda self: self.env.company)

    _sql_constraints = [
        ("isbn_company_uniq", "unique(isbn, company_id)", "ISBN must be unique per company."),
    ]

    @api.constrains("copies")
    def _check_copies(self):
        for book in self:
            if book.copies < 0:
                # 18.0: prefer self.env._ with the same arguments
                raise ValidationError(_("Copies cannot be negative."))

    def action_make_available(self):
        self.write({"state": "available"})
```

Display name, 16.0:

```python
    def name_get(self):
        return [(book.id, f"[{book.isbn}] {book.name}" if book.isbn else book.name) for book in self]
```

Display name, 17.0 and 18.0 (`name_get` is deprecated in 17.0 and removed in 18.0):

```python
    @api.depends("name", "isbn")
    def _compute_display_name(self):
        for book in self:
            book.display_name = f"[{book.isbn}] {book.name}" if book.isbn else book.name
```

### 19.0 and 20.0

```python
from odoo import api, fields, models
from odoo.exceptions import ValidationError


class LibraryBook(models.Model):
    _name = "library.book"
    _description = "Library Book"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(required=True, tracking=True)
    isbn = fields.Char(index=True)
    copies = fields.Integer(default=1)
    state = fields.Selection(
        [("draft", "Draft"), ("available", "Available")], default="draft", tracking=True)
    company_id = fields.Many2one(
        "res.company", required=True, default=lambda self: self.env.company)

    _isbn_company_uniq = models.Constraint(
        "UNIQUE(isbn, company_id)", "ISBN must be unique per company.")

    @api.depends("name", "isbn")
    def _compute_display_name(self):
        for book in self:
            book.display_name = f"[{book.isbn}] {book.name}" if book.isbn else book.name

    @api.constrains("copies")
    def _check_copies(self):
        for book in self:
            if book.copies < 0:
                raise ValidationError(self.env._("Copies cannot be negative."))

    def action_make_available(self):
        self.write({"state": "available"})
```

## Views

### 16.0

```xml
<odoo>
    <record id="library_book_view_tree" model="ir.ui.view">
        <field name="name">library.book.view.tree</field>
        <field name="model">library.book</field>
        <field name="arch" type="xml">
            <tree>
                <field name="name"/>
                <field name="isbn"/>
                <field name="state"/>
            </tree>
        </field>
    </record>

    <record id="library_book_view_form" model="ir.ui.view">
        <field name="name">library.book.view.form</field>
        <field name="model">library.book</field>
        <field name="arch" type="xml">
            <form>
                <header>
                    <button name="action_make_available" type="object" string="Make available"
                            class="btn-primary" states="draft"/>
                    <field name="state" widget="statusbar"/>
                </header>
                <sheet>
                    <group>
                        <field name="name"/>
                        <field name="isbn" attrs="{'required': [('state', '=', 'available')]}"/>
                        <field name="copies"/>
                        <field name="company_id" groups="base.group_multi_company"/>
                    </group>
                </sheet>
                <div class="oe_chatter">
                    <field name="message_follower_ids"/>
                    <field name="activity_ids"/>
                    <field name="message_ids"/>
                </div>
            </form>
        </field>
    </record>

    <record id="library_book_action" model="ir.actions.act_window">
        <field name="name">Books</field>
        <field name="res_model">library.book</field>
        <field name="view_mode">tree,form</field>
    </record>
</odoo>
```

### 17.0

Same as 16.0 except the conditional attributes, which are Python expressions:

```xml
<button name="action_make_available" type="object" string="Make available"
        class="btn-primary" invisible="state != 'draft'"/>
<field name="isbn" required="state == 'available'"/>
<!-- in a list: column_invisible="..." hides the whole column -->
```

### 18.0, 19.0 and 20.0

```xml
<record id="library_book_view_list" model="ir.ui.view">
    <field name="name">library.book.view.list</field>
    <field name="model">library.book</field>
    <field name="arch" type="xml">
        <list>
            <field name="name"/>
            <field name="isbn"/>
            <field name="state"/>
        </list>
    </field>
</record>

<record id="library_book_view_form" model="ir.ui.view">
    <field name="name">library.book.view.form</field>
    <field name="model">library.book</field>
    <field name="arch" type="xml">
        <form>
            <header>
                <button name="action_make_available" type="object" string="Make available"
                        class="btn-primary" invisible="state != 'draft'"/>
                <field name="state" widget="statusbar"/>
            </header>
            <sheet>
                <group>
                    <field name="name"/>
                    <field name="isbn" required="state == 'available'"/>
                    <field name="copies"/>
                    <field name="company_id" groups="base.group_multi_company"/>
                </group>
            </sheet>
            <chatter/>
        </form>
    </field>
</record>

<record id="library_book_action" model="ir.actions.act_window">
    <field name="name">Books</field>
    <field name="res_model">library.book</field>
    <field name="view_mode">list,form</field>
</record>
```

Kanban card: 16.0-17.0 `<templates><t t-name="kanban-box"><div class="oe_kanban_global_click">...`;
18.0+ `<templates><t t-name="card"><field name="name"/>...`.

### Inheriting an existing view (all versions)

```xml
<record id="view_order_form_inherit_library" model="ir.ui.view">
    <field name="name">sale.order.form.inherit.library</field>
    <field name="model">sale.order</field>
    <field name="inherit_id" ref="sale.view_order_form"/>
    <field name="arch" type="xml">
        <field name="payment_term_id" position="after">
            <field name="library_book_id"/>
        </field>
    </field>
</record>
```

Read the parent view of the project's version before writing the anchor: field names and
`name=` attributes on pages and groups move between versions.

## Groups and access rights

### Groups, 16.0 to 18.0

```xml
<record id="library_group_manager" model="res.groups">
    <field name="name">Library Manager</field>
    <field name="category_id" ref="base.module_category_services"/>
    <field name="implied_ids" eval="[(4, ref('base.group_user'))]"/>
    <field name="users" eval="[(4, ref('base.user_admin'))]"/>
</record>
```

### Groups, 19.0 and 20.0

```xml
<record id="res_groups_privilege_library" model="res.groups.privilege">
    <field name="name">Library</field>
    <field name="category_id" ref="base.module_category_services"/>
</record>
<record id="library_group_manager" model="res.groups">
    <field name="name">Manager</field>
    <field name="privilege_id" ref="res_groups_privilege_library"/>
    <field name="implied_ids" eval="[(4, ref('base.group_user'))]"/>
    <field name="user_ids" eval="[(4, ref('base.user_admin'))]"/>
</record>
```

Menus, views and actions restricted to a group: `groups_id` up to 18.0, `group_ids` from 19.0
(`<field name="group_ids" eval="[(4, ref('library_group_manager'))]"/>`), or the `groups`
attribute on `<menuitem>`, which works in every version.

### Access rights, 16.0 to 19.0

`security/ir.model.access.csv`:

```csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_library_book_user,library.book.user,model_library_book,base.group_user,1,0,0,0
access_library_book_manager,library.book.manager,model_library_book,library_loans.library_group_manager,1,1,1,1
```

Multi-company record rule (global: no `groups`), in `security/library_security.xml`:

```xml
<record id="library_book_rule_company" model="ir.rule">
    <field name="name">Library book: multi-company</field>
    <field name="model_id" ref="model_library_book"/>
    <field name="domain_force">[('company_id', 'in', company_ids)]</field>
</record>
```

### Access rights, 20.0

`security/ir.access.csv` (the `model_id` column holds the model name; the row without group is
a restriction applied to everyone):

```csv
id,name,model_id,group_id/id,operation,domain
access_library_book_user,library.book.user,library.book,base.group_user,r,
access_library_book_manager,library.book.manager,library.book,library_loans.library_group_manager,crud,
library_book_rule_company,Library book: multi-company,library.book,,crud,"[('company_id', 'in', company_ids)]"
```

## Test (all versions)

```python
from odoo.exceptions import ValidationError
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestLibraryBook(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.book = cls.env["library.book"].create({"name": "Dune", "isbn": "978-0441"})

    def test_negative_copies_are_refused(self):
        with self.assertRaises(ValidationError):
            self.book.copies = -1

    def test_make_available(self):
        self.book.action_make_available()
        self.assertEqual(self.book.state, "available")
```

Import it from `tests/__init__.py` (`from . import test_library_book`) or it never runs.
