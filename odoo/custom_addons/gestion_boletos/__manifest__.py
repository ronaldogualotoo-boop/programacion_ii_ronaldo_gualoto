{
    'name': 'Gestión de boletos y reservas',
    'summary': 'Boletos de vuelo vinculados a pasajeros',
    'description': 'Permite reservar y administrar boletos de vuelo.',
    'author': 'Ronaldo Gualoto',
    'category': 'Services',
    'version': '19.0.1.0.0',
    'application': True,
    'depends': [
        'base',
        'gestion_pasajeros',
        'gestion_vuelos',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/boleto_views.xml',
    ],
}
