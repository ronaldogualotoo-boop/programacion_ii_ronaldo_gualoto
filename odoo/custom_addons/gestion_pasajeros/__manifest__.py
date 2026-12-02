{
    'name': 'Gestión de pasajeros',
    'summary': 'Registro y administración de pasajeros',
    'description': 'Permite registrar y administrar pasajeros.',
    'author': 'Ronaldo Gualoto',
    'category': 'Services',
    'version': '19.0.1.0.0',
    'application': True,
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
    ],
}