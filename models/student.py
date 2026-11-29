
from odoo import models, fields


class Student(models.Model):
    _name = 'student.management'
    _description = 'Student Management'

    name = fields.Char(string='Student Name', required=True)
    student_id = fields.Char(string='Student ID')
    department = fields.Char(string='Department')
    email = fields.Char(string='Email')
