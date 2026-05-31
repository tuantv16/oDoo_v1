from odoo import api, fields, models, _
from odoo.exceptions import UserError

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

    state = fields.Selection(
        [
            ('available', 'Available'),
            ('borrowed', 'Borrowed'),
            ('lost', 'Lost'),
        ],
        string='Status',
        default='available',
        required=True
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('code', 'New') == 'New':
                vals['code'] = self.env['ir.sequence'].next_by_code('library.book.code') or 'New'

        return super().create(vals_list)
    
    def unlink(self):
        for record in self:
            if record.state == 'borrowed':
                raise UserError(_('Bạn không thể xóa bản ghi này vì tôi sử dụng unlink'))

        return super().unlink()

    def action_borrow(self):
        for record in self:
            if record.state != 'available':
                raise UserError(_('Chỉ sách đang Available mới có thể Borrow.'))
            record.state = 'borrowed'

    def action_return_available(self):
        for record in self:
            if record.state != 'borrowed':
                raise UserError(_('Chỉ sách đang Borrowed mới có thể trả về Available.'))
            record.state = 'available'

    def action_mark_lost(self):
        for record in self:
            if record.state == 'lost':
                raise UserError(_('Sách này đã ở trạng thái Lost.'))
            record.state = 'lost'

    author_id = fields.Many2one(
        comodel_name='library.author',
        string='Author id',
        required=True,
        ondelete='restrict'
    )

    category_ids = fields.Many2many(
        comodel_name='library.category',
        relation='library_book_category_rel',
        column1='book_id',
        column2='category_id',
        string='Categories'
    )

    published_date = fields.Date(
        string='Published Date'
    )

    pages = fields.Integer(
        string='Pages'
    )

    description = fields.Text(
        string='Description'
    )

    internal_note = fields.Text(
        string='Internal Note'
    )
