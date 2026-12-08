{
    'name': 'Gestión de vuelos',
    'summary': 'Administración de vuelos de aerolíneas',
    'description': 'Permite registrar y administrar vuelos.',
    'author': 'Ronaldo Gualoto',
    'category': 'Services',
    'version': '19.0.1.0.0',
    'application': True,
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/vuelo_views.xml',
    ],
}
