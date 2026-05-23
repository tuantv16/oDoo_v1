# -*- coding: utf-8 -*-
{
    'name': 'Library Management',
    'version': '1.0',
    'summary': 'Manage library students',
    'description': """
        Library Management Module
        - Manage students with id, name and age
    """,
    'category': 'Education',
    'author': 'Your Name',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/student_views.xml',
        'views/menu_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
