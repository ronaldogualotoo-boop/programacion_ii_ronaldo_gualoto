# -*- coding: utf-8 -*-

Equipo = env['equipo_prestamos.equipo_prestamos']
etiquetas = dict(Equipo._fields['estado'].selection)

equipos = Equipo.search([])
print(f'{len(equipos)} equipos registrados\n')

for estado, etiqueta in etiquetas.items():
    grupo = equipos.filtered(lambda e, est=estado: e.estado == est)
    print(f'{etiqueta} ({len(grupo)})')
    for equipo in grupo: 
        print(f' {equipo.codigo_equipo or "sin código":<12} {equipo.name}')
    print("__===__")

