Equipo = env['equipo_prestamos.equipo_prestamos']
EQUIPOS = [
    {
        'codigo_equipo': 'EQ-0101',
        'name': 'Laptop Dell Latitude 5440',
        'description': 'Tipo de equipo: laptop',
    },
    {
        'codigo_equipo': 'EQ-0102',
        'name': 'Laptop HP ProBook 450',
        'description': 'Tipo de equipo: laptop',
    },
    {
        'codigo_equipo': 'EQ-0103',
        'name': 'Proyector Epson EB-X51',
        'description': 'Tipo de equipo: proyector',
    },
    {
        'codigo_equipo': 'EQ-0101',
        'name': 'Cámara',
        'description': 'Tipo de equipo: cámara',
    },
    {
        'codigo_equipo': 'EQ-0104',
        'name': 'Laptop Dell Latitude 5440',
        'description': 'Tipo de equipo: laptop',
    },
]

creados = 0

for equipo in EQUIPOS:
    if Equipo.search_count([
        ('codigo_equipo', '=', equipo['codigo_equipo']),
    ]):
        print(f'{equipo["codigo_equipo"]} ya existe, no se creará.')
        continue

    Equipo.create(equipo)
    creados += 1
    print(f'Equipo {equipo["codigo_equipo"]} creado.')

env.cr.commit()
total = Equipo.search_count([])
print(f'\n{creados} equipos nuevos. Total en la base de datos: {total}')