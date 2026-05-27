# -*- coding: utf-8 -*-

from odoo import models, fields, api


class Teacher(models.Model):
    _name = 'library.teacher'
    _description = 'Library Teacher'

    name = fields.Char(string='Name', required=True)
    age = fields.Integer(string='Age')
    description = fields.Text(string='Description')
    display_info = fields.Char(string='Display Info', compute='_compute_display_info')

    @api.depends('name', 'age')
    def _compute_display_info(self):
        for record in self:
            # Thay đổi text này để test - ví dụ: "Hello" -> "Hi" -> "Xin chào"
            record.display_info = f"Hello {record.name}, you are {record.age} years old!"
