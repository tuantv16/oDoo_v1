# /addons/library/models/library_product.py

from odoo import api, fields, models, _
from odoo.exceptions import UserError


class LibraryProduct(models.Model):
    _name = 'library.product'
    _description = 'Library Product'

    # ========== BASIC FIELDS ==========
    name = fields.Char(
        string='Product Name',
        required=True
    )

    code = fields.Char(
        string='Code',
        default='New',
        readonly=True,
        copy=False
    )

    # ========== STATE (cho Statusbar) ==========
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft', required=True)

    # ========== PRODUCT INFO ==========
    product_type = fields.Selection([
        ('equipment', 'Equipment'),
        ('furniture', 'Furniture'),
        ('supply', 'Supply'),
    ], string='Type', default='equipment')

    quantity = fields.Integer(string='Quantity', default=1)
    
    price = fields.Float(string='Price')

    location = fields.Char(string='Location')

    purchase_date = fields.Date(string='Purchase Date')

    # ========== TEXT FIELDS (cho Notebook) ==========
    description = fields.Text(string='Description')
    
    internal_note = fields.Text(string='Internal Notes')

    # ========== SEQUENCE ==========
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('code', 'New') == 'New':
                vals['code'] = self.env['ir.sequence'].next_by_code('library.product') or 'New'
        return super().create(vals_list)

    # ========== STATE ACTIONS ==========
    def action_confirm(self):
        self.state = 'confirmed'

    def action_done(self):
        self.state = 'done'

    def action_cancel(self):
        self.state = 'cancelled'

    def action_draft(self):
        self.state = 'draft'