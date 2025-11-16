from odoo import http
from odoo.http import request, route
from odoo.addons.portal.controllers.portal import CustomerPortal

class EmployeeFamilyPortal(CustomerPortal):
    @route('/my/employee-family', auth='user', website=True)
    def portal_employee_family_list(self):
        employee = request.env['hr.employee'].sudo().search([('user_id', '=', request.env.user.id)], limit=1)

        if not employee:
            return request.render("Website.404")
        
        families = employee.family_ids

        return request.render('employee_family.portal_employee_family_list', {
            'families' : families,
            'employee' : employee
        })

      

    @route('/my/employee-family/create', auth='user', website=True)
    def portal_employee_family_create_form(self):
        return request.render('employee_family.portal_employee_family_create')


    @route('/my/employee-family/create/submit', type='http', auth='user', methods=['POST'], website=True)
    def create_employee_family_submit(self, **post):
        data = post
        required_fields = ['name', 'family_relation', 'date_of_birth']
        missing_fields = [field for field in required_fields if not data.get(field)]


        if missing_fields:
            return request.render('employee_family.portal_employee_family_create', {
                'error_message': 'Please fill all required fields.',
                'data': data 
            })
        
        employee = request.env['hr.employee'].sudo().search([('user_id', '=', request.env.user.id)], limit=1)
          
        data = {
            'name' : data.get('name'),
            'family_relation' : data.get('family_relation'),
            'date_of_birth' : data.get('date_of_birth'),
            'employee_id' : employee.id
        }
        request.env['employee.family'].sudo().create(data)

        return request.redirect('/my/employee-family')


    @route('/my/employee-family/<int:family_id>/edit', auth='user', website=True)
    def portal_employee_family_edit_form(self, family_id):
        family = request.env['employee.family'].sudo().browse(family_id)

        if not family:
            return request.render('Family not Found')
        
        return request.render('employee_family.portal_employee_family_edit', {
            'data' : family
        })


    @route('/my/employee-family/<int:family_id>/edit/submit', type='http', auth='user', methods=['POST'], website=True)
    def update_employee_family_submit(self, family_id, **post):
        family = request.env['employee.family'].sudo().browse(family_id)
        data = post
        required_fields = ['name', 'family_relation', 'date_of_birth']
        missing_fields = [field for field in required_fields if not data.get(field)]


        if missing_fields:
            return request.render('employee_family.portal_employee_family_create', {
                'error_message': 'Please fill all required fields.',
                'data': data 
            })
        
        data = {
            'name' : data.get('name'),
            'family_relation' : data.get('family_relation'),
            'date_of_birth' : data.get('date_of_birth')
        }

        family.write(data)

        return request.redirect('/my/employee-family')


