{
    'name': "equipo_prestamos",

    'summary': "Gestión básica de equipos para préstamos",

    'description': """
Permite registrar equipos disponibles para préstamos y consultar su información básica.
    """,

    'author': "Ronaldo Gualoto",
    'website': "https://www.example.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Inventory',
    'version': '0.1',
    'application': True,

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'views/equipo_views.xml',
        'views/marca_views.xml',
        'views/etiqueta_views.xml',
        'views/pretamo_views.xml',
        'views/templates.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

