from odoo import api, fields, models


class LibraryBook(models.Model):
    _name = 'library.book'
    _description = 'Library Book'

    code = fields.Char(
        string='Book Code',
        readonly=True,
        copy=False,
        default='New',
        index=True
    )

    name = fields.Char(
        string='Book Name',
        required=True
    )

    author = fields.Char(
        string='Author'
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('code', 'New') == 'New':
                vals['code'] = self.env['ir.sequence'].next_by_code('library.book.code') or 'New'

        return super().create(vals_list)