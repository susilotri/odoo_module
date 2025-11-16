{
    'name': "employee_family",
    'summary': "Short (1 phrase/line) summary of the module's purpose",
    'description': """Projects Technical Test From PT. Megasurya Mas""",
    'author': "Tri Susilo",
    'website': "https://www.yourcompany.com",
    'category': 'Human Resources',
    'version': '0.1',
    'depends': ['base', 'hr', 'portal'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/employees.xml',
        'views/portal_list.xml',
        'views/portal_form.xml',
        'views/portal_form_edit.xml'
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'installable': True,
    'application': True,
}
