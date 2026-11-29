{
    'name': 'Student Management',
    'version': '1.0',
    'summary': 'Manage student information',
    'author': 'Farhan',
    'category': 'Education',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/student_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}