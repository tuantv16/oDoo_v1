# -*- coding: utf-8 -*-

from odoo import models, fields


class Student(models.Model):
    _name = 'library.student'
    _description = 'Library Student'

    name = fields.Char(string='Name', required=True)
    age = fields.Integer(string='Age')
