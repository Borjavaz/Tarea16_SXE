# -*- coding: utf-8 -*-

{
    'name': 'partner_chinese_stats',

    'summary': 'Módulo que permite ver el signo del horóscopo chino',

    'description': """
Este módulo extiende el modelo res_partner añadiendo los siguientes 3 campos a los contactos:
- Fecha de nacimiento
- Edad (calculada automáticamente)
- Signo del horóscopo chino (calculado automáticamente)
""",
    'author': "Empleado sufridor",
    'website': "https://www.nocobrolosuficiente.com",

    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base', 'contacts'],

    # always loaded
    'data': [
        #'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}
