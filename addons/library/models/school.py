from odoo import models, fields, api

class School(models.Model):
    _name = 'library.school'
    _description = 'Library School'

    name = fields.Char(string='Name', required=True)
    description = fields.Text(string='Description')
    #address = fields.Char(string='Address')
    # One2many: 1 school có nhiều student
    student_ids = fields.One2many('library.student', 'school_id', string='Students')

    display_info = fields.Char(
        string='Display Info',
        compute='_compute_display_info',
        store=True
    )

    @api.depends('name', 'description')
    def _compute_display_info(self):
        for record in self:
            record.display_info = f"{record.name} - {record.description}"