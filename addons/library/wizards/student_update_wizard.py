# -*- coding: utf-8 -*-

from odoo import models, fields, api


class StudentUpdateWizard(models.TransientModel):
    """Wizard để cập nhật hàng loạt thông tin student"""
    _name = 'student.update.wizard'
    _description = 'Student Update Wizard'

    new_description = fields.Text(string='New Description')
    add_age = fields.Integer(string='Add Years to Age', default=0)
    student_ids = fields.Many2many('library.student', string='Students')

    @api.model
    def default_get(self, fields_list):
        """Lấy các student đang được chọn từ list view"""
        res = super().default_get(fields_list)
        active_ids = self.env.context.get('active_ids', [])
        if active_ids:
            res['student_ids'] = [(6, 0, active_ids)]
        return res

    def action_update_students(self):
        """Cập nhật thông tin cho các student được chọn"""
        for student in self.student_ids:
            vals = {}
            if self.new_description:
                vals['description'] = self.new_description
            if self.add_age:
                vals['age'] = student.age + self.add_age
            if vals:
                student.write(vals)
        
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Success',
                'message': f'Updated {len(self.student_ids)} student(s)!',
                'type': 'success',
                'sticky': False,
            }
        }
