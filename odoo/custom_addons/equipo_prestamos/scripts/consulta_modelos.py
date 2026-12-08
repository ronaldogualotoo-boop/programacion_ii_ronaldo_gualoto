#Instancia de modelo
Etiqueta=env['equipo.prestamos.etiqueta']
#recuperar datos de la base de datos
etiquetas=Etiqueta.search([])
#imprimir ids
etiquetas
etiquetas.ids
# ver
etiquetas.mapped('name')
