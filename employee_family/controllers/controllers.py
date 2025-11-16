# -*- coding: utf-8 -*-
# from odoo import http


# class EmployeeFamily(http.Controller):
#     @http.route('/employee_family/employee_family', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/employee_family/employee_family/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('employee_family.listing', {
#             'root': '/employee_family/employee_family',
#             'objects': http.request.env['employee_family.employee_family'].search([]),
#         })

#     @http.route('/employee_family/employee_family/objects/<model("employee_family.employee_family"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('employee_family.object', {
#             'object': obj
#         })

