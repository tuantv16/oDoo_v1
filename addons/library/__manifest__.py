# -*- coding: utf-8 -*-
{
    'name': 'Library Management',
    'version': '1.0',
    'summary': 'Manage library students and teachers',
    'description': """
        Library Management Module
        - Manage students with id, name and age
        - Manage teachers with id, name and age
    """,
    'category': 'Education',
    'author': 'Your Name',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/student_views.xml',
        'views/teacher_views.xml',
        'views/school_views.xml',
        'views/score_views.xml',
        'views/library_book_views.xml',
        'views/library_author_views.xml',
        'views/library_category_views.xml',
        'views/menu_views.xml',
        'wizards/student_update_wizard_views.xml',
        'reports/student_report.xml', 
        'data/default_data.xml',
        'data/ir_sequence_data.xml',
        'data/library_product_sequence.xml',
        'views/library_product_views.xml',
        
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
