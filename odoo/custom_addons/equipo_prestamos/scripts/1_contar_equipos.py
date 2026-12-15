# -*- coding: utf-8 -*-

Equipo = env['equipo.prestamos.equipo']
Prestamo = env['equipo.prestamos.prestamo']

print('Equipos : ', Equipo.search_count([]))
print('Prestamos : ', Prestamo.search_count([]))
print('Prestamos activos : ', Prestamo.search_count([('estado', '=', 'activo')]))

exec(open('/home/alumnos/Documents/programacion_ii_ronaldo_gualoto/odoo/custom_addons/equipo_prestamos/scripts/2_listar_equipos.py', encoding='utf-8').read())