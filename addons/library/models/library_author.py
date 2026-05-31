from odoo import fields, models
class LibraryAuthor(models.Model):
    _name = 'library.author'
    _description = 'Library Author'
    
    name = fields.Char(
        string='Author Name',
        required=True
    )

    email = fields.Char(
        string='Email'
    )

    phone = fields.Char(
        string='Phone'
    )

    book_ids = fields.One2many(
        comodel_name='library.book',
        inverse_name='author_id',
        string='Books'
    )
