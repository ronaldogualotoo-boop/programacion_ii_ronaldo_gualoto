# Ejecutar estos ejemplos dentro de `odoo shell`.

Equipo = env['equipo_prestamos.equipo_prestamos']
Etiqueta = env['equipo_prestamos.etiqueta']

# Consultar equipos y etiquetas.
equipos = Equipo.search([])
etiquetas = Etiqueta.search([])
len(equipos)
equipos.ids
equipos.mapped('name')
etiquetas.mapped('name')

# Mostrar equipos, incluyendo marca y etiquetas cuando existan.
for equipo in equipos:
    print('Código:', equipo.codigo_equipo)
    print('Nombre del equipo:', equipo.name)
    if equipo.marca_id:
        print('Marca:', equipo.marca_id.name)
    print('Estado:', equipo.estado)
    print('Etiquetas:', ', '.join(equipo.etiqueta_ids.mapped('name')))

# Buscar equipos por estado o nombre, y ordenar por nombre.
equipos_disponibles = Equipo.search([('estado', '=', 'disponible')])
equipos_mantenimiento = Equipo.search([('estado', '=', 'mantenimiento')])
cantidad_equipos_mantenimiento = len(equipos_mantenimiento)
print('Cantidad de equipos en mantenimiento:', cantidad_equipos_mantenimiento)
equipos_filtrados = Equipo.search([('name', 'ilike', 'laptop')])
equipos_ordenados = Equipo.search([], order='name')

# Operaciones entre recordsets.
a = Equipo.browse([1, 2, 3])
b = Equipo.browse([2, 3, 4])
union = a | b
interseccion = a & b
diferencia = a - b

# Usuario conectado al shell.
env.user.name
