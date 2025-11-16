# -*- coding: utf-8 -*-

from odoo import models, fields, api


class EmployeeFamily(models.Model):
    _name = 'employee.family'
    _description = 'employee_family'

    name = fields.Char(string="Name")
    date_of_birth = fields.Date(string="Date Of Birth")
    family_relation = fields.Selection(
        selection=[
            ('father', 'Father'),
            ('mother', 'Mother'),
            ('husband', 'Husband'),
            ('wife', 'Wife'),
            ('sibling', 'Sibling'),
            ('child', 'Child'),
        ],
        string='Family Relation',
        default='father',
        required=True
    )
    employee_id = fields.Many2one(
        comodel_name='hr.employee',
        string='Employee',
        required=True,
        ondelete='restrict'
    )



class Employee(models.Model):
    _inherit= 'hr.employee'


    family_ids = fields.One2many('employee.family', 'employee_id', string='Employee Family')

