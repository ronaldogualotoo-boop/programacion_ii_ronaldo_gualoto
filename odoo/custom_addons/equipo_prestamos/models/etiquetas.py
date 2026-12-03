from odoo import fields, models


class Etiqueta(models.Model):
    _name = 'equipo_prestamos.etiqueta'
    _description = 'Categoría de equipo'
    _order = 'name'

    name = fields.Char(string='Nombre', required=True)
    description = fields.Text(string='Descripción')
    equipo_ids = fields.One2many(
        'equipo_prestamos.equipo_prestamos',
        'etiqueta_id',
        string='Equipos',
    )
