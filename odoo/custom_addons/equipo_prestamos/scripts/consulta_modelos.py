# Instancia de modelo
Etiqueta = env['equipo.prestamos.etiqueta']

# recuperar datos de la base de datos
etiquetas = Etiqueta.search([])

# imprimir ids
etiquetas
etiquetas.ids

# ver lista de un campo específico
etiquetas.mapped('name')

#tamaño de arreglo de modelo 

len ( arreglo)
len (etiquetas)

# filtrar datos de base de datos
equipos.filtered(lambda e: e.estado == 'disponible')

# ordernar por un campo

# borrar caché de shell
env.cr.rollback()
env.invalidate_all()  # luego volver a montar los modelos y consultar en base de datos


#teoria de conjuntos 
a = Equipo.browse([1,2,3])
b = Equipo.browse([2,3,4])
a | b  # unión 
a & b  # intersección
a - b  # diferencia


# recorrer un recordset

for prestamo in env['equipo.prestamos.prestamo'].browse(self.ids):
    print('prestamo equipo' + prestamo.equipo_id.name)

for equipo in equipos:
    print("Nombre del equipo: " + equipo.name)
    if (equipo.marca_id):
        print("marca: "+ equipo.marca_id.name) 
        
# recorrer un recordset

for prestamo in env['equipo.prestamos.prestamo'].browse(self.ids):
    print('prestamo equipo'+prestamo.equipo_id.name)

Equipo=env['equipo.prestamos.equipos']
equipos=Equipo.search([])
for equipo in equipos:
    print("Nombre del equipo: "+equipo.name)
    if (equipo.marca_id):
        print("marca: "+equipo.marca_id.name)
   
# contexto de usuario     
env.user.name


# Consulta de grupos de Usuarios
env.ref('base.group_user')


# Consulta de contexto

env.context
{'lang': 'en_US', 'tz': 'Europe/Brussels', 'uid': 1}


# sudo - privilegios elevados

env['equipo.prestamos.prestamo'].sudo().search_count([])


#consultas

Equipo.search([('estado', '=', 'disponible')])
Equipo.search([('estado', '=', 'disponible'), ('name', '=', 'nueva laptop')])

equipos = Equipo.search([], order='name desc', limit=4, offset=0)
equipos.mapped('name')
['SILLA EJECUTIVA', 'NUEVA LAPTOP', 'MONITOR LG 32 PULGADAS', 'MONITOR 24"']

for equipo in equipos:
    print("Equipo nombre", equipo.name)
    print("Equipo codigo", equipo.codigo)

Equipo nombre SILLA EJECUTIVA
Equipo codigo SILLA1
Equipo nombre NUEVA LAPTOP
Equipo codigo abc1
Equipo nombre MONITOR LG 32 PULGADAS
Equipo codigo LG01
Equipo nombre MONITOR 24"
Equipo codigo MON24

for equipo in Equipo.search([], order='name desc', limit=4, offset=0):
    print("nombre equipo :", equipo.name)

nombre equipo : SILLA EJECUTIVA
nombre equipo : NUEVA LAPTOP
nombre equipo : MONITOR LG 32 PULGADAS
nombre equipo : MONITOR 24"

Equipo.search_count([])
Equipo.search_count([('estado', '=', 'disponible')])

# Dominios del rango
Equipo.search([('estado', '=', 'disponible')])
Equipo.search([('estado', '!=', 'disponible')])
Equipo.search([('estado', 'in' ['disponible','mantenimiento'])])

equipos = Equipo.search([('estado', '!=', 'disponible')])
equipos
equipo.prestamos.equipo(1,)

Equipo.search([('estado', 'in', ['disponible', 'mantenimiento'])])
equipo.prestamos.equipo(1, 2, 3, 4, 5, 6, 7)

equipos = Equipo.search([('estado', 'in', ['disponible', 'mantenimiento'])])
equipos
equipo.prestamos.equipo(1, 2, 3, 4, 5, 6, 7)

equipos = Equipo.search_count([('estado', 'in', ['disponible', 'mantenimiento'])])
equipos
7

equipos = Equipo.search_count([('estado', 'not in', ['disponible', 'mantenimiento'])])
equipos
7

equipos = Equipo.search_count([('name', 'like', 'moni')])
equipos
0

equipos = Equipo.search_count([('name', 'like', 'MONI')])
equipos
2

equipos = Equipo.search_count([('name', 'not like', 'MONI')])
equipos
2

equipos = Equipo.search_count([('name', 'ilike', 'moni')])
equipos
2

equipos = Equipo.search_count([('name', 'not ilike', 'moni')])
equipos
2

equipos = Equipo.search_count([('id', '>=', 3)])
equipos = Equipo.search_count([('id', '>', 3)])
equipos = Equipo.search_count([('id', '<=', 3)])
equipos = Equipo.search_count([('id', '<', 3)])
equipos = Equipo.search_count(['|', ('id', '<', 3)])

Equipo.search(['|', ('estado', '=', 'disponible'), ('categoria', '=', 'proyector')])
equipos = Equipo.search(['|', ('estado', '=', 'disponible'), ('categoria', '=', 'proyector')])
equipos
equipo.prestamos.equipo(1, 2, 3, 4, 5, 6, 7)

equipos = Equipo.search([('estado', '=', 'disponible'), '|', ('estado', '=', 'disponible'), ('categoria', '=', 'proyector')])

Equipo.search(['|', ('estado', '=', 'disponible'), ('categoria', '=', 'impresora')])
Equipo.search(['|', ('estado', '=', 'disponible'), ('categoria', '=', 'nueva laptop')])


def dominio_equipos(self, categoria=None, solo_disponibles=False):
    filtro = ()
    if categoria:
        filtro.append(('categoria', '=', categoria))
    if solo_disponibles:
        filtro.append(('estado', '=', 'disponible'))
    return self.env['equipo.prestamos.equipo'].search[filtro]

Equipo = env['equipo_prestamos.equipo_prestamos']

Equipo.search_read( [('estado', '=', 'disponible')],['name', 'codigo_equipo'])

Vuelo = env['gestion_vuelos.vuelo']
vuelo = Vuelo.search([('codigo', '=', 'ESCRIBE_AQUI_EL_CODIGO')], limit=1)
vuelo.read(['codigo', 'aerolinea', 'estado'])

vuelo.write({'estado': 'retrasado'})
env.cr.commit()
Etiqueta.create([
    {
        'name': 'Equipo de oficina',
        'codigo': 'eq011',
        'descripcion': 'descripcion equipos de oficina',
    },
    {
        'name': 'Mesas de oficina',
        'codigo': 'eq012',
        'descripcion': 'descripcion mesas de oficina',
    },
])

Etiqueta = env['equipo.prestamos.etiqueta']
Etiqueta.create([{'name': 'Equipo de oficina', 'codigo': 'eq011', 'descripcion': 'descripcion equipos de oficina'}, {'name': 'Mesas de oficina', 'codigo': 'eq012', 'descripcion': 'descripcion mesas de oficina'}])
env.cr.commit()

equipo = Equipo.browse(1)
>>> equipo.write({'name': 'laptop ABC'})
True
>>> env.cr.commit()

Equipo.search([('categoria', '=', 'otro')]).write({'estado': 'mantenimiento'})
True
>>> env.cr.commit()

Equipo.create({
    'name': "Monitor SAMNSUM 55 PULGADAS",
    'codigo': 'mon021',
    'categoria': 'otro',
    'prestamo_ids': [
        Command.create({'solicitante_id': 1, 'fecha_prestamo': '2026-12-01'}),
        Command.create({'solicitante_id': 2, 'fecha_prestamo': '2026-12-12'}),
    ]
})

etiqueta_para_eliminar = Etiqueta.browse(6)
etiqueta_para_eliminar.unlink()

Equipo.search_read([('estado', '=', 'disponible')], ['name', 'codigo', 'categoria'])

env['equipo.prestamos.prestamo'].read_group(domain=[], groupby=['estado'], aggregates=['id:count'],)

Equipo.search_read([('estado', '=', 'disponible')], ['name', 'codigo', 'categoria'])

env['equipo.prestamos.prestamo'].read_group(domain=[], groupby=['estado'], aggregates=['id:count'],)


env['equipo_prestamos.prestamo']._read_group(
    domain=[('estado', '!=', 'devuelto')],
    groupby=['persona_recibe', 'fecha_prestamo:month'],
    aggregates=['id:count'],
)

contador = env['equipo_prestamos.prestamo']._read_group(
    domain=[('estado', '!=', 'devuelto')],
    groupby=['persona_recibe', 'fecha_prestamo:month'],
    aggregates=['id:count'],
)

Prestamo = env['equipo_prestamos.prestamo']
Equipo = env['equipo_prestamos.equipo_prestamos']
#para calcular el número de préstamos por solicitante y mes

env['equipo.prestamos.prestamo']._read_group(
    domain=[('estado', '!=', 'devuelto')],
    groupby=['solicitante_id', 'fecha_prestamo:month'],
    aggregates=['id:count'],
)

env['equipo.prestamos.prestamo']._read_group(
    domain=[('estado', '!=', 'devuelto')],
    groupby=['solicitante_id', 'fecha_prestamo:month'],
    aggregates=['id:count_distinct'],
)


Prestamo._read_group(domain=[], groupby=[], aggregates=['dias_atraso:sum'])
Prestamo._read_group(domain=[], groupby=[], aggregates=['dias_atraso:avg'])
Prestamo._read_group(domain=[], groupby=[], aggregates=['dias_atraso:min', 'dias_atraso:max'])


